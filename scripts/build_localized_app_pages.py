#!/usr/bin/env python3
"""Build the localized nurse-app comparison pages from scripts/comparison_pages/<lang>.json.

Each JSON file holds one language: the page texts, the interface labels and the apps, with facts
taken from that country's App Store listings (read in full) and Google Play / developer sites for
Android, checked on the date in the file. Re-check every 4-8 weeks.

Rules: an app with paid plans is "free download; <price>" in the page's language, ours included
(the nurse app has no free tier). Only say an app lacks something when its full listing doesn't
mention it. Never claim Android without seeing the Google Play listing or the developer's site.
"""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://myshiftplanner.app"


def e(text: str) -> str:
    return html.escape(text, quote=False)


def a(text: str) -> str:
    return html.escape(text, quote=True)


def app_section(c: dict, app: dict, number: int) -> str:
    ui = c["ui"]
    link = (
        ui["our_app_link"]
        if app.get("ours")
        else f'<a class="text-link" href="{a(app["store"])}" target="_blank" rel="noopener noreferrer">{e(ui["store_link"].format(name=app["name"]))}</a>'
    )
    good = "".join(f"<li>{e(x)}</li>" for x in app["good"])
    consider = "".join(f"<li>{e(x)}</li>" for x in app["consider"])
    anchor = app["name"].lower().replace(" ", "-")
    return (
        f'<h2 id="{a(anchor)}">{number}. {e(app["name"])}</h2>'
        f"<p><strong>{e(ui['best_for'])}:</strong> {e(app['best_for'])}.</p>"
        f"<p>{e(app['summary'])}</p>"
        f"<p><strong>{e(ui['price'])}:</strong> {e(app['price'])}. <strong>{e(ui['platforms'])}:</strong> {e(app['platforms'])}. <strong>{e(ui['rating'])}:</strong> {e(app['rating'])}.</p>"
        f"<h3>{e(ui['good'])}</h3><ul>{good}</ul><h3>{e(ui['consider'])}</h3><ul>{consider}</ul><p>{link}</p>"
    )


def table(c: dict) -> str:
    ui = c["ui"]
    rows = "".join(
        f"<tr><th scope=\"row\">{e(x['name'])}</th><td>{e(x['best_for'])}</td><td>{e(x['price'])}</td><td>{e(x['platforms'])}</td><td>{e(x['rating'])}</td></tr>"
        for x in c["apps"]
    )
    head = "".join(f'<th scope="col">{e(ui[k])}</th>' for k in ("th_app", "th_best", "th_price", "th_platforms", "th_rating"))
    return (
        '<div class="comparison-table-wrap"><table class="comparison-table">'
        f"<caption>{e(ui['table_caption'].format(date=c['checked_human']))}</caption>"
        f"<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>"
    )


def schema(c: dict) -> str:
    ui = c["ui"]
    url = f"{BASE}/{c['slug']}/"
    graph = [
        {
            "@type": "Article",
            "headline": c["h1"],
            "description": c["description"],
            "inLanguage": c["lang"],
            "datePublished": c.get("published", c["checked"]),
            "dateModified": c["checked"],
            "author": {"@type": "Organization", "name": "My Shift Planner", "url": f"{BASE}{ui['about_url']}"},
            "publisher": {"@type": "Organization", "name": "My Shift Planner"},
            "mainEntityOfPage": url,
        },
        {
            "@type": "ItemList",
            "name": ui["list_name"],
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": x["name"], "url": x.get("url") or x["store"]}
                for i, x in enumerate(c["apps"])
            ],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "My Shift Planner", "item": f"{BASE}{ui['home_url']}"},
                {"@type": "ListItem", "position": 2, "name": ui["crumb_guides"], "item": f"{BASE}{ui['guides_url']}"},
                {"@type": "ListItem", "position": 3, "name": ui["crumb_page"], "item": url},
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in c["faq"]
            ],
        },
    ]
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + body.replace("</", "<\\/") + "</script>"


