#!/usr/bin/env python3
"""Build data-led nurse guides (answer first, sourced numbers, FAQ + FAQPage JSON-LD from one list).

- /guides/how-many-hours-do-nurses-work-a-week/

Every number on these pages comes from a named source listed in SOURCES. Check the sources again
before changing a figure; never add a number without a source.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://myshiftplanner.app"

SOURCES = {
    "ncsbn2022": (
        "Smiley RA et al. The 2022 National Nursing Workforce Survey. Journal of Nursing Regulation, Volume 14, Supplement, April 2023 (NCSBN).",
        "https://www.journalofnursingregulation.com/article/S2155-8256(23)00047-9/fulltext",
    ),
    "stimpfel2012": (
        "Stimpfel AW, Sloane DM, Aiken LH. The longer the shifts for hospital nurses, the higher the levels of burnout and patient dissatisfaction. Health Affairs, 31(11), November 2012.",
        "https://pmc.ncbi.nlm.nih.gov/articles/PMC3608421/",
    ),
    "iom2004": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, citing Institute of Medicine, Keeping Patients Safe (2004).",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod5/07.html",
    ),
    "dol54": (
        "U.S. Department of Labor, Wage and Hour Division. Fact Sheet #54: The Health Care Industry and Calculating Overtime Pay.",
        "https://www.dol.gov/agencies/whd/fact-sheets/54-healthcare-overtime",
    ),
}

HOURS_PAGE = {
    "slug": "guides/how-many-hours-do-nurses-work-a-week",
    "published": "2026-12-08",
    "modified": "2026-12-08",
    "date_human": "8 December 2026",
    "crumb": "Nurse weekly hours",
    "eyebrow": "Nursing work hours",
    "title": "How Many Hours Do Nurses Work a Week? (2022 Survey Data)",
    "description": "Most US registered nurses work 32 to 40 hours a week (54.6%), and 29.6% work more than 40. Weekly hours by schedule, overtime rules and work-hour limits.",
    "h1": "How many hours do nurses work a week?",
    "lead": (
        "Most US registered nurses work 32 to 40 hours a week: 54.6% in the 2022 National Nursing Workforce Survey. "
        "About 3 in 10 (29.6%) work more than 40 hours, and 15.8% work fewer than 32. "
        "On 12-hour shifts, three shifts make a 36-hour week; in a large study of hospital nurses, 70% worked shifts of 12 hours or longer."
    ),
    "sources": ["ncsbn2022", "stimpfel2012", "dol54", "iom2004"],
    "related": [
        ("/guides/nurse-12-hour-shift-schedule/", "12-hour nurse shifts"),
        ("/guides/2-2-3-shift-schedule/", "2-2-3 schedule"),
        ("/guides/shift-pay-calculator/", "Shift pay calculator"),
    ],
}

HOURS_TABLE = [
    ("1 to 15 hours", "3.6%"),
    ("16 to 23 hours", "3.4%"),
    ("24 to 31 hours", "8.8%"),
    ("32 to 40 hours", "54.6%"),
    ("41 to 50 hours", "19.0%"),
    ("51 to 60 hours", "6.0%"),
    ("61 hours or more", "4.6%"),
]

SCHEDULE_TABLE = [
    ("Three 12-hour shifts", "3", "36"),
    ("Four 10-hour shifts", "4", "40"),
    ("Five 8-hour shifts", "5", "40"),
    ("Three 12-hour shifts plus one extra 12-hour shift", "4", "48"),
    ("2-2-3 rotation with 12-hour shifts", "7 every 14 days", "42 on average (84 hours in 14 days)"),
]

HOURS_FAQ = [
    (
        "How many hours a week is full time for a nurse?",
        "Each employer sets its own full-time hours. With 12-hour shifts, three shifts make 36 hours; with 8-hour shifts, five shifts make 40. "
        "In the 2022 National Nursing Workforce Survey, 54.6% of US registered nurses worked 32 to 40 hours in a typical week.",
    ),
    (
        "How many 12-hour shifts does a nurse work a week?",
        "Three 12-hour shifts make 36 hours a week, and four make 48. On a 2-2-3 rotation, a nurse works 7 shifts every 14 days, an average of 42 hours a week.",
    ),
    (
        "Do nurses get overtime after 36 hours?",
        "Not under federal law alone. The US Fair Labor Standards Act requires overtime for non-exempt employees after 40 hours in a workweek, and hospitals may instead use the 8 and 80 system: "
        "overtime after 8 hours in a day and after 80 hours in a 14-day period. Some states, union contracts and employers pay overtime earlier, so check your own contract.",
    ),
    (
        "What is the maximum number of hours a nurse should work?",
        "The Institute of Medicine's 2004 report Keeping Patients Safe recommended limiting nurses' work to 12 hours in any 24-hour period and 60 hours in any 7-day period, to reduce fatigue-related errors. "
        "It is a recommendation, not a law; your state and employer may set their own rules.",
    ),
    (
        "How can I keep track of my hours as a nurse?",
        "Record the real start and end time of every shift, including overtime and extra shifts, and add them up by week and by pay period. "
        "A shift planner app such as My Nurse Shift Planner does this automatically and estimates your pay; for a single week, the free shift pay calculator on this site works in your browser.",
    ),
]


def e(text: str) -> str:
    return html.escape(text, quote=False)


def a(text: str) -> str:
    return html.escape(text, quote=True)


def cite(key: str, number: int) -> str:
    return f'<sup><a class="cite" href="#source-{key}">{number}</a></sup>'


def table(caption: str, head: list[str], rows: list[tuple]) -> str:
    th = "".join(f'<th scope="col">{e(h)}</th>' for h in head)
    body = "".join(
        "<tr>" + f'<th scope="row">{e(r[0])}</th>' + "".join(f"<td>{e(c)}</td>" for c in r[1:]) + "</tr>" for r in rows
    )
    return (
        f'<div class="comparison-table-wrap"><table class="comparison-table comparison-table-compact"><caption>{e(caption)}</caption>'
        f"<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>"
    )


def hours_body(n: dict) -> str:
    return f"""
        <h2>Weekly hours of US registered nurses</h2>
        <p>The National Council of State Boards of Nursing surveys US nurses every two years. In its 2022 survey, more than half of registered nurses worked 32 to 40 hours in a typical week across all their nursing jobs, and the share working 41 to 50 hours rose to 19.0%, from 14.5% in 2020.{cite("ncsbn2022", n["ncsbn2022"])}</p>
        {table("Hours US registered nurses worked in a typical week, all nursing positions, 2022", ["Hours in a typical week", "Share of RNs"], HOURS_TABLE)}
        <p>The same survey found that 17.6% of registered nurses work in two or more nursing positions, which is one reason some weekly totals go well past 40 hours.{cite("ncsbn2022", n["ncsbn2022"])}</p>

        <h2>Why so many nurses work 36 hours</h2>
        <p>Long shifts are common in hospital nursing. In a study of 22,275 hospital nurses in California, New Jersey, Pennsylvania and Florida (surveyed 2005 to 2008), 65% worked shifts of 12 to 13 hours and another 5% worked shifts of more than 13 hours.{cite("stimpfel2012", n["stimpfel2012"])} With 12-hour shifts, three shifts make a 36-hour week.</p>
        {table("Weekly hours for common nursing schedules", ["Schedule", "Shifts per week", "Hours per week"], SCHEDULE_TABLE)}
        <p>Scheduled hours are not always paid hours: unpaid breaks, handover that runs late and on-call time can each change the total. Record the real start and end time of every shift.</p>

        <h2>When overtime starts</h2>
        <p>Under the US Fair Labor Standards Act, non-exempt employees are owed overtime at one and a half times their regular rate after 40 hours in a workweek. Hospitals may instead use the 8 and 80 system, with overtime after 8 hours in a workday and after 80 hours in a 14-day period, if employees agree to it in advance.{cite("dol54", n["dol54"])} States, union contracts and employers can pay overtime earlier, so your own contract decides what you are owed.</p>

        <h2>How many hours is too many?</h2>
        <p>The Institute of Medicine's 2004 report Keeping Patients Safe recommended limiting nurses' work to 12 hours in any 24-hour period and 60 hours in any 7-day period, to reduce fatigue-related errors.{cite("iom2004", n["iom2004"])} In the hospital study above, nurses working shifts of 10 hours or longer were up to two and a half times more likely than nurses on shorter shifts to report burnout and job dissatisfaction, and to plan to leave their job.{cite("stimpfel2012", n["stimpfel2012"])}</p>
        <p>This guide is general information, not medical, legal or employment advice.</p>

        <h2>How to track your own hours</h2>
        <ul>
          <li><strong>Log every shift with its real times,</strong> including extra shifts, callbacks and overtime.</li>
          <li><strong>Add up hours by week and by pay period,</strong> because overtime can be counted either way.</li>
          <li><strong>Keep each employer separate</strong> if you work for more than one hospital or agency.</li>
          <li><strong>Compare your totals with your payslip</strong> each pay period.</li>
        </ul>
        <p>My Nurse Shift Planner adds up your weekly and monthly hours and overtime across up to 10 workplaces and estimates your pay. For a quick one-off estimate, use the free <a class="text-link" href="/guides/shift-pay-calculator/">shift pay calculator</a>.</p>
