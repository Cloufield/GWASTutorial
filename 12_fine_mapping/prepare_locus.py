"""Rebuild the teaching locus from the frozen PLINK 2 archive."""
import csv
import gzip
import math
from pathlib import Path

root = Path(__file__).resolve().parent
rows = {}
with gzip.open(root / "1kgeas.B1.glm.firth.gz", "rt") as stream:
    for r in csv.DictReader(stream, delimiter="\t"):
        if r["#CHROM"] != "2" or abs(int(r["POS"]) - 55513738) >= 500000:
            continue
        if r["TEST"] != "ADD" or r["ERRCODE"] != "." or r["Z_STAT"] == "NA":
            continue
        snp, ref, alt = r["ID"], r["REF"], r["ALT"]
        if snp in rows or {ref, alt} != {r["A1"], r["OMITTED"]} or ref == alt:
            raise ValueError(snp)
        sign = 1 if r["A1"] == alt else -1
        odds, se, z, p, freq = map(float, (r["OR"], r["LOG(OR)_SE"], r["Z_STAT"], r["P"], r["A1_FREQ"]))
        if not all(map(math.isfinite, (odds, se, z, p, freq))) or not (odds > 0 and se > 0 and 0 <= p <= 1 and 0 <= freq <= 1):
            raise ValueError(snp)
        beta = sign * math.log(odds)
        if beta * sign * z < 0:
            raise ValueError(snp)
        rows[snp] = [snp, 2, r["POS"], alt, ref, beta, se, sign*z, p,
                     odds**sign, int(r["OBS_CT"]), freq if sign == 1 else 1-freq]

# PLINK extracts in BIM order, regardless of the order of the --extract list.
panel = root.parent / "01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim"
ordered = []
with panel.open() as stream:
    for line in stream:
        chrom, snp, _, pos, a1, a2 = line.split()
        if snp in rows:
            if chrom != "2" or rows[snp][2:5] != [pos, a1, a2]:
                raise ValueError(f"Position or allele mismatch at {snp}")
            ordered.append(snp)
if not ordered or len(set(ordered)) != len(ordered) or set(ordered) != rows.keys():
    raise ValueError("Expected exactly one BIM row per retained variant")
with (root / "sig_locus.tsv").open("w") as stream:
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow("SNPID CHR POS EA NEA BETA SE Z P OR N EAF".split())
    writer.writerows(rows[snp] for snp in ordered)
(root / "sig_locus.snplist").write_text("\n".join(ordered) + "\n")
print(f"Aligned {len(ordered)} variants to panel A1")

# Correction
# 2026-12-21 A02 Aligned effects, odds, frequencies and signed LD to BIM A1.
# 2026-12-21 A16 Rebuilt one locus from the archived GWAS and checked marker order.
