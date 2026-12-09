# myshiftplanner-website

Download attribution uses `assets/js/attribution.js`. Untagged visits use
`website_nurse` or `website_work`; a validated `?campaign=...` or `utm_campaign`
label is kept through same-app navigation and forwarded as the App Store `ct` token.
Labels are limited to 30 letters, digits, underscores or hyphens. Never put
recipient names, emails or identifiers in campaign labels. Existing email campaign
configuration is managed separately.

GA4 `app_store_click` measures clicks; `offer_code_click` measures redemption-link
clicks. Neither is an install or purchase. App Store Connect displays a campaign
after at least five individual Apple Accounts download through it, subject to
Apple's attribution window and reporting delay. The provider token was verified
in App Store Connect on 2026-09-19. Shared links without a campaign parameter cannot
distinguish an email visitor from another visitor to the same URL.

After generating pages run `python3 scripts/apply_attribution.py` (also called by
`apply_technical_seo.py`). Run `node --test tests/attribution.test.cjs` to check attribution.

Static GitHub Pages website for `myshiftplanner.app`, including the root planner chooser, the nurse and work planner pages, localized guides, and browser-based planning tools.

## Publishing checks

After rebuilding localized pages, run the maintenance scripts in this order:

```sh
python3 scripts/refine_localized_copy.py
python3 scripts/apply_technical_seo.py
python3 scripts/apply_copy_rewrites.py
python3 scripts/app_page_facts.py
python3 scripts/build_app_sections.py
python3 scripts/seo_meta.py
python3 scripts/generate_sitemap.py
```

The first pass repairs app-specific terminology in generated translations, the second applies shared metadata and analytics loading, `apply_copy_rewrites.py` puts back the hand-written texts in `scripts/copy_rewrites.json` over the machine translations, `app_page_facts.py` writes the facts box, FAQ and structured data of the English nurse and work pages, the About page "in brief" block and the facts in `llms.txt` / `llms-full.txt` from one set of data (prices, trial, devices), `seo_meta.py` restores the hand-written titles and descriptions in `scripts/seo_meta.json` and checks that every indexable page has a title of at most 70 characters and a description of 25-160 characters (the same check runs on every push in `.github/workflows/seo-check.yml`), and the final pass regenerates the canonical sitemap with language alternates and updated modification dates.

AI access and citation guidance is published in `robots.txt`, `llms.txt`, and `llms-full.txt`. These machine-readable resources are intentionally not linked from the visible website navigation. Keep them aligned when adding substantial guides or tools.

## Hosting and the security certificate

The site is served by GitHub Pages from `main`, behind Cloudflare: the four `A` records and the `www`
record of `myshiftplanner.app` are proxied (orange cloud), and Cloudflare's SSL/TLS mode for the domain
is set to **Full** by hand (not "Automatic" and not "Full (strict)").

Why: behind the Cloudflare proxy GitHub cannot renew its own certificate for the domain. With
"Full (strict)" Cloudflare refuses GitHub's expired certificate and every page answers error 526: that
happened on 4 October 2026 and the site was down for two days. In "Full" mode Cloudflare does not check
GitHub's certificate, and visitors get Cloudflare's own certificate, which Cloudflare renews by itself.

`.github/workflows/site-check.yml` checks every day that the pages open and that the certificate
visitors get has at least 14 days left; GitHub emails the repository owner when it fails.

## Headers, footers and the per-app pages

`scripts/build_app_sections.py` gives every page the header and footer of the app it belongs to: pages under
`/nurse/`, the nurse guides and the comparison pages show the nurse app; pages under `/work/` show the work app;
the planner chooser, the shared Guides page, About and the general guides show the neutral My Shift Planner
icon. It also builds, in all six languages, both privacy pages (copies of the official policies on paulcrp.com,
in `scripts/app_sections/<lang>/*_privacy.part`), the work app's Support and Contact pages and the two app
guide pages `/nurse/guides/` and `/work/guides/` (noindex, so only the shared `/guides/` page is indexed).
Texts live in `scripts/app_sections/<lang>/strings.json`. New guides: add nurse-only slugs to `NURSE_GUIDES`.

## Nurse app comparison and data guides

- `scripts/build_nurse_app_pages.py`: English comparison pages (best nurse shift apps, NurseGrid alternatives).
- `scripts/build_localized_app_pages.py`: comparison pages in other languages, one data file per language in `scripts/comparison_pages/<lang>.json` (facts from that country's App Store, checked on the date in the file).
- `scripts/build_nurse_guides.py`: data-led English guides (weekly hours, night shift sleep) with numbered sources.

Facts about other apps change: re-check prices, ratings and features every 4 to 8 weeks, read each listing in full before saying an app lacks something, and never claim Android without seeing the Google Play listing or the developer's site.
