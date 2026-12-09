#!/usr/bin/env python3
"""Build the nurse app comparison pages from one set of app facts:

- /nurse/guides/best-shift-planner-apps-for-nurses/
- /nurse/guides/nursegrid-alternatives/

Facts about other apps come from their own US App Store listings (and Google Play / their website
for Android), checked on CHECKED. Re-check every 4-8 weeks: prices, ratings and features change.
Wording rule: every app with paid plans is "Free download; <plan price>", ours included (the nurse
app has no free tier). The visible FAQ and the FAQPage JSON-LD are built from the same list.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://myshiftplanner.app"
CHECKED = "2026-12-08"
CHECKED_HUMAN = "8 December 2026"

APPS = [
    {
        "name": "My Nurse Shift Planner",
        "url": f"{BASE}/nurse/",
        "store": "https://apps.apple.com/app/my-nurse-shift-planner/id6764406102",
        "best_for": "Tracking your hours, overtime and estimated pay across up to 10 workplaces, privately",
        "price": "Free download; Premium $5.99/month or $29.99/year, 7-day free trial",
        "platforms": "iPhone, iPad",
        "rating": "5.0 (4 ratings)",
        "summary": "A personal nurse shift calendar built around pay and hours. You add day, night, 12-hour, on-call, callback, overtime, PTO and education shifts, apply rotation presets, and the app adds up your hours and estimates your gross pay from your hourly rate, night and weekend differentials, holiday pay, overtime and bonuses.",
        "good": [
            "Up to 10 work profiles for hospitals, units, clinics or agencies in one calendar",
            "Estimated monthly pay with differentials, holiday pay, overtime and bonuses",
            "No account needed; schedule stored on your device with optional iCloud sync",
            "Home and lock screen widgets, shift reminders, PDF and CSV exports",
        ],
        "consider": [
            "iPhone and iPad only; no Android version",
            "No coworker calendars or shift swaps; it plans your own schedule",
            "New on the App Store, so it has few ratings so far",
        ],
        "ours": True,
    },
    {
        "name": "NurseGrid",
        "store": "https://apps.apple.com/us/app/id949731866",
        "best_for": "Seeing coworkers' schedules and swapping shifts when your unit uses it",
        "price": "Free (no in-app purchases)",
        "platforms": "iPhone, Apple Watch, Android",
        "rating": "4.9 (154,661 ratings)",
        "summary": "A free shift calendar and social network for nurses. Its listing says it is used by 1 in 8 US nurses. Besides your own calendar, it lets you compare calendars with colleagues, swap shifts, signal availability, pick up open shifts, message coworkers and browse job opportunities.",
        "good": [
            "Free, with a very large US nurse community",
            "Shift swaps, open shifts and colleague calendars",
            "Calendars for several worksites, plus an Apple Watch app",
        ],
        "consider": [
            "Most useful when your coworkers use it too",
            "Its listing focuses on calendars, swaps and jobs rather than pay estimates",
        ],
    },
    {
        "name": "Supershift",
        "store": "https://apps.apple.com/us/app/id1104165041",
        "best_for": "A calendar with no account, offline use and automatic shift alarms",
        "price": "Free download; Pro lifetime $39.99",
        "platforms": "iPhone, iPad, Apple Watch, Android",
        "rating": "4.9 (6,063 ratings)",
        "summary": "A shift calendar for nurses, doctors, paramedics, police, factory and retail workers and other shift workers. It needs no account and works offline, supports several shifts per day, rotations up to 2 years ahead, calendar sharing and wake-up alarms set per shift type, and tracks earnings, shift differentials, hours and overtime.",
        "good": [
            "No account and no internet needed",
            "Several shifts per day, custom colors and emojis, dark mode",
            "Smart alarms per shift type and calendar sharing",
            "Tracks earnings, shift differentials, hours per shift type and overtime",
        ],
        "consider": [
            "Built for all shift workers rather than nursing specifically",
            "PDF export and calendar export need the one-time Pro upgrade",
        ],
    },
    {
        "name": "MyDuty",
        "store": "https://apps.apple.com/us/app/id990247742",
        "best_for": "Sharing your duty calendar with a group of colleagues",
        "price": "Free download with ads; Premium from $3.99",
        "platforms": "iPhone, iPad, Android",
        "rating": "4.8 (1,144 ratings)",
        "summary": "A nurse duty calendar with a strong sharing side: you can share your schedule in a few taps, create groups to see everyone's duties at once, and talk to other nurses on a message board. It also has a widget and a vacation-day counter.",
        "good": [
            "Group view of colleagues' duties",
            "Vacation-day counter and widget",
            "Available in 13 languages",
        ],
        "consider": [
            "Shows ads unless you pay to remove them",
            "Uses sign-in with email, Facebook or Apple ID",
        ],
    },
    {
        "name": "Nursie",
        "store": "https://apps.apple.com/us/app/id6538714730",
        "best_for": "Pay estimates and group sharing on both iPhone and Android",
        "price": "Free download; Pro $4.99/month or $24.99/year",
        "platforms": "iPhone, iPad, Android",
        "rating": "4.0 (2 ratings)",
        "summary": "A nurse shift planner with shift templates, recurring rotations, pay estimates and overtime rules, shift reminders and group schedule sharing with an invite code.",
        "good": [
            "Nurse-specific shift templates and rotation automation",
            "Pay estimates and custom overtime rules",
            "Group sharing with an invite code; also on Android",
        ],
        "consider": [
            "New on the App Store, so it has few ratings so far",
        ],
    },
    {
        "name": "Spoke",
        "store": "https://apps.apple.com/us/app/id1016565262",
        "best_for": "A simple color-coded rota calendar with automatic rotations, in many languages",
        "price": "Free download; Pro $4.99/month or $34.99/year",
        "platforms": "iPhone, iPad, Android",
        "rating": "4.7 (14,348 ratings)",
        "summary": "A general shift calendar that shows a full month at a glance. You color-code shifts, fill the calendar from a rotation, add up to two shifts and memos per day, and sync between iPhone and iPad with iCloud.",
        "good": [
            "Fast rotation fill and two shifts per day",
            "Widget, iCloud sync and schedule sharing",
            "Available in 31 languages",
        ],
        "consider": [
            "A general shift calendar, not nursing-specific",
            "Pay estimates are not part of its listing's feature list",
        ],
    },
]

FAQ_BEST = [
    (
        "What is the best free shift planner app for nurses?",
        "NurseGrid is free and is the most widely used nurse calendar in the US, which makes it the best free choice if your coworkers use it for swaps. "
        "Supershift is free to download, needs no account and offers a one-time Pro upgrade. "
        "My Nurse Shift Planner is free to download and includes a 7-day free trial of Premium.",
    ),
    (
        "Which nurse shift app estimates my pay?",
        "My Nurse Shift Planner estimates your gross pay from your hourly rate, night and weekend differentials, holiday pay, overtime and bonuses, across up to 10 workplaces. "
        "Nursie offers pay estimates with custom overtime rules, and Supershift tracks earnings, shift differentials and overtime. All give planning estimates, not payroll records.",
    ),
    (
        "Can I use a nurse shift planner without creating an account?",
        "Yes. My Nurse Shift Planner and Supershift both work without an account and store your schedule on your device. "
        "MyDuty, by contrast, uses sign-in with email, Facebook or Apple ID.",
    ),
    (
        "Which nurse shift planner apps work on Android?",
        "NurseGrid, Supershift, MyDuty, Nursie and Spoke are available on Android. My Nurse Shift Planner is for iPhone and iPad only.",
    ),
    (
        "What is the best nurse schedule app for iPhone?",
        "If your unit swaps shifts in NurseGrid, use NurseGrid. If you want a private calendar that also tracks your hours and estimated pay across several hospitals or agencies, "
        "My Nurse Shift Planner is built for that. If you only need a fast calendar with alarms and no account, Supershift is a good fit.",
    ),
]


FAQ_NURSEGRID = [
    (
        "What is the best alternative to NurseGrid?",
        "It depends on what you are missing. To track hours and estimated pay, My Nurse Shift Planner (iPhone and iPad), Nursie and Supershift (both also Android) work from your rates. "
        "For a calendar with no account and shift alarms, Supershift is a strong choice. To see a group of colleagues' duties, MyDuty is built for that.",
    ),
    (
        "Is there a NurseGrid alternative that tracks pay?",
        "Yes. My Nurse Shift Planner estimates your gross pay from your hourly rate, night and weekend differentials, holiday pay, overtime and bonuses, across up to 10 workplaces. "
        "Nursie offers pay estimates with custom overtime rules, and Supershift tracks earnings, shift differentials and overtime. All are planning estimates, not payroll records.",
    ),
    (
        "Is there a NurseGrid alternative without an account?",
        "Yes. My Nurse Shift Planner and Supershift both work without an account and keep your schedule on your device.",
    ),
    (
        "Can I use NurseGrid and another shift app together?",
        "Yes. Many nurses keep NurseGrid for swaps with their unit and use a personal planner for their own hours and pay. You enter your shifts in each app.",
    ),
    (
        "Is NurseGrid free?",
        "Yes. On " + CHECKED_HUMAN + ", NurseGrid's US App Store listing showed it as free with no in-app purchases.",
    ),
]

PAGES = [
    {
        "slug": "nurse/guides/best-shift-planner-apps-for-nurses",
        "published": "2026-12-08",
        "crumb": "Best nurse shift apps",
        "eyebrow": "App comparison",
        "title": "Best Shift Planner Apps for Nurses (2026): 6 Apps Compared",
        "description": "Six shift planner apps for nurses compared: NurseGrid, Supershift, MyDuty, Nursie, Spoke and My Nurse Shift Planner. Prices, features and who each fits.",
        "h1": "The best shift planner apps for nurses in 2026",
        "lead": (
            "The best shift planner app for a nurse depends on one question: does your unit already share its schedule in an app? "
            "If it does, NurseGrid is the most widely used choice in the US for seeing coworkers' schedules and swapping shifts. "
            "If you plan your own schedule, the strongest options are My Nurse Shift Planner (hours and estimated pay across several workplaces), "
            "Supershift (no account, with a one-time Pro upgrade) and Nursie (pay estimates and group sharing, also on Android)."
        ),
        "apps": ["My Nurse Shift Planner", "NurseGrid", "Supershift", "MyDuty", "Nursie", "Spoke"],
        "list_name": "Shift planner apps for nurses",
        "table_caption": "Shift planner apps for nurses",
        "table_column": "Best for",
        "intro_sections": "",
        "how_to_choose": [
            ("Your unit already uses an app for swaps", "use that app, most often NurseGrid, for swaps and coworker schedules."),
            ("You want to know your hours and pay", "choose an app that tracks pay, such as My Nurse Shift Planner, Nursie or Supershift."),
            ("You work for several hospitals or agencies", "look for work profiles, such as the 10 profiles in My Nurse Shift Planner or several worksites in NurseGrid."),
            ("You don't want an account", "My Nurse Shift Planner and Supershift work without one."),
            ("You use Android", "NurseGrid, Supershift, MyDuty, Nursie or Spoke."),
        ],
        "related": [("/nurse/guides/nursegrid-alternatives/", "NurseGrid alternatives"), ("/nurse/guides/nurse-12-hour-shift-schedule/", "12-hour nurse shifts"), ("/work/guides/shift-pay-calculator/", "Shift pay calculator")],
        "faq": "FAQ_BEST",
    },
    {
        "slug": "nurse/guides/nursegrid-alternatives",
        "published": "2026-12-08",
        "crumb": "NurseGrid alternatives",
        "eyebrow": "App alternatives",
        "title": "NurseGrid Alternatives (2026): 5 Nurse Shift Apps Compared",
        "description": "Five NurseGrid alternatives for nurses compared: My Nurse Shift Planner, Supershift, MyDuty, Nursie and Spoke. What each does better, prices and devices.",
        "h1": "NurseGrid alternatives for nurses in 2026",
        "lead": (
            "The best NurseGrid alternative depends on what you need that NurseGrid doesn't give you. "
            "To track your hours and estimated pay, try My Nurse Shift Planner (iPhone and iPad), Nursie or Supershift (both also on Android). "
            "For a calendar with no account and automatic shift alarms, try Supershift. To see a group of colleagues' duties, try MyDuty. "
            "If your unit swaps shifts in NurseGrid, you can keep it for swaps and use a personal planner next to it."
        ),
        "apps": ["My Nurse Shift Planner", "Supershift", "MyDuty", "Nursie", "Spoke"],
        "list_name": "NurseGrid alternatives",
        "table_caption": "NurseGrid alternatives",
        "table_column": "Choose it if",
        "choose_if": {
            "My Nurse Shift Planner": "You want your hours, overtime and estimated pay next to your shifts, without an account",
            "Supershift": "You want a fast calendar with alarms, no account and offline use",
            "MyDuty": "You want to see a group of colleagues' duties in one place",
            "Nursie": "You want pay estimates and group sharing, also on Android",
            "Spoke": "You want a simple color-coded rota with automatic rotations",
        },
        "intro_sections": (
            "<h2>What NurseGrid does well</h2>"
            "<p>NurseGrid is free, with no in-app purchases on its US App Store listing, and has a 4.9 rating from 154,661 ratings. Its listing says 1 in 8 US nurses use it. "
            "It is built around your colleagues: compare calendars, swap shifts, pick up open shifts, message coworkers and browse jobs, with an Apple Watch app. "
            "If your unit runs swaps in NurseGrid, those features are hard to replace.</p>"
            "<h2>Why nurses look for an alternative</h2><ul>"
            "<li><strong>You want your hours and pay in the same calendar.</strong> NurseGrid's listing focuses on calendars, swaps and jobs rather than pay estimates.</li>"
            "<li><strong>Your coworkers don't use NurseGrid,</strong> so the swap and colleague features don't help you.</li>"
            "<li><strong>You prefer a private calendar</strong> without social and job features.</li>"
            "<li><strong>You want to use an iPad.</strong> NurseGrid's App Store listing names iPhone and Apple Watch, not iPad.</li>"
            "</ul>"
        ),
        "how_to_choose": [
            ("Hours and estimated pay", "My Nurse Shift Planner (iPhone, iPad), Nursie or Supershift (both also Android)."),
            ("No account and offline use", "My Nurse Shift Planner or Supershift."),
            ("Seeing colleagues' duties", "MyDuty or Nursie's group sharing."),
            ("Several hospitals or agencies", "My Nurse Shift Planner, with up to 10 work profiles."),
            ("Android", "Supershift, MyDuty, Nursie or Spoke."),
        ],
        "related": [("/nurse/guides/best-shift-planner-apps-for-nurses/", "Best nurse shift apps"), ("/nurse/guides/nurse-12-hour-shift-schedule/", "12-hour nurse shifts"), ("/work/guides/shift-pay-calculator/", "Shift pay calculator")],
        "faq": "FAQ_NURSEGRID",
    },
]



def e(text: str) -> str:
    return html.escape(text, quote=False)


def a(text: str) -> str:
    return html.escape(text, quote=True)


def app_section(app: dict, number: int) -> str:
    link = (
        f'<a class="text-link" href="/nurse/">My Nurse Shift Planner</a> (our app)'
        if app.get("ours")
        else f'<a class="text-link" href="{a(app["store"])}" target="_blank" rel="noopener noreferrer">{e(app["name"])} on the App Store</a>'
    )
    good = "".join(f"<li>{e(x)}</li>" for x in app["good"])
    consider = "".join(f"<li>{e(x)}</li>" for x in app["consider"])
    return (
        f'<h2 id="{app["name"].lower().replace(" ", "-")}">{number}. {e(app["name"])}</h2>'
        f"<p><strong>Best for:</strong> {e(app['best_for'])}.</p>"
        f"<p>{e(app['summary'])}</p>"
        f"<p><strong>Price:</strong> {e(app['price'])}. <strong>Works on:</strong> {e(app['platforms'])}. <strong>App Store rating (US):</strong> {e(app['rating'])}.</p>"
        f"<h3>Good for</h3><ul>{good}</ul><h3>Keep in mind</h3><ul>{consider}</ul><p>{link}</p>"
    )


def apps_for(page: dict) -> list[dict]:
    by_name = {x["name"]: x for x in APPS}
    return [by_name[name] for name in page["apps"]]


def table(page: dict) -> str:
    choose = page.get("choose_if", {})
    rows = "".join(
        f"<tr><th scope=\"row\">{e(x['name'])}</th><td>{e(choose.get(x['name'], x['best_for']))}</td><td>{e(x['price'])}</td><td>{e(x['platforms'])}</td><td>{e(x['rating'])}</td></tr>"
        for x in apps_for(page)
    )
    return (
        '<div class="comparison-table-wrap"><table class="comparison-table">'
        f"<caption>{e(page['table_caption'])}, US App Store, checked {CHECKED_HUMAN}</caption>"
        f'<thead><tr><th scope="col">App</th><th scope="col">{e(page["table_column"])}</th><th scope="col">Price (US)</th><th scope="col">Works on</th><th scope="col">Rating</th></tr></thead>'
        f"<tbody>{rows}</tbody></table></div>"
    )


def schema(page: dict, faq: list) -> str:
    url = f"{BASE}/{page['slug']}/"
    graph = [
        {
            "@type": "Article",
            "headline": page["h1"],
            "description": page["description"],
            "datePublished": page["published"],
            "dateModified": CHECKED,
            "author": {"@type": "Organization", "name": "My Shift Planner", "url": f"{BASE}/about/"},
            "publisher": {"@type": "Organization", "name": "My Shift Planner"},
            "mainEntityOfPage": url,
        },
        {
            "@type": "ItemList",
            "name": page["list_name"],
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": x["name"], "url": x.get("url") or x["store"]}
                for i, x in enumerate(apps_for(page))
            ],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "My Shift Planner", "item": f"{BASE}/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{BASE}/guides/"},
                {"@type": "ListItem", "position": 3, "name": page["crumb"], "item": url},
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faq
            ],
        },
    ]
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + body.replace("</", "<\\/") + "</script>"


def render(page: dict) -> str:
    faq = globals()[page["faq"]]
    url = f"{BASE}/{page['slug']}/"
    sections = "".join(app_section(x, i + 1) for i, x in enumerate(apps_for(page)))
    faq_html = "".join(f"<h3>{e(q)}</h3><p>{e(ans)}</p>" for q, ans in faq)
    choose = "".join(f"<li><strong>{e(k)}:</strong> {e(v)}</li>" for k, v in page["how_to_choose"])
    related = "".join(f'<a href="{href}">{e(label)}</a>' for href, label in page["related"]) + '<a href="/guides/">All guides</a>'
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <script src="/assets/js/analytics.js" defer></script>
    <script src="/assets/js/attribution.js" defer></script><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="icon" type="image/png" sizes="32x32" href="/assets/images/favicon-nurse-32.png"><link rel="apple-touch-icon" sizes="180x180" href="/assets/images/apple-touch-icon-nurse.png">
    <title>{e(page['title'])}</title>
    <meta name="description" content="{a(page['description'])}">
    <meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{url}">
    <meta property="og:type" content="article"><meta property="og:site_name" content="My Shift Planner"><meta property="og:title" content="{a(page['h1'])}"><meta property="og:description" content="{a(page['description'])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/images/social/my-nurse-shift-planner.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="My Nurse Shift Planner calendar and app icon">
    <meta name="twitter:image" content="{BASE}/assets/images/social/my-nurse-shift-planner.jpg"><meta name="twitter:card" content="summary_large_image">
    <link rel="alternate" type="application/atom+xml" title="My Shift Planner Guides" href="{BASE}/feed.xml">
    <link rel="preload" href="/assets/fonts/nunito-latin-variable.woff2" as="font" type="font/woff2" crossorigin>
    {schema(page, faq)}
    <link rel="stylesheet" href="/assets/css/styles.css">
  </head>
  <body><div class="site-shell">
    <header class="topbar"><div class="topbar-inner"><a class="brand" href="/nurse/"><img src="/assets/images/optimized/nurse-icon-256.webp" width="256" height="256" alt="My Nurse Shift Planner icon"><span class="brand-copy"><strong>My Nurse Shift Planner</strong><span>Resources for nursing schedules</span></span></a><button class="nav-toggle" type="button" aria-label="Open menu" aria-expanded="false"><span></span><span></span><span></span></button><nav class="nav" aria-label="Primary"><a href="/">Home</a><a href="/guides/">All Guides</a><a href="/nurse/">Nurse Planner</a><a href="/work/">Work Planner</a></nav></div></header>
    <main>
      <section class="guide-hero"><div class="section-inner"><div class="glass-card guide-hero-card"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/guides/">Guides</a><span>/</span><span>{e(page['crumb'])}</span></nav><span class="eyebrow">{e(page['eyebrow'])}</span><h1>{e(page['h1'])}</h1><p>{e(page['lead'])}</p><p class="guide-updated">Published and checked {CHECKED_HUMAN}</p><div class="author-card"><strong>Written by <a class="text-link" href="/about/">My Shift Planner</a>, the makers of My Nurse Shift Planner</strong><p>We list our own app first. Facts about the other apps come from their own App Store listings and were checked on {CHECKED_HUMAN}.</p></div></div></div></section>
      <section class="content-section content-section-tight"><div class="section-inner guide-layout"><article class="glass-card guide-article">
        <div class="guide-callout"><strong>How we compared</strong><p>We looked at personal schedule apps a nurse can download today, not hospital-wide staff scheduling systems. Prices are US App Store prices on {CHECKED_HUMAN} and can change; ratings are the US App Store average and count on that day.</p></div>
        {page['intro_sections']}
        <h2>Quick comparison</h2>{table(page)}
        {sections}
        <h2>How to choose</h2><ul>{choose}</ul>
        <h2>Frequently asked questions</h2>{faq_html}
        <div class="glass-card resource-cta"><div><span class="content-kicker">Our app</span><h2>Plan your shifts, hours and estimated pay privately</h2><p>My Nurse Shift Planner is free to download for iPhone and iPad, with a 7-day free trial of Premium.</p></div><div class="cta-row"><a class="button" href="/nurse/">Explore Nurse Planner</a></div></div>
      </article><aside class="guide-aside"><strong>Related resources</strong><nav aria-label="Related guides">{related}</nav></aside></div></section>
    </main>
    <footer class="footer"><div class="footer-inner"><div class="glass-card footer-card"><div class="footer-brand"><span><strong>My Shift Planner</strong><span>Private schedule planning for real shift work</span></span></div><nav class="footer-links" aria-label="Footer"><a href="/">Home</a><a href="/guides/">Guides</a><a href="/nurse/">Nurse Planner</a><a href="/work/">Work Planner</a><a href="/nurse/privacy.html">Privacy</a></nav><p class="footer-copyright">&copy; 2026 My Shift Planner</p></div></div></footer>
  </div><script src="/assets/js/site.js" defer></script></body>
</html>
"""


def main() -> None:
    for page in PAGES:
        out = ROOT / page["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(page), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
