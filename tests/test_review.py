"""Offline regression tests. Run with python -m unittest discover -s tests."""
import gzip
from itertools import permutations
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
lift = runpy.run_path(str(ROOT / "37_liftover/liftover_from_bim.py"))
smr = runpy.run_path(str(ROOT / "45_functional_interpretation/smr_inputs.py"))
links = runpy.run_path(str(ROOT / ".development/scripts/check_crosslinks.py"))


class RevisionTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.tmp = Path(scratch.name)

    def test_esi_order_and_off_panel_conflicts(self):
        bim, esi, gwas, output, ma = [self.tmp / f for f in ("a.bim", "a.esi", "g.gz", "b.bim", "b.ma")]
        bim.write_text("1 x 0 1 G A\n1 y 0 2 T C\n1 z 0 3 C A\n")
        with gzip.open(gwas, "wt") as f:
            f.write("CHR POS SNPID Allele1 Allele2 AF_Allele2 N BETA SE p.value\n"
                    "1 1 x A G .1 30 .01 .01 .05\n1 2 y T C .3 30 .02 .1 .7\n"
                    "1 3 z A C .4 30 .01 .1 .8\n")
        rows = ["1 rs1 0 1 G A\n", "1 rs8 0 1 A G\n", "1 rs1 0 2 T C\n"]
        for order in permutations(rows):
            esi.write_text("".join(order) + "1 rs3 0 3 A C\n")
            smr["prepare"](esi, bim, gwas, output, ma)
            self.assertEqual([r.split()[0] for r in ma.read_text().splitlines()], ["SNP", "rs3"])
            self.assertEqual([r.split()[1] for r in output.read_text().splitlines()],
                             ["unmatched_0", "unmatched_1", "rs3"])
        esi.write_text("1 rs1 0 1 G A\n1 rs1 0 999 T C\n")
        with self.assertRaisesRegex(ValueError, "No unambiguous overlap"):
            smr["prepare"](esi, bim, gwas, output, ma)

    def test_chain_gaps_and_reverse_strand(self):
        chain = self.tmp / "fixture.chain.gz"
        with gzip.open(chain, "wt") as f:
            f.write("chain 1 chr1 100 + 0 12 chr2 100 + 10 21 1\n5 2 1\n5\n\n"
                    "chain 1 chr1 100 + 0 5 chr3 100 - 10 15 2\n5\n")
        forward, reverse = lift["parse_chain_file"](chain)
        project = lift["map_position_through_chain"]
        self.assertEqual([project(forward, i) for i in (4, 5, 6, 7, 8, 11, 12)],
                         [14, None, None, 16, 17, 20, None])
        self.assertEqual([project(reverse, i) for i in (0, 4, 5)], [89, 85, None])
        find = lift["find_chains_for_mapping"]
        self.assertEqual(find([forward], "chr1", 7), [])
        self.assertEqual(find([reverse], "chr1", 1, "chr3", 90), [reverse])
        self.assertEqual(find([reverse], "chr1", 1, "chr3", 91), [])
        self.assertEqual(lift["find_chains_for_position"]([reverse], "chr3", 90, False), [reverse])

    def test_phasing_ambiguity_on_both_sides(self):
        # Exercise the actual extraction step without requiring PLINK or SHAPEIT.
        script = (ROOT / "30_phasing/phasing_shapeit2.sh").read_text()
        extract = script[script.index('[[ -s "$SHAPEIT2_REFLEGEND_GZ"'):].split("\nplink2")[0]
        with gzip.open(self.tmp / "legend.gz", "wt") as f:
            f.write("id position a0 a1\nr1 100 A G\nr2 101 C T\nr3 101 A T\n"
                    "r4 102 A G\nr5 103 A G\nr6 104 T C\n")
        (self.tmp / "study.bim").write_text(
            "22 a 0 100 G A\n22 b 0 100 A G\n22 c 0 101 T C\n"
            "22 d 0 102 G A\n22 d 0 103 G A\n22 ok 0 104 C T\n")
        cmd = ("CHR=22; SHAPEIT2_REFLEGEND_GZ=legend.gz; SUBSET_PREFIX=study; "
               "SHAPEIT_REF_EXTRACT_SNPS=keep.txt\n" + extract)
        subprocess.run(["bash", "-euo", "pipefail", "-c", cmd], cwd=self.tmp, check=True)
        self.assertEqual((self.tmp / "keep.txt").read_text(), "ok\n")
        self.assertEqual(len((self.tmp / "keep.excluded.tsv").read_text().splitlines()), 6)

    def test_export_is_idempotent_and_preserves_anchor(self):
        page = self.tmp / "05_PCA.md"
        page.write_text("[QC](../04_Data_QC/#preparation)")
        (self.tmp / "04_Data_QC.md").write_text("## Preparation")
        for _ in range(2):
            links["export_chapter_links"](self.tmp)
            self.assertEqual(page.read_text(), "[QC](04_Data_QC.md#preparation)")


# Correction
# 2026-12-21 A58, R01, A27, B02 Added offline tests for ambiguous IDs, chains and site links.
