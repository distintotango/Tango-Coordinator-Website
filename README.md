# Tango Coordinator website

The public website of Tango Coordinator, Alordem's WhatsApp assistant for tango teachers, organisers, maestros and shops.

- `index.html`: the English page (the source).
- `es/`, `pt/`, `it/`, `fr/`: the same page in Spanish, Portuguese, Italian and French, written by `build_languages.py` from `i18n/<code>.json`. Do not edit them by hand.
- La Ronda's page lives in its own repository, distintotango/La-Ronda-Website (https://laronda.tangocoordinator.com): the "More about La Ronda" button links there.
- `brand/`: the logo files.

## Changing the text

1. Edit `index.html`.
2. Add the translation of each new or changed text block to `i18n/es.json`, `pt.json`, `it.json` and `fr.json` (keyed by the English).
3. Run `python3 build_languages.py`. It rewrites the four language pages and lists any block still in English.

## Publish on Vercel

Import this repository in Vercel as a project with the framework preset **Other** and no build command: the pages are already built. Then add the domain under Settings, Domains. If the domain is not `tangocoordinator.com`, change `SITE` in `build_languages.py` and the `hreflang` links at the top of `index.html`, then rebuild.

## Addresses to fill in

In the last scripts of `index.html` (then rebuild): `GUIDE_NUMBER`, `GUIDE_ADDRESS` (the La Ronda buttons), `DEMO_ON` and `ASK_NUMBER` (the demo is by invitation: its buttons ask for one on that number) and `ALORDEN_ADDRESS` (the "About Alordem" link in the footer). Empty values keep those buttons and links hidden.

## Links page, previews and sitemap (25 Dec 2026)

`python3 build_languages.py` also runs `build_pages.py`, which writes them from `pages/`. See CLAUDE.md.
