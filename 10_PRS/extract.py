"""Select BBJ T2D weights matching the QC panel, preserving Allele2 as effect."""
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from prepare_data import BBJ, T2D, number, rows


def extract(bim, stats, output):
    panel = {}
    with bim.open() as source:
        for line in source:
            chrom, snp, _, pos, a, b = line.split()
            if snp in panel:
                raise ValueError(f"Duplicate BIM ID {snp}")
            panel[snp] = (chrom, pos, a, b)
    seen = set()
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        staged = Path(tmp) / output.name
        with staged.open("w") as out:
            print("SNPID\tAllele2\tBETA\tp.value", file=out)
            for row in rows(stats, BBJ):
                snp = row["SNPID"].replace("_", ":")
                if snp not in panel:
                    continue
                chrom, pos, a, b = panel[snp]
                if (snp in seen or (chrom, pos) != (row["CHR"], row["POS"]) or a == b
                        or {a, b} != {row["Allele1"], row["Allele2"]}):
                    raise ValueError(f"Ambiguous or inconsistent variant {snp}")
                number(row["BETA"])
                number(row["p.value"], 0, 1)
                print(snp, row["Allele2"], row["BETA"], row["p.value"], sep="\t", file=out)
                seen.add(snp)
        if not seen:
            raise ValueError("No matching variants. Check assembly and SNP IDs.")
        staged.replace(output)
    print(f"Matched {len(seen)} of {len(panel)} panel variants")


if __name__ == "__main__":
    extract(Path("../04_Data_QC/sample_data.clean.bim"), Path(T2D), Path("t2d_plink_reduced.txt"))

# Correction 2026-12-21 Select columns by name and check ID, position and allele pair.