"""


def faq_html(faq: list) -> str:
    return "<h2>Frequently asked questions</h2>" + "".join(f"<h3>{e(q)}</h3><p>{e(ans)}</p>" for q, ans in faq)


def sources_html(keys: list[str]) -> str:
    items = "".join(
        f'<li id="source-{k}">{e(SOURCES[k][0])} <a class="text-link" href="{a(SOURCES[k][1])}" target="_blank" rel="noopener noreferrer">Source</a></li>'
        for k in keys
    )
    return f'<h2>Sources</h2><ol class="source-list">{items}</ol>'


def schema(page: dict, faq: list) -> str:
    url = f"{BASE}/{page['slug']}/"
    graph = [
        {
            "@type": "Article",
            "headline": page["h1"],
            "description": page["description"],
            "datePublished": page["published"],
            "dateModified": page["modified"],
            "author": {"@type": "Organization", "name": "My Shift Planner", "url": f"{BASE}/about/"},
            "publisher": {"@type": "Organization", "name": "My Shift Planner"},
            "mainEntityOfPage": url,
            "citation": [SOURCES[k][1] for k in page["sources"]],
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


def render(page: dict, body: str, faq: list) -> str:
    url = f"{BASE}/{page['slug']}/"
    related = "".join(f'<a href="{h}">{e(t)}</a>' for h, t in page["related"]) + '<a href="/guides/">All guides</a>'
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
      <section class="guide-hero"><div class="section-inner"><div class="glass-card guide-hero-card"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/guides/">Guides</a><span>/</span><span>{e(page['crumb'])}</span></nav><span class="eyebrow">{e(page['eyebrow'])}</span><h1>{e(page['h1'])}</h1><p>{e(page['lead'])}</p><p class="guide-updated">Published and checked {page['date_human']}</p><div class="author-card"><strong>Written by <a class="text-link" href="/about/">My Shift Planner</a></strong><p>Every figure comes from a named source, listed at the end of the page.</p></div></div></div></section>
      <section class="content-section content-section-tight"><div class="section-inner guide-layout"><article class="glass-card guide-article">
        {body}
        {faq_html(faq)}
        {sources_html(page['sources'])}
        <div class="glass-card resource-cta"><div><span class="content-kicker">Track your hours</span><h2>See your weekly hours, overtime and estimated pay</h2><p>My Nurse Shift Planner is free to download for iPhone and iPad, with a 7-day free trial of Premium.</p></div><div class="cta-row"><a class="button" href="/nurse/">Explore Nurse Planner</a></div></div>
      </article><aside class="guide-aside"><strong>Related resources</strong><nav aria-label="Related guides">{related}</nav></aside></div></section>
    </main>
    <footer class="footer"><div class="footer-inner"><div class="glass-card footer-card"><div class="footer-brand"><span><strong>My Shift Planner</strong><span>Private schedule planning for real shift work</span></span></div><nav class="footer-links" aria-label="Footer"><a href="/">Home</a><a href="/guides/">Guides</a><a href="/nurse/">Nurse Planner</a><a href="/work/">Work Planner</a><a href="/nurse/privacy.html">Privacy</a></nav><p class="footer-copyright">&copy; 2026 My Shift Planner</p></div></div></footer>
  </div><script src="/assets/js/site.js" defer></script></body>
</html>
"""


def main() -> None:
    numbers = {k: i + 1 for i, k in enumerate(HOURS_PAGE["sources"])}
    out = ROOT / HOURS_PAGE["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(HOURS_PAGE, hours_body(numbers), HOURS_FAQ), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
