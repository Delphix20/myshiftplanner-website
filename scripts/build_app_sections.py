#!/usr/bin/env python3
"""Give every page the header and footer of the app it belongs to, and build the per-app pages.

Each page belongs to one section:
  nurse  /nurse/... (including the nurse guides in /nurse/guides/): nurse icon, links stay in the nurse app
  work   /work/... (including the shift work guides in /work/guides/): work icon, links stay in the work app
  site   the planner chooser, the common Guides page and About: both app icons

Pages built here (in all six languages), from the texts in scripts/app_sections/<lang>/:
  nurse/privacy.html                  from nurse_privacy.part (copy of the official policy on paulcrp.com)
  work/privacy.html                   from work_privacy.part
  work/support.html, work/contact.html
  nurse/guides/index.html, work/guides/index.html   each app's guide list, taken from the common
                                      /guides/ page (rows that link into that app's /guides/ folder)

Run after editing the texts or adding a page:  python3 scripts/build_app_sections.py
When the official privacy policy on paulcrp.com changes, update scripts/app_sections/en/*_privacy.part,
the dates in each strings.json and the translations.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "scripts" / "app_sections"
BASE = "https://myshiftplanner.app"
LANGS = ["en", "es", "fr", "de", "it", "pt-br", "ja"]
HREFLANG = {"en": "en", "es": "es", "fr": "fr", "de": "de", "it": "it", "pt-br": "pt-BR", "ja": "ja"}
OG_LOCALE = {"es": "es_ES", "fr": "fr_FR", "de": "de_DE", "it": "it_IT", "pt-br": "pt_BR", "ja": "ja_JP"}
LANG_NAMES = [("en", "English"), ("es", "Español"), ("fr", "Français"), ("de", "Deutsch"), ("it", "Italiano"),
              ("pt-br", "Português (Brasil)"), ("ja", "日本語")]
CSS = "/assets/css/styles.css?v=20260819-6"

APP_NAMES = {
    "en": {"nurse": "My Nurse Shift Planner", "work": "My Work Shift Planner"},
    "de": {"nurse": "Mein Pflege Dienstplan", "work": "Mein Schichtplan"},
    "fr": {"nurse": "Mon Planning Infirmier", "work": "Mon Planning de Travail"},
    "es": {"nurse": "Mis Turnos de Enfermería", "work": "Mis Turnos de Trabajo"},
    "pt-br": {"nurse": "Meus Plantões de Enfermagem", "work": "Meus Turnos de Trabalho"},
    "ja": {"nurse": "看護師シフト管理", "work": "シフト管理・勤務表カレンダー"},
    "it": {"nurse": "I Miei Turni Infermieri", "work": "I Miei Turni di Lavoro"},
}
APP_STORE = {
    "nurse": "https://apps.apple.com/app/my-nurse-shift-planner/id6764406102?pt=127823620&amp;ct=website_nurse&amp;mt=8",
    "work": "https://apps.apple.com/app/my-work-shift-planner/id6769349635?pt=127823620&amp;ct=website_work&amp;mt=8",
}
ICON = {
    "nurse": ("/assets/images/optimized/nurse-icon-256.webp", 256),
    "work": ("/assets/images/optimized/work-icon-256.webp", 256),
}


STRINGS = {lang: json.loads((DATA / lang / "strings.json").read_text()) for lang in LANGS
           if (DATA / lang / "strings.json").exists()}


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def prefix(lang: str) -> str:
    return "" if lang == "en" else f"/{lang}"


def split_lang(rel: str) -> tuple[str, str]:
    first = rel.split("/", 1)[0]
    if first in LANGS[1:] and "/" in rel:
        return first, rel.split("/", 1)[1]
    return "en", rel


def section_of(path: str) -> str:
    if path.startswith("nurse/"):
        return "nurse"
    if path.startswith("work/"):
        return "work"
    return "site"


def name_of(lang: str, section: str) -> str:
    return APP_NAMES[lang][section] if section in ("nurse", "work") else "My Shift Planner"


# ---------------------------------------------------------------- header and footer

def brand_html(lang: str, section: str) -> str:
    s = STRINGS[lang]
    name = name_of(lang, section)
    href = f"{prefix(lang)}/{section}/" if section != "site" else f"{prefix(lang)}/"
    return (f'<a class="brand" href="{href}">{icons_html(lang, section)}'
            f'<span class="brand-copy"><strong>{esc(name)}</strong><span>{esc(s["taglines"][section])}</span></span></a>')


def icons_html(lang: str, section: str) -> str:
    """The app's own icon, or both app icons on the pages shared by the two apps."""
    alt = STRINGS[lang]["labels"]["app_icon_alt"]
    if section == "site":
        imgs = "".join(f'<img src="{ICON[a][0]}" width="{ICON[a][1]}" height="{ICON[a][1]}" alt="{esc(alt.format(name=APP_NAMES[lang][a]))}" decoding="async">'
                       for a in ("nurse", "work"))
        return f'<span class="brand-icons">{imgs}</span>'
    return f'<img src="{ICON[section][0]}" width="{ICON[section][1]}" height="{ICON[section][1]}" alt="{esc(alt.format(name=APP_NAMES[lang][section]))}" decoding="async">'


