#!/usr/bin/env python3
"""Build the lobby TV page.

    python build.py                      # slides.json + template.html -> index.html
    python build.py --data other.json --out site/index.html

Validates slides.json against the format described in HANDOFF.md, then embeds it
into template.html so index.html is a single self-contained file.
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BLOCK_TYPES = {"schedule", "event", "text", "list"}
MAX_WORDS_WARN = 95  # above this a slide gets small on screen; consider splitting


def words(obj) -> int:
    if isinstance(obj, str):
        return len(obj.split())
    if isinstance(obj, list):
        return sum(words(x) for x in obj)
    if isinstance(obj, dict):
        return sum(words(v) for k, v in obj.items() if k not in {"type", "col", "highlight", "id", "seconds", "columns", "image"})
    return 0


def validate(data: dict) -> list[str]:
    errs, warns = [], []
    meta = data.get("meta")
    if not isinstance(meta, dict):
        errs.append("missing 'meta' object")
    else:
        for key in ("week_label", "always"):
            if not meta.get(key):
                errs.append(f"meta.{key} is required")
        for a in meta.get("always", []):
            if not {"label", "value"} <= set(a):
                errs.append(f"meta.always item needs label and value: {a}")
    slides = data.get("slides")
    if not slides:
        errs.append("no slides")
    for n, s in enumerate(slides or [], 1):
        tag = f"slide {n} ({s.get('id', '?')})"
        if not s.get("title"):
            errs.append(f"{tag}: missing title")
        if s.get("columns", 1) not in (1, 2):
            errs.append(f"{tag}: columns must be 1 or 2")
        for b in s.get("blocks", []):
            if b.get("type") not in BLOCK_TYPES:
                errs.append(f"{tag}: unknown block type {b.get('type')!r}")
            if b.get("type") == "schedule":
                for r in b.get("rows", []):
                    if "time" not in r or "label" not in r:
                        errs.append(f"{tag}: schedule row needs time and label: {r}")
            if b.get("type") == "event" and not b.get("title"):
                errs.append(f"{tag}: event needs a title")
            if s.get("columns") == 2 and b.get("col") not in (1, 2):
                errs.append(f"{tag}: in a 2-column slide every block needs col 1 or 2")
        img = s.get("image")
        if img is not None and not (isinstance(img, dict) and str(img.get("src", "")).startswith("https://")):
            errs.append(f"{tag}: image needs an https:// src")
        txt = json.dumps({k: v for k, v in s.items() if k != "image"})
        if "http" in txt or "www." in txt or "click here" in txt.lower():
            errs.append(f"{tag}: contains a link or 'click here' - links are not shown on the TV")
        w = words(s)
        if w > MAX_WORDS_WARN:
            warns.append(f"{tag}: {w} words - consider splitting into two slides")
    for w in warns:
        print("WARNING:", w)
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=HERE / "slides.json", type=Path)
    ap.add_argument("--template", default=HERE / "template.html", type=Path)
    ap.add_argument("--out", default=HERE / "index.html", type=Path)
    args = ap.parse_args()

    data = json.loads(args.data.read_text(encoding="utf-8"))
    errs = validate(data)
    if errs:
        for e in errs:
            print("ERROR:", e)
        return 1

    # Escape "</" so the JSON can't close the <script> tag early.
    payload = json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/")
    tpl = args.template.read_text(encoding="utf-8")
    marker = "/*__SLIDES_JSON__*/"
    if tpl.count(marker) != 1:
        print("ERROR: template marker missing")
        return 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(tpl.replace(marker, payload), encoding="utf-8")
    print(f"Built {args.out} with {len(data['slides'])} slides")
    return 0


if __name__ == "__main__":
    sys.exit(main())
