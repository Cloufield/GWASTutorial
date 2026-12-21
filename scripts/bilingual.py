"""Export translations, track English revisions and build one search index per language."""
import argparse
from copy import deepcopy
from functools import cache
import hashlib
import re
import subprocess
import tempfile
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parents[1]
LANGUAGES = ("zh", "ja")
DOCS = ROOT / "docs"
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING = re.compile(r"^[ \t]*(#{1,6})\s+(.+)")


def read(path):
    return path.read_text(encoding="utf-8")


def load(path):
    return yaml.safe_load(read(path))


@cache
def interface(lang):
    return load(ROOT / lang / "interface.yml")


def pages(nav):
    for group in nav:
        for value in group.values():
            if isinstance(value, list):
                yield from pages(value)
            else:
                yield value


def navigation(nav, labels):
    translated = []
    for group in nav:
        for key, value in group.items():
            if isinstance(value, list):
                children = navigation(value, labels)
                if key == "Home":
                    children.insert(1, {labels["glossary.md"]: "glossary.md"})
                translated.append({labels[key]: children})
            else:
                translated.append({labels[value]: value})
    return translated


def prose(lines):
    """Skip fenced examples, including those nested inside admonitions."""
    fence = None
    for i, line in enumerate(lines):
        if fence:
            if re.fullmatch(r"\s*" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = None
        elif match := FENCE.match(line):
            fence = match[1]
        else:
            yield i, line


def heading_ids(source):
    body = re.sub(r"\A---\n.*?\n---\n", "", source, flags=re.S)
    html = markdown.markdown(body, extensions=[
        "toc", "md_in_html", "admonition", "pymdownx.details", "pymdownx.superfences",
        "pymdownx.arithmatex", "tables", "pymdownx.magiclink",
    ])
    return [(int(level), anchor) for level, anchor in re.findall(r'<h([1-6]) id="([^"]+)"', html)]


def shared_link(match, names):
    prefix, path = match.groups()
    if path in names or path.startswith(("#", "/", "mailto:")) or ":" in path:
        return match[0]
    if path.endswith(".md"):
        # Four historical pages only exist in the English tree.
        return prefix + "../" + path[:-3] + "/"
    return prefix + "../" + path


def translate_page(name, source, translation, names, title, lang):
    ui = interface(lang)
    if name == "datasets.md":
        translation = render_datasets(translation, lang)
    lines = translation.splitlines()
    headings = [(i, len(m[1])) for i, s in prose(lines) if (m := HEADING.match(s))]
    anchors = heading_ids(source)
    if [n for _, n in headings] != [n for n, _ in anchors]:
        raise ValueError(f"{name}: heading levels differ: {headings} vs {anchors}")
    for (i, _), (_, anchor) in zip(headings, anchors):
        lines[i] = lines[i].rstrip() + " {#" + anchor + "}"
    for i, line in prose(lines):
        if line.startswith("title: ") and i < 12 and lines[0] == "---":
            lines[i] = "title: " + title
        elif not line.startswith("<!--"):
            lines[i] = re.sub(r'(\]\()([^()\s#?]+)', lambda m: shared_link(m, names), line)
    slug = "" if name == "index.md" else name[:-3] + "/"
    note = (f'<div class="translation-credit">{ui["credit"]} · <a href="../{slug}" '
            f'hreflang="en">{ui["original"]}</a> · <a href="glossary/">{ui["terms"]}</a></div>')
    if not headings:
        lines.insert(0, "# " + title)
    lines.insert(headings[0][0] + 1 if headings else 1, "\n" + note + "\n")
    return "\n".join(lines).rstrip() + "\n"


def render_datasets(template, lang):
    """Use the same study records and file metadata as the English reference."""
    from render_datasets import BBJ_STUDIES, REGISTRY, RESOURCES, chapters, files, table

    ui = interface(lang)
    labels = load(ROOT / lang / "resources.yml")
    bbj, koges = REGISTRY["bbj"], REGISTRY["koges"]
    studies = list(BBJ_STUDIES.values())
    traits = ui["traits"]
    rows, cases = [], []
    for entry in [*studies, koges]:
        cohort = "KoGES" if entry is koges else "BBJ"
        build = koges["build"] if entry is koges else bbj["build"]
        trait = traits.get(entry["label"], entry["label"])
        source = entry.get("accession", "PheWeb")
        rows.append([trait, cohort, f"{entry['n']:,}", build,
                     f"[{source}]({entry['source']})", chapters(entry)])
        if "cases" in entry:
            cases.append(ui["counts"].format(trait=trait, **entry))

    groups = {}
    for key, item in RESOURCES.items():
        label, detail = labels[key]
        link = f"[{label}]({item['source']})"
        for field in ("index", "paper"):
            if field in item:
                link += f" · [{ui[field]}]({item[field]})"
        groups.setdefault(item["section"], []).append([link, detail, chapters(item)])

    def downloads(title, entries):
        names = {**traits, **{item["name"]: labels[k][0] for k, item in RESOURCES.items()}}
        result = files(title, entries)
        for key, value in names.items():
            result = result.replace(f"[{key}](", f"[{value}](")
        for key, value in ui["status"].items():
            result = result.replace(f" · {key} · ", f" · {value} · ")
        return result

    return template.format(
        bbj=bbj, koges=koges, mqtl=RESOURCES["mqtl"],
        size=sum(e["size"] for e in studies) / 10**9,
        studies=table(ui["studies"], rows),
        cases=" · ".join(cases),
        downloads=downloads(ui["downloads"], studies + [koges]),
        bundled=downloads(ui["bundled"],
                          [r for r in RESOURCES.values() if r["section"] == "sample"]),
        public=downloads(ui["public"],
                         [RESOURCES["hm3"], *(r for r in RESOURCES.values() if "record" in r)]),
        gene=downloads(ui["gene"], [RESOURCES["magma_gene"]]),
        **{key: table(ui["resources"], group) for key, group in groups.items()},
    )


def glossary(terms, lang):
    ui = interface(lang)
    rows = ["# " + ui["glossary"] + " {#glossary}", "",
            f'<div class="translation-credit">{ui["compiled"]}</div>', "",
            f'<div class="term-filter" hidden><label for="term-query">{ui["filter"]}</label>'
            f'<input type="search" placeholder="{ui["placeholder"]}" id="term-query">'
            '<span role="status"></span></div>', "",
            '<div class="term-list" markdown="1">', "",
            "| " + " | ".join(ui["columns"]) + " |", "| --- | --- | --- | --- |"]
    seen = set()
    for en, abbr, term, note in sorted(terms, key=lambda row: row[0].casefold()):
        if not en or not term or not note or en.casefold() in seen:
            raise ValueError(f"Duplicate or incomplete glossary entry: {en}")
        seen.add(en.casefold())
        rows.append(f"| {en} | {abbr or ''} | {term} | {note} |")
    return "\n".join(rows) + "\n\n</div>\n"


def digest(name):
    return hashlib.sha256((DOCS / name).read_bytes()).hexdigest()


def review(names, approved, lang):
    record = ROOT / lang / "translation_status.yml"
    versions = load(record) if record.exists() else {}
    for name in approved:
        if name not in names or not (ROOT / lang / name).is_file():
            raise ValueError(f"Unknown translation: {name}")
        versions[name] = digest(name)
    if approved:
        record.write_text(yaml.safe_dump(versions, sort_keys=True), encoding="utf-8")
    return sorted(name for name in names if versions.get(name) != digest(name))


def export(names, lang):
    source, out = ROOT / lang, DOCS / lang
    stale = review(names, [], lang)
    if stale:
        print(f"[{lang}] Translations pending review: " + ", ".join(stale))
    labels = load(source / "navigation.yml")
    out.mkdir(exist_ok=True)
    for name in names:
        body = translate_page(name, read(DOCS / name), read(source / name), names, labels[name], lang)
        (out / name).write_text(body, encoding="utf-8")
    terms = load(source / "glossary.yml")
    (out / "glossary.md").write_text(glossary(terms, lang), encoding="utf-8")


def preview():
    from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    from functools import partial

    # Mirror the production prefix without exposing the checkout or local data.
    with tempfile.TemporaryDirectory() as folder:
        (Path(folder) / "GWASTutorial").symlink_to(ROOT / "site", target_is_directory=True)
        handler = partial(SimpleHTTPRequestHandler, directory=folder)
        with ThreadingHTTPServer(("127.0.0.1", 9999), handler) as server:
            for prefix in ("", "zh/", "ja/"):
                print("http://127.0.0.1:9999/GWASTutorial/" + prefix, flush=True)
            server.serve_forever()


def localized_config(base, lang):
    config = deepcopy(base)
    config.pop("exclude_docs", None)
    config.update(docs_dir=f"docs/{lang}", site_dir=f"site/{lang}",
                  site_url=base["site_url"] + lang + "/")
    config["nav"] = navigation(base["nav"], load(ROOT / lang / "navigation.yml"))
    config["theme"]["language"] = lang
    config["copyright"] = interface(lang)["copyright"]
    config["markdown_extensions"].append("attr_list")
    for key in ("extra_css", "extra_javascript"):
        config[key] = [s if "://" in s else "../" + s for s in config[key]]
    return config


def build(config):
    subprocess.run(["zensical", "build", "--clean"], cwd=ROOT, check=True)
    for lang in LANGUAGES:
        localized = localized_config(config, lang)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=ROOT, suffix=".yml") as tmp:
            yaml.safe_dump(localized, tmp, allow_unicode=True, sort_keys=False)
            tmp.flush()
            subprocess.run(["zensical", "build", "--clean", "-f", tmp.name], cwd=ROOT, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["export", "build", "check", "approve", "serve"])
    parser.add_argument("files", nargs="*")
    parser.add_argument("--lang", choices=LANGUAGES, help="Review one translation (approve defaults to zh)")
    args = parser.parse_intermixed_args()
    if args.files and args.action != "approve":
        parser.error("Only approve takes page names")
    if args.lang and args.action not in ("approve", "check"):
        parser.error("--lang applies to check or approve only")
    config = load(ROOT / "mkdocs.yml")
    names = list(pages(config["nav"]))
    if args.action == "serve":
        preview()
    elif args.action == "build":
        build(config)
    elif args.action == "export":
        for lang in LANGUAGES:
            export(names, lang)
    else:
        if args.action == "approve" and not args.files:
            parser.error("Name the translated pages you have reviewed")
        pending = []
        languages = [args.lang or "zh"] if args.action == "approve" or args.lang else LANGUAGES
        for lang in languages:
            stale = review(names, args.files if args.action == "approve" else [], lang)
            pending.extend(f"{lang}/{name}" for name in stale)
        if pending:
            raise SystemExit("Translations pending review: " + ", ".join(pending))

# Correction 2026-12-21 Export translated chapters with stable IDs and independent search.
