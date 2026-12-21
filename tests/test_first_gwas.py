"""Run the real tutorial scripts on a small, deterministic PLINK panel."""
import csv
import math
import os
from pathlib import Path
import random
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing"
QC = "04_Data_QC/run_QC.sh"
PCA = "05_PCA/run_pca.sh"
ASSOCIATION = "06_Association_tests/run_association_test.sh"


def make_panel(folder):
    """192 subjects, one duplicate pair, one heterozygosity outlier and one failed SNP."""
    folder.mkdir()
    rng = random.Random(20261221)
    ids = [f"S{i:03d}" for i in range(192)]
    prefix = folder / PREFIX
    with open(f"{prefix}.fam", "w") as fam, (folder / "1kgeas_binary.txt").open("w") as pheno:
        print("FID IID B1", file=pheno)
        for i, iid in enumerate(ids):
            print(iid, iid, 0, 0, 1, -9, file=fam)
            print(iid, iid, -9 if i == 10 else 1 + i % 2, file=pheno)

    with open(f"{prefix}.bed", "wb") as bed, open(f"{prefix}.bim", "w") as bim:
        bed.write(b"\x6c\x1b\x01")  # PLINK SNP-major format.
        for j in range(1200):
            # A is the rarer, risk-increasing allele. Keep the signal out of PC fitting.
            chrom, pos, snp = 22, 10000 + j * 1000, f"rs{j}"
            if j == 0:
                chrom, pos, snp = 1, 49000000, "signal"
            print(chrom, snp, 0, pos, "A", "G", file=bim)
            calls = []
            for i in range(len(ids)):
                p = (0.15 if i % 2 == 0 else 0.48) if j == 0 else 0.32
                copies = int(rng.random() < p) + int(rng.random() < p)
                calls.append((3, 2, 0)[copies])  # 00 AA, 10 AG, 11 GG
            calls[2] = calls[0]
            calls[-1] = 2
            if j == 1:
                calls[:12] = [1] * 12  # 01 missing
            bed.write(bytes(a | b << 2 | c << 4 | d << 6 for a, b, c, d in
                            zip(calls[::4], calls[1::4], calls[2::4], calls[3::4])))


def read_table(path):
    with path.open() as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


@unittest.skipUnless(shutil.which("plink") and shutil.which("plink2"), "requires PLINK 1.9 and 2")
class FirstGWAS(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        for name in (QC, PCA, ASSOCIATION, "05_PCA/high-ld-hg19.txt"):
            path = self.root / name
            path.parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / name, path)
        make_panel(self.root / "01_Dataset")

    def chapter(self, script):
        # The wrappers prepend ~/tools/bin. Isolate HOME to test the binaries on PATH.
        result = subprocess.run(["bash", script], cwd=self.root, timeout=60,
                                env=dict(os.environ, HOME=str(self.root), LC_ALL="C"),
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        self.assertEqual(result.returncode, 0, result.stdout[-1800:])
        return result.stdout

    def test_qc_pca_association(self):
        self.chapter(QC)
        clean = self.root / "04_Data_QC"
        samples = {line.split()[1] for line in (clean / "sample_data.clean.fam").read_text().splitlines()}
        snps = {line.split()[1] for line in (clean / "sample_data.clean.bim").read_text().splitlines()}
        self.assertNotIn("S191", samples)
        self.assertNotIn("rs1", snps)
        self.assertIn("signal", snps)
        self.assertGreater(len(samples), 180)

        self.chapter(PCA)
        pc = self.root / "05_PCA"
        self.assertNotIn("signal", (pc / "plink_results.prune.in").read_text().split())
        keep = {line.split()[-1] for line in (pc / "plink_results.king.cutoff.in.id").read_text().splitlines()
                if not line.startswith("#")}
        self.assertEqual(len(keep & {"S000", "S002"}), 1)
        self.assertIn("S010", keep)
        scores = read_table(pc / "plink_results_projected.sscore")
        self.assertEqual({row["IID"] for row in scores}, samples)
        for k in range(1, 11):
            values = [float(row[f"PC{k}_AVG"]) for row in scores]
            self.assertTrue(all(map(math.isfinite, values)))
            self.assertGreater(max(values), min(values))

        log = self.chapter(ASSOCIATION)
        rows = read_table(self.root / "06_Association_tests/1kgeas.B1.glm.firth")
        self.assertEqual({row["ID"] for row in rows}, snps)
        signal, = [row for row in rows if row["ID"] == "signal"]
        self.assertEqual(signal["ERRCODE"], ".")
        self.assertEqual(signal["A1"], "A")
        self.assertEqual(int(signal["OBS_CT"]), len(keep) - 1)  # S010 has missing B1.
        self.assertGreater(float(signal["OR"]), 1)
        self.assertTrue(0 < float(signal["P"]) < 0.001)
        self.assertIn(f". {sum(r['ERRCODE'] == '.' for r in rows)}", log)

# Correction 2026-12-21 Test the first GWAS in isolation with a seeded synthetic panel.
