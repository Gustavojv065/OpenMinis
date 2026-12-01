#!/usr/bin/env python3
"""Generate video through HeyGen and retrieve the finished MP4 by video ID."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import NamedTemporaryFile
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


API = "https://api.heygen.com/v3/models/videos"
MAX_VIDEO_BYTES = 150 * 1024 * 1024


class NoRedirect(HTTPRedirectHandler):
    """Keep credentials on the explicitly configured API host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class HttpsDownload(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not secure_url(newurl):
            raise ValueError("Video download redirected to an invalid destination")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def secure_url(url: str) -> bool:
    try:
        parsed = urlsplit(url)
        return parsed.scheme == "https" and bool(parsed.hostname) and not (
            parsed.username or parsed.password
        )
    except ValueError:
        return False


def call_api(path: str, key: str, payload: dict | None = None) -> dict:
    body = json.dumps(payload).encode("utf-8") if payload is not None else None
    request = Request(API + path, data=body, headers={
        "X-Api-Key": key, "Accept": "application/json", "Content-Type": "application/json",
    })
    with build_opener(NoRedirect).open(request, timeout=30) as response:
        data = json.loads(response.read(512 * 1024))
    result = data.get("data", data) if isinstance(data, dict) else None
    if not isinstance(result, dict):
        raise ValueError("HeyGen returned an invalid video response")
    return result


def download_mp4(url: str, output: Path) -> None:
    if not secure_url(url):
        raise ValueError("HeyGen did not provide a valid HTTPS download")
    if output.suffix.lower() != ".mp4":
        raise ValueError("The output path must end in .mp4")

    with NamedTemporaryFile(dir=output.parent, prefix=".altiv-video-", delete=False) as pending:
        temporary = Path(pending.name)
        try:
            # The signed download URL is fetched without the API key.
            with build_opener(HttpsDownload).open(url, timeout=30) as response:
                total = 0
                while block := response.read(1024 * 1024):
                    total += len(block)
                    if total > MAX_VIDEO_BYTES:
                        raise ValueError("The download exceeds the 150 MiB limit")
                    pending.write(block)
            pending.close()
            verified = subprocess.run(
                ["ffprobe", "-v", "error", "-select_streams", "v:0",
                 "-show_entries", "stream=codec_type:format=format_name", "-of", "json", str(temporary)],
                capture_output=True, check=False,
            )
            info = json.loads(verified.stdout) if verified.returncode == 0 else {}
            formats = info.get("format", {}).get("format_name", "").split(",")
            if "mp4" not in formats or not info.get("streams"):
                raise ValueError("The provider response is not a playable MP4")
            os.link(temporary, output)
        finally:
            temporary.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("create", help="Submit one billable video generation")
    create.add_argument("--prompt-file", type=Path, required=True)
    create.add_argument("--duration", type=int, choices=range(5, 16), default=5)
    create.add_argument("--aspect-ratio", choices=["16:9", "9:16", "1:1"], default="16:9")
    create.add_argument("--approve-credits", action="store_true", required=True)
    for command in ("status", "download"):
        subparser = commands.add_parser(command)
        subparser.add_argument("video_id")
        if command == "download":
            subparser.add_argument("output", type=Path)
    args = parser.parse_args()
    key = os.environ.get("HEYGEN_API_KEY", "").strip()
    if not key:
        parser.error("Set HEYGEN_API_KEY in the app's Environment Variables")

    try:
        if args.command == "create":
            prompt = args.prompt_file.read_text(encoding="utf-8").strip()
            if not 1 <= len(prompt) <= 5000:
                raise ValueError("Prompt must contain between 1 and 5000 characters")
            result = call_api("", key, {
                "model": "heygen-video-1", "mode": "text_to_video", "prompt": prompt,
                "duration": args.duration, "resolution": "480p", "aspect_ratio": args.aspect_ratio,
            })
            video_id = result.get("video_id")
            if not isinstance(video_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", video_id):
                raise ValueError("HeyGen did not return a valid video ID")
            print(json.dumps({"video_id": video_id, "status": "submitted"}))
            return

        if not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", args.video_id):
            raise ValueError("Invalid video ID")
        result = call_api(f"/{args.video_id}", key)
        status = result.get("status")
        if not isinstance(status, str) or not status:
            raise ValueError("HeyGen did not return a video status")
        if args.command == "status":
            print(json.dumps({"video_id": args.video_id, "status": status}))
            return
        if status != "completed":
            raise ValueError(f"Video cannot be downloaded while its status is {status}")
        url = result.get("video_url")
        if not isinstance(url, str):
            raise ValueError("HeyGen did not return the finished video URL")
        download_mp4(url, args.output)
        print(json.dumps({"video_id": args.video_id, "status": status, "output": str(args.output)}))
    except HTTPError as error:
        parser.exit(1, f"Media request failed (HTTP {error.code})\n")
    except URLError:
        parser.exit(1, "Media service connection failed\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
