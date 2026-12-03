#!/usr/bin/env python3
"""Render every slide of index.html at TV resolution and report fit/timing.

    pip install playwright && python -m playwright install chromium   # once
    python check_render.py                     # screenshots -> shots/
    python check_render.py --page index.html --out shots

Exits non-zero if any slide still overflows after auto-shrink, or was shrunk
below 80% (text too small to read from across a lobby).
"""
import argparse
import json
import shutil
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
MIN_OK_SCALE = 0.80


def launch(p):
    try:
        return p.chromium.launch()
    except Exception:
        chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
        if not chrome:
            raise
        return p.chromium.launch(executable_path=chrome)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--page", default=HERE / "index.html", type=Path)
    ap.add_argument("--out", default=HERE / "shots", type=Path)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    url = args.page.resolve().as_uri()

    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page(viewport={"width": args.width, "height": args.height})
        page.goto(url + "?slide=1")
        page.wait_for_function("window.__report", timeout=20000)  # graphics load first (max 8 s)
        report = page.evaluate("window.__report")
        for r in report:
            page.goto(f"{url}?slide={r['n']}")
            page.wait_for_function("window.__report", timeout=20000)
            page.wait_for_timeout(1200)  # let the fade-in finish
            page.screenshot(path=str(args.out / f"slide{r['n']:02d}.png"))
        browser.close()

    bad = False
    total = 0
    print(f"{'#':>2}  {'secs':>4}  {'words':>5}  {'scale':>5}  title")
    for r in report:
        flag = ""
        if r["overflow"]:
            flag, bad = "  <-- OVERFLOWS: split this slide", True
        elif r["fit_scale"] < MIN_OK_SCALE:
            flag, bad = "  <-- text shrunk too far: split or trim", True
        total += r["seconds"]
        img = f"  [image {r['image']}]" if r.get("image") else ""
        print(f"{r['n']:>2}  {r['seconds']:>4}  {r['words']:>5}  {r['fit_scale']:>5.2f}  {r['title']}{img}{flag}")
    print(f"Full loop: {total // 60}m {total % 60}s.  Screenshots in {args.out}/")
    (args.out / "report.json").write_text(json.dumps(report, indent=1))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
