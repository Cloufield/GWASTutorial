"""Check the generated site under its published URL prefix, without a network."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit

BASE = "https://cloufield.github.io/GWASTutorial/"
CHAPTERS = {"43_nonlinear_gwas": "epistasis_concept.png", "57_chrX": "chrXY_PAR_regions.png"}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.links, self.body = set(), set(), set()
        self.nav = set()
        self.article = False
        self.outlines = 0
        self.tables = 0
        self.table_rows = 0
        self.reading_list = False
        self.paragraph = None
        self.errors = []
        self.headings, self.switches = [], []
        text = path.read_text(encoding="utf-8")
        self.math = Counter(re.findall(r'<(?:span|div) class="arithmatex">(.*?)</(?:span|div)>', text, re.S))
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article":
            self.article = True
        if tag == "a" and "gwas-language" in attrs.get("class", "").split():
            self.switches.append(attrs.get("href", ""))
        if self.article:
            if tag in ("h1", "h2", "h3", "h4", "h5", "h6") and attrs.get("id"):
                self.headings.append((tag, attrs["id"]))
            if tag == "table":
                self.tables += 1
            if tag == "tr":
                self.table_rows += 1
            if tag == "div" and "reading-list" in attrs.get("class", "").split():
                self.reading_list = True
        if self.article and tag == "details" and "chapter-outline" in attrs.get("class", "").split():
            self.outlines += 1
            if "open" in attrs:
                self.errors.append("chapter outline should start collapsed")
        if self.article and tag == "div" and "toc" in attrs.get("class", "").split():
            self.errors.append("unconverted inline table of contents")
        if self.article and tag == "p":
            self.paragraph = ""
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        url = attrs.get({"a": "href", "img": "src", "iframe": "src"}.get(tag))
        if url:
            self.links.add(url)
            if self.article:
                self.body.add(url)
            else:
                self.nav.add(url)

    def handle_data(self, data):
        if self.paragraph is not None:
            self.paragraph += data

    def handle_endtag(self, tag):
        if tag == "article":
            self.article = False
        if tag == "p" and self.paragraph is not None:
            if re.search(r"\n[ \t]*(?:[-*+] |\d+\. )", self.paragraph):
                self.errors.append("list inside paragraph: " + self.paragraph[:55])
            self.paragraph = None


def check_languages(root, pages, errors):
    for prefix, lang in [("", "en"), ("zh/", "zh"), ("ja/", "ja")]:
        index = root / prefix / "search.json"
        if not index.is_file():
            errors.append(f"missing {prefix}search.json")
            continue
        data = json.loads(index.read_text(encoding="utf-8"))
        locations = {item["location"].split("#")[0] for item in data["items"]}
        expected = {"" if p.stem == "index" else p.stem + "/"
                    for p in (root.parent / "docs" / prefix).glob("*.md")}
        if data["config"].get("lang") != [lang]:
            errors.append(f"{prefix}search.json: expected language {lang}. Check the Zensical version in requirements-docs.txt.")
        if locations != expected:
            errors.append(f"{prefix}search.json: unexpected or missing pages {sorted(locations ^ expected)}")

    for source in (root.parent / "docs" / "zh").glob("*.md"):
        path = "" if source.stem == "index" else source.stem + "/"
        glossary = path == "glossary/"
        paths = ["zh/" + path, "ja/" + path]
        if not glossary:
            paths.append(path)
        for slug in paths:
            name = slug + "index.html"
            if name not in pages:
                errors.append(f"missing page {name}")
                continue
            page = pages[name]
            expected = [BASE + other for other in paths if other != slug]
            if glossary:
                expected.append(BASE)
            links = [urljoin(BASE + name, href) for href in page.switches]
            if sorted(links) != sorted(expected):
                errors.append(f"{name}: expected language links to {expected}, got {links}")
            if glossary or slug == path or path + "index.html" not in pages:
                continue
            english = pages[path + "index.html"]
            if english.headings != page.headings and not (
                    source.stem == "76_R_resources" and not english.headings and len(page.headings) == 1):
                errors.append(f"{name}: translated heading IDs or levels differ")
            if (english.tables, english.table_rows) != (page.tables, page.table_rows):
                errors.append(f"{name}: table or row count differs")
            if english.math != page.math:
                errors.append(f"{name}: rendered math differs")
            if english.outlines != page.outlines:
                errors.append(f"{name}: translated chapter outline missing")


def check(root):
    pages = {p.relative_to(root).as_posix(): Page(p) for p in root.rglob("*.html")
             if p.name != "404.html"}
    errors = []
    docs = root.parent / "docs"
    if (docs / "zh").is_dir():
        check_languages(root, pages, errors)
    for source in [*docs.glob("*.md"), *(docs / "zh").glob("*.md"), *(docs / "ja").glob("*.md")]:
        text = source.read_text(encoding="utf-8")
        name = "index.html" if source.stem == "index" else source.stem + "/index.html"
        name = (source.parent.relative_to(docs) / name).as_posix()
        if source.stem == "90_Recommended_Reading":
            rows = [line for line in text.splitlines() if line.startswith("|")]
            tables = sum(line.startswith("|-") for line in rows)
            page = pages.get(name)
            if not page or not page.reading_list or not tables or (
                    page.tables, page.table_rows) != (tables, len(rows) - tables):
                errors.append(f"{name}: missing reading list, table or citation row")
        if re.search(r"(?m)^\[TOC\]\s*$", text):
            if name not in pages or pages[name].outlines != 1:
                errors.append(f"{name}: expected one chapter outline for [TOC]")
    for name, page in pages.items():
        errors.extend(f"{name}: {error}" for error in page.errors)
        for link in page.links:
            target = urlsplit(urljoin(BASE + name.removesuffix("index.html"), link))
            if target.netloc != urlsplit(BASE).netloc or target.scheme not in ("http", "https"):
                continue
            if not target.path.startswith("/GWASTutorial/"):
                if not urlsplit(link).netloc:
                    errors.append(f"{name}: outside site: {link}")
                continue
            path = unquote(target.path).removeprefix("/GWASTutorial/")
            if not path or path.endswith("/"):
                path += "index.html"
            if not (root / path).is_file():
                errors.append(f"{name}: missing {link}")
            elif path in pages and target.fragment and unquote(target.fragment) not in pages[path].ids:
                errors.append(f"{name}: missing anchor {link}")
    if "index.html" not in pages:
        return errors + ["missing index.html"]
    home = pages["index.html"]
    for slug, image in CHAPTERS.items():
        if slug + "/index.html" not in pages:
            errors.append(f"missing chapter {slug}")
            continue
        if not all(any(urljoin(BASE, u) == BASE + slug + "/" for u in links)
                   for links in (home.body, home.nav)):
            errors.append(f"missing homepage link to {slug}")
        if not any(u.endswith("/images/" + image) for u in pages[slug + "/index.html"].body):
            errors.append(f"missing image on {slug}")
    print(f"{len(pages)} pages, {sum(len(p.links) for p in pages.values())} link targets (deduplicated per page)")
    return errors


if __name__ == "__main__":
    failures = check(Path(sys.argv[1] if len(sys.argv) > 1 else "site"))
    print("\n".join(failures))
    sys.exit(bool(failures))

# Correction 2026-12-21 Check built links, anchors, images, navigation and list markup.
# Correction 2026-12-21 Verify that each inline TOC renders once and starts collapsed.
# Correction 2026-12-21 Check that all reading tables and rows survive the Markdown build.
# Correction 2026-12-21 Include interactive plots in local link validation.
