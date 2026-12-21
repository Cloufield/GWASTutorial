"""Offline checks for the Chinese and Japanese sources and generated Markdown."""
from collections import Counter
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bilingual as b


class TranslationTests(unittest.TestCase):
    lang = "zh"

    @classmethod
    def setUpClass(cls):
        cls.nav = b.load(b.ROOT / "mkdocs.yml")["nav"]
        cls.names = list(b.pages(cls.nav))
        cls.source = b.ROOT / cls.lang
        cls.out = b.DOCS / cls.lang
        cls.labels = b.load(cls.source / "navigation.yml")
        cls.ui = b.interface(cls.lang)

    def test_navigation_and_sources(self):
        names = set(self.names)
        self.assertEqual(len(names), 70)
        self.assertEqual(len(self.names), len(names))
        self.assertEqual({p.name for p in self.source.glob("*.md")}, names)
        self.assertEqual({p.name for p in self.out.glob("*.md")}, names | {"glossary.md"})
        translated = b.navigation(self.nav, self.labels)
        self.assertEqual(list(b.pages(translated)), ["index.md", "glossary.md", *self.names[1:]])

    def test_exports_and_attribution(self):
        for name in self.names:
            with self.subTest(name=name):
                source, translation = b.read(b.DOCS / name), b.read(self.source / name)
                self.assertRegex(translation, r"[ぁ-んァ-ヶ]" if self.lang == "ja" else r"[\u4e00-\u9fff]")
                page = b.read(self.out / name)
                self.assertEqual(page.count(self.ui["credit"]), 1)
                self.assertIn(f'hreflang="en">{self.ui["original"]}</a>', page)
                self.assertIn(f'href="glossary/">{self.ui["terms"]}</a>', page)
                self.assertEqual(page, b.translate_page(name, source, translation, self.names,
                                                        self.labels[name], self.lang))

    def test_code_and_equations(self):
        for name in self.names:
            for pattern in (r"^\s*(```[^\n]*\n.*?^\s*```)", r"(?<!\\)\$\$.*?\$\$",
                            r"(?<!`)`([^`\n]+)`(?!`)"):
                with self.subTest(name=name, pattern=pattern):
                    en, translated = (
                        Counter(re.findall(pattern, b.read(path / name), re.M | re.S))
                        for path in (b.DOCS, self.out)
                    )
                    self.assertEqual(en, translated)

    def test_registry_metadata(self):
        # Study identifiers, files, checksums and cited releases must survive localization.
        original, translated = (b.read(folder / "datasets.md") for folder in (b.DOCS, self.out))
        for pattern in (r"GCST[0-9]+", r"\b[0-9a-f]{32,64}\b", r"\d{4}-\d{2}-\d{2}", r"\]\(([^)]+)\)"):
            self.assertEqual(Counter(re.findall(pattern, original)), Counter(re.findall(pattern, translated)))

    def test_glossary(self):
        terms = b.load(self.source / "glossary.yml")
        self.assertEqual(b.read(self.out / "glossary.md"), b.glossary(terms, self.lang))
        abbrs = [abbr for _, abbr, _, _ in terms if abbr]
        self.assertEqual(len(abbrs), len(set(abbrs)))
        self.assertTrue({"GWAS", "LD", "SNP", "PCA", "PRS", "MR"} <= set(abbrs))
        for invalid in ([terms[0], terms[0]], [["Trait", "", "性状", ""]]):
            with self.assertRaises(ValueError):
                b.glossary(invalid, self.lang)

    def test_review_requires_explicit_approval(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / self.lang).mkdir()
            status = root / self.lang / "translation_status.yml"
            with patch.multiple(b, DOCS=root, ROOT=root):
                names = ["a.md", "b.md"]
                for name in names:
                    (root / self.lang / name).touch()
                    (root / name).write_text("before", encoding="utf-8")
                self.assertEqual(b.review(names, [], self.lang), names)
                self.assertEqual(b.review(names, names, self.lang), [])
                baseline = status.read_bytes()
                (root / "a.md").write_text("after", encoding="utf-8")
                self.assertEqual(b.review(names, [], self.lang), ["a.md"])
                self.assertEqual(status.read_bytes(), baseline)
                self.assertEqual(b.review(names, ["b.md"], self.lang), ["a.md"])
                self.assertEqual(b.review(names, ["a.md"], self.lang), [])
                with self.assertRaises(ValueError):
                    b.review(names, ["unknown.md"], self.lang)

    def test_links_and_examples(self):
        body = "# Title\n\n## Test\n\n```bash\n# example\n[plot](example.png)\n```"
        zh = body.replace("Title", "标题").replace("Test", "测试")
        text = b.translate_page("index.md", body, zh + "\n\n[图](example.png)\n[测试](a.md#test)",
                                ["a.md"], "首页", self.lang)
        self.assertIn("## 测试 {#test}", text)
        self.assertIn("[plot](example.png)", text)
        self.assertIn("[图](../example.png)", text)
        self.assertIn("[测试](a.md#test)", text)
        with self.assertRaises(ValueError):
            b.translate_page("index.md", body, "# 标题", [], "首页", self.lang)


class JapaneseTranslationTests(TranslationTests):
    lang = "ja"

    def test_glossaries_cover_the_same_terms(self):
        def keys(lang):
            return {(term, abbr) for term, abbr, _, _ in b.load(b.ROOT / lang / "glossary.yml")}

        self.assertEqual(keys("ja"), keys("zh"))
        self.assertGreaterEqual(len(keys("ja")), 135)

    def test_builds_are_independent(self):
        base = b.load(b.ROOT / "mkdocs.yml")
        for lang in b.LANGUAGES:
            translated = b.localized_config(base, lang)
            self.assertEqual(translated["theme"]["language"], lang)
            self.assertEqual(translated["site_url"], base["site_url"] + lang + "/")
            self.assertEqual(translated["site_dir"], "site/" + lang)
            self.assertEqual(translated["docs_dir"], "docs/" + lang)
            self.assertIn(f"/{lang}/", base["exclude_docs"])
            self.assertNotIn("exclude_docs", translated)
        self.assertEqual(base, b.load(b.ROOT / "mkdocs.yml"))

    def test_review_is_per_language(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            with patch.multiple(b, DOCS=root, ROOT=root):
                names = ["page.md"]
                (root / "page.md").touch()
                for lang in b.LANGUAGES:
                    (root / lang).mkdir()
                    (root / lang / "page.md").touch()
                    self.assertEqual(b.review(names, names, lang), [])
                (root / "page.md").write_text("new source", encoding="utf-8")
                self.assertEqual(b.review(names, names, "ja"), [])
                self.assertEqual(b.review(names, [], "zh"), names)


if __name__ == "__main__":
    unittest.main()
