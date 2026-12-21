"""Offline tests for chapter entry points and generated-site checks."""
import gzip
import io
import hashlib
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import prepare_data as data
import gwas_catalog as catalog
from dataset_registry import MANIFEST, load_registry
from render_datasets import OUTPUT, render
from references import FILES, WEIGHTS

site = runpy.run_path(str(ROOT / ".development/scripts/check_site.py"))
HEADER = b"\t".join(catalog.HEADER.split()) + b"\n"
ROW = b"1\t50\tG\tA\t.3\t-.2\t.1\t.04\tNA\n"
MAP = b"rsid A1 A2 #CHROM POS\nrs1 A G 1 50\n"


def archive(path, content):
    with tarfile.open(path, "w:gz") as tar:
        for name, value in content.items():
            m = tarfile.TarInfo(name)
            m.size = len(value)
            tar.addfile(m, io.BytesIO(value))


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.tmp)
        shutil.copytree(ROOT / "scripts", "scripts")
        shutil.copy(MANIFEST, "datasets.yml")

    def script(self, name, *args, ok=True, **kwargs):
        p = Path(name)
        p.parent.mkdir(exist_ok=True)
        shutil.copy(ROOT / name, p)
        proc = subprocess.run(["bash", name, *args], text=True, capture_output=True, **kwargs)
        self.assertEqual(proc.returncode == 0, ok, proc.stdout + proc.stderr)

    def test_offline_missing_and_corrupt(self):
        with patch("subprocess.run") as download:
            with self.assertRaises(FileNotFoundError):
                data.sample(True)
            path = Path(data.SAMPLE + ".zip")
            path.write_bytes(b"corrupt")
            with self.assertRaisesRegex(ValueError, "checksum"):
                data.sample(False)
            self.assertEqual(path.read_bytes(), b"corrupt")
            download.assert_not_called()

    def test_timeout_or_html_does_not_publish(self):
        for timeout in [True, False]:
            def fake_download(cmd, check):
                Path(cmd[-2]).write_bytes(b"<html>unavailable</html>")
                if timeout:
                    raise subprocess.CalledProcessError(28, cmd)
            with patch("subprocess.run", fake_download):
                with self.assertRaises((ValueError, subprocess.CalledProcessError)):
                    data.sample(False)
            self.assertEqual({p.name for p in self.tmp.iterdir()}, {"scripts", "datasets.yml"})

    def test_sample_reuse_and_conflicting_output(self):
        shutil.copy(ROOT / "01_Dataset" / (data.SAMPLE + ".zip"), ".")
        data.sample(True)
        data.sample(True)
        fam = Path(data.SAMPLE + ".fam")
        self.assertEqual(len(fam.read_text().splitlines()), 504)
        fam.write_text("custom")
        with self.assertRaisesRegex(ValueError, "differs"):
            data.sample(True)
        self.assertEqual(fam.read_text(), "custom")

    def fixtures(self, content=HEADER + ROW, markers=MAP):
        """Pin synthetic checksums only inside the disposable CLI copy."""
        root = self.tmp / ".gwas-data"
        root.mkdir(exist_ok=True)
        env = patch.dict(os.environ, GWAS_CATALOG_DIR=str(root))
        env.start()
        self.addCleanup(env.stop)
        raw, mapping = gzip.compress(content), gzip.compress(markers)
        (root / catalog.HM3).write_bytes(mapping)
        for study in catalog.STUDIES.values():
            (root / study.filename).write_bytes(raw)
        path = Path("datasets.yml")
        registry = json.loads(path.read_text())
        registry["resources"]["hm3"]["sha256"] = hashlib.sha256(mapping).hexdigest()
        for study in registry["bbj"]["studies"].values():
            study["md5"] = hashlib.md5(raw, usedforsecurity=False).hexdigest()
            study["size"] = len(raw)
        path.write_text(json.dumps(registry))
        return root

    def test_ranges_resume_and_verify_before_publish(self):
        def response(request, timeout):
            start = int(request.get_header("Range").split("=")[1].split("-")[0])
            offsets.append(start)
            part = io.BytesIO(b"ab" if not start else b"cd")
            part.status = 206
            part.getheader = lambda name: f"bytes {start}-3/4"
            return part
        dest, url, offsets = Path("test.gz"), "https://example.org/file", []
        with patch.object(catalog, "urlopen", response), patch.object(catalog.time, "sleep"):
            with self.assertRaisesRegex(ValueError, "checksum"):
                catalog.cached(dest, url, "0" * 32, False, 4)
            self.assertFalse(dest.exists())
            digest = hashlib.md5(b"abcd").hexdigest()
            catalog.cached(dest, url, digest, False, 4)
        self.assertEqual(offsets, [0, 2, 0, 2])
        with patch.object(catalog, "urlopen") as remote:
            catalog.cached(dest, url, digest, True, 4)
            with self.assertRaises(FileNotFoundError):
                catalog.cached(Path("missing"), url, digest, True)
            remote.assert_not_called()

    def test_catalog_rejects_ambiguous_or_invalid_matches(self):
        raw, ref, dest = Path("raw.gz"), Path("ref.gz"), Path("out.gz")
        dest.write_bytes(b"keep")
        for body, mapping in [
            (ROW + ROW, MAP), (ROW, MAP + b"rs2 G A 1 50\n"),
            (ROW, MAP + b"rs1 G A 2 10\n"), (ROW, MAP.replace(b"A G", b"T C")),
            (ROW.replace(b"\tG\t", b"\tT\t"), MAP.replace(b"A G", b"A T")),
            (ROW.replace(b".04", b"0"), MAP), (ROW.replace(b"-.2", b"nan"), MAP),
            (ROW.replace(b".1", b"-1"), MAP), (ROW.replace(b".3", b"1.2"), MAP),
            (ROW.replace(b".04", b"1.1"), MAP), (b"truncated\n", MAP), (b"", MAP)
        ]:
            raw.write_bytes(gzip.compress(HEADER + body))
            ref.write_bytes(gzip.compress(mapping))
            with self.assertRaises(ValueError):
                catalog.convert(raw, catalog.STUDIES["RA"], ref, dest)
            self.assertEqual(dest.read_bytes(), b"keep")

    def test_prs_named_columns_overlap_and_failures(self):
        folder = Path("10_PRS")
        folder.mkdir()
        shutil.copy(ROOT / folder / "extract.py", folder)
        Path("04_Data_QC").mkdir()
        Path("04_Data_QC/sample_data.clean.bim").write_text("1 1:50:A:G 0 50 G A\n")
        root = self.fixtures()
        for _ in range(2):
            self.script("10_PRS/extract.sh", "--offline")
        result = folder / "t2d_plink_reduced.txt"
        expected = "SNPID\tAllele2\tBETA\tp.value\n1:50:A:G\tG\t-.2\t.04\n"
        self.assertEqual(result.read_text(), expected)
        (root / catalog.STUDIES["T2D"].filename).write_bytes(b"broken")
        self.script("10_PRS/extract.sh", "--offline", ok=False)
        self.assertEqual(result.read_text(), expected)
        extract = runpy.run_path(str(folder / "extract.py"))["extract"]
        table = gzip.decompress((folder / data.T2D).read_bytes())
        for content in [table.replace(b"BETA", b"OR"), table + table.splitlines(True)[1],
                        table.replace(b"\tA\t", b"\tT\t"), table.replace(b"-.2", b"nan"),
                        table.replace(b".04", b"1.5"), table.replace(b"1:50", b"2:50")]:
            (folder / data.T2D).write_bytes(gzip.compress(content))
            with self.assertRaises(ValueError):
                extract(Path("04_Data_QC/sample_data.clean.bim"), folder / data.T2D, result)
            self.assertEqual(result.read_text(), expected)

    def test_smr_uses_original_panel_without_prs(self):
        self.fixtures()
        Path("01_Dataset").mkdir()
        Path("01_Dataset", data.SAMPLE + ".bim").write_text("1 panel_id 0 50 A G\n")
        folder = Path("45_functional_interpretation")
        folder.mkdir()
        subprocess.run([sys.executable, "../scripts/prepare_data.py", "smr", "--offline"],
                       cwd=folder, check=True, capture_output=True)
        row = gzip.decompress((folder / data.T2D).read_bytes()).splitlines()[1]
        self.assertEqual(row.split(), b"1 50 panel_id A G .3 177415 -.2 .1 .04".split())
        self.assertFalse(Path("10_PRS").exists())

    def test_registry_export_and_integrity(self):
        registry = load_registry()
        page = render()
        self.assertEqual(OUTPUT.read_text(encoding="utf-8"), page)
        self.assertIn("datasets.md", (ROOT / "mkdocs.yml").read_text())
        for study in catalog.STUDIES.values():
            self.assertIn(study.md5, page)
            self.assertIn(study.url, page)
        for url, digest, _, _ in FILES.values():
            self.assertIn(url, page)
            self.assertIn(digest, page)
        for item in registry["resources"].values():
            if item["section"] == "sample":
                data.checksum(ROOT / "01_Dataset" / item["file"], item["sha256"])
        self.assertIn(registry["koges"]["url"], page)
        self.assertIn(registry["resources"]["mqtl"]["url"], page)
        self.assertIn(catalog.HM3_HASH, page)

    def test_registry_rejects_conflicting_metadata(self):
        path = Path("datasets.yml")
        for key, value in (("cases", 1), ("md5", "bad"), ("accession", "GCST90018736"),
                           ("chapters", ["unknown"])):
            registry = json.loads(MANIFEST.read_text())
            registry["bbj"]["studies"]["T2D"][key] = value
            path.write_text(json.dumps(registry))
            with self.assertRaises(ValueError):
                load_registry(path)
        path.write_text('{"format":1,"format":2}')
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            load_registry(path)

    def test_catalog_chapter_consistency(self):
        def read(name):
            return (ROOT / name).read_text(encoding="utf-8")

        overview = read("docs/datasets.md")
        for trait, study in catalog.STUDIES.items():
            rows = [line for line in overview.splitlines() if line.startswith("|")
                    and study.accession in line]
            self.assertEqual(len(rows), 1, trait)
            self.assertIn(f"{study.n:,}", rows[0])
        for chapter, traits in [("08_LDSC", ("HDLC", "LDLC")), ("13_heritability", ("RA",))]:
            munge = read(chapter + "/0_munge.sh")
            for trait in traits:
                name = f"{catalog.STUDIES[trait].accession}.{trait}.tsv.gz"
                self.assertIn(name, munge)
                self.assertIn(name, read(chapter + "/README.md"))
            for flag in ("--a1 A1", "--a2 A2", "--frq EAF", "--signed-sumstats BETA,0", "--N-col N"):
                self.assertEqual(munge.count(flag), len(traits))
        for name in ("README.md", "2_gene_based_tests.sh"):
            self.assertIn(f"N={catalog.STUDIES['HDLC'].n}", read("09_Gene_based_analysis/" + name))
        for name in ("10_PRS/README.md", "45_functional_interpretation/run_smr.sh",
                     "16_mendelian_randomization/README.md", "docs/TwoSampleMR.md"):
            self.assertIn(data.T2D, read(name))
        nb = read("16_mendelian_randomization/TwoSampleMR.ipynb")
        self.assertEqual(nb, read("docs/TwoSampleMR.ipynb"))
        code = ["".join(c["source"]) for c in json.loads(nb)["cells"] if c["cell_type"] == "code"]
        for name in ("16_mendelian_randomization/README.md", "docs/TwoSampleMR.md"):
            page = read(name)
            for block in code:
                for line in block.splitlines():
                    if line.strip():
                        self.assertIn(line.strip(), page, name)

    def test_mr_release_and_koges(self):
        folder = Path("16_mendelian_randomization")
        folder.mkdir()
        self.fixtures()
        bmi = folder / "koges_bmi.txt.gz"
        bmi.write_bytes(gzip.compress(b"rsids alt ref beta sebeta af pval\nrs1 A T .3 .1 .4 .01\n"))
        self.script(str(folder / "download_sumstats.sh"), "--offline")
        self.assertEqual(gzip.decompress((folder / data.T2D).read_bytes()).splitlines()[1].split(),
                         b"1 50 rs1 A G .3 177415 -.2 .1 .04".split())
        bmi.write_bytes(bmi.read_bytes()[:-6])
        self.script(str(folder / "download_sumstats.sh"), "--offline", ok=False)

    def test_magma_raw_p_and_ldsc(self):
        folder = Path("08_LDSC")
        self.fixtures(HEADER + b"3\t42\tG\tA\t.3\t-.05\t.1\t.003\tNA\n",
                      b"rsid A1 A2 #CHROM POS\nrs5 A G 3 42\n")
        self.script("08_LDSC/download_data.sh", "--offline")
        lipid = folder / "GCST90018736.HDLC.tsv.gz"
        table = gzip.decompress(lipid.read_bytes())
        self.assertEqual(table.splitlines()[1].split(), b"rs5 3 42 G A .3 -.05 .1 .003 74970".split())
        fmt = "09_Gene_based_analysis/0_format.sh"
        self.script(fmt)
        result = Path(fmt).parent / "HDLC_chr3.magma.input.p.txt"
        self.assertEqual(result.read_text(), "rs5 .003\n")
        for invalid in [table.replace(b"\tP\t", b"\tLOGP\t"), table.replace(b".003", b"-1"),
                        table.replace(b"\t3\t", b"\t1\t"), table + table.splitlines(True)[1]]:
            lipid.write_bytes(gzip.compress(invalid))
            self.script(fmt, ok=False)
            self.assertEqual(result.read_text(), "rs5 .003\n")

    def test_ldsc_stops_after_first_failure(self):
        stub = self.tmp / "tools/ldsc/ldsc.py"
        stub.parent.mkdir(parents=True)
        stub.write_text('#!/bin/bash\necho "$@" >> "$HOME/calls"\nexit 2\n')
        stub.chmod(0o755)
        self.script("08_LDSC/1_ldsc_h2.sh", ok=False, env=dict(os.environ, HOME=str(self.tmp)))
        self.assertEqual(len(Path("calls").read_text().splitlines()), 1)

    def test_hla_filter_by_column_name(self):
        folder = Path("13_heritability")
        folder.mkdir()
        shutil.copy(ROOT / folder / "download.sh", folder)
        snps = Path("tools/ldsc/resource/w_hm3.snplist")
        snps.parent.mkdir(parents=True)
        snps.write_text("SNP A1 A2\nrs1 G A\n")
        stub = self.tmp / "munge_sumstats.py"
        stub.write_text("#!/bin/bash\nexit 0\n")
        stub.chmod(0o755)
        self.fixtures(HEADER + b"6\t25000000\tG\tA\t.3\t.2\t.1\t.1\tNA\n"
                      b"6\t25000001\tG\tA\t.3\t.2\t.1\t.1\tNA\n",
                      b"rsid A1 A2 #CHROM POS\nrs1 G A 6 25000000\nrs2 G A 6 25000001\n")
        self.script("13_heritability/0_munge.sh",
                    env=dict(os.environ, HOME=str(self.tmp), PATH=f"{self.tmp}:{os.environ['PATH']}"))
        result = gzip.decompress((folder / "BBJ_RA_noHLA.txt.gz").read_bytes())
        self.assertEqual(len(result.splitlines()), 2)
        self.assertEqual(result.splitlines()[1].split(), b"rs1 6 25000000 G A .3 .2 .1 .1 178616".split())

    def test_mqtl_incomplete_and_multiple_sets(self):
        content = {"folder/x.besd": b"1", "folder/x.esi": b"2"}
        archive("EAS.tar.gz", content)
        with self.assertRaises(ValueError):
            data.mqtl(True)
        self.assertFalse(Path("EAS_mQTL").exists())
        archive("EAS.tar.gz", {**content, "folder/x.epi": b"3"})
        complete = Path("EAS.tar.gz").read_bytes()
        Path("EAS.tar.gz").write_bytes(complete[:-5])
        with self.assertRaises(EOFError):
            data.mqtl(True)
        self.assertFalse(Path("EAS_mQTL").exists())
        Path("EAS.tar.gz").write_bytes(complete)
        data.mqtl(True)
        Path("EAS_mQTL/y.besd").write_bytes(b"extra")
        with self.assertRaises(ValueError):
            data.mqtl(True)

    def test_reference_paths_and_conflicts(self):
        import references
        name = WEIGHTS + ".tgz"
        url, _, target, pattern = FILES[name]
        archive(name, {"folder/" + pattern.format(i): b"1" for i in range(1, 23)})
        digest = hashlib.md5(Path(name).read_bytes(), usedforsecurity=False).hexdigest()
        with patch.dict(FILES, {name: (url, digest, target, pattern)}, clear=True):
            for _ in range(2):
                references.prepare(True)
            modified = Path(target) / pattern.format(2)
            modified.write_bytes(b"custom")
            with self.assertRaises(ValueError):
                references.prepare(True)
            self.assertEqual(modified.read_bytes(), b"custom")

    def test_lists_navigation_and_fragments(self):
        links = ""
        for slug, image in site["CHAPTERS"].items():
            links += f'<a href="{slug}/">chapter</a>'
            Path(slug).mkdir()
            (Path(slug) / "index.html").write_text(f'<article><img src="../images/{image}"></article>')
            Path("images").mkdir(exist_ok=True)
            (Path("images") / image).touch()
        home = Path("index.html")
        home.write_text(f'<nav>{links}</nav><article>{links}<p>Intro</p><ul><li>x</li></ul></article>')
        self.assertEqual(site["check"](self.tmp), [])
        home.write_text(f'<article>{links}<p>Intro\n- x</p><a href="#absent">link</a></article>')
        errors = site["check"](self.tmp)
        for message in ["missing homepage", "missing anchor", "list inside"]:
            self.assertTrue(any(message in e for e in errors))

    def test_collapsed_chapter_outline(self):
        page = Path("chapter.html")
        for markup, valid in [
            ('<details class="chapter-outline"><summary>On this page</summary></details>', True),
            ('<details class="chapter-outline" open></details>', False),
            ('<div class="toc"></div>', False),
        ]:
            with self.subTest(markup=markup):
                page.write_text(f'<article>{markup}</article>')
                parsed = site["Page"](page)
                self.assertEqual(not parsed.errors, valid)
                if valid:
                    self.assertEqual(parsed.outlines, 1)

# Correction 2026-12-21 Add offline release tests with synthetic tables and the bundled ZIP.
# Correction 2026-12-21 Cover collapsed, expanded and legacy outlines.
# Correction 2026-12-21 Test Catalog checksums, range retries and allele-aware chapter inputs.
# Correction 2026-12-21 Check study fields, MR examples and the independent SMR panel.
# Correction 2026-12-21 Validate registry entries, rendered links and bundled checksums.
