"""Integration tests for real local MP4 export and timeline validation."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SCRIPT = (Path(__file__).resolve().parents[2] /
          "src/android/app/src/altiv/assets/default_mount/usr/local/bin/altiv-studio-video.py")
spec = importlib.util.spec_from_file_location("altiv_studio_video", SCRIPT)
video = importlib.util.module_from_spec(spec)
spec.loader.exec_module(video)


class StudioVideoTests(unittest.TestCase):
    def test_limits_and_local_inputs(self):
        with tempfile.TemporaryDirectory() as folder:
            timeline = Path(folder) / "timeline.json"
            for scene in ({"seconds": True}, {"seconds": 61},
                          {"seconds": 2, "image": "../outside.png"},
                          {"seconds": 2, "image": "https://example.com/photo.jpg"}):
                with self.subTest(scene=scene):
                    timeline.write_text(json.dumps({"scenes": [scene]}))
                    with self.assertRaises(ValueError):
                        video.load_timeline(timeline)
            timeline.write_text(json.dumps({"scenes": [{"seconds": 30}] * 3}))
            with self.assertRaises(ValueError):
                video.load_timeline(timeline)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "requires FFmpeg")
    def test_export_video_with_image_captions_and_audio(self):
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder)
            ffmpeg = ["ffmpeg", "-loglevel", "error", "-nostdin"]
            subprocess.run(ffmpeg + ["-f", "lavfi", "-i", "color=c=red:s=100x60",
                                     "-frames:v", "1", "-threads", "1", str(project / "photo.png")],
                           check=True)
            subprocess.run(ffmpeg + ["-f", "lavfi", "-i", "sine=frequency=440:duration=1",
                                     str(project / "voice.wav")], check=True)
            source = project / "timeline.json"
            output = project / "commercial.mp4"
            source.write_text(json.dumps({
                "ratio": "9:16", "audio": "voice.wav",
                "scenes": [
                    {"seconds": 1, "caption": "Café: sabor 100%"},
                    {"seconds": 2, "caption": "Visite hoje", "image": "photo.png"},
                ],
            }))
            result = video.render(source, output)
            self.assertEqual(("completed", 3, 540, 960, True), (
                result["status"], result["duration"], result["width"], result["height"], result["audio"],
            ))
            subprocess.run(ffmpeg + ["-xerror", "-i", str(output), "-f", "null", "-"], check=True)
            original = output.read_bytes()
            with self.assertRaises(ValueError):
                video.render(source, output)
            self.assertEqual(original, output.read_bytes())
