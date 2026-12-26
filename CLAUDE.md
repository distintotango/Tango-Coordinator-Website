# Tango Coordinator website

Read this first in every new chat. The owner is Nick (Nicholas Wild, trading as Alordem, London). Written 9 Dec 2026;
update it when something here stops being true.

**Name (owner, 23 Dec 2026):** the parent company is **Alordem**, renamed from Alorden because alorden.com was taken.
The old spelling stays only in technical names: the `alorden` repositories and Render services, and code names such as
`ALORDEN_ADDRESS`.

**Addresses (owner, 23 Dec 2026; La Ronda under Tango Coordinator since 24 Dec 2026): alordem.com, never .vercel.app or .onrender.com.** alordem.com (Alordem),
tangocoordinator.com (Tango Coordinator), laronda.tangocoordinator.com (La Ronda), hq.alordem.com and server.alordem.com. The old
Vercel address sends visitors on (`redirects` in `vercel.json`).

## What this is

The public marketing website of Tango Coordinator: Alordem's WhatsApp assistant (and app) for tango teachers,
organisers, maestros and shops. One static page, no framework, no build step on the host. It sells the product; it
never runs it. The product itself (the assistant, the teacher's and dancers' apps, the HQ) is the
`tangocoordinator/alorden` repository; read its CLAUDE.md and `docs/reference/5-change-log.md` (newest last) when a
question is about what the product does, because this page must describe it truthfully.

- `index.html`: the English page, the only source. Everything (styles, scripts, the demo chats) is inside it.
- The "Between lessons" section (26 Dec 2026): eight features from the Alordem repository's `app/between.py`. The line "Gym
  software fills classes. We look after the art." is the owner's idea (help artists rather than gyms), used on Alordem's site too.
- **Start your app** (owner, 26 Dec 2026: "Do the same for the Tango Coordinator website"), the same as on alordem.com: the hero's
  form makes a preview in the browser from the words in `#c-words` (kept in the page so they are translated); "Create my app" needs
  a WhatsApp number and posts it to `server.alordem.com/signup/ask` (`app/app_requests.py` in the alorden repository, whose `KINDS`
  must have every chip here). If the server can't answer, WhatsApp opens with the message written for `ASK_NUMBER`.
- `es/`, `pt/`, `it/`, `fr/`: written by `build_languages.py` from `i18n/<code>.json`. Never edit them by hand.
- `build_pages.py` and `pages/` (25 Dec 2026, run by `build_languages.py`): the links page (`links/`, which the QR code opens), the
  guides for dance teachers (`guides/`), the preview shown when a link is shared, `sitemap.xml` and `robots.txt`. Words
  in `pages/<code>.md`, all five languages; links in `pages/site.json`. Never edit `links/`, `guides/` or the
  `<!-- preview -->` tags by hand. A guide says only what the product does. The same script is on the three sites.
- `brand/qr/`: the QR code, which opens `/links`. That address is printed: never move or remove the page.
- Instagram: @tangocoordinator (owner, 25 Dec 2026); Alordem's is @alordem.ai.
- Contact email on all three sites: alordem.management@gmail.com (owner, 25 Dec 2026), in place of his personal one.
- `.vercelignore`: files kept off the public site (24 Dec 2026). A new internal note, script or folder must be added to it, or
  anyone can open it at the site's address.
- `vercel.json`: the security headers Vercel sends (23 Dec 2026). Its Content-Security-Policy allows this site's own files
  only: a new outside host must be added to the right line, or the browser blocks it.
- `brand/`: logo files. `README.md`: publishing and the addresses to fill in.
- Hosted on Vercel from `main` (framework preset Other, no build command). The owner deploys; nothing here deploys.
  Its address is https://tangocoordinator.com/ (owner, 23 Dec 2026): `SITE` in `build_languages.py`, the
  `hreflang` links in `index.html`, and the links from the Alordem and La Ronda sites all use it.

There is a second, older local clone of this same repository on some machines (`Tango-Coordinator-Website`, the
GitHub name with capitals). Work in the up-to-date one; check `git log` against `origin/main` before editing.

