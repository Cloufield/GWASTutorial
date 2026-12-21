#!/usr/bin/env python3
"""Verify relative links in Markdown files under docs/ resolve in the repository.

Each docs/*.md file is treated as copied from a source tree (README or topic folder).
Exported page links resolve under docs/. Other links use the original chapter directory.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

# docs/<stem>.md -> repo-relative directory containing the source .md (POSIX for display)
_OVERRIDES: dict[str, str] = {
    "index": ".",
    "Imputation": "31_imputation",
    "Phasing": "30_phasing",
    "LiftOver": "37_liftover",
    "basics": "90_Recommended_Reading",
    "PRS_evaluation": "10_PRS",
    "plot_PCA": "05_PCA",
    "Visualization": "06_Association_tests",
    "TwoSampleMR": "16_mendelian_randomization",
    "prs_tutorial": "10_PRS",
    "prs_evaluation": "10_PRS",
    "finemapping_susie": "12_fine_mapping",
}

# Skip images: only check [...](...) where [ is not preceded by !
_LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)")


def _link_target(raw: str) -> str:
    s = raw.strip()
    if s.endswith('"') and ' "' in s:
        s = s.rsplit(" ", 1)[0].strip()
    if s.startswith("<") and s.endswith(">"):
        s = s[1:-1]
    s = s.strip()
    if "#" in s:
        s = s.split("#", 1)[0]
    return unquote(s.strip())


def _source_base(repo: Path, stem: str) -> Path:
    if stem in _OVERRIDES:
        return (repo / _OVERRIDES[stem]).resolve()
    d = repo / stem
    if (d / "README.md").is_file():
        return d.resolve()
    return (repo / "docs").resolve()


def _target_exists(repo: Path, resolved: Path) -> bool:
    if resolved.is_file():
        return True
    if resolved.is_dir():
        return True
    # Directory links sometimes omit trailing slash
    if (resolved / "README.md").is_file():
        return True
    return False


def export_chapter_links(docs_dir: Path) -> None:
    """Convert links copied by deploy.sh to sibling site pages, retaining fragments."""
    pattern = re.compile(r"(?<=\]\()\.\./(\d\d_\w+/|README\.md)(#[^)]*)?(?=\))")
    for page in docs_dir.glob("*.md"):
        text = page.read_text(encoding="utf-8")

        def page_link(match):
            name = "index.md" if match[1] == "README.md" else match[1].rstrip("/") + ".md"
            if not (docs_dir / name).is_file():
                raise ValueError(f"{page.name}: missing chapter page {name}")
            return name + (match[2] or "")

        converted = pattern.sub(page_link, text)
        converted = converted.replace('<iframe src="../assets/plots/', '<iframe src="assets/plots/')
        converted = converted.replace("](../docs/images/", "](images/")

        prefix = "docs/" if page.name == "index.md" else "../docs/"
        for name in ("datasets.md", "Visualization.md"):
            converted = converted.replace(f"]({prefix}{name}", f"]({name}")

        converted = re.sub(r"(?<=\]\()(?:\.\./)?LICENSE(?=\))", "LICENSE.txt", converted)
        converted = converted.replace("](../THIRD_PARTY_NOTICES.md", "](THIRD_PARTY_NOTICES.md")

        def script_link(match):
            script = _source_base(docs_dir.parent, page.stem) / match[0]
            if not script.is_file():
                raise ValueError(f"{page.name}: missing script {script.name}")
            return f"https://github.com/cloufield/GWASTutorial/blob/main/{page.stem}/{script.name}"

        converted = re.sub(r"(?<=\]\()[\w.-]+\.(?:sh|py)(?=\))", script_link, converted)
        if page.name == "index.md":
            converted = converted.replace("](docs/images/", "](images/")
            # Keep repository links to published chapters portable in local previews.
            converted = re.sub(
                r"(?<=\]\()https://cloufield\.github\.io/GWASTutorial/(\d\d_\w+|Visualization|Phasing|Imputation)/(?=[#)])",
                lambda m: m[1] + ".md" if (docs_dir / (m[1] + ".md")).is_file() else m[0],
                converted,
            )
        if converted != text:
            page.write_text(converted, encoding="utf-8")


def check_docs(repo: Path, docs_dir: Path) -> list[str]:
    errors: list[str] = []
    for md_path in sorted(docs_dir.glob("*.md")):
        stem = md_path.stem
        base = _source_base(repo, stem)
        text = md_path.read_text(encoding="utf-8", errors="replace")
        for m in _LINK_RE.finditer(text):
            raw_url = m.group(2)
            url = _link_target(raw_url)
            if not url or url.startswith("#"):
                continue
            lower = url.lower()
            if lower.startswith(
                ("http://", "https://", "mailto:", "ftp://", "data:", "javascript:")
            ):
                continue
            # Site-root style (rare); nothing to verify on disk
            if url.startswith("/"):
                continue

            if re.fullmatch(r"\.\./\d\d_\w+/", url):
                errors.append(f"{md_path.name}: unexported chapter link {raw_url!r}")
                continue
            if (url.startswith("images/")
                    or url in ("index.md", "datasets.md", "Visualization.md", "Phasing.md", "Imputation.md", "LICENSE.txt", "THIRD_PARTY_NOTICES.md")
                    or re.fullmatch(r"\d\d_\w+\.md", url)):
                joined = (docs_dir / url).resolve()
            else:
                joined = (base / url).resolve()
            try:
                joined.relative_to(repo.resolve())
            except ValueError:
                errors.append(f"{md_path.relative_to(repo)}: escapes repo: {raw_url!r}")
                continue
            if not _target_exists(repo, joined):
                errors.append(
                    f"{md_path.relative_to(repo)}: missing {url!r} "
                    f"(from {base.relative_to(repo) if base.is_relative_to(repo) else base})"
                )
    return errors


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--repo",
        type=Path,
        default=None,
        help="Repository root (default: repo root, parent of .development/)",
    )
    p.add_argument(
        "--docs",
        type=Path,
        default=None,
        help="Docs directory (default: <repo>/docs)",
    )
    p.add_argument("--export-chapter-links", action="store_true",
                   help="Rewrite copied chapter directory links as sibling Markdown links")
    args = p.parse_args()
    if args.repo is None:
        from _repo_paths import REPO_ROOT

        repo = REPO_ROOT
    else:
        repo = args.repo.resolve()
    docs_dir = (args.docs or repo / "docs").resolve()
    if not docs_dir.is_dir():
        print(f"error: docs directory not found: {docs_dir}", file=sys.stderr)
        return 2
    if args.export_chapter_links:
        export_chapter_links(docs_dir)
    errors = check_docs(repo, docs_dir)
    if errors:
        for line in errors:
            print(line, file=sys.stderr)
        print(f"\n{len(errors)} broken link(s)", file=sys.stderr)
        return 1
    print("Cross-link check: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Correction
# 2026-12-21 B02 Resolve exported chapter links relative to docs and provide an explicit export step.
# Correction 2026-12-21 Export images, helper script URLs and local homepage links.
# Correction 2026-12-21 Resolve dataset links from both GitHub sources and exported pages.
# Correction 2026-12-21 Resolve site copies of the license and notices.
# Correction 2026-12-21 Resolve image links relative to the exported homepage.
# Correction 2026-12-21 Keep first-GWAS links and their section anchors in the local site.
# Correction 2026-12-21 Resolve the phasing and imputation chapters locally in the workflow map.
# Correction 2026-12-21 Resolve embedded plots relative to the Markdown file.
