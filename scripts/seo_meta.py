#!/usr/bin/env python3
"""Apply the hand-written titles and descriptions in scripts/seo_meta.json, then check every page.

Bing Webmaster Tools reports a title over 70 characters or a meta description outside 25-160
characters as an SEO error, so every indexable page must stay within those limits.

    python3 scripts/seo_meta.py           apply seo_meta.json, then check (exit 1 on problems)
    python3 scripts/seo_meta.py --check   check only (used by .github/workflows/seo-check.yml)

Run it after scripts/build_localized_site.py, which would otherwise bring back the long
machine-translated texts.
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TITLE_MAX = 70
DESCRIPTION_MIN, DESCRIPTION_MAX = 25, 160

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
DESCRIPTION_RE = re.compile(r'(<meta name="description" content=")([^"]*)(")')
NOINDEX_RE = re.compile(r'<meta name="robots" content="[^"]*noindex', re.I)


def attr(text: str) -> str:
    return html.escape(text, quote=True)


def apply() -> int:
    overrides = json.loads((ROOT / "scripts/seo_meta.json").read_text(encoding="utf-8"))
    changed = 0
    for path, meta in overrides.items():
        if path.startswith("_"):
            continue
        file = ROOT / path
        text = original = file.read_text(encoding="utf-8")
        if "title" in meta:
            text = TITLE_RE.sub(lambda _: f"<title>{html.escape(meta['title'], quote=False)}</title>", text, count=1)
        if "description" in meta:
            if not DESCRIPTION_RE.search(text):
                raise SystemExit(f"{path}: no meta description tag to replace")
            text = DESCRIPTION_RE.sub(lambda m: m.group(1) + attr(meta["description"]) + m.group(3), text, count=1)
        if text != original:
            file.write_text(text, encoding="utf-8")
            changed += 1
    return changed


def check() -> list[str]:
    problems = []
    for file in sorted(ROOT.glob("**/*.html")):
        rel = file.relative_to(ROOT).as_posix()
        if rel.startswith((".git/", "node_modules/")):
            continue
        text = file.read_text(encoding="utf-8")
        if NOINDEX_RE.search(text):
            continue
        title_match = TITLE_RE.search(text)
        title = html.unescape(title_match.group(1).strip()) if title_match else ""
        desc_match = DESCRIPTION_RE.search(text)
        description = html.unescape(desc_match.group(2)) if desc_match else ""
        if not title:
            problems.append(f"{rel}: missing title")
        elif len(title) > TITLE_MAX:
            problems.append(f"{rel}: title is {len(title)} characters (max {TITLE_MAX}): {title}")
        if not DESCRIPTION_MIN <= len(description) <= DESCRIPTION_MAX:
            problems.append(
                f"{rel}: description is {len(description)} characters ({DESCRIPTION_MIN}-{DESCRIPTION_MAX}): {description}"
            )
    return problems


def main() -> None:
    if "--check" not in sys.argv:
        print(f"applied seo_meta.json to {apply()} page(s)")
    problems = check()
    for problem in problems:
        print(problem)
    if problems:
        raise SystemExit(f"{len(problems)} page(s) outside the title/description limits")
    print("all indexable pages are within the title and description limits")


if __name__ == "__main__":
    main()