def page(c: dict) -> str:
    ui = c["ui"]
    url = f"{BASE}/{c['slug']}/"
    date = c["checked_human"]
    sections = "".join(app_section(c, x, i + 1) for i, x in enumerate(c["apps"]))
    faq = "".join(f"<h3>{e(q)}</h3><p>{e(ans)}</p>" for q, ans in c["faq"])
    choose = "".join(f"<li><strong>{e(k)}:</strong> {e(v)}</li>" for k, v in c["choose"])
    aside = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in ui["aside_links"])
    return f"""<!DOCTYPE html>
<html lang="{c['lang']}">
  <head>
    <script src="/assets/js/analytics.js" defer></script>
    <script src="/assets/js/attribution.js" defer></script><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="icon" type="image/png" sizes="32x32" href="/assets/images/favicon-nurse-32.png"><link rel="apple-touch-icon" sizes="180x180" href="/assets/images/apple-touch-icon-nurse.png">
    <title>{e(c['title'])}</title>
    <meta name="description" content="{a(c['description'])}">
    <meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{url}">
    <meta property="og:type" content="article"><meta property="og:locale" content="{c['og_locale']}"><meta property="og:site_name" content="My Shift Planner"><meta property="og:title" content="{a(c['h1'])}"><meta property="og:description" content="{a(c['description'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/images/social/my-nurse-shift-planner.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{a(ui['og_image_alt'])}">
    <meta name="twitter:image" content="{BASE}/assets/images/social/my-nurse-shift-planner.jpg"><meta name="twitter:card" content="summary_large_image">
    <link rel="preload" href="/assets/fonts/nunito-latin-variable.woff2" as="font" type="font/woff2" crossorigin>
    {schema(c)}
    <link rel="stylesheet" href="/assets/css/styles.css">
  </head>
  <body><div class="site-shell">
    {ui['header']}
    <main>
      <section class="guide-hero"><div class="section-inner"><div class="glass-card guide-hero-card"><nav class="breadcrumb" aria-label="{a(ui['breadcrumb_label'])}"><a href="{ui['home_url']}">{e(ui['crumb_home'])}</a><span>/</span><a href="{ui['guides_url']}">{e(ui['crumb_guides'])}</a><span>/</span><span>{e(ui['crumb_page'])}</span></nav><span class="eyebrow">{e(ui['eyebrow'])}</span><h1>{e(c['h1'])}</h1><p>{e(c['lead'])}</p><p class="guide-updated">{e(ui['published'].format(date=date))}</p><div class="author-card"><strong>{ui['author']}</strong><p>{e(ui['author_note'].format(date=date))}</p></div></div></div></section>
      <section class="content-section content-section-tight"><div class="section-inner guide-layout"><article class="glass-card guide-article">
        <div class="guide-callout"><strong>{e(ui['method_title'])}</strong><p>{e(ui['method'].format(date=date))}</p></div>
        <h2>{e(ui['quick'])}</h2>{table(c)}
        {sections}
        <h2>{e(ui['choose_title'])}</h2><ul>{choose}</ul>
        <h2>{e(ui['faq_title'])}</h2>{faq}
        <div class="glass-card resource-cta"><div><span class="content-kicker">{e(ui['cta_kicker'])}</span><h2>{e(ui['cta_title'])}</h2><p>{e(ui['cta_text'])}</p></div><div class="cta-row"><a class="button" href="{ui['nurse_url']}">{e(ui['cta_button'])}</a></div></div>
      </article><aside class="guide-aside"><strong>{e(ui['aside_title'])}</strong><nav aria-label="{a(ui['aside_title'])}">{aside}</nav></aside></div></section>
    </main>
    {ui['footer']}
  </div><script src="/assets/js/site.js" defer></script></body>
</html>
"""


def main() -> None:
    langs = sys.argv[1:] or sorted(p.stem for p in (ROOT / "scripts/comparison_pages").glob("*.json"))
    for lang in langs:
        c = json.loads((ROOT / f"scripts/comparison_pages/{lang}.json").read_text(encoding="utf-8"))
        text = page(c)
        for marker in c.get("nbsp_before", []):  # e.g. keep "6,99 €" on one line
            text = text.replace(marker, " " + marker.lstrip())
        out = ROOT / c["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