def nav_links(lang: str, section: str) -> list[tuple[str, str]]:
    L = STRINGS[lang]["labels"]
    p = prefix(lang)
    if section == "site":
        return [(f"{p}/", L["home"]), (f"{p}/nurse/", L["nurse_planner"]), (f"{p}/work/", L["work_planner"]),
                (f"{p}/guides/", L["guides"]), (f"{p}/about/", L["about"])]
    a = f"{p}/{section}"
    return [(f"{a}/", L["home"]), (f"{a}/#features", L["features"]), (f"{a}/guides/", L["guides"]),
            (f"{a}/support.html", L["support"]), (f"{a}/contact.html", L["contact"])]


def footer_links(lang: str, section: str) -> list[tuple[str, str]]:
    L = STRINGS[lang]["labels"]
    p = prefix(lang)
    if section == "site":
        return [(f"{p}/nurse/", L["nurse_planner"]), (f"{p}/work/", L["work_planner"]), (f"{p}/guides/", L["guides"]),
                (f"{p}/about/", L["about"]), (f"{p}/nurse/support.html", L["nurse_support"]),
                (f"{p}/work/support.html", L["work_support"]), (f"{p}/nurse/privacy.html", L["nurse_privacy"]),
                (f"{p}/work/privacy.html", L["work_privacy"])]
    a = f"{p}/{section}"
    links = [(f"{a}/", L[f"{section}_planner"]), (f"{a}/guides/", L["guides"]), (f"{a}/support.html", L["support"]),
             (f"{a}/contact.html", L["contact"]), (f"{a}/privacy.html", L["privacy"])]
    if section == "nurse":
        links.append((f"{a}/healthcarestaffdiscount/", L["discounts"]))
    links += [(f"{p}/about/", L["about"]), (f"{p}/", L["all_planners"])]
    return links


def links_html(links: list[tuple[str, str]], current: str) -> str:
    out = []
    for href, label in links:
        mark = ' aria-current="page"' if href == current else ""
        out.append(f'<a href="{href}"{mark}>{esc(label)}</a>')
    return "".join(out)


def footer_html(lang: str, section: str, current: str) -> str:
    s = STRINGS[lang]
    name = name_of(lang, section)
    return ('<footer class="footer"><div class="footer-inner"><div class="glass-card footer-card">'
            f'<div class="footer-brand"><span><strong>{esc(name)}</strong><span>{esc(s["taglines"][section])}</span></span></div>'
            f'<nav class="footer-links" aria-label="{esc(s["labels"]["footer_aria"])}">{links_html(footer_links(lang, section), current)}</nav>'
            f'<p class="footer-copyright">&copy; 2026 {esc(name)}</p></div></div></footer>')


