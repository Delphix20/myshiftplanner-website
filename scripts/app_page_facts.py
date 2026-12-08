#!/usr/bin/env python3
"""Write the facts box, the FAQ and the app structured data on the English nurse and work pages.

The visible FAQ and the FAQPage JSON-LD are built from the same data below, so they always match.
Prices are the regular US App Store prices (checked in App Store Connect on 2026-12-08). Seasonal
sale prices are shown in the apps only and are not published here.

Run again after changing anything below: the blocks between the <!-- app-facts --> and
<!-- app-faq --> markers and the MobileApplication JSON-LD are replaced, nothing else.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://myshiftplanner.app"
CHECKED = "2026-12-08"

APPS = {
    "nurse/index.html": {
        "name": "My Nurse Shift Planner",
        "url": f"{BASE}/nurse/",
        "app_store": "https://apps.apple.com/app/my-nurse-shift-planner/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": f"{BASE}/assets/images/localized/en/nurse-calendar-800.webp",
        "monthly": "5.99",
        "yearly": "29.99",
        "languages": 14,
        "title": "My Nurse Shift Planner: Nurse Schedule App for iPhone &amp; iPad",
        "description": "Nurse schedule app for iPhone and iPad. Plan 12-hour, night and on-call shifts, track hours and overtime, and estimate your pay. 7-day free trial.",
        "lead": "My Nurse Shift Planner is a nurse schedule app for iPhone and iPad. Plan 12-hour, night and on-call shifts, apply your rotation, track hours and overtime, and see your estimated pay in one private calendar.",
        "schema_description": "A nurse schedule app for iPhone and iPad: a private shift calendar, work hours tracker and pay estimator for nurses and healthcare staff.",
        "features": [
            "Monthly nurse shift calendar",
            "Day, night, 12-hour, on-call, callback, overtime, PTO, sick and education shifts",
            "Rotation presets and quick multi-day adding",
            "Work hours, overtime and estimated gross pay with differentials and bonuses",
            "Up to 10 work profiles for hospitals, units, clinics or agencies",
            "Shift reminders and home screen widgets",
            "CSV and PDF exports",
            "No account needed; optional iCloud sync",
        ],
        "facts": [
            ("What it is", "A personal shift calendar, hours tracker and pay estimator for nurses and healthcare staff."),
            ("Works on", "iPhone and iPad with iOS or iPadOS 18 or later. There is no Android version."),
            ("Price", "Free download. Premium costs $5.99 a month or $29.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country and can be lower during seasonal sales."),
            ("Privacy", "No account needed. Your schedule is stored on your device, with optional iCloud sync through your Apple account."),
            ("Languages", "14 languages, including English, Spanish, French, German, Portuguese and Japanese."),
            ("Not for", "Hospital-wide staff scheduling or swapping shifts with coworkers. It plans your own shifts."),
        ],
        "faq": [
            ("What is the best shift planner app for nurses?",
             "It depends on what you need. If your hospital publishes the unit schedule in a team app such as NurseGrid, use that app to see coworkers and swap shifts. "
             "If you want a private calendar for your own shifts, hours and estimated pay on iPhone or iPad, My Nurse Shift Planner is built for that: 12-hour and night shifts, rotation presets, overtime, several workplaces, reminders and PDF or CSV exports, with no account to create."),
            ("How much does My Nurse Shift Planner cost?",
             "The app is free to download. Premium costs $5.99 a month or $29.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country."),
            ("Does it work for 12-hour shifts and night shifts?",
             "Yes. You can add day, night, 12-hour, on-call, callback, overtime, PTO, sick and education shifts, set your own start and end times, and apply a rotation preset to fill future weeks."),
            ("Can I track my hours and estimate my pay?",
             "Yes. The app adds up your monthly hours and overtime and estimates your gross pay from your hourly rate, night and weekend differentials, holiday pay, overtime and bonuses. It is an estimate for planning, not a payroll record."),
            ("Can I use it for more than one hospital or job?",
             "Yes. You can create up to 10 work profiles, for example one per hospital, unit, clinic or agency, and see all your shifts in one calendar."),
            ("Do I need an account, and where is my schedule stored?",
             "You don't need an account. Your schedule is stored on your iPhone or iPad. You can turn on iCloud sync to keep it on your other Apple devices through your own Apple account."),
        ],
    },
    "work/index.html": {
        "name": "My Work Shift Planner",
        "url": f"{BASE}/work/",
        "app_store": "https://apps.apple.com/app/my-work-shift-planner/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "4.99",
        "yearly": "24.99",
        "languages": 18,
        "title": "My Work Shift Planner: Shift Work Calendar App for iPhone",
        "description": "Shift work calendar app for iPhone and iPad. Plan rotating shifts, track hours and overtime, and estimate pay across several jobs. 7-day free trial.",
        "lead": "My Work Shift Planner is a shift work calendar app for iPhone and iPad. Plan rotating and changing shifts, track hours and overtime, and estimate your pay across one or several jobs in one private calendar.",
        "schema_description": "A shift work calendar app for iPhone and iPad: a private shift planner, work hours tracker and pay estimator for changing schedules and multiple jobs.",
        "features": [
            "Monthly shift calendar",
            "Day, evening, night, overtime, standby, on-call, split, double, training and leave shifts",
            "Rotation presets and quick multi-day adding",
            "Work hours, overtime and estimated pay with differentials and bonuses",
            "Up to 10 work profiles for jobs, sites or contracts",
            "Shift reminders and home screen widgets",
            "CSV and PDF exports",
            "No account needed; optional iCloud sync",
        ],
        "facts": [
            ("What it is", "A personal shift calendar, hours tracker and pay estimator for people whose work schedule changes."),
            ("Who it's for", "Shift workers in retail, hospitality, manufacturing, logistics, security, transport, public services and other jobs."),
            ("Works on", "iPhone and iPad with iOS or iPadOS 18 or later. There is no Android version."),
            ("Price", "Free download. Premium costs $4.99 a month or $24.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country and can be lower during seasonal sales."),
            ("Privacy", "No account needed. Your schedule is stored on your device, with optional iCloud sync through your Apple account."),
            ("Languages", "18 languages, including English, Spanish, French, German, Portuguese and Japanese."),
        ],
        "faq": [
            ("What is the best app to plan shift work?",
             "It depends on who makes the schedule. If your employer runs scheduling in a team app, use that app for swaps and approvals. "
             "If you want your own private calendar for changing shifts, hours and estimated pay on iPhone or iPad, My Work Shift Planner is built for that: rotation presets, many shift types, several jobs, reminders and PDF or CSV exports, with no account to create."),
            ("How much does My Work Shift Planner cost?",
             "The app is free to download. Premium costs $4.99 a month or $24.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country."),
            ("Can it handle rotating shifts like 2-2-3 or 4-on/4-off?",
             "Yes. Rotation presets fill future weeks from a start date, and you can still edit single days. To preview a pattern first, try the free rotating shift schedule generator on this site."),
            ("Can I track hours and pay for more than one job?",
             "Yes. You can create up to 10 work profiles, one per job, site or contract, and see all your shifts in one calendar. Set your hourly rate, differentials, overtime rules, unpaid breaks and bonuses, and the app estimates your hours and pay for the month. It is an estimate for planning, not a payroll record."),
            ("Do I need an account, and where is my schedule stored?",
             "You don't need an account. Your schedule is stored on your iPhone or iPad. You can turn on iCloud sync to keep it on your other Apple devices through your own Apple account."),
        ],
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def facts_block(app: dict) -> str:
    cards = "\n".join(
        f"""              <article class="glass-card info-card">
                <h3>{esc(k)}</h3>
                <p>{esc(v)}</p>
              </article>"""
        for k, v in app["facts"]
    )
    return f"""<!-- app-facts:start (generated by scripts/app_page_facts.py) -->
        <section class="section" id="at-a-glance" aria-labelledby="at-a-glance-title">
          <div class="section-inner">
            <div class="section-head">
              <h2 id="at-a-glance-title">At a glance</h2>
              <p>The key facts about {esc(app["name"])}, checked {human_date(CHECKED)}.</p>
            </div>
            <div class="grid grid-3">
{cards}
            </div>
          </div>
        </section>
        <!-- app-facts:end -->"""


def faq_block(app: dict) -> str:
    items = "\n".join(
        f"""              <details class="glass-card faq-item">
                <summary>{esc(q)}</summary>
                <div class="faq-answer"><p>{esc(a)}</p></div>
              </details>"""
        for q, a in app["faq"]
    )
    return f"""<!-- app-faq:start (generated by scripts/app_page_facts.py) -->
        <section class="section" id="faq" aria-labelledby="faq-title">
          <div class="section-inner">
            <div class="section-head">
              <h2 id="faq-title">Frequently asked questions</h2>
            </div>
            <div class="faq-card">
{items}
            </div>
          </div>
        </section>
        <!-- app-faq:end -->"""


def human_date(iso: str) -> str:
    year, month, day = iso.split("-")
    months = "January February March April May June July August September October November December".split()
    return f"{int(day)} {months[int(month) - 1]} {year}"


def schema(app: dict) -> str:
    def plan(name: str, price: str, unit: str) -> dict:
        return {
            "@type": "Offer",
            "name": name,
            "price": price,
            "priceCurrency": "USD",
            "eligibleRegion": {"@type": "Country", "name": "US"},
            "priceSpecification": {
                "@type": "UnitPriceSpecification",
                "price": price,
                "priceCurrency": "USD",
                "billingDuration": 1,
                "unitCode": unit,
            },
            "description": "Auto-renewable subscription with a 7-day free trial.",
        }

    data = {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "name": app["name"],
        "url": app["url"],
        "description": app["schema_description"],
        "image": app["image"],
        "applicationCategory": "BusinessApplication",
        "applicationSubCategory": "Productivity",
        "operatingSystem": "iOS 18.0 or later, iPadOS 18.0 or later",
        "downloadUrl": app["app_store"],
        "installUrl": app["app_store"],
        "sameAs": [app["app_store"]],
        "featureList": app["features"],
        "isAccessibleForFree": True,
        "offers": [
            {"@type": "Offer", "name": "Free download", "price": "0", "priceCurrency": "USD"},
            plan("Premium monthly", app["monthly"], "MON"),
            plan("Premium yearly", app["yearly"], "ANN"),
        ],
        "publisher": {"@type": "Organization", "name": "My Shift Planner", "url": f"{BASE}/about/"},
    }
    if app["screenshot"]:
        data["screenshot"] = app["screenshot"]
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in app["faq"]
        ],
    }
    body = json.dumps([data, faq], ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{body}\n    </script>'


def replace_block(text: str, name: str, block: str, anchor: str) -> str:
    pattern = re.compile(rf"<!-- {name}:start.*?<!-- {name}:end -->", re.S)
    if pattern.search(text):
        return pattern.sub(lambda _: block, text)
    index = text.index(anchor)
    return text[:index] + block + "\n\n        " + text[index:]


def main() -> None:
    for path, app in APPS.items():
        file = ROOT / path
        text = file.read_text(encoding="utf-8")
        text = re.sub(r"<title>.*?</title>", f"<title>{app['title']}</title>", text, count=1, flags=re.S)
        text = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + app["description"] + m.group(2), text, count=1)
        text = re.sub(
            r'(<p class="lead hero-sequence hero-sequence-subtitle">).*?(</p>)',
            lambda m: m.group(1) + esc(app["lead"]) + m.group(2),
            text,
            count=1,
            flags=re.S,
        )
        text = re.sub(
            r'<script type="application/ld\+json">\s*[\[{].*?"MobileApplication".*?</script>',
            lambda _: schema(app),
            text,
            count=1,
            flags=re.S,
        )
        text = replace_block(text, "app-facts", facts_block(app), '<section class="section" id="pain-points">')
        text = replace_block(text, "app-faq", faq_block(app), '<section class="section" id="about">')
        file.write_text(text, encoding="utf-8")
        print("updated", path)


if __name__ == "__main__":
    main()
