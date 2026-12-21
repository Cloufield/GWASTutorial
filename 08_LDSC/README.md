---
module_id: 08_LDSC
type: hands_on
title: LD score regression
prerequisites: [06_Association_tests]
produces: [BBJ_HDLC.sumstats.gz, BBJ_LDLC.sumstats.gz]
primary_script: 0_munge.sh
tools: [ldsc]
concepts:
  - LD score regression
  - SNP heritability
  - genetic correlation
---

# LD score regression

---


**On this page**

[TOC]

---


## Introduction

LDSC is one of the most commonly used command-line tools to estimate inflation, heritability, genetic correlation and cell/tissue type specificity from GWAS summary statistics. 

---


### LD: Linkage disequilibrium

Linkage disequilibrium (LD) :  non-random association of alleles at different loci in a given population. ([Wiki](https://en.wikipedia.org/wiki/Linkage_disequilibrium))

---


### LD score

LD score $l_j$ for a SNP $j$ is defined as the sum of $r^2$ for the SNP and other SNPs in a region. 

$$
l_j= \Sigma_k{r^2_{j,k}}
$$

---


### LD score regression

Key idea: A variant will have higher test statistics if it is in LD with causal variant, and the elevation is proportional to the correlation ( $r^2$ ) with the causal variant.  

$$
E[\chi^2|l_j] = {{Nh^2l_j}\over{M}} + Na + 1
$$

- $N$: sample size.
- $M$ : number of SNPs.
- $h^2$ : observed-scale heritability
- $a$ : the effect of confounding factors, including cryptic relatedness and population stratification.

![LD Score Regression Example](images/ld_score_example.jpg)

For more details of LD score regression, please refer to :

- Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.

---



## Preparation

!!! note "Required data and tools"

    - **Environment: LDSC** — Python 2 **conda** env ([Install LDSC](#install-ldsc)); [Miniconda](https://cloufield.github.io/GWASTutorial/80_miniconda/) if needed.
    - **Reference: LDSC resources** — EAS weights and partitioned scores on [Zenodo](https://zenodo.org/records/10515792); **EAS genome-wide LD scores** via Google Cloud (`gsutil`) for some tutorials.
    - **Data: GWAS summary statistics** — BBJ HDL-C / LDL-C examples ([Munge sumstats](#munge-sumstats)).

---

### Install LDSC

LDSC can be downloaded from github (GPL-3.0 license):
[https://github.com/bulik/ldsc](https://github.com/bulik/ldsc)

Use a [Conda installation](../80_miniconda/) for the legacy LDSC environment. Start with Python 3.10+ active and save its path for the tutorial's input checks. Create the LDSC environment using the file in the LDSC clone. Keep the analysis interpreter separate.

```Bash
export PREP_PYTHON="$(command -v python3)"
mkdir -p ~/tools
cd ~/tools

# clone the ldsc github repository
git clone https://github.com/bulik/ldsc.git

# create a virtual environment for ldsc (python2)
cd ldsc
conda env create --file environment.yml
# Activate ldsc at the analysis step below.
```

---



## Data preparation

We use the Japanese BioBank Japan (BBJ) studies from [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/). Choose the original GRCh37 files in the GWAS Catalog. The Miami plot shows the HapMap3 subset of the two Catalog studies. The example regression logs further down illustrate an earlier release. Rerun the scripts for current estimates.

![HDL-C above and LDL-C below, by chromosome in the BBJ HapMap3 subset](../docs/images/bbj-catalog-miami.png)

---


### Download sample summary statistics

```Bash
# From 08_LDSC
bash download_data.sh
```

---


The helper prepares the Japanese HDL-C and LDL-C studies with Python 3.10+. It writes `GCST90018736.HDLC.tsv.gz` and `GCST90018741.LDLC.tsv.gz` in this chapter. For study sizes, raw files, matching rules and cache setup, see [Datasets & Reference Panels](../docs/datasets.md#gwas-summary-statistics). With the cache in place, run `bash download_data.sh --offline`.

For LDSC, `A1` is the Catalog effect allele, `A2` is the other allele, and `EAF` and `BETA` refer to `A1`. The map supplies rsIDs. LDSC also needs the separate `w_hm3.snplist` allele list below.

### Download reference files

Precomputed LD-score resources for **S-LDSC** (standard LD scores, baseline and baseline-LD models, weights, 1000 Genomes Phase 3 plink/frequency files, HapMap3 SNP lists, example sumstats, and GRCh38-related bundles) are distributed on Zenodo as **S-LDSC reference files** ([record 10515792](https://zenodo.org/records/10515792); DOI [10.5281/zenodo.10515792](https://doi.org/10.5281/zenodo.10515792); Steven Gazal; CC BY 4.0). See the record description for the full file list (EUR and EAS), `readme_baseline_versions.txt`, and the **107 independent** GWAS sumstats archive `sumstats_indep107.tgz`.

For **this tutorial** (EAS BBJ traits), download and unpack the EAS archives from Zenodo, plus the HapMap3 allele list used by `munge_sumstats.py` (see note below). **EAS genome-wide LD scores** for univariate `--h2` / `--rg` and **LDSC-SEG** Cahoy scores are **not** in record 10515792; those still come from the Broad **requester-pays** bucket via `gsutil`.

From the repository root, run the following in Bash. Only public files are requested. The helper checks Zenodo's published MD5 values before unpacking and verifies the paths expected by the numbered scripts.

```bash
(
  set -e
  helper="$PWD/scripts/prepare_data.py"
  mkdir -p "$HOME/tools/ldsc/resource"
  cd "$HOME/tools/ldsc/resource"
  python3 "$helper" references
)
```

For an offline run, use the [public reference downloads and checksums](../docs/datasets.md#ld-reference-panels). Put the three EAS archives and `w_hm3.snplist.gz` in `~/tools/ldsc/resource/` and append `--offline` to the Python command. Remove any `?download=1` suffix from the filenames. Move conflicting files aside before retrying.

!!! warning "Separate requester-pays downloads"
    Standard heritability and genetic correlation need `eas_ldscores/`. The cell-type example needs `Cahoy_EAS_1000Gv3_ldscores/`. Use approved local copies or run only the required commands below after confirming billing and setting `BILLING_PROJECT`. These requests may incur charges.

```bash
(
set -e
cd "$HOME/tools/ldsc/resource"
: "${BILLING_PROJECT:?Set an authorized billing project first}"
# EAS LD scores for standard --h2 / --rg (Google Cloud, requester-pays — not on Zenodo 10515792)
gsutil -u "$BILLING_PROJECT" cp gs://broad-alkesgroup-public-requester-pays/LDSCORE/eas_ldscores.tar.bz2 .
tar -xjf eas_ldscores.tar.bz2

# Cell-type LDSC-SEG scores (Google Cloud, requester-pays)
gsutil -u "$BILLING_PROJECT" cp gs://broad-alkesgroup-public-requester-pays/LDSCORE/LDSC_SEG_ldscores/Cahoy_EAS_1000Gv3_ldscores.tar.gz .
tar -xzf Cahoy_EAS_1000Gv3_ldscores.tar.gz
)
```

**EUR analyses** can take `1000G_Phase3_ldscores.tgz`, `1000G_Phase3_weights_hm3_no_MHC.tgz`, `1000G_Phase3_plinkfiles.tgz`, and the EUR baseline / baselineLD archives from the [same Zenodo record](https://zenodo.org/records/10515792) instead of the EAS filenames above.

---


## Munge sumstats

Before the analysis, we need to format and clean the raw sumstats.

After preparing the files, open a shell in `08_LDSC/` with Python 3.10+ active. Keep that interpreter for the offline data checks and activate the legacy environment for LDSC.

```bash
export PREP_PYTHON="$(command -v python3)"
conda activate ldsc
export PATH="$HOME/tools/ldsc:$PATH"
bash 0_munge.sh
```

The script rechecks the cached inputs and runs the equivalent of the following commands. Keep the same shell for subsequent `ldsc.py` commands.

```bash
snplist=~/tools/ldsc/resource/w_hm3.snplist
munge_sumstats.py \
    --sumstats GCST90018736.HDLC.tsv.gz \
    --merge-alleles "$snplist" \
    --a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
    --chunksize 500000 --out BBJ_HDLC
munge_sumstats.py \
    --sumstats GCST90018741.LDLC.tsv.gz \
    --merge-alleles "$snplist" \
    --a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
    --chunksize 500000 --out BBJ_LDLC
```

After munging, you will get two munged and formatted files:

```
BBJ_HDLC.sumstats.gz
BBJ_LDLC.sumstats.gz
```
And these are the files we will use to run LD score regression.

---


## LD score regression

Univariate LD score regression is utilized to estimate heritability and confounding factors (cryptic relatedness and population stratification) of a certain trait. 

- Reference : Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.

Using the munged sumstats, we can run:

```Bash
ldsc.py \
  --h2 BBJ_HDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_HDLC

ldsc.py \
  --h2 BBJ_LDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_LDLC

```

### GWAS Catalog results

With the Japanese studies above, the local EAS LD scores and PLINK-NG LDSC v0.1, we obtained the following estimates. Filter settings and software versions can affect the results.

| Quantity | SNPs in regression | Estimate (SE) |
| --- | ---: | ---: |
| HDL-C SNP heritability | 1,029,063 | 0.1707 (0.0260) |
| LDL-C SNP heritability | 1,029,065 | 0.0817 (0.0126) |
| HDL-C and LDL-C genetic correlation | 1,028,896 | 0.0147 (0.0905) |

### Historical HDL-C log (2022)

The example below shows how to read the output from the earlier release.

```Bash
cat BBJ_HDLC.log
*********************************************************************
* LD Score Regression (LDSC)
* Version 1.0.1
* (C) 2014-2019 Brendan Bulik-Sullivan and Hilary Finucane
* Broad Institute of MIT and Harvard / MIT Department of Mathematics
* GNU General Public License v3
*********************************************************************
Call: 
./ldsc.py \
--h2 BBJ_HDLC.sumstats.gz \
--ref-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ \
--out BBJ_HDLC \
--w-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ 

Beginning analysis at Sat Dec 24 20:40:34 2022
Reading summary statistics from BBJ_HDLC.sumstats.gz ...
Read summary statistics for 1020377 SNPs.
Reading reference panel LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read reference panel LD Scores for 1208050 SNPs.
Removing partitioned LD Scores with zero variance.
Reading regression weight LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read regression weight LD Scores for 1208050 SNPs.
After merging with reference panel LD, 1012040 SNPs remain.
After merging with regression SNP LD, 1012040 SNPs remain.
Using two-step estimator with cutoff at 30.
Total Observed scale h2: 0.1583 (0.0281)
Lambda GC: 1.1523
Mean Chi^2: 1.2843
Intercept: 1.0563 (0.0114)
Ratio: 0.1981 (0.0402)
Analysis finished at Sat Dec 24 20:40:41 2022
Total time elapsed: 6.57s
```

The 2022 log gives the following values.

- Observed scale h2 = 0.1583
- lambda GC = 1.1523 
- intercept = 1.0563
- Ratio = 0.1981

According to LDSC documents, Ratio measures the proportion of the inflation in the mean chi^2 that the LD Score regression intercept ascribes to causes other than polygenic heritability. The value of ratio should be close to zero, though in practice values of 10-20% are not uncommon.

$$
Ratio = {{intercept-1}\over{mean(\chi^2)-1}}
$$

---


## Distribution of h2 and intercept across traits in UKB

The Neale Lab estimated SNP heritability using LDSC across more than 4,000 primary GWAS in UKB. You can check the distributions of SNP heritability and intercept estimates using the following link to get the idea of what you can expect from LD score regresion:

https://nealelab.github.io/UKBB_ldsc/viz_h2.html

---



## Cross-trait LD score regression

Cross-trait LD score regression is employed to estimate the genetic correlation between a pair of traits.

Regress the product of aligned z scores on LD score. The expression below assumes no additional correlated confounding.

$$
E[z_{1j}z_{2j}] = {{\sqrt{N_1N_2}\rho_g}\over{M}}l_j + {{\rho N_s}\over{\sqrt{N_1N_2}}}
$$

- $z_ij$ : z score of trait i for SNP j
- $N_i$ : sample size of trait i
- $N_s$ is the number of individuals shared by the two studies.
- $\rho$ is their cross-trait phenotypic correlation. With no overlap this intercept contribution vanishes. Shared population structure or technical artifacts may also affect the fitted intercept.
- $\rho_g$ : genetic covariance 
- $l_j$ : LD score
- $M$ : number of SNPs

Then we can get the genetic correlation by :

$$
r_g = {{\rho_g}\over{\sqrt{h_1^2h_2^2}}}
$$

- Reference: Bulik-Sullivan, Brendan, et al. "An atlas of genetic correlations across human diseases and traits." Nature genetics 47.11 (2015): 1236-1241.

```Bash
ldsc.py \
  --rg BBJ_HDLC.sumstats.gz,BBJ_LDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_HDLC_LDLC

```
**Historical cross-trait log (2022).** The earlier release gave a different estimate. See the [GWAS Catalog results](#gwas-catalog-results) for the current example.

```
*********************************************************************
* LD Score Regression (LDSC)
* Version 1.0.1
* (C) 2014-2019 Brendan Bulik-Sullivan and Hilary Finucane
* Broad Institute of MIT and Harvard / MIT Department of Mathematics
* GNU General Public License v3
*********************************************************************
Call: 
./ldsc.py \
--ref-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ \
--out BBJ_HDLC_LDLC \
--rg BBJ_HDLC.sumstats.gz,BBJ_LDLC.sumstats.gz \
--w-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ 

Beginning analysis at Thu Dec 29 21:02:37 2022
Reading summary statistics from BBJ_HDLC.sumstats.gz ...
Read summary statistics for 1020377 SNPs.
Reading reference panel LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read reference panel LD Scores for 1208050 SNPs.
Removing partitioned LD Scores with zero variance.
Reading regression weight LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read regression weight LD Scores for 1208050 SNPs.
After merging with reference panel LD, 1012040 SNPs remain.
After merging with regression SNP LD, 1012040 SNPs remain.
Computing rg for phenotype 2/2
Reading summary statistics from BBJ_LDLC.sumstats.gz ...
Read summary statistics for 1217311 SNPs.
After merging with summary statistics, 1012040 SNPs remain.
1012040 SNPs with valid alleles.

Heritability of phenotype 1
---------------------------
Total Observed scale h2: 0.1054 (0.0383)
Lambda GC: 1.1523
Mean Chi^2: 1.2843
Intercept: 1.1234 (0.0607)
Ratio: 0.4342 (0.2134)

Heritability of phenotype 2/2
-----------------------------
Total Observed scale h2: 0.0543 (0.0211)
Lambda GC: 1.0833
Mean Chi^2: 1.1465
Intercept: 1.0583 (0.0335)
Ratio: 0.398 (0.2286)

Genetic Covariance
------------------
Total Observed scale gencov: 0.0121 (0.0106)
Mean z1*z2: -0.001
Intercept: -0.0198 (0.0121)

Genetic Correlation
-------------------
Genetic Correlation: 0.1601 (0.1821)
Z-score: 0.8794
P: 0.3792


Summary of Genetic Correlation Results
p1                    p2      rg      se       z       p  h2_obs  h2_obs_se  h2_int  h2_int_se  gcov_int  gcov_int_se
BBJ_HDLC.sumstats.gz  BBJ_LDLC.sumstats.gz  0.1601  0.1821  0.8794  0.3792  0.0543     0.0211  1.0583     0.0335   -0.0198       0.0121

Analysis finished at Thu Dec 29 21:02:47 2022
Total time elapsed: 10.39s
```

---



## Partitioned LD regression

Partitioned LD regression is utilized to evaluate the contribution of each functional group to the total SNP heritability.

$$
E[\chi^2] = N \sum\limits_C \tau_C l(j,C) + Na + 1
$$

- $C$ : functional categories
- $l(j,C)$ : LD score for SNP j with respect to C. 
- $\tau_C$ : per-SNP contribution of category C to heritability


- Reference: Finucane, Hilary K., et al. "Partitioning heritability by functional annotation using genome-wide association summary statistics." Nature genetics 47.11 (2015): 1228-1235.

```Bash
ldsc.py \
  --h2 BBJ_HDLC.sumstats.gz \
  --overlap-annot \
  --ref-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_baseline_v1_2_ldscores/baseline. \
  --frqfile-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_plinkfiles/1000G.EAS.QC. \
  --w-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_weights_hm3_no_MHC/weights.EAS.hm3_noMHC. \
  --out BBJ_HDLC_baseline

```

---


## Celltype specificity LD regression 

LDSC-SEG :  LD score regression applied to specifically expressed genes

An extension of Partitioned LD regression. Categories are defined by tissue or cell-type specific genes.

- Reference: Finucane, Hilary K., et al. "Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types." Nature genetics 50.4 (2018): 621-629.

```Bash
ldsc.py \
  --h2-cts BBJ_HDLC.sumstats.gz \
  --ref-ld-chr-cts ~/tools/ldsc/resource/Cahoy_EAS_1000Gv3_ldscores/Cahoy.EAS.ldcts \
  --ref-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_baseline_v1_2_ldscores/baseline. \
  --w-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_weights_hm3_no_MHC/weights.EAS.hm3_noMHC. \
  --out BBJ_HDLC_baseline_cts
```

---

## Sample script

From the repository root, first complete [Install LDSC](#install-ldsc), prepare both BBJ files and check the reference paths in the numbered scripts.

!!! example "Run the full pipeline"
    ```bash
    cd 08_LDSC
    export PREP_PYTHON="$(command -v python3)"
    conda activate ldsc
    bash 0_munge.sh && bash 1_ldsc_h2.sh && bash 2_ldsc_rg.sh && \
        bash 3_ldsc_partitioned.sh && bash 4_ldsc_seg.sh
    ```

Numbered helpers: `0_munge.sh`, `1_ldsc_h2.sh`, `2_ldsc_rg.sh`, `3_ldsc_partitioned.sh`, `4_ldsc_seg.sh`, `download_data.sh`.

---

## Key terms

LD score regression, LDSC, SNP heritability, genetic correlation, partitioned heritability, LDSC-SEG, summary statistics munging

---

## References
- Gazal, S. S-LDSC reference files (1000 Genomes Phase 3 LD scores, baseline/baseline-LD models, weights, plink/frequency files, HapMap3 lists, example sumstats). Zenodo (2024). https://doi.org/10.5281/zenodo.10515792
- Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.
- Bulik-Sullivan, Brendan, et al. "An atlas of genetic correlations across human diseases and traits." Nature genetics 47.11 (2015): 1236-1241.
- Finucane, Hilary K., et al. "Partitioning heritability by functional annotation using genome-wide association summary statistics." Nature genetics 47.11 (2015): 1228-1235.
- Finucane, Hilary K., et al. "Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types." Nature genetics 50.4 (2018): 621-629.
- [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/). Source of the Japanese GWAS Catalog summary statistics.
- Historical example only. Kanai, Masahiro, et al. "Genetic analysis of quantitative traits in the Japanese population links cell types to complex human diseases." Nature genetics 50.3 (2018): 390-400.

## Correction

- **2026-12-21 · A41** Defined the overlap term of cross-trait LD score regression.
- **2026-12-21 · R02** Pointed to the available munging script and listed the numbered LDSC steps.
- **2026-12-21** Added spacing so Markdown renders the intended lists.
- **2026-12-21** Separate public and billable resources and check local inputs and filenames.
- **2026-12-21** Switched to the Japanese GWAS Catalog studies and updated the Miami plot, shared cache instructions and effect alleles.
- **2026-12-21** Listed both lipid outputs and separated the Catalog estimates from the 2022 logs.
- **2026-12-21** Moved shared study and reference download lists to the dataset page.