def app_guide_breadcrumbs(text: str, lang: str, app: str) -> str:
    """A guide inside an app: App name / Guides / page, linking to the app and its guide list."""
    L = STRINGS[lang]["labels"]
    p = prefix(lang)
    name = APP_NAMES[lang][app]

    def crumb(m: re.Match) -> str:
        last = re.search(r'<span>/</span><span>(.*?)</span></nav>$', m.group(0), re.S)
        return (f'<nav class="breadcrumb" aria-label="{esc(L["breadcrumb_aria"])}"><a href="{p}/{app}/">{esc(name)}</a>'
                f'<span>/</span><a href="{p}/{app}/guides/">{esc(L["guides"])}</a><span>/</span><span>{last.group(1)}</span></nav>')
    text = re.sub(r'<nav class="breadcrumb".*?</nav>', crumb, text, count=1, flags=re.S)

    def ld(m: re.Match) -> str:
        items = json.loads("[" + m.group(1) + "]")
        if len(items) >= 3:
            items[0].update(name=name, item=f"{BASE}{p}/{app}/")
            items[1].update(name=L["guides"], item=f"{BASE}{p}/{app}/guides/")
        return '"itemListElement":' + json.dumps(items, ensure_ascii=False, separators=(",", ":"))
    return re.sub(r'"itemListElement":\s*\[(\s*\{\s*"@type":\s*"ListItem".*?\})\s*\]', ld, text, count=1, flags=re.S)


def current_url(path: str, lang: str) -> str:
    url = f"{prefix(lang)}/{path}"
    return url[: -len("index.html")] if url.endswith("index.html") else url


def apply_chrome(file: Path) -> bool:
    rel = file.relative_to(ROOT).as_posix()
    lang, path = split_lang(rel)
    if lang not in STRINGS:
        return False
    text = file.read_text()
    original = text
    section = section_of(path)
    current = current_url(path, lang)
    is_landing = path == "index.html"
    app_home = path in ("nurse/index.html", "work/index.html")

    if not is_landing and '<header class="topbar">' in text:
        text = re.sub(r'<a class="brand" href="[^"]*">.*?</a>', lambda m: brand_html(lang, section), text, count=1, flags=re.S)
        if app_home:
            # The app home pages keep their in-page menu; only the Guides and Support links change.
            L = STRINGS[lang]["labels"]
            a = f"{prefix(lang)}/{section}"
            nav = re.search(r'<nav class="nav"[^>]*>.*?</nav>', text, re.S)
            block = nav.group(0)
            block = re.sub(r'<a href="[^"]*/guides/">', f'<a href="{a}/guides/">', block)
            if "support.html" not in block:
                block = block.replace("</nav>", f'<a href="{a}/support.html">{esc(L["support"])}</a></nav>')
            block = re.sub(r'<a href="support.html">', f'<a href="{a}/support.html">', block)
            text = text.replace(nav.group(0), block)
            # Links to the common guide list from an app page go to that app's own guide list.
            text = text.replace(f'href="{prefix(lang)}/guides/"', f'href="{a}/guides/"')
        else:
            nav_aria = esc(STRINGS[lang]["labels"]["nav_aria"])
            text = re.sub(r'<nav class="nav"[^>]*>.*?</nav>',
                          lambda m: f'<nav class="nav" aria-label="{nav_aria}">{links_html(nav_links(lang, section), current)}</nav>',
                          text, count=1, flags=re.S)
    if re.fullmatch(r"(nurse|work)/guides/[^/]+/index\.html", path):
        text = app_guide_breadcrumbs(text, lang, section)
    if is_landing and "brand-icons" in text:
        # The home page shows both app icons in its cards right below, so its header shows the name only.
        text = re.sub(r'<span class="brand-icons">.*?</span>', '', text, count=1, flags=re.S)
    if is_landing:
        text = re.sub(r'(<footer class="landing-footer">.*?<nav class="footer-links"[^>]*>).*?(</nav>)',
                      lambda m: m.group(1) + links_html(footer_links(lang, "site"), current) + m.group(2), text, count=1, flags=re.S)
    elif '<footer class="footer">' in text:
        text = re.sub(r'<footer class="footer">.*?</footer>', lambda m: footer_html(lang, section, current), text, count=1, flags=re.S)
    if text != original:
        file.write_text(text)
        return True
    return False


