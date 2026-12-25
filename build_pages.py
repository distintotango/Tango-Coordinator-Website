"""The site's smaller pages and what search engines and chats read about it (25 Dec 2026). build_languages.py runs it at
the end; run it alone after changing only pages/<code>.md:  python3 build_pages.py

- links/ : the page the QR code opens, with the ways to reach us (pages/site.json "links", words in pages/<code>.md);
- guides/ : short guides for people searching the web, when pages/<code>.md has any;
- the preview shown when a link is shared (og: tags), in every page, from that page's own title and description;
- sitemap.xml and robots.txt.
The same file on the Alordem, Tango Coordinator and La Ronda sites: change all three. Standard library only.

pages/<code>.md: "= name" starts a page; "title:", "description:" and other "word: text" lines come first; then "# "
a heading, "- " a list item, "@ " the "how we do it" box, and any other line a paragraph. **bold** works.
"""

import html
import json
import re
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).parent
CONFIG = json.loads((HERE / "pages" / "site.json").read_text(encoding="utf-8"))
SITE, NAME = CONFIG["site"], CONFIG["name"]
LANGS = {"en": "English", "es": "Español", "pt": "Português", "it": "Italiano", "fr": "Français"}
LOCALES = {"en": "en_GB", "es": "es_ES", "pt": "pt_BR", "it": "it_IT", "fr": "fr_FR"}
MARK = re.compile(r"  <!-- preview -->.*?<!-- /preview -->\n", re.S)

# On the links page a phone goes to its own language once; on a guide the reader stays where the search led.
REMEMBER = """<script>
  document.querySelectorAll("[data-lang]").forEach(a => a.addEventListener("click", () => {
    try { localStorage.setItem("lang", a.dataset.lang); } catch (e) {}
  }));
</script>"""
CHOOSE = """<script>
  (function () {
    if (document.documentElement.lang !== "en") return;
    let kept = null;
    try { kept = localStorage.getItem("lang"); } catch (e) {}
    const want = kept || (navigator.languages || [navigator.language || ""]).map(l => l.slice(0, 2).toLowerCase())
      .find(l => ["en", "es", "pt", "it", "fr"].includes(l));
    if (want && want !== "en" && ["es", "pt", "it", "fr"].includes(want)) location.replace("/" + want + "/links/");
  })();
</script>"""


def read(code: str) -> dict[str, dict]:
    """Every page of one language: {name: {"title", ..., "body": [(kind, text)]}}."""
    pages: dict[str, dict] = {}
    path = HERE / "pages" / f"{code}.md"
    if not path.exists():
        return pages
    page: dict = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("= "):
            page = pages[line[2:]] = {"body": []}
        elif not page["body"] and (m := re.match(r"([a-z]+): (.+)", line)):
            page[m.group(1)] = m.group(2)
        elif line:
            kind = {"#": "h2", "-": "li", "@": "how"}.get(line[0] if line[1:2] == " " else "", "p")
            page["body"].append((kind, line if kind == "p" else line[2:]))
    return pages


def words(text: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(text, quote=False))


def at(code: str, path: str) -> str:
    """A page's path on the site, from its root."""
    return "/" + ("" if code == "en" else f"{code}/") + path


def alternates(path: str) -> str:
    rows = [("en", at("en", path)), ("x-default", at("en", path))] + [(c, at(c, path)) for c in LANGS if c != "en"]
    return "".join(f'  <link rel="alternate" hreflang="{c}" href="{SITE}{p[1:]}">\n' for c, p in rows)


def shell(code: str, path: str, title: str, description: str, body: str, extra: str = "", head: str = "") -> str:
    langs = " · ".join(f'<b lang="{c}">{n}</b>' if c == code else f'<a href="{at(c, path)}" lang="{c}" data-lang="{c}">{n}</a>'
                       for c, n in LANGS.items())
    return f"""<!doctype html>
<html lang="{code}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
{alternates(path)}  <meta name="description" content="{html.escape(description)}">
{head}  <link rel="icon" type="image/svg+xml" href="/brand/icon.svg">
  <link rel="stylesheet" href="/brand/pages.css">
</head>
<body>
{body}
<footer><p class="langs">{langs}</p><p>© 2026 Alordem</p></footer>
{REMEMBER}{extra}
</body>
</html>
"""


def whatsapp(w: dict) -> str:
    return f'https://wa.me/{CONFIG["whatsapp"]}?text={quote(w["message"])}'


def links_page(code: str, pages: dict) -> str:
    w = pages["links"]
    rows = []
    for row in CONFIG["links"]:
        url = whatsapp(w) if row["to"] == "whatsapp" else at(code, row["to"][1:]) if row["to"].startswith("/") else row["to"]
        small = f'<small>{html.escape(row["small"])}</small>' if row.get("small") else ""
        rows.append(f'  <a class="link{" first" if not rows else ""}" href="{html.escape(url)}">{words(w[row["word"]])}{small}</a>')
    body = (f'<main class="links">\n  <img src="/brand/icon.svg" width="84" height="84" alt="">\n  <h1>{words(w["title"])}</h1>\n'
            f'  <p class="lead">{words(w["lead"])}</p>\n' + "\n".join(rows) + "\n</main>")
    return shell(code, "links/", w["title"], w["lead"], body, CHOOSE, '  <meta name="robots" content="noindex">\n')


