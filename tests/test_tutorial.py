"""Consistency checks across teaching sources, exported files and the study route."""
import ast
from graphlib import TopologicalSorter
import json
from pathlib import Path
import re
import runpy
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CHECKS = ROOT / ".development/scripts"
MODULES = ROOT / ".development/kg/modules"


def notebook_code(path):
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    return ["".join(c["source"]) for c in cells if c["cell_type"] == "code"]


class TutorialConsistency(unittest.TestCase):
    def test_module_dependencies_and_entry_points(self):
        paths = {p.stem: p for p in MODULES.glob("*.json")}
        self.assertIn("06_Association_tests", paths)
        graph = TopologicalSorter()
        for name, path in paths.items():
            with self.subTest(module=name):
                module = json.loads(path.read_text(encoding="utf-8"))
                source = ROOT / module["source_readme"]
                self.assertTrue(source.is_file(), source)
                self.assertEqual(module["module_id"], name)
                self.assertFalse(set(module["prerequisites"]) - paths.keys())
                graph.add(name, *module["prerequisites"])
                if module.get("primary_script"):
                    script = source.parent / module["primary_script"]
                    self.assertTrue(script.is_file(), script)
                    self.assertIn(f"primary_script: {module['primary_script']}", source.read_text())
        self.assertEqual(set(graph.static_order()), paths.keys())

    def test_chapter_shell_syntax(self):
        scripts = sorted(ROOT.glob("[0-9][0-9]_*/**/*.sh"))
        self.assertTrue(scripts)
        for path in scripts:
            with self.subTest(script=path.name):
                result = subprocess.run(["bash", "-n", str(path)], text=True, capture_output=True)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_published_notebooks(self):
        sources = {p.name: p for p in ROOT.glob("[0-9][0-9]_*/*.ipynb")}
        for page in DOCS.glob("*.ipynb"):
            with self.subTest(notebook=page.name):
                self.assertTrue(notebook_code(page))
                if page.name != "prs_evaluation.ipynb":  # legacy example lives only in docs
                    self.assertEqual(page.read_bytes(), sources[page.name].read_bytes())

    def test_visualization_input_and_plot(self):
        cells = notebook_code(ROOT / "06_Association_tests/Visualization.ipynb")
        calls = [n for text in cells for n in ast.walk(ast.parse(text))
                 if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)]
        read, = [n for n in calls if n.func.attr == "Sumstats"]
        filename = ast.literal_eval(read.args[0])
        module = json.loads((MODULES / "06_Association_tests.json").read_text())
        self.assertIn(filename, module["produces"])
        self.assertIn(filename, (DOCS / "Visualization.md").read_text())
        self.assertEqual(next(ast.literal_eval(k.value) for k in read.keywords if k.arg == "fmt"), "plink2")
        self.assertLess(next(i for i, text in enumerate(cells) if "plot_mqq(" in text),
                        next((i for i, text in enumerate(cells) if "download_ref(" in text), len(cells)))

    def test_first_gwas_route(self):
        home = (DOCS / "index.md").read_text()
        route, = [line for line in home.splitlines() if "**Your first GWAS**" in line]
        self.assertEqual(re.findall(r"\]\(([^)#]+)", route), [
            "80_miniconda.md", "01_Dataset.md", "04_Data_QC.md", "05_PCA.md",
            "06_Association_tests.md", "Visualization.md"])
        for name in ("04_Data_QC", "05_PCA", "06_Association_tests"):
            module = json.loads((MODULES / f"{name}.json").read_text())
            self.assertIn(f"bash {name}/{module['primary_script']}", (DOCS / f"{name}.md").read_text())

    def test_chapter_links(self):
        check = runpy.run_path(str(CHECKS / "check_crosslinks.py"))["check_docs"]
        self.assertEqual(check(ROOT, DOCS), [])

    def test_reading_tables(self):
        source = (ROOT / "90_Recommended_Reading/README.md").read_text()
        self.assertEqual(source, (DOCS / "90_Recommended_Reading.md").read_text())
        inside = source.split('<div class="reading-list" markdown="1">', 1)[1].rsplit("</div>", 1)[0]
        rows = [line for line in inside.splitlines() if line.startswith("|")]
        self.assertEqual(rows, [line for line in source.splitlines() if line.startswith("|")])
        self.assertEqual(sum("Why recommended" in line for line in rows), 2)
        columns = 0
        for row in rows:
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if cells[0] in ("Year", "Description"):
                columns = len(cells)
            self.assertEqual(len(cells), columns, row)
            self.assertTrue(all(cells), row)

# Correction 2026-12-21 Verify chapter dependencies, notebooks, navigation and reading tables.