# ---------------------------------------------------------------- new pages

def page_url(lang: str, path: str) -> str:
    url = f"{BASE}{prefix(lang)}/{path}"
    return url[: -len("index.html")] if url.endswith("index.html") else url


def head_html(lang: str, path: str, section: str, title: str, description: str, jsonld: list[dict], noindex: bool = False) -> str:
    url = page_url(lang, path)
    fav = "nurse" if section == "nurse" else "work" if section == "work" else "nurse"
    image = {"nurse": "my-nurse-shift-planner", "work": "my-work-shift-planner"}.get(section, "my-shift-planner")
    alternates = "".join(f'\n    <link rel="alternate" hreflang="{HREFLANG[l]}" href="{page_url(l, path)}">' for l in LANGS)
    alternates += f'\n    <link rel="alternate" hreflang="x-default" href="{page_url("en", path)}">'
    locale = f'\n    <meta property="og:locale" content="{OG_LOCALE[lang]}">' if lang in OG_LOCALE else ""
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large"
    ld = "".join(f'\n    <script type="application/ld+json">{json.dumps(item, ensure_ascii=False, separators=(",", ":"))}</script>' for item in jsonld)
    return f"""<!DOCTYPE html>
<html lang="{HREFLANG[lang]}">
  <head>
    <script src="/assets/js/analytics.js" defer></script>
    <script src="/assets/js/attribution.js" defer></script>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="icon" type="image/png" sizes="16x16" href="/assets/images/favicon-{fav}-16.png">
    <link rel="icon" type="image/png" sizes="32x32" href="/assets/images/favicon-{fav}-32.png">
    <link rel="icon" type="image/png" sizes="192x192" href="/assets/images/favicon-{fav}-192.png">
    <link rel="apple-touch-icon" sizes="180x180" href="/assets/images/apple-touch-icon-{fav}.png">
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}">
    <meta name="robots" content="{robots}">
    <link rel="canonical" href="{url}">{alternates}
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="My Shift Planner">
    <meta property="og:title" content="{esc(title)}">
    <meta property="og:description" content="{esc(description)}">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{BASE}/assets/images/social/{image}.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:image" content="{BASE}/assets/images/social/{image}.jpg">
    <meta name="twitter:card" content="summary_large_image">{locale}
    <link rel="alternate" type="application/atom+xml" title="My Shift Planner Guides" href="{BASE}/feed.xml">{ld}
    <link rel="stylesheet" href="{CSS}">
  </head>"""


def language_menu(lang: str, path: str) -> str:
    current = dict(LANG_NAMES)[lang]
    mark = ' aria-current="page"'
    items = "".join(
        f'<a href="{current_url(path, l)}" lang="{HREFLANG[l]}"{mark if l == lang else ""}>{name}</a>'
        for l, name in LANG_NAMES)
    return (f'<details class="language-menu"><summary aria-label="Language: {current}">{"EN" if lang == "en" else lang[:2].upper()}</summary>'
            f'<div class="language-menu-panel">{items}</div></details>')


