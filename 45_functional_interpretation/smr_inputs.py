"""Prepare the BBJ example and classify SMR results. Requires Python 3."""
import gzip
import math
import re
import sys
from collections import Counter
from contextlib import ExitStack


def probability(value):
    try:
        p = float(value)
    except ValueError:
        return None
    return p if math.isfinite(p) and 0 <= p <= 1 else None


def classify(source, target):
    """One probe test per row. Keep all rows in the Bonferroni family."""
    with open(source) as f:
        header = next(f).split()
        i, j = header.index("p_SMR"), header.index("p_HEIDI")
        rows = [line.split() for line in f if line.strip()]
    alpha = 0.05 / max(len(rows), 1)
    groups = ("filtered", "invalid_smr", "invalid_heidi", "heterogeneity", "nonsignificant")
    counts = dict.fromkeys(groups, 0)
    with ExitStack() as stack:
        files = {}
        for group in groups:
            path = target if group == "filtered" else target + "." + group
            files[group] = stack.enter_context(open(path, "w"))
            print(*header, sep="\t", file=files[group])
        for row in rows:
            if len(row) != len(header):
                raise ValueError("Expected explicit NA for missing fields")
            p, q = probability(row[i]), probability(row[j])
            if p is None:
                group = "invalid_smr"
            elif q is None:
                group = "invalid_heidi"
            elif p >= alpha:
                group = "nonsignificant"
            elif q < 0.05:
                group = "heterogeneity"
            else:
                group = "filtered"
            counts[group] += 1
            print(*row, sep="\t", file=files[group])
    print("Probe rows", len(rows), "SMR cutoff", alpha, counts)


def key(chrom, pos, a, b):
    # Require matching build and forward-strand SNVs before joining.
    if len(a) != 1 or len(b) != 1 or a not in "ACGT" or b not in "ACGT" or a == b:
        return None
    return chrom, pos, min(a, b), max(a, b)


def panel_key(fields):
    return key(fields[0], fields[3], fields[4], fields[5])


def prepare(esi, bim, gwas, new_bim, ma):
    with open(bim) as f:
        panel = Counter(panel_key(line.split()) for line in f)
    # Count IDs across the whole ESI, including rows outside the LD panel.
    # Only panel keys need to be stored. A repeated key is never eligible.
    ids, mapping = Counter(), {}
    with open(esi) as f:
        for line in f:
            fields = line.split()
            rs = fields[1]
            ids[rs] += 1
            k = panel_key(fields)
            if k and panel[k] == 1:
                mapping[k] = None if k in mapping else rs
    candidates = {k: rs for k, rs in mapping.items()
                  if rs and ids[rs] == 1 and re.fullmatch(r"rs[0-9]+", rs)}
    print("Repeated ESI IDs", sum(n > 1 for n in ids.values()),
          "repeated ESI keys on panel", sum(v is None for v in mapping.values()),
          "repeated BIM keys", sum(k is not None and n > 1 for k, n in panel.items()))
    del ids, mapping, panel
    hits, counts = {}, Counter()
    with gzip.open(gwas, "rt") as f:
        header = next(f).split()
        columns = [header.index(name) for name in
                   ("Allele2", "Allele1", "AF_Allele2", "BETA", "SE", "p.value", "N")]
        if header[0].lstrip("#") != "CHR" or header[1] != "POS":
            raise ValueError("Check BBJ coordinate columns")
        for line in f:
            fields = line.split()
            a, b, af, beta, se, p, n = [fields[i] for i in columns]
            k = key(fields[0], fields[1], a, b)
            if k not in candidates:
                counts["unmatched"] += 1
                continue
            if k in hits:
                counts["duplicate"] += 1
                hits[k] = None
            else:
                hits[k] = [candidates[k], a, b, af, beta, se, p, n]
    matched = {k: row for k, row in hits.items() if row}
    print("Unique eligible panel keys", len(candidates), "matched", len(matched), counts)
    if not matched:
        raise ValueError("No unambiguous overlap. Check assembly, IDs and alleles.")
    with open(bim) as src, open(new_bim, "w") as dest, open(ma, "w") as out:
        print("SNP\tA1\tA2\tfreq\tb\tse\tp\tn", file=out)
        for i, line in enumerate(src):
            fields = line.split()
            row = matched.get(panel_key(fields))
            fields[1] = row[0] if row else f"unmatched_{i}"
            print(*fields, sep="\t", file=dest)
            if row:
                print(*row, sep="\t", file=out)


if __name__ == "__main__":
    {"prepare": prepare, "filter": classify}[sys.argv[1]](*sys.argv[2:])

# Correction
# 2026-12-21 A03 Validated both P values and separated unevaluable probes.
# 2026-12-21 A58 Matched unique SNV allele pairs across ESI, GWAS and BIM.
# 2026-12-21 A58 Reject repeated IDs across the full ESI before selecting unique panel matches.
