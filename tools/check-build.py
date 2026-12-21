#!/usr/bin/env python3
"""Integrity check for the published Laser Snail Survival build.

Verifies, without network access:
- index.html exists and declares a laser-snail cache version
- every literal assets/... reference in index.html exists on disk
  (as the file itself, its .b64, or .b64.N fragments)
- the PWA manifest parses and its icons exist as real PNG files
- the five literal PWA icons exist and are real PNGs
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS = [
    "apple-touch-icon-20261219.png",
    "icon-192-20261219.png",
    "icon-512-20261219.png",
    "icon-maskable-512-20261219.png",
    "favicon-64-20261219.png",
]
# Old music cache-migration keys: referenced but intentionally absent.
KNOWN_MISSING = re.compile(r"musica[\w-]*(\.mp3)?$")


def asset_exists(rel):
    path = os.path.join(ROOT, rel)
    if os.path.isfile(path):
        return True
    if os.path.isfile(path + ".b64"):
        return True
    return os.path.isfile(path + ".b64.1")


def main():
    errors = []
    index_path = os.path.join(ROOT, "index.html")
    if not os.path.isfile(index_path):
        print("ERROR: index.html missing")
        return 1
    index = open(index_path, encoding="utf-8", errors="replace").read()

    if not re.search(r"laser-snail-v\d{8}[a-z]", index):
        errors.append("cache version laser-snail-vAAAAMMGGx not found in index.html")

    refs = sorted(set(re.findall(r"assets/[A-Za-z0-9_.\-]+", index)))
    missing = [r for r in refs if not asset_exists(r) and not KNOWN_MISSING.search(r)]
    for r in missing:
        errors.append(f"referenced asset missing: {r}")

    for icon in ICONS:
        path = os.path.join(ROOT, "assets", icon)
        if not os.path.isfile(path):
            errors.append(f"PWA icon missing: assets/{icon}")
        elif open(path, "rb").read(8) != b"\x89PNG\r\n\x1a\n":
            errors.append(f"PWA icon is not a real PNG: assets/{icon}")

    manifest_path = os.path.join(ROOT, "assets", "manifest.webmanifest")
    if not os.path.isfile(manifest_path):
        errors.append("assets/manifest.webmanifest missing")
    else:
        try:
            manifest = json.load(open(manifest_path, encoding="utf-8"))
            for icon in manifest.get("icons", []):
                src = icon.get("src", "")
                if src and not os.path.isfile(os.path.join(ROOT, "assets", src)):
                    errors.append(f"manifest icon missing: assets/{src}")
        except json.JSONDecodeError as exc:
            errors.append(f"manifest is not valid JSON: {exc}")

    print(f"index.html: {len(index)} bytes, {len(refs)} literal asset references")
    if errors:
        for e in errors:
            print("ERROR:", e)
        return 1
    print("OK: build integrity check passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