def page_html(lang: str, path: str, section: str, title: str, description: str, main: str, jsonld: list[dict], noindex: bool = False) -> str:
    L = STRINGS[lang]["labels"]
    body_class = ' class="work-theme"' if section == "work" else ""
    current = current_url(path, lang)
    return f"""{head_html(lang, path, section, title, description, jsonld, noindex)}
  <body{body_class}>
    <div class="site-shell">
      <header class="topbar">
        <div class="topbar-inner topbar-with-language">
          {brand_html(lang, section)}
          <button class="nav-toggle" type="button" aria-label="{esc(L["open_menu"])}" aria-expanded="false"><span></span><span></span><span></span></button>
          <nav class="nav" aria-label="{esc(L["nav_aria"])}">{links_html(nav_links(lang, section), current)}</nav>
          {language_menu(lang, path)}
        </div>
      </header>

      <main>
{main}
      </main>

      {footer_html(lang, section, current)}
    </div>
    <script src="/assets/js/site.js" defer></script>
  </body>
</html>
"""


def webpage_ld(lang: str, path: str, title: str, description: str) -> dict:
    return {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": page_url(lang, path),
            "description": description, "inLanguage": HREFLANG[lang],
            "isPartOf": {"@type": "WebSite", "name": "My Shift Planner", "url": f"{BASE}{prefix(lang)}/"}}


def build_privacy(lang: str, app: str) -> None:
    s = STRINGS[lang]["privacy"]
    name = APP_NAMES[lang][app]
    fragment = (DATA / lang / f"{app}_privacy.part").read_text().strip()
    title = s["title"].format(name=name)
    description = s["description"].format(name=name)
    note = f'\n              <p>{esc(s["translation_note"])}</p>' if s.get("translation_note") else ""
    body = "\n".join("              " + line for line in fragment.splitlines())
    main = f"""        <section class="section">
          <div class="section-inner">
            <div class="section-head">
              <h1>{esc(s["h1"])}</h1>
              <p><strong>{esc(s["last_updated"])}</strong> {esc(s[f"{app}_date"])}</p>{note}
            </div>
            <article class="glass-card legal-card">
{body}
            </article>
          </div>
        </section>"""
    path = f"{app}/privacy.html"
    write(lang, path, page_html(lang, path, app, title, description, main, [webpage_ld(lang, path, title, description)]))


def build_work_support(lang: str) -> None:
    s = STRINGS[lang]["work_support"]
    items = []
    for q, a in s["faq"]:
        answer = esc(a).replace("hello@myshiftplanner.app",
                                '<a class="text-link" href="mailto:hello@myshiftplanner.app">hello@myshiftplanner.app</a>')
        items.append(f"""              <details class="glass-card faq-item">
                <summary>{esc(q)}</summary>
                <div class="faq-answer">
                  <p>{answer}</p>
                </div>
              </details>""")
    main = f"""        <section class="section">
          <div class="section-inner">
            <div class="section-head">
              <h1>{esc(s["h1"])}</h1>
              <p>{esc(s["intro"])}</p>
            </div>
            <article class="faq-card">
{chr(10).join(items)}
            </article>
          </div>
        </section>"""
    path = "work/support.html"
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": HREFLANG[lang],
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faq"]]}
    write(lang, path, page_html(lang, path, "work", s["title"], s["description"], main,
                                [webpage_ld(lang, path, s["title"], s["description"]), faq_ld]))


def build_work_contact(lang: str) -> None:
    s = STRINGS[lang]["work_contact"]
    main = f"""        <section class="page-hero">
          <div class="section-inner">
            <article class="glass-card page-hero-card">
              <span class="eyebrow">{esc(s["eyebrow"])}</span>
              <h1>{esc(s["h1"])}</h1>
              <p>{esc(s["intro"])}</p>
            </article>
          </div>
        </section>

        <section class="section">
          <div class="section-inner">
            <div class="contact-list">
              <article class="glass-card contact-item">
                <div>
                  <strong>{esc(s["email_title"])}</strong>
                  <span>{esc(s["email_text"])}</span>
                </div>
                <a class="text-link" href="mailto:hello@myshiftplanner.app">hello@myshiftplanner.app</a>
              </article>
              <article class="glass-card contact-item">
                <div>
                  <strong>{esc(s["store_title"])}</strong>
                  <span>{esc(s["store_text"])}</span>
                </div>
                <a class="text-link" href="{APP_STORE["work"]}" target="_blank" rel="noopener noreferrer">{esc(s["store_link"])}</a>
              </article>
            </div>
          </div>
        </section>"""
    path = "work/contact.html"
    write(lang, path, page_html(lang, path, "work", s["title"], s["description"], main,
                                [webpage_ld(lang, path, s["title"], s["description"])]))


