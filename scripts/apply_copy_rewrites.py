#!/usr/bin/env python3
"""Replace machine-translated texts with the hand-written versions in scripts/copy_rewrites.json.

Each page has a list of [old, new] pairs, matched exactly in the HTML. A key with a wildcard
(for example "de/**/*.html") applies its pairs to every matching page, wherever they occur. Run it after
scripts/build_localized_site.py (which regenerates the machine translations). A pair whose
old text is missing is reported, unless the new text is already there (already applied).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    data = json.loads((ROOT / "scripts/copy_rewrites.json").read_text(encoding="utf-8"))
    missing = 0
    for path, pairs in data.items():
        if path.startswith("_"):
            continue
        if "*" in path:
            total = 0
            for file in sorted(ROOT.glob(path)):
                text = file.read_text(encoding="utf-8")
                new_text = text
                for old, new in pairs:
                    new_text = new_text.replace(old, new)
                if new_text != text:
                    file.write_text(new_text, encoding="utf-8")
                    total += 1
            print(f"{path}: {total} page(s) changed")
            continue
        file = ROOT / path
        text = file.read_text(encoding="utf-8")
        changed = 0
        for old, new in pairs:
            if old in text:
                text = text.replace(old, new)
                changed += 1
            elif new not in text:
                missing += 1
                print(f"{path}: not found: {old[:80]}")
        file.write_text(text, encoding="utf-8")
        print(f"{path}: {changed} replaced")
    if missing:
        sys.exit(f"{missing} text(s) not found")


if __name__ == "__main__":
    main()
