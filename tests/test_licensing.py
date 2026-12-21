"""Offline checks for published notices and the synthetic METAL example."""
import csv
import math
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DistributionTests(unittest.TestCase):
    def test_published_notices_match_originals(self):
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (ROOT / "docs/LICENSE.txt").read_bytes())
        source = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        self.assertIn("](LICENSE)", source)
        self.assertEqual(source.replace("](LICENSE)", "](LICENSE.txt)"),
                         (ROOT / "docs/THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8"))

    def test_synthetic_cohorts(self):
        folder = ROOT / "11_meta_analysis/GlucoseExample"
        commands = (folder / "metal.txt").read_text().splitlines()
        files = [line.split()[1] for line in commands if line.startswith("PROCESS ")]
        self.assertEqual(files, ["cohort_a.tsv", "cohort_b.tsv", "cohort_c.tsv"])
        self.assertLess(commands.index("SCHEME STDERR"), commands.index("PROCESS cohort_a.tsv"))
        effects, weights = [], []
        for file in files:
            with (folder / file).open(newline="") as handle:
                rows = list(csv.DictReader(handle, delimiter="\t"))
            self.assertEqual([row["SNP"] for row in rows], ["toy1", "toy2", "toy3"])
            for row in rows:
                beta, se = float(row["BETA"]), float(row["SE"])
                self.assertGreater(se, 0)
                self.assertAlmostEqual(float(row["P"]), math.erfc(abs(beta / se) / math.sqrt(2)), 9)
                if row["SNP"] == "toy1":
                    self.assertEqual({row["EA"], row["OA"]}, {"A", "G"})
                    effects.append(beta if row["EA"] == "A" else -beta)
                    weights.append(se ** -2)
        self.assertEqual(effects, [0.1, 0.2, 0.3])
        pooled = sum(b * w for b, w in zip(effects, weights)) / sum(weights)
        self.assertAlmostEqual(pooled, 1 / 6)
        self.assertAlmostEqual(sum(weights) ** -0.5, 1 / 30)

# Correction 2026-12-21 Check published copies and independently verify allele alignment.
