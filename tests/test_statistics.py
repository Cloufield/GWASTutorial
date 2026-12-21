"""Numerical regressions using hand-solvable inputs, without external datasets."""
import csv
import gzip
from importlib.util import find_spec
import math
from pathlib import Path
import runpy
import shutil
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "requires NumPy and SciPy")
class MetaAnalysis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        functions = runpy.run_path(str(ROOT / "11_meta_analysis/manual_meta_ivw.py"))
        cls.meta = staticmethod(functions["meta_one_variant"])

    def test_inverse_variance(self):
        # Weights 4 and 1. Reject a simple mean or a one-sided P value.
        fe = self.meta([1., -1.], [.5, 1.])["fixed"]
        self.assertAlmostEqual(fe["beta_fe"], .6)
        self.assertAlmostEqual(fe["se_fe"], math.sqrt(.2))
        self.assertAlmostEqual(fe["p"], math.erfc(.6 / math.sqrt(.4)))

    def test_heterogeneity(self):
        result = self.meta([-2., 0., 2.], [1., 1., 1.])
        het = result["heterogeneity"]
        self.assertAlmostEqual(het["Q"], 8.)
        self.assertEqual(het["df"], 2)
        self.assertAlmostEqual(het["p_het"], math.exp(-4))
        self.assertAlmostEqual(het["I2_percent"], 75.)
        self.assertAlmostEqual(result["random"]["tau2"], 3.)
        self.assertAlmostEqual(result["random"]["se_re"], math.sqrt(4/3))

    def test_no_heterogeneity(self):
        result = self.meta([.2, .2], [1., 1.])
        self.assertEqual(result["random"]["tau2"], 0)
        self.assertEqual(result["heterogeneity"]["I2_percent"], 0)
        self.assertAlmostEqual(result["random"]["se_re"], result["fixed"]["se_fe"])


class FineMapping(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name)
        self.folder = root / "12_fine_mapping"
        self.folder.mkdir()
        self.script = self.folder / "prepare_locus.py"
        shutil.copyfile(ROOT / self.script.parent.name / self.script.name, self.script)
        self.panel = root / "01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim"
        self.panel.parent.mkdir()
        self.panel.write_text("2 flip 0 55513739 G A\n2 direct 0 55513738 G A\n")
        header = "#CHROM POS ID REF ALT A1 OMITTED TEST OR LOG(OR)_SE Z_STAT P A1_FREQ OBS_CT ERRCODE"
        with gzip.open(self.folder / "1kgeas.B1.glm.firth.gz", "wt") as stream:
            writer = csv.writer(stream, delimiter="\t")
            writer.writerow(header.split())
            for name, pos, pair, error in [
                ("direct", 55513738, "G A", "."),
                ("flip", 55513739, "A G", "."),
                ("failed", 55513740, "G A", "FIRTH_CONVERGE_FAIL"),
                ("edge", 56013738, "G A", "."),
            ]:
                writer.writerow(f"2 {pos} {name} A G {pair} ADD 2 .35 1.98 .0477 .25 150 {error}".split())

    def test_orientation_and_ld_order(self):
        runpy.run_path(str(self.script))
        with (self.folder / "sig_locus.tsv").open() as stream:
            rows = list(csv.DictReader(stream, delimiter="\t"))
        self.assertEqual([r["SNPID"] for r in rows], ["flip", "direct"])
        self.assertEqual((self.folder / "sig_locus.snplist").read_text().split(), ["flip", "direct"])
        for row, sign in zip(rows, [-1, 1]):
            self.assertEqual((row["EA"], row["NEA"]), ("G", "A"))
            for col, value in {"OR": 2**sign, "BETA": sign*math.log(2), "Z": sign*1.98,
                               "EAF": .75 if sign < 0 else .25, "P": .0477, "SE": .35}.items():
                self.assertAlmostEqual(float(row[col]), value, msg=col)

    def test_unmatched_allele_stops_before_output(self):
        self.panel.write_text(self.panel.read_text().replace("55513739 G A", "55513739 T A"))
        with self.assertRaisesRegex(ValueError, "mismatch"):
            runpy.run_path(str(self.script))
        self.assertFalse((self.folder / "sig_locus.tsv").exists())

# Correction 2026-12-21 Protect meta-analysis estimates, allele direction and LD order.
