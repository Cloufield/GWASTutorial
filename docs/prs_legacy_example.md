# Legacy PLINK 1 profile exercise

Requires separately generated `1kgeas.<threshold>.profile` files. Run in the directory containing those files and matching PCs, with the same relative paths as `10_PRS`.

Use `prs_tutorial.ipynb` from `10_PRS` for PLINK 2 `.sscore` files. Each label comes from `range_list`, starting at 0.001. The example uses `SCORE1_AVG` (sum divided by its allele denominator), so check denominators before comparing with sums. The separate historical `.profile` exercise uses PLINK 1 scores and its own inputs. Historical analysis sets contained 199 cases among 498 people and 200 among 502, respectively. Recount complete cases on every run.

The simulated T2D population prevalence is K = 0.4. Report the observed case fraction separately. Scores and thresholds are compared in the same simulated sample here. Select thresholds in validation data and evaluate a fixed model in independent individuals, or use nested resampling. Both simulation and scoring involve T2D summary effects. Verify weight sources and check discovery overlap and evaluate calibration as well as discrimination.

Use a Python 3.10 kernel with `prslink==0.0.1`. The example joins on IID alone, so it checks that each file has unique, nonmissing IIDs. Use a shared FID/IID mapping before running if IIDs repeat across families. Each row of the audit shows the number of IDs present in every input so far. The final analysis also excludes missing values and invalid case codes. Keep the recoded 0/1 outcome as an integer. PRSlink 0.0.1 treats floating-point outcomes as quantitative. Check TYPE=B, N and N_CASE in the results.

To compare formats on the same panel, first run `bash clumping.sh` in `10_PRS`. Then generate PLINK 1.9 profiles from the same weights, clumped IDs and threshold ranges using the commands below. Keep the PCs from the first step. This controlled comparison does not reconstruct the historical 502-person example.


```bash
awk '{print substr($1,3),$2,$3}' range_list > legacy_range
plink --bfile ../04_Data_QC/sample_data.clean \
  --score t2d_plink_reduced.txt 1 2 3 header \
  --q-score-range legacy_range SNP.pvalue \
  --extract 1kgeas.valid.snp --out 1kgeas

```


```python
import pandas as pd
import prslink as pl
from importlib.metadata import version
print("PRSlink", version("prslink"), "pandas", pd.__version__)
a = pl.PRS()
shared_ids = None

def audit_ids(path, iid):
    global shared_ids
    ids = pd.read_csv(path, sep=r"\s+", usecols=[iid], dtype="string")[iid]
    if ids.isna().any() or ids.duplicated().any():
        raise ValueError(f"{path}: missing or repeated {iid}")
    shared_ids = set(ids) if shared_ids is None else shared_ids.intersection(ids)
    print(path, "rows", len(ids), "shared IDs", len(shared_ids))
    if not shared_ids:
        raise ValueError("No IDs in common")

thresholds = ["0.001", "0.05", "0.1", "0.2", "0.3", "0.4", "0.5"]
for label in thresholds:
    path = f"1kgeas.{label}.profile"
    audit_ids(path, "IID")
    a.add_score(path, "IID", ["SCORE"], [label], sep=r"\s+")

```


```python
audit_ids("../01_Dataset/t2d/1kgeas_t2d.txt", "IID")
a.add_pheno("../01_Dataset/t2d/1kgeas_t2d.txt", "IID", ["T2D"], types="B", sep=r"\s+")
audit_ids("1kgeas.eigenvec", "IID")
a.add_covar("1kgeas.eigenvec", "IID", ["PC1", "PC2", "PC3", "PC4", "PC5"], sep=r"\s+")
print("Union before complete-case filtering", len(a.data))
a.data = a.data.loc[a.data["IID"].isin(shared_ids)].copy()
y = pd.to_numeric(a.data["T2D"], errors="coerce")
a.data = a.data.loc[y.isin([1, 2])].copy()
a.data["T2D"] = a.data["T2D"].astype("int64") - 1
a.data = a.data.dropna(subset=["T2D", *a.score_cols, *a.covar_cols])
if a.data.T2D.nunique() != 2 or a.data.IID.duplicated().any():
    raise ValueError("Expected unique samples with both cases and controls")
print("Excluded after ID overlap", len(shared_ids) - len(a.data))
print("N, cases, case fraction", len(a.data), a.data.T2D.sum(), a.data.T2D.mean())
a.set_k({"T2D": 0.4})

```

## In-sample illustration

All curves and statistics use these same individuals. Do not report the largest value as held-out performance.


```python
results = a.evaluate(a.pheno_cols, a.score_cols, a.covar_cols, r2_lia=True)
if (len(results) != len(a.score_cols) or not results["TYPE"].eq("B").all()
        or not results["N"].eq(len(a.data)).all()
        or not results["N_CASE"].eq(a.data.T2D.sum()).all()):
    raise ValueError("Unexpected score count or analysis denominator")
print(results)

```


```python
a.plot_roc(a.pheno_cols, a.score_cols, a.covar_cols)
a.plot_prs(scores=a.score_cols, fig_args={"figsize": (10, 5)})
a.plot_prs(scores=a.score_cols, phenos=["T2D"], fig_args={"figsize": (10, 5)})

```

## Correction

- **2026-12-21 · A11** Matched the 0.001 threshold to the input filenames.
- **2026-12-21 · A12** Used simulated prevalence 0.4 and counted complete cases separately.
- **2026-12-21 · A13** Separated PLINK 2 scoring from legacy profiles and avoided filename collisions.
- **2026-12-21 · A14** Labeled in-sample evaluation and required independent assessment.
- **2026-12-21 · A13** Audited IID overlap and required a binary model with verified case and sample counts at every threshold.