def guide_page(code: str, name: str, pages: dict) -> str:
    g, w, out, items = pages[name], pages["links"], [], []
    for kind, text in g["body"] + [("end", "")]:
        if kind == "li":
            items.append(f"    <li>{words(text)}</li>")
            continue
        if items:
            out.append("  <ul>\n" + "\n".join(items) + "\n  </ul>")
            items = []
        if kind == "how":
            out.append(f'  <aside><h2>{words(w["how"])}</h2><p>{words(text)}</p>'
                       f'<p><a class="button" href="{html.escape(whatsapp(w))}">{words(w["ask"])}</a> '
                       f'<a href="{at(code, "")}">{words(w["site"])}</a></p></aside>')
        elif kind != "end":
            out.append(f"  <{kind}>{words(text)}</{kind}>")
    others = "".join(f'    <li><a href="{at(code, f"guides/{n}/")}">{words(p["title"])}</a></li>\n'
                     for n, p in guides(pages).items() if n != name)
    top = (f'<header><a href="{at(code, "")}"><img src="/brand/icon.svg" width="36" height="36" alt="">{NAME}</a>'
           + ("" if name == "guides" else f'<a href="{at(code, "guides/")}">{words(w["all"])}</a>') + "</header>")
    more = (f'  <ul class="cards">\n{others}  </ul>' if name == "guides" else
            f'  <nav><h2>{words(w["all"])}</h2>\n  <ul>\n{others}  </ul></nav>')
    body = f'{top}\n<main>\n  <h1>{words(g["title"])}</h1>\n' + "\n".join(out) + f"\n{more}\n</main>"
    path = "guides/" if name == "guides" else f"guides/{name}/"
    return shell(code, path, g["title"] + ("" if NAME in g["title"] else f" · {NAME}"), g["description"], body)


def guides(pages: dict) -> dict:
    return {n: p for n, p in pages.items() if n not in ("links", "guides")}


def check(every: dict[str, dict]) -> None:
    """The five languages say the same things: the same pages, words and kinds of line."""
    def shape(pages: dict) -> list:
        return [(n, sorted(k for k in p if k != "body"), [kind for kind, _ in p["body"]]) for n, p in pages.items()]
    for code in LANGS:
        for one, other in zip(shape(every[code]), shape(every["en"])):
            if one != other:
                raise SystemExit(f"pages/{code}.md differs from pages/en.md at '{other[0]}': {one} / {other}")
        if len(every[code]) != len(every["en"]):
            raise SystemExit(f"pages/{code}.md has not the same pages as pages/en.md")


def preview(page: str, code: str, path: str) -> str:
    """The og: tags, written again from the page's own title and description."""
    page = MARK.sub("", page)
    title = re.search(r"<title>(.*?)</title>", page, re.S).group(1).strip()
    found = re.search(r'  <meta name="description" content="([^"]*)">\n', page)
    tags = {"og:type": "website", "og:site_name": NAME, "og:title": title, "og:description": found.group(1),
            "og:url": SITE + at(code, path)[1:], "og:locale": LOCALES[code], "og:image": f"{SITE}brand/share.png",
            "og:image:width": "1200", "og:image:height": "630", "og:image:alt": NAME}
    lines = "".join(f'  <meta property="{k}" content="{v}">\n' for k, v in tags.items())
    block = f'  <!-- preview -->\n{lines}  <meta name="twitter:card" content="summary_large_image">\n  <!-- /preview -->\n'
    return page[:found.end()] + block + page[found.end():]


def main() -> None:
    every = {code: read(code) for code in LANGS}
    check(every)
    made = 0
    for code, pages in every.items():
        for name in pages:
            path = "links/" if name == "links" else "guides/" if name == "guides" else f"guides/{name}/"
            if name != "links" and "guides" not in pages:
                continue
            text = links_page(code, pages) if name == "links" else guide_page(code, name, pages)
            target = HERE / at(code, path)[1:] / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(preview(text, code, path), encoding="utf-8")
            made += 1
    listed = []
    for name in CONFIG["pages"]:  # the pages build_languages.py writes
        path = "" if name == "index.html" else name
        listed.append(path)
        for code in LANGS:
            target = HERE / at(code, name)[1:]
            text = target.read_text(encoding="utf-8")
            if code != "en" and every["en"]:  # the footer's links to these pages, in the same language
                text = re.sub(r'href="/(links|guides)/"', rf'href="/{code}/\1/"', text)
            target.write_text(preview(text, code, path), encoding="utf-8")
    if "guides" in every["en"]:
        listed += ["guides/"] + [f"guides/{n}/" for n in guides(every["en"])]
    rows = "".join(f"  <url>\n    <loc>{SITE}{at(code, path)[1:]}</loc>\n" + "".join(
        f'    <xhtml:link rel="alternate" hreflang="{c}" href="{SITE}{at(c, path)[1:]}"/>\n' for c in LANGS) + "  </url>\n"
        for path in listed for code in LANGS)
    (HERE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                      f'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{rows}</urlset>\n', encoding="utf-8")
    (HERE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    print(f"{made} smaller pages, previews on {len(CONFIG['pages']) * len(LANGS)} pages, {len(listed) * len(LANGS)} addresses in the sitemap")


if __name__ == "__main__":
    main()
