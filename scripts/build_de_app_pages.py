#!/usr/bin/env python3
"""Build /de/guides/dienstplan-apps-pflege/ (German comparison of duty-roster apps for nurses).

Facts come from the German App Store listings (apps.apple.com/de), read in full, and from Google
Play / the developer's website for Android, checked on CHECKED. Re-check every 4-8 weeks.
Wording rule: an app with paid plans is "Kostenloser Download; <Preis>", ours included (no free tier).
Only say an app lacks something when its full listing really doesn't mention it.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://myshiftplanner.app"
CHECKED = "2026-12-08"
CHECKED_HUMAN = "8. Dezember 2026"
SLUG = "de/guides/dienstplan-apps-pflege"
URL = f"{BASE}/{SLUG}/"

TITLE = "Dienstplan-Apps für Pflegekräfte im Vergleich (2026)"
DESCRIPTION = "Sechs Dienstplan-Apps für Pflegekräfte im Vergleich: Supershift, Dienstplan-Kalender, Schichter, SHIFTAR, MYDUTY und Mein Pflege Dienstplan."
H1 = "Dienstplan-Apps für Pflegekräfte im Vergleich"
LEAD = (
    "Welche Dienstplan-App für Pflegekräfte am besten passt, hängt davon ab, ob Sie nur Ihre Dienste sehen oder auch Stunden und Gehalt im Blick behalten wollen. "
    "Für den persönlichen Dienstplan sind die stärksten Optionen Supershift (ohne Konto, mit Auswertung von Verdienst und Zulagen, auch für Android), "
    "Mein Pflege Dienstplan (Stunden und voraussichtliches Gehalt über bis zu 10 Arbeitgeber, speziell für die Pflege) und Schichter (einmal kaufen, kein Abo). "
    "Kostenlos mit Werbung sind Dienstplan-Kalender und SHIFTAR."
)

APPS = [
    {
        "name": "Mein Pflege Dienstplan",
        "url": f"{BASE}/de/nurse/",
        "store": "https://apps.apple.com/de/app/id6764406102",
        "best_for": "Stunden, Überstunden und voraussichtliches Gehalt über bis zu 10 Arbeitgeber, privat und ohne Konto",
        "price": "Kostenloser Download; Premium 6,99 €/Monat oder 29,99 €/Jahr, 7 Tage kostenlos testen",
        "platforms": "iPhone, iPad",
        "rating": "noch keine Bewertungen in Deutschland",
        "summary": "Ein persönlicher Dienstplan für Pflegekräfte mit Schwerpunkt auf Stunden und Gehalt. Sie tragen Tag-, Nacht-, 12-Stunden- und Bereitschaftsdienste, Rufdienst-Einsätze, Überstunden, Urlaub und Fortbildung ein, nutzen Rotationsvorlagen, und die App schätzt Ihr Bruttogehalt aus Stundenlohn, Nacht- und Wochenendzuschlägen, Feiertagszuschlägen, Überstunden und Prämien.",
        "good": [
            "Bis zu 10 Arbeitsprofile für Krankenhäuser, Stationen, Praxen oder Zeitarbeit",
            "Geschätztes Monatsgehalt mit Zuschlägen, Feiertagen, Überstunden und Prämien",
            "Kein Konto nötig; Daten auf dem Gerät, iCloud-Synchronisierung optional",
            "Widgets, Erinnerungen vor Diensten, PDF- und CSV-Export",
        ],
        "consider": [
            "Nur für iPhone und iPad, keine Android-Version",
            "Kein Diensttausch und keine Teamansicht; die App plant Ihre eigenen Dienste",
            "Neu im App Store, daher noch wenige Bewertungen",
        ],
        "ours": True,
    },
    {
        "name": "Supershift",
        "store": "https://apps.apple.com/de/app/id1104165041",
        "best_for": "Ein schneller Dienstplan ohne Konto, mit Weckern pro Schichtart und Auswertung von Verdienst und Zulagen",
        "price": "Kostenloser Download; Pro lebenslang 39,99 €",
        "platforms": "iPhone, iPad, Apple Watch, Android",
        "rating": "4,8 (34.390 Bewertungen)",
        "summary": "Ein Dienstplan für Pflegekräfte, Rettungsdienst, Polizei, Feuerwehr, Flughafenpersonal und andere Schichtberufe. Laut App-Store-Eintrag braucht er kein Konto und kein Internet, unterstützt mehrere Schichten pro Tag, Rotationen bis zu 2 Jahre im Voraus und Wecker pro Schichtart und wertet Verdienst, Schichtzulagen, Stunden und Überstunden aus.",
        "good": [
            "Kein Konto und kein Internet nötig",
            "Mehrere Schichten pro Tag und Rotationen bis zu 2 Jahre im Voraus",
            "Auswertung von Verdienst, Schichtzulagen, Stunden und Überstunden",
            "Apple Watch und Teilen des Dienstplans",
        ],
        "consider": [
            "Für alle Schichtberufe gemacht, nicht speziell für die Pflege",
            "PDF- und Kalender-Export nur mit dem einmaligen Pro-Kauf",
        ],
    },
    {
        "name": "Dienstplan-Kalender",
        "store": "https://apps.apple.com/de/app/id536118948",
        "best_for": "Schnelles Eintragen mit Vorlagen, mit vielen einzeln kaufbaren Extras",
        "price": "Kostenloser Download mit Werbung; Extras ab 0,99 €, alle Extras 4,99 €",
        "platforms": "iPhone, iPad, Android",
        "rating": "4,1 (2.531 Bewertungen)",
        "summary": "Ein klassischer Dienstplan-Kalender: Sie legen Vorlagen wie Früh- und Spätschicht an und tragen einen Monat mit wenigen Klicks ein. Er zeigt Feiertage und Kalenderwochen und kennt Doppeldienste. Als optionale Extras gibt es unter anderem PDF-Export, iCloud-Abgleich, wiederkehrende Schichtzyklen, Stunden- und Überstundenberechnung und eine Web-Version im Abo.",
        "good": [
            "Sehr schnelles Eintragen mit eigenen Vorlagen",
            "Feiertage, Kalenderwochen und Doppeldienste",
            "Stunden- und Überstundenberechnung als Extra",
            "Auch für Android",
        ],
        "consider": [
            "Ohne Kauf mit Werbung",
            "Viele Funktionen sind einzeln kostenpflichtige Extras",
        ],
    },
    {
        "name": "Schichter",
        "store": "https://apps.apple.com/de/app/id1297890902",
        "best_for": "Einmal kaufen, kein Abo: Schichtkalender mit Apple Watch, Live-Aktivität und Stundenauswertung",
        "price": "6,99 € einmalig; iCloud-Synchronisierung 2,49 €",
        "platforms": "iPhone, iPad, Apple Watch",
        "rating": "4,6 (1.589 Bewertungen)",
        "summary": "Ein Schichtkalender eines deutschen Entwicklers für Pflege, Krankenhaus, Polizei, Feuerwehr, Produktion und Gastronomie. Sie bauen Ihren Plan aus Vorlagen, tauschen Dienste, tragen Urlaub und Fehlzeiten ein und werten Arbeitsstunden und Urlaubstage aus, mit CSV- und PDF-Export, Widgets, Live-Aktivität und Apple-Watch-App.",
        "good": [
            "Einmaliger Kauf statt Abo",
            "Stunden- und Urlaubsauswertung mit CSV- und PDF-Export",
            "Live-Aktivität, Widgets und Bearbeiten auf der Apple Watch",
        ],
        "consider": [
            "Kostenpflichtiger Download",
            "Eine Gehaltsschätzung nennt der App-Store-Eintrag nicht",
        ],
    },
    {
        "name": "SHIFTAR",
        "store": "https://apps.apple.com/de/app/id1441499274",
        "best_for": "Ein einfacher kostenloser Schichtkalender mit Gehaltsberechnung bis zum nächsten Zahltag",
        "price": "Kostenloser Download mit Werbung; Premium-Abo ab 1,99 €",
        "platforms": "iPhone",
        "rating": "4,6 (2.137 Bewertungen)",
        "summary": "Ein bewusst einfacher Schichtkalender: Sie tippen auf Schaltflächen wie Früh-, Spät- oder Nachtschicht und füllen so einen Monat in kurzer Zeit. Die App berechnet, wie viel Gehalt Sie bis heute verdient haben und am nächsten Zahltag bekommen, und synchronisiert mit dem iPhone-Kalender. Premium entfernt Werbung und bringt Widgets und Datensicherung.",
        "good": [
            "Sehr einfache Bedienung",
            "Gehaltsberechnung bis zum nächsten Zahltag",
            "Synchronisierung mit dem iPhone-Kalender",
        ],
        "consider": [
            "Laut App-Store-Eintrag nur für iPhone",
            "Werbung, Widgets und Datensicherung hängen am Premium-Abo",
        ],
    },
    {
        "name": "MYDUTY",
        "store": "https://apps.apple.com/de/app/id990247742",
        "best_for": "Dienstpläne in einer Gruppe mit Kolleginnen und Kollegen teilen",
        "price": "Kostenloser Download mit Werbung; Premium 3,99 € oder 29,99 €",
        "platforms": "iPhone, iPad, Apple Watch, Android",
        "rating": "4,7 (2.429 Bewertungen)",
        "summary": "Ein Dienstkalender für Pflegekräfte mit Schwerpunkt auf dem Teilen: Sie bilden Gruppen, sehen die Dienste der Mitglieder auf einen Blick und schreiben in einem geschlossenen Gruppenforum. Dazu kommen ein Widget, eine Urlaubstage-Verwaltung und ein privater Kalender.",
        "good": [
            "Gruppen mit Teamansicht der Dienste",
            "Urlaubstage-Verwaltung und Widget",
            "Auch für Android",
        ],
        "consider": [
            "Mit Werbung, solange Sie nicht bezahlen",
            "Anmeldung per E-Mail, Facebook oder Apple",
        ],
    },
]

FAQ = [
    (
        "Welche Dienstplan-App ist kostenlos?",
        "Supershift, Dienstplan-Kalender, SHIFTAR und MYDUTY sind kostenlos herunterzuladen; Dienstplan-Kalender, SHIFTAR und MYDUTY zeigen ohne Kauf Werbung. "
        "Mein Pflege Dienstplan ist ebenfalls kostenlos herunterzuladen, Premium lässt sich 7 Tage kostenlos testen.",
    ),
    (
        "Welche App berechnet mein Gehalt als Pflegekraft?",
        "Mein Pflege Dienstplan schätzt Ihr Bruttogehalt aus Stundenlohn, Nacht- und Wochenendzuschlägen, Feiertagszuschlägen, Überstunden und Prämien, über bis zu 10 Arbeitgeber. "
        "Supershift wertet Verdienst, Schichtzulagen und Überstunden aus, SHIFTAR berechnet das Gehalt bis zum nächsten Zahltag. Alle liefern Schätzungen, keine Gehaltsabrechnung.",
    ),
    (
        "Gibt es eine Dienstplan-App ohne Abo?",
        "Ja. Schichter kostet einmalig 6,99 €, Supershift Pro einmalig 39,99 €, und bei Dienstplan-Kalender kaufen Sie Extras einzeln oder alle zusammen für 4,99 €.",
    ),
    (
        "Welche Dienstplan-Apps gibt es auch für Android?",
        "Supershift, Dienstplan-Kalender und MYDUTY gibt es auch für Android. Mein Pflege Dienstplan gibt es nur für iPhone und iPad.",
    ),
    (
        "Brauche ich für eine Dienstplan-App ein Konto?",
        "Nicht unbedingt. Mein Pflege Dienstplan und Supershift funktionieren ohne Konto und speichern Ihren Dienstplan auf dem Gerät. MYDUTY nutzt eine Anmeldung per E-Mail, Facebook oder Apple.",
    ),
]

CHOOSE = [
    ("Ihr Arbeitgeber verteilt den Dienstplan per App", "nutzen Sie für Tausch und Freigaben die App Ihres Arbeitgebers, etwa shyftplan, Planday oder Papershift; für Ihren privaten Überblick kann eine der Apps hier zusätzlich helfen."),
    ("Sie wollen Stunden und Gehalt sehen", "Mein Pflege Dienstplan, Supershift oder SHIFTAR."),
    ("Sie arbeiten für mehrere Arbeitgeber oder in der Zeitarbeit", "Mein Pflege Dienstplan mit bis zu 10 Arbeitsprofilen."),
    ("Sie möchten kein Abo", "Schichter, Supershift Pro oder die Extras von Dienstplan-Kalender."),
    ("Sie nutzen Android", "Supershift, Dienstplan-Kalender oder MYDUTY."),
]


def e(text: str) -> str:
    return html.escape(text, quote=False)


def a(text: str) -> str:
    return html.escape(text, quote=True)


def app_section(app: dict, number: int) -> str:
    link = (
        '<a class="text-link" href="/de/nurse/">Mein Pflege Dienstplan</a> (unsere App)'
        if app.get("ours")
        else f'<a class="text-link" href="{a(app["store"])}" target="_blank" rel="noopener noreferrer">{e(app["name"])} im App Store</a>'
    )
    good = "".join(f"<li>{e(x)}</li>" for x in app["good"])
    consider = "".join(f"<li>{e(x)}</li>" for x in app["consider"])
    anchor = app["name"].lower().replace(" ", "-")
    return (
        f'<h2 id="{anchor}">{number}. {e(app["name"])}</h2>'
        f"<p><strong>Gut für:</strong> {e(app['best_for'])}.</p>"
        f"<p>{e(app['summary'])}</p>"
        f"<p><strong>Preis:</strong> {e(app['price'])}. <strong>Geräte:</strong> {e(app['platforms'])}. <strong>Bewertung (App Store Deutschland):</strong> {e(app['rating'])}.</p>"
        f"<h3>Stärken</h3><ul>{good}</ul><h3>Zu beachten</h3><ul>{consider}</ul><p>{link}</p>"
    )


def table() -> str:
    rows = "".join(
        f"<tr><th scope=\"row\">{e(x['name'])}</th><td>{e(x['best_for'])}</td><td>{e(x['price'])}</td><td>{e(x['platforms'])}</td><td>{e(x['rating'])}</td></tr>"
        for x in APPS
    )
    return (
        '<div class="comparison-table-wrap"><table class="comparison-table">'
        f"<caption>Dienstplan-Apps für Pflegekräfte, App Store Deutschland, geprüft am {CHECKED_HUMAN}</caption>"
        '<thead><tr><th scope="col">App</th><th scope="col">Gut für</th><th scope="col">Preis (DE)</th><th scope="col">Geräte</th><th scope="col">Bewertung</th></tr></thead>'
        f"<tbody>{rows}</tbody></table></div>"
    )


def schema() -> str:
    graph = [
        {
            "@type": "Article",
            "headline": H1,
            "description": DESCRIPTION,
            "inLanguage": "de",
            "datePublished": CHECKED,
            "dateModified": CHECKED,
            "author": {"@type": "Organization", "name": "My Shift Planner", "url": f"{BASE}/de/about/"},
            "publisher": {"@type": "Organization", "name": "My Shift Planner"},
            "mainEntityOfPage": URL,
        },
        {
            "@type": "ItemList",
            "name": "Dienstplan-Apps für Pflegekräfte",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": x["name"], "url": x.get("url") or x["store"]}
                for i, x in enumerate(APPS)
            ],
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "My Shift Planner", "item": f"{BASE}/de/"},
                {"@type": "ListItem", "position": 2, "name": "Ratgeber", "item": f"{BASE}/de/guides/"},
                {"@type": "ListItem", "position": 3, "name": "Dienstplan-Apps im Vergleich", "item": URL},
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in FAQ
            ],
        },
    ]
    body = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + body.replace("</", "<\\/") + "</script>"


def page() -> str:
    sections = "".join(app_section(x, i + 1) for i, x in enumerate(APPS))
    faq = "".join(f"<h3>{e(q)}</h3><p>{e(ans)}</p>" for q, ans in FAQ)
    choose = "".join(f"<li><strong>{e(k)}:</strong> {e(v)}</li>" for k, v in CHOOSE)
    return f"""<!DOCTYPE html>
