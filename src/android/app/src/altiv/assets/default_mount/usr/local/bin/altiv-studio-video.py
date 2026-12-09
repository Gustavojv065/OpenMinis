#!/usr/bin/env python3
"""Compose an offline MP4 from a local JSON timeline, stills and optional audio."""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import textwrap

FORMATS = {"16:9": (960, 540), "9:16": (540, 960), "1:1": (640, 640)}
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".webp"}
AUDIO_FORMATS = {".aac": "aac", ".m4a": "mov", ".mp3": "mp3", ".ogg": "ogg", ".wav": "wav"}
PALETTE = ("172447", "264653", "432371", "254532")
FPS = 24


def local_media(project, name, extensions):
    if not isinstance(name, str) or not name or Path(name).is_absolute():
        raise ValueError("Media paths must be relative to the timeline directory")
    path = (project / name).resolve()
    if not path.is_relative_to(project) or path.suffix.lower() not in extensions:
        raise ValueError("Unsupported media path or file type")
    if not path.is_file() or not 0 < path.stat().st_size <= 32 * 1024 * 1024:
        raise ValueError("Media is missing, empty or larger than 32 MiB")
    return path


def load_timeline(source):
    with source.open("rb") as handle:
        data = handle.read(32769)
    if len(data) > 32768:
        raise ValueError("Timeline exceeds 32 KiB")
    timeline = json.loads(data.decode("utf-8"))
    if not isinstance(timeline, dict):
        raise ValueError("Timeline must be a JSON object")
    ratio = timeline.get("ratio", "16:9")
    if not isinstance(ratio, str) or ratio not in FORMATS:
        raise ValueError("Ratio must be 16:9, 9:16 or 1:1")
    raw_scenes = timeline.get("scenes")
    if not isinstance(raw_scenes, list) or not 1 <= len(raw_scenes) <= 10:
        raise ValueError("Provide 1 to 10 scenes")
    scenes = []
    for index, scene in enumerate(raw_scenes):
        if not isinstance(scene, dict):
            raise ValueError("Each scene must be a JSON object")
        seconds = scene.get("seconds")
        if type(seconds) is not int or not 1 <= seconds <= 30:
            raise ValueError("Scene duration must be 1 to 30 whole seconds")
        caption = scene.get("caption", "")
        if not isinstance(caption, str) or len(caption) > 96 or any(
            ord(character) < 32 for character in caption
        ):
            raise ValueError("Captions must be a single line of up to 96 characters")
        background = scene.get("background", PALETTE[index % len(PALETTE)])
        if not isinstance(background, str) or not re.fullmatch("[0-9A-Fa-f]{6}", background):
            raise ValueError("Scene background must be a six-digit hex color")
        image = local_media(source.parent, scene["image"], IMAGE_TYPES) if "image" in scene else None
        scenes.append((seconds, caption, background, image))
    duration = sum(scene[0] for scene in scenes)
    if duration > 60:
        raise ValueError("Total timeline duration must not exceed 60 seconds")
    audio = local_media(source.parent, timeline["audio"], AUDIO_FORMATS) if "audio" in timeline else None
    return FORMATS[ratio], duration, scenes, audio


def ffmpeg(directory, *arguments):
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-filter_threads", "2",
         *arguments],
        cwd=directory, check=True, timeout=180,
    )


def render_scene(directory, scene, size, index):
    seconds, caption, background, image = scene
    width, height = size
    if image is None:
        source = ["-f", "lavfi", "-i", f"color=c=0x{background}:s={width}x{height}:r={FPS}"]
        filters = []
    else:
        # The single decoded image is extended to the scene duration, independent of its format.
        source = ["-protocol_whitelist", "file", "-f", "image2", "-pattern_type", "none", "-i", str(image)]
        filters = [
            f"scale={width}:{height}:force_original_aspect_ratio=decrease",
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2:color=0x{background}",
            f"fps={FPS}", f"tpad=stop_mode=clone:stop_duration={seconds}",
        ]
    filters.append("setsar=1")
    if caption:
        lines = textwrap.wrap(caption, width=25 if width <= 640 else 34)
        (directory / "caption.txt").write_text("\n".join(lines), encoding="utf-8")
        filters.append(
            f"drawtext=fontfile=font.ttf:textfile=caption.txt:expansion=none:"
            f"fontcolor=white:fontsize={width // 24}:line_spacing=6:"
            "box=1:boxcolor=black@0.8:boxborderw=12:x=(w-tw)/2:y=h-th-h/10"
        )
    filters.extend(("fade=t=in:d=0.25", f"fade=t=out:st={seconds - 0.25}:d=0.25"))
    ffmpeg(
        directory, *source, "-vf", ",".join(filters), "-t", str(seconds), "-an",
        "-threads", "2", "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
        f"scene-{index}.mp4",
    )


def render(source, output):
    if output.suffix.lower() != ".mp4" or output.exists() or output.is_symlink():
        raise ValueError("Choose a new output filename ending in .mp4")
    size, duration, scenes, audio = load_timeline(source.resolve())
    with tempfile.TemporaryDirectory(prefix=".altiv-render-", dir=output.parent) as temporary:
        directory = Path(temporary).resolve()
        if any(scene[1] for scene in scenes):
            import reportlab
            shutil.copyfile(Path(reportlab.__file__).parent / "fonts" / "Vera.ttf", directory / "font.ttf")
        for index, scene in enumerate(scenes):
            render_scene(directory, scene, size, index)
        (directory / "scenes.txt").write_text(
            "".join(f"file scene-{index}.mp4\n" for index in range(len(scenes))), encoding="ascii"
        )
        mix = [] if audio is None else [
            "-protocol_whitelist", "file", "-f", AUDIO_FORMATS[audio.suffix.lower()],
            "-i", str(audio), "-map", "0:v:0", "-map", "1:a:0",
            "-af", "apad", "-c:a", "aac", "-b:a", "128k",
        ]
        ffmpeg(
            directory, "-f", "concat", "-safe", "1", "-i", "scenes.txt",
            *mix, "-t", str(duration), "-c:v", "copy", "-movflags", "+faststart", "final.mp4",
        )
        probe = subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries",
             "stream=codec_name,codec_type,width,height:format=duration", "-of", "json", "final.mp4"],
            cwd=directory, capture_output=True, check=True, timeout=15,
        )
        result = json.loads(probe.stdout)
        streams = result["streams"]
        video = streams[0]
        if (video.get("codec_name") != "h264" or (video.get("width"), video.get("height")) != size
                or abs(float(result["format"]["duration"]) - duration) > 0.1
                or (audio is not None and not any(s["codec_type"] == "audio" for s in streams))):
            raise ValueError("Rendered MP4 did not match the timeline")
        output.absolute().hardlink_to(directory / "final.mp4")
    return {
        "status": "completed", "output": str(output.resolve()), "duration": duration,
        "width": size[0], "height": size[1], "audio": audio is not None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path, help="JSON with ratio, optional audio and scenes")
    parser.add_argument("output", type=Path, help="New .mp4 file")
    args = parser.parse_args()
    try:
        result = render(args.timeline, args.output)
    except (ValueError, OSError, ImportError, subprocess.SubprocessError) as error:
        parser.exit(1, f"Render failed: {error}\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
