#!/usr/bin/env python3
"""Build data-led nurse guides (answer first, sourced numbers, FAQ + FAQPage JSON-LD from one list).

- /nurse/guides/how-many-hours-do-nurses-work-a-week/
- /nurse/guides/night-shift-sleep-schedule-for-nurses/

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
    "niosh_m9": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, Module 9: Coping with the Night and Evening Shifts. CDC, last reviewed March 2020.",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod9/05.html",
    ),
    "niosh_m9_light": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, Module 9: Coping with the Night and Evening Shifts (light). CDC.",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod9/03.html",
    ),
    "niosh_m7": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, Module 7: Napping, an Important Fatigue Countermeasure. CDC.",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod7/06.html",
    ),
    "niosh_m6": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, Module 6: Improving Your Sleep and Alertness. CDC.",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod6/11.html",
    ),
    "niosh_m6_env": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, Module 6: Create a Good Sleep Environment. CDC.",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod6/02.html",
    ),
    "niosh_m2": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, Module 2: How Much Sleep Do You Need? CDC.",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod2/08.html",
    ),
    "niosh_m3": (
        "NIOSH Training for Nurses on Shift Work and Long Work Hours, Module 3: Risks Associated With Shift Work and Long Work Hours (drowsy driving). CDC.",
        "https://archive.cdc.gov/www_cdc_gov/niosh/work-hour-training-for-nurses/longhours/mod3/11.html",
    ),
}

HOURS_PAGE = {
    "slug": "nurse/guides/how-many-hours-do-nurses-work-a-week",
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
        ("/nurse/guides/nurse-12-hour-shift-schedule/", "12-hour nurse shifts"),
        ("/work/guides/2-2-3-shift-schedule/", "2-2-3 schedule"),
        ("/work/guides/shift-pay-calculator/", "Shift pay calculator"),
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

NIGHT_PAGE = {
    "slug": "nurse/guides/night-shift-sleep-schedule-for-nurses",
    "published": "2026-12-08",
    "modified": "2026-12-08",
    "date_human": "8 December 2026",
    "crumb": "Night shift sleep",
    "eyebrow": "Night shift sleep",
    "title": "Night Shift Sleep Schedule for Nurses: Sample Plan and Tips",
    "description": "A sample night shift sleep schedule for nurses, based on CDC/NIOSH guidance: when to sleep after a shift, naps before nights, light, caffeine and days off.",
    "h1": "Night shift sleep schedule for nurses",
    "lead": (
        "The plan recommended in the CDC's NIOSH training for nurses: go to bed as soon as you get home and sleep as long as you can in a completely dark room. "
        "On days off, stay up until about 3 or 4 a.m. and sleep until noon or 1 p.m., so some hours, such as 8 a.m. to noon, are sleep time every day. "
        "Take a nap before your first night, avoid caffeine near the end of your shift, and don't drive home if you are very sleepy."
    ),
    "sources": ["niosh_m9", "niosh_m7", "niosh_m9_light", "niosh_m6", "niosh_m3", "niosh_m6_env", "niosh_m2"],
    "related": [
        ("/work/guides/night-shift-planning/", "Night shift checklist"),
        ("/nurse/guides/how-many-hours-do-nurses-work-a-week/", "Nurse weekly hours"),
        ("/nurse/guides/nurse-12-hour-shift-schedule/", "12-hour nurse shifts"),
    ],
    "author_note": "Based on the CDC/NIOSH training program for nurses on shift work and long work hours. General information, not medical advice.",
}

NIGHT_TABLE = [
    ("Before the first night", "Nap in the afternoon or early evening, for example 1.5 to 3 hours", "Stay awake all day and then work all night"),
    ("First half of the shift", "Spend time in brightly lit areas", "Long stretches in dim light when you need to stay alert"),
    ("Second half of the shift", "Lower your light exposure and stop caffeine", "Coffee near the end of the shift"),
    ("Going home", "Get a ride, take a taxi or nap first if you are very sleepy", "Driving drowsy"),
    ("About 8 a.m. to early afternoon", "Go straight to bed in a dark, quiet, cool room and sleep as long as you can", "Errands and chores before sleeping"),
    ("Late afternoon", "A nap before the next shift if you can", "Skipping sleep to fit in the day"),
    ("Days off", "Stay up until about 3 or 4 a.m. and sleep until noon or 1 p.m.", "Switching fully back to night sleep and day wake every week"),
]

NIGHT_FAQ = [
    (
        "What is the best sleep schedule for night shift nurses?",
        "Sleep as soon as you get home and as long as you can, in a completely dark room. On days off, go to bed around 3 or 4 a.m. and get up around noon or 1 p.m., "
        "so the same hours, for example 8 a.m. to noon, are sleep time on both work days and days off. This compromise schedule is described in the CDC's NIOSH training for nurses.",
    ),
    (
        "Should I sleep before my first night shift?",
        "Yes. Don't stay awake all day before your first night. Studies summarized by NIOSH found that naps of 1.5 to 3 hours in the afternoon or evening before a night shift improved alertness during the shift.",
    ),
    (
        "How do I switch back to days after night shifts?",
        "Avoid staying up the whole day after your last night, which leaves you awake for too many hours. NIOSH suggests keeping some sleep hours the same every day instead of fully switching back and forth each week, which can feel like constant jet lag.",
    ),
    (
        "When should I stop drinking caffeine on a night shift?",
        "Avoid caffeine in the last part of your shift. Caffeine takes about 30 minutes to work and has a half-life of 5 to 6 hours, so coffee near the end of a night shift can still disturb your sleep the next morning.",
    ),
    (
        "How many hours of sleep do night shift nurses need?",
        "The same as other adults: 7 or more hours a day is the US national recommendation, and most adults need about 7 to 8 hours of good-quality sleep. Night workers usually get less, so nap when you can and see a doctor if sleep problems persist.",
    ),
]


def night_body(n: dict) -> str:
    return f"""
        <div class="guide-callout"><strong>General information, not medical advice</strong><p>If you have ongoing sleep problems, a health condition or questions about sleep aids, talk to your doctor or a sleep specialist.</p></div>
        <h2>A sample sleep schedule for 12-hour night shifts</h2>
        <p>The example below is for a 7 p.m. to 7 a.m. shift and follows the NIOSH guidance cited on this page. Move the times to match your own shift.</p>
        {table("Example plan for 7 p.m. to 7 a.m. night shifts", ["When", "Do", "Avoid"], NIGHT_TABLE)}

        <h2>Before your first night shift</h2>
        <p>Staying awake all day before a first night shift, or all day after the last one, leaves you awake for too many hours and raises the risk of accidents and injuries.{cite("niosh_m9", n["niosh_m9"])} A long nap before the first night helps instead. Studies summarized by NIOSH found more alertness during the night after a 1.5-hour nap from 3:30 to 5:00 p.m., a 2.5-hour nap from 7:30 to 10:00 p.m., and a 3-hour nap from 2 to 5 p.m., compared with no nap.{cite("niosh_m7", n["niosh_m7"])}</p>

        <h2>During the shift: light and caffeine</h2>
        <ul>
          <li><strong>First half of the shift:</strong> spend as much time as you can in brightly lit areas to stay more alert.{cite("niosh_m9_light", n["niosh_m9_light"])}</li>
          <li><strong>Second half of the shift:</strong> reduce your light exposure so it is easier to sleep when you get home, unless you are very sleepy.{cite("niosh_m9_light", n["niosh_m9_light"])}</li>
          <li><strong>Caffeine:</strong> it takes about 30 minutes to work and has a half-life of 5 to 6 hours, so coffee near the end of a night shift can still cause restlessness or waking the next morning.{cite("niosh_m6", n["niosh_m6"])}</li>
        </ul>

        <h2>Getting home and sleeping</h2>
        <p>If you are very sleepy, don't drive: ask someone to drive you, take a taxi or public transport, or take a short nap before driving. Shift work and long hours are among the top factors that raise the risk of car crashes, and night workers are at high risk.{cite("niosh_m3", n["niosh_m3"])} Sunglasses on the way home can help you sleep longer, but they can also make you sleepier, so wear them only if someone else is driving.{cite("niosh_m9_light", n["niosh_m9_light"])}</p>
        <ul>
          <li><strong>Go straight to bed</strong> and sleep as long as you can. The more sleep you get before 2 p.m., the better rested you will be.{cite("niosh_m9", n["niosh_m9"])}</li>
          <li><strong>Make the room completely dark</strong> with blackout shades or an eye mask, and block light under the door.{cite("niosh_m6_env", n["niosh_m6_env"])}</li>
          <li><strong>Keep it quiet and cool:</strong> earplugs or a fan, phone on do not disturb, and a cool bedroom.{cite("niosh_m6_env", n["niosh_m6_env"])}</li>
          <li><strong>Eat a small meal</strong> before bed if you would otherwise wake up hungry.{cite("niosh_m9", n["niosh_m9"])}</li>
        </ul>

        <h2>Days off: keep some sleep hours the same</h2>
        <p>Switching fully back to night sleep on every day off can leave you in a constant state of jet lag. NIOSH describes a compromise: on work nights, sleep from about 8 a.m. for as long as you can; on days off, stay up until 3 or 4 a.m. and sleep until noon or 1 p.m. That way some hours, such as 8 a.m. to noon, are sleep time every day.{cite("niosh_m9", n["niosh_m9"])}</p>

        <h2>How much sleep you need</h2>
        <p>US national health goals recommend 7 or more hours of sleep a day for adults, and most adults need about 7 to 8 hours of good-quality sleep. About 32% of US healthcare workers report sleeping 6 hours or less a day.{cite("niosh_m2", n["niosh_m2"])} If you still feel very sleepy despite good habits, a sleep disorder may be the cause, and it is worth seeing a doctor.</p>

        <h2>Plan your nights ahead</h2>
        <p>Seeing your night blocks early makes it easier to plan naps, rides home and days off. My Nurse Shift Planner shows day and night shifts clearly in a monthly calendar, sends reminders before each shift and keeps overtime and estimated pay next to your schedule. For the scheduling side, see the <a class="text-link" href="/work/guides/night-shift-planning/">night shift planning checklist</a>.</p>
"""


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
        <p>My Nurse Shift Planner adds up your weekly and monthly hours and overtime across up to 10 workplaces and estimates your pay. For a quick one-off estimate, use the free <a class="text-link" href="/work/guides/shift-pay-calculator/">shift pay calculator</a>.</p>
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
      <section class="guide-hero"><div class="section-inner"><div class="glass-card guide-hero-card"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/guides/">Guides</a><span>/</span><span>{e(page['crumb'])}</span></nav><span class="eyebrow">{e(page['eyebrow'])}</span><h1>{e(page['h1'])}</h1><p>{e(page['lead'])}</p><p class="guide-updated">Published and checked {page['date_human']}</p><div class="author-card"><strong>Written by <a class="text-link" href="/about/">My Shift Planner</a></strong><p>{e(page.get("author_note", "Every figure comes from a named source, listed at the end of the page."))}</p></div></div></div></section>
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
    for page, body, faq in ((HOURS_PAGE, hours_body, HOURS_FAQ), (NIGHT_PAGE, night_body, NIGHT_FAQ)):
        numbers = {k: i + 1 for i, k in enumerate(page["sources"])}
        out = ROOT / page["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(page, body(numbers), faq), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