<html lang="de">
  <head>
    <script src="/assets/js/analytics.js" defer></script>
    <script src="/assets/js/attribution.js" defer></script><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="icon" type="image/png" sizes="32x32" href="/assets/images/favicon-nurse-32.png"><link rel="apple-touch-icon" sizes="180x180" href="/assets/images/apple-touch-icon-nurse.png">
    <title>{e(TITLE)}</title>
    <meta name="description" content="{a(DESCRIPTION)}">
    <meta name="robots" content="index, follow, max-image-preview:large"><link rel="canonical" href="{URL}">
    <meta property="og:type" content="article"><meta property="og:locale" content="de_DE"><meta property="og:site_name" content="My Shift Planner"><meta property="og:title" content="{a(H1)}"><meta property="og:description" content="{a(DESCRIPTION)}"><meta property="og:url" content="{URL}"><meta property="og:image" content="{BASE}/assets/images/social/my-nurse-shift-planner.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="Kalender und App-Symbol von Mein Pflege Dienstplan">
    <meta name="twitter:image" content="{BASE}/assets/images/social/my-nurse-shift-planner.jpg"><meta name="twitter:card" content="summary_large_image">
    <link rel="preload" href="/assets/fonts/nunito-latin-variable.woff2" as="font" type="font/woff2" crossorigin>
    {schema()}
    <link rel="stylesheet" href="/assets/css/styles.css">
  </head>
  <body><div class="site-shell">
    <header class="topbar"><div class="topbar-inner"><a class="brand" href="/de/nurse/"><img src="/assets/images/optimized/nurse-icon-256.webp" width="256" height="256" alt="Symbol von Mein Pflege Dienstplan"><span class="brand-copy"><strong>Mein Pflege Dienstplan</strong><span>Ratgeber für Pflege-Dienstpläne</span></span></a><button class="nav-toggle" type="button" aria-label="Menü öffnen" aria-expanded="false"><span></span><span></span><span></span></button><nav class="nav" aria-label="Hauptmenü"><a href="/de/">Start</a><a href="/de/guides/">Alle Ratgeber</a><a href="/de/nurse/">Pflege-Dienstplan</a><a href="/de/work/">Schichtplan</a></nav></div></header>
    <main>
      <section class="guide-hero"><div class="section-inner"><div class="glass-card guide-hero-card"><nav class="breadcrumb" aria-label="Brotkrumen"><a href="/de/">Start</a><span>/</span><a href="/de/guides/">Ratgeber</a><span>/</span><span>Dienstplan-Apps im Vergleich</span></nav><span class="eyebrow">App-Vergleich</span><h1>{e(H1)}</h1><p>{e(LEAD)}</p><p class="guide-updated">Veröffentlicht und geprüft am {CHECKED_HUMAN}</p><div class="author-card"><strong>Geschrieben von <a class="text-link" href="/de/about/">My Shift Planner</a>, dem Team hinter Mein Pflege Dienstplan</strong><p>Unsere eigene App steht an erster Stelle. Die Angaben zu den anderen Apps stammen aus ihren Einträgen im deutschen App Store, geprüft am {CHECKED_HUMAN}.</p></div></div></div></section>
      <section class="content-section content-section-tight"><div class="section-inner guide-layout"><article class="glass-card guide-article">
        <div class="guide-callout"><strong>So haben wir verglichen</strong><p>Verglichen haben wir Apps für den persönlichen Dienstplan, die Pflegekräfte heute herunterladen können, keine Dienstplan-Software für ganze Kliniken. Preise und Bewertungen stammen aus dem deutschen App Store vom {CHECKED_HUMAN} und können sich ändern.</p></div>
        <h2>Schnellvergleich</h2>{table()}
        {sections}
        <h2>So finden Sie die passende App</h2><ul>{choose}</ul>
        <h2>Häufige Fragen</h2>{faq}
        <div class="glass-card resource-cta"><div><span class="content-kicker">Unsere App</span><h2>Dienste, Stunden und voraussichtliches Gehalt privat planen</h2><p>Mein Pflege Dienstplan ist kostenlos für iPhone und iPad, Premium lässt sich 7 Tage kostenlos testen.</p></div><div class="cta-row"><a class="button" href="/de/nurse/">Mehr zu Mein Pflege Dienstplan</a></div></div>
      </article><aside class="guide-aside"><strong>Weitere Ratgeber</strong><nav aria-label="Weitere Ratgeber"><a href="/de/guides/nurse-12-hour-shift-schedule/">12-Stunden-Dienste planen</a><a href="/de/guides/night-shift-planning/">Nachtdienste planen</a><a href="/de/guides/shift-pay-calculator/">Schichtlohnrechner</a><a href="/de/guides/">Alle Ratgeber</a></nav></aside></div></section>
    </main>
    <footer class="footer"><div class="footer-inner"><div class="glass-card footer-card"><div class="footer-brand"><span><strong>My Shift Planner</strong><span>Private Dienstplanung für echte Schichtarbeit</span></span></div><nav class="footer-links" aria-label="Fußzeile"><a href="/de/">Start</a><a href="/de/guides/">Ratgeber</a><a href="/de/nurse/">Pflege-Dienstplan</a><a href="/de/work/">Schichtplan</a><a href="/de/nurse/privacy.html">Datenschutz</a></nav><p class="footer-copyright">&copy; 2026 My Shift Planner</p></div></div></footer>
  </div><script src="/assets/js/site.js" defer></script></body>
</html>
"""


def main() -> None:
    out = ROOT / SLUG / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    # keep "6,99 €" together on one line
    out.write_text(page().replace(" €", "\u00a0€"), encoding="utf-8")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
