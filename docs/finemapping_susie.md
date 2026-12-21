# Fine-mapping a simulated chromosome 2 locus

Run in `12_fine_mapping` after extracting the chapter 01 panel. Use Python 3, PLINK 1.9, R with susieR, pandas and matplotlib. The frozen archive has 220,793 failures out of 1,128,732 tests. The causal variant 2:55620927:G:A failed, so only proxies can be assessed here.


```python
import subprocess
import pandas as pd
subprocess.run(["bash", "calculate_ldr.sh"], check=True)
s = pd.read_csv("sig_locus.tsv", sep="\t")
print(len(s), s.N.describe())
s.head()

```

## Align effects with LD

The preparation script aligns each estimate and signed Z to BIM A1. The R script verifies the counted alleles, mean-imputes missing calls and calculates signed LD. N varies across variants. Compare the median-N fit against both endpoints. The binary-trait and reference-panel approximations still matter.


```python
subprocess.run(["Rscript", "run_susie.R"], check=True)
pip = pd.read_csv("susie_pip.tsv", sep="\t")
assert pip.SNPID.equals(s.SNPID)
s = s.merge(pip, validate="one_to_one")
s.plot.scatter(x="POS", y="PIP")
s.nlargest(10, "PIP")

```

Inspect the credible sets printed by R and compare nearby tags. Inclusion probabilities are conditional on the variants available to this model.

## Correction

- **2026-12-21 · A02** Aligned effects, odds, frequencies and signed LD to BIM A1.
- **2026-12-21 · A09** Counted failed fits and distinguished the archive from new analyses.
- **2026-12-21 · A16** Rebuilt one locus from the archived GWAS and checked marker order.
- **2026-12-21 · A17** Compared median and endpoint sample sizes in SuSiE-RSS.
