#!/usr/bin/env python3
"""Read-only release audit for an ALTIV ARM64 APK.

Usage: python3 scripts/audit_altiv_apk.py path/to/app-altiv-debug.apk
Does not require Android SDK or third-party packages.
"""
import argparse
import re
import sys
import zipfile

EXPECTED_SKILLS = 93
REQUIRED_ASSETS = (
    "assets/default_mount/usr/local/bin/altiv-document.py",
    "assets/default_mount/usr/local/bin/altiv-video.py",
    "assets/default_mount/usr/local/bin/altiv-media-check",
)

def audit(path):
    errors = []
    with zipfile.ZipFile(path) as apk:
        names = apk.namelist()
        skills = [name for name in names if re.fullmatch(
            r"assets/altiv-skills/skills/[^/]+/SKILL\.md", name)]
        print(f"Native ALTIV skills: {len(skills)}/{EXPECTED_SKILLS}")
        if len(skills) != EXPECTED_SKILLS:
            errors.append("Native skill count differs from 93")
        for asset in REQUIRED_ASSETS:
            present = asset in names
            print(f"{'OK' if present else 'MISSING'}: {asset}")
            if not present:
                errors.append(f"Missing asset: {asset}")
        for suffix in ("ffmpeg", "ffprobe"):
            present = any(re.search(r"/(?:usr/bin|bin)/" + suffix + r"$", n)
                          for n in names)
            print(f"{'OK' if present else 'MISSING'}: {suffix}")
            if not present:
                errors.append(f"Missing media binary: {suffix}")
        # Historical package IDs, licenses and migration paths may still
        # legitimately contain Minis. Never replace them blindly.
        resource_candidates = [n for n in names if n.startswith("res/") and
                               (n.endswith(".xml") or n.endswith(".txt"))]
        visible_hits = []
        for name in resource_candidates:
            data = apk.read(name)
            if b"Minis" in data or b"minis-mcp-cli" in data:
                visible_hits.append(name)
        if visible_hits:
            print("Review possible legacy branding resources:", ", ".join(visible_hits[:20]))
        print("Note: UI branding, OAuth and media quality require device tests.")
    if errors:
        for error in errors:
            print("FAIL:", error, file=sys.stderr)
        return 1
    print("PASS: packaged capability baseline verified")
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("apk", help="APK file to inspect")
    args = parser.parse_args()
    sys.exit(audit(args.apk))