def build_app_guides(lang: str, app: str) -> None:
    s = STRINGS[lang]["app_guides"][app]
    L = STRINGS[lang]["labels"]
    hub = (ROOT / (f"{lang}/" if lang != "en" else "") / "guides/index.html").read_text()
    groups = []
    for m in re.finditer(r'<section class="content-section content-section-tight guide-group".*?</section>', hub, re.S):
        block = m.group(0)
        rows = re.findall(r'<a class="guide-row" href="[^"]+">.*?</a>', block, re.S)
        keep = [r for r in rows if f"/{app}/guides/" in r]
        if not keep:
            continue
        nav = re.search(r'(<nav class="glass-card guide-list"[^>]*>).*?(</nav>)', block, re.S)
        rows_html = "\n".join("                " + r for r in keep)
        block = block.replace(nav.group(0), f"{nav.group(1)}\n{rows_html}\n            {nav.group(2)}")
        groups.append("        " + block)
    if app == "nurse":
        # The nurse page leads with the nurse group; the shared page puts it last.
        groups.sort(key=lambda g: 'aria-labelledby="group-nurses"' not in g)
    p = prefix(lang)
    updated = re.search(r'<p class="guide-updated">.*?</p>', hub)
    main = f"""        <section class="guide-hero">
          <div class="section-inner">
            <div class="glass-card guide-hero-card">
              <nav class="breadcrumb" aria-label="{esc(L["breadcrumb_aria"])}"><a href="{p}/{app}/">{esc(APP_NAMES[lang][app])}</a><span>/</span><span>{esc(L["guides"])}</span></nav>
              <span class="eyebrow">{esc(s["eyebrow"])}</span>
              <h1>{esc(s["h1"])}</h1>
              <p>{esc(s["intro"])}</p>
              {updated.group(0) if updated else ""}
            </div>
          </div>
        </section>

{chr(10).join(groups)}

        <section class="content-section content-section-tight">
          <div class="section-inner">
            <p class="guide-all-link"><a class="text-link" href="{p}/guides/">{esc(s["all_guides_text"])}</a></p>
          </div>
        </section>

        <section class="content-section">
          <div class="section-inner">
            <div class="glass-card resource-cta">
              <div><span class="content-kicker">{esc(s["cta_kicker"])}</span><h2>{esc(s["cta_title"])}</h2><p>{esc(s["cta_text"])}</p></div>
              <div class="cta-row"><a class="button" href="{p}/{app}/">{esc(s["cta_button"])}</a></div>
            </div>
          </div>
        </section>"""
    path = f"{app}/guides/index.html"
    write(lang, path, page_html(lang, path, app, s["title"], s["description"], main,
                                [webpage_ld(lang, path, s["title"], s["description"])]))


def write(lang: str, path: str, text: str) -> None:
    file = ROOT / (f"{lang}/" if lang != "en" else "") / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)


def main() -> None:
    built = 0
    for lang in LANGS:
        if lang not in STRINGS:
            print(f"skip {lang}: no scripts/app_sections/{lang}/strings.json")
            continue
        for app in ("nurse", "work"):
            build_privacy(lang, app)
            build_app_guides(lang, app)
        build_work_support(lang)
        build_work_contact(lang)
        built += 6
    changed = 0
    for file in sorted(ROOT.rglob("*.html")):
        if ".git" in file.parts or "scripts" in file.parts or "node_modules" in file.parts:
            continue
        changed += apply_chrome(file)
    print(f"built {built} pages, updated header/footer on {changed} pages")


if __name__ == "__main__":
    main()