## The three sites, kept in step

Tango Coordinator (this repository), La Ronda (`distintotango/la-ronda-website`) and Alordem
(`distintotango/alorden-website`) look and behave alike: the same five languages, the flag menu at the top right, the
same footer facts. When a shared fact changes (a name, the company line, the privacy promise, the language menu),
change all three in the same round.

- Names (owner, 20 Nov 2026): **Alordem** is the parent company; **Tango Coordinator** is its dance product (Salsa
  Coordinator and so on for other dances); **La Ronda** is the free WhatsApp city guide, a customer of Alordem, run by
  Tango Coordinator. "Alupia" is not a name any more. The footer says Tango Coordinator is an Alordem product, and
  links to the Alordem website.
- La Ronda: this site links to its own site ("More about La Ronda"). La Ronda launches only once Tango Coordinator
  has five paying customers (owner, 8 Dec 2026); until then its website stays up but nothing here may promise it is
  live in a city.

## What the page may and may not say

These follow decisions in the Alordem repository. Check its change log before changing anything about price,
Meta, or what the product does.

- **Price.** A fixed monthly subscription, the same every month (owner, 6 Dec 2026), set by the size of the school
  (owner, 9 Dec 2026). The page names no plans
  (no Essentials, Pro or add-ons), no WhatsApp per-message prices and no price figures unless the owner gives them.
  Every customer gets the whole package. The AI has a fair-use limit and customers are told about it.
- **WhatsApp and Meta.** The customer pays Meta directly with their own card, no mark-up. Meta may ask to verify
  the business. Never say Alordem or Tango Coordinator is a Meta "Tech Provider" or "Business Partner" until the
  owner says Meta has approved it. Never claim an official relationship with Meta or WhatsApp.
- **Websites.** A school's own website can show its classes, events, prices and so on as live feeds in its own design;
  booking and paying open the school's own app in a new tab. Tango Coordinator does not host schools' public sites.
- **The assistant** only handles the school's bookings and the things the product really does; it never teaches
  technique (that is the teacher's). Do not describe features that are not built; when unsure, check the Alordem repo.
- **Privacy.** Nothing from Google, no cookies, no analytics, no outside fonts or scripts. Keep it that way: a new
  external request needs the owner's yes.
- Examples use made-up names only (Jane's Tango, Friday Milonga); never real dancers or real numbers. The sales
  WhatsApp number in the contact link is the owner's choice; don't change it unasked.

## Changing the text

1. Edit `index.html`.
2. Add the translation of every new or changed text block to `i18n/es.json`, `pt.json`, `it.json` and `fr.json`,
   keyed by the English exactly as it appears (spaces tidied). `__title` and `__description` are the page's title and
   description. Names that stay in English go in `KEEP_ENGLISH` in `build_languages.py`.
3. Run `python3 build_languages.py`. It rewrites the four pages and lists, per language, any block still in English.
   Today the only ones left are the demo's made-up names and initials (Tango Festival, Milonga del Sur, JT...), which
   is expected. Anything else in that list is a missing translation: add it and run again.
4. Translations are machine-written in the owner's absence; say so when you add many, and suggest a native speaker
   reads them.

## Checking before you finish

- Open the page in Chromium (Playwright is installed on the build machine) in English and at least one other
  language, at phone (390 px), tablet (820 px) and laptop widths (1240 to 1500 px, where the header was too wide on
  8 Dec 2026). The header and its tabs must fit on one line at every width in every language; long languages (French,
  Portuguese) are the test.
- No console errors; the flag menu switches language and the choice is remembered.
- Screenshots for the owner at deviceScaleFactor 2, from the page itself (it holds no personal data).

## How to work with the owner

The same as the Alordem repository: UK English, no em dashes, direct and honest; say what was checked and what was
not (a real phone, the live Vercel address). Act on clear requests; ask only about decisions that are the owner's
(prices, what customers are promised, anything said about Meta). At the end of a round: commit, push the working
branch, open a pull request and merge it, then report item by item. Never commit secrets (there should be none here).
