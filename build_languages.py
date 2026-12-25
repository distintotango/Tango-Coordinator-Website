"""Writes the website in every language: es/index.html, pt/index.html, it/index.html, fr/index.html.

Run it after changing index.html or a translation:  python3 website/build_languages.py
Each text block of index.html (an element with text of its own, like a heading, a paragraph or a list item) is
looked up by its English in i18n/<code>.json and replaced by its translation; blocks without one stay in English
and are listed at the end, so you know what still needs translating. Standard library only.
"""

import json
import re
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).parent
SITE = "https://tangocoordinator.com/"
LANGS = ["es", "pt", "it", "fr"]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SKIP_TAGS = {"script", "style", "svg", "output", "head"}
SKIP_CLASSES = {"langs", "lang-menu", "logo"}
KEEP_ENGLISH = {"Instagram", "MT", "Jane's Tango", "feedback", "alordem.management@gmail.com", "Friday Milonga", "FM", "TC", "Tango Coordinator"}  # names, the word students type, the address


def key(html: str) -> str:
    """The English text block as the browser writes it, with spaces tidied: how the translations are keyed."""
    return re.sub(r"\s+", " ", html.replace("&#39;", "'").replace("&quot;", '"')).strip()


class Blocks(HTMLParser):
    """Finds every text block: (start, end) of its inner HTML in the source."""

    def __init__(self, source: str):
        super().__init__(convert_charrefs=False)
        self.lines = [0]
        for line in source.splitlines(keepends=True):
            self.lines.append(self.lines[-1] + len(line))
        self.stack: list[dict] = []
        self.found: list[tuple[int, int]] = []

    def position(self) -> int:
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        classes = set((dict(attrs).get("class") or "").split())
        skip = tag in SKIP_TAGS or bool(classes & SKIP_CLASSES) or any(e["skip"] for e in self.stack)
        start = self.position() + len(self.get_starttag_text())
        self.stack.append({"tag": tag, "start": start, "skip": skip, "own_text": False})

    def handle_endtag(self, tag):
        while self.stack:
            element = self.stack.pop()
            if element["tag"] == tag:
                if element["own_text"] and not element["skip"]:
                    self.found.append((element["start"], self.position()))
                return

    def handle_data(self, data):
        if self.stack and re.search(r"[^\W\d_]", data):  # text with a letter in it, directly in this element
            self.stack[-1]["own_text"] = True


def blocks(source: str) -> list[tuple[int, int]]:
    parser = Blocks(source)
    parser.feed(source)
    # a block inside another block belongs to the outer one (like <b> inside a <p>): keep the outer ones
    found = sorted(parser.found, key=lambda s: (s[0], -s[1]))
    outer: list[tuple[int, int]] = []
    for start, end in found:
        if outer and start >= outer[-1][0] and end <= outer[-1][1]:
            continue
        outer.append((start, end))
    return outer


def build(code: str, source: str, spans: list[tuple[int, int]]) -> tuple[str, list[str]]:
    words = json.loads((HERE / "i18n" / f"{code}.json").read_text(encoding="utf-8"))
    page, missing = source, []
    for start, end in reversed(spans):
        english = key(source[start:end])
        if english in words:
            page = page[:start] + words[english] + page[end:]
        elif english not in KEEP_ENGLISH:
            missing.append(english)
    page = page.replace('<html lang="en">', f'<html lang="{code}">', 1)
    page = re.sub(r"<title>.*?</title>", f"<title>{words['__title']}</title>", page, count=1, flags=re.S)
    page = re.sub(r'<meta name="description" content="[^"]*">',
                  f'<meta name="description" content="{words["__description"]}">', page, count=1)
    # the chosen flag: pressed in both menus, and shown on the language button
    page = page.replace('aria-pressed="true" title="English"', 'aria-pressed="false" title="English"')
    page = re.sub(rf'(data-lang="{code}" lang="{code}") aria-pressed="false"', r'\1 aria-pressed="true"', page)
    flag = re.search(rf'data-lang="{code}"[^>]*><svg class="flag"[^>]*>(.*?)</svg>', page, re.S).group(1)
    page = re.sub(r'(<summary title="Language"><svg class="flag"[^>]*>).*?(</svg><span>)EN(</span>)',
                  lambda m: m.group(1) + flag + m.group(2) + code.upper() + m.group(3), page, count=1, flags=re.S)
    return page, missing


def alternates(prefix: str) -> str:
    links = [f'  <link rel="alternate" hreflang="en" href="{SITE}">', f'  <link rel="alternate" hreflang="x-default" href="{SITE}">']
    links += [f'  <link rel="alternate" hreflang="{c}" href="{SITE}{c}/">' for c in LANGS]
    return prefix + "\n".join(links) + "\n"


def main() -> None:
    source = (HERE / "index.html").read_text(encoding="utf-8")
    if 'hreflang="x-default"' not in source:  # the English page lists every language too (once)
        source = source.replace("</title>\n", "</title>\n" + alternates(""), 1)
        (HERE / "index.html").write_text(source, encoding="utf-8")
    spans = blocks(source)
    for code in LANGS:
        page, missing = build(code, source, spans)
        (HERE / code).mkdir(exist_ok=True)
        (HERE / code / "index.html").write_text(page, encoding="utf-8")
        print(f"{code}: {len(spans) - len(missing) - len(KEEP_ENGLISH)} of {len(spans) - len(KEEP_ENGLISH)} blocks translated"
              + (f"; still in English: {missing}" if missing else ""))


if __name__ == "__main__":
    main()
    import build_pages  # the links page, the guides, link previews and the sitemap (25 Dec 2026)
    build_pages.main()
