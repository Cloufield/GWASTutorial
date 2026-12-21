---
module_id: 12_fine_mapping
type: hands_on
title: Fine-mapping
prerequisites: [06_Association_tests]
produces: [sig_locus_mt.raw, sig_locus_mt.ld, susie_pip.tsv]
primary_script: calculate_ldr.sh
tools: [python3, plink, R, susieR]
concepts:
  - fine-mapping
  - posterior inclusion probability
  - credible set
  - SuSiE
---

# Fine-mapping

---


**On this page**

[TOC]

---


## Introduction

Fine-mapping aims to identify the causal variant(s) within a locus for a disease, given the evidence of the significant association of the locus (or genomic region) in GWAS of a disease.

After identifying a significant association signal in GWAS, fine-mapping helps narrow down which specific variant(s) are likely to be causal, rather than just being in linkage disequilibrium (LD) with the true causal variant.

!!! info "What is fine-mapping?"
    Fine-mapping is a statistical approach used to identify the most likely causal variant(s) within a genomic region that shows significant association with a trait. It helps distinguish between:

    - **Causal variants**: Variants that directly affect the trait
    - **Tag variants**: Variants that are associated only because they are in LD with causal variants

Fine-mapping using individual-level data is usually performed by fitting the multiple linear regression model:

$$y = Xb + e$$

where:

- $y$ is the phenotype vector
- $X$ is the genotype matrix
- $b = (b_1, …, b_J)^T$ is a vector of genetic effects of variants
- $e$ is the error term

Fine-mapping using Bayesian methods aims to estimate the **PIP (posterior inclusion probability)**, which indicates the evidence for variant $j$ having a non-zero effect (i.e., being causal).

!!! info "PIP (Posterior Inclusion Probability)"
    PIP is the probability that a variant is causal, given the observed data. It is calculated by summing the **posterior probabilities** over all models that include variant $j$ as causal:

    $$ PIP_j := Pr(b_j \neq 0 | X, y) $$

    - PIP ranges from 0 to 1
    - Higher PIP values indicate stronger evidence that the variant is causal
    - Variants with PIP > 0.5 are often considered strong candidates for being causal

!!! info "Bayesian methods and Posterior probability"
    Bayesian fine-mapping uses Bayes' theorem to calculate the posterior probability of each model (configuration of causal variants):

    $$ Pr(M_m | O) = \frac{Pr(O | M_m) Pr(M_m)}{\sum_{i=1}^n Pr(O | M_i) Pr(M_i)} $$

    where:

    - $O$: Observed data (genotypes and phenotypes)
    - $M$: Models (the configurations of causal variants in the context of fine-mapping)
    - $Pr(M_m | O)$: **Posterior Probability** of model $m$ (probability that model $m$ is true given the data)
    - $Pr(O | M_m)$: **Likelihood** (the probability of observing the data given that model $m$ is true)
    - $Pr(M_m)$: **Prior** distribution of model $m$ (the prior probability that model $m$ is true)
    - $\sum_{i=1}^n Pr(O | M_i) Pr(M_i)$: **Evidence** (the probability of observing the data), namely $Pr(O)$

!!! info "Credible sets"
    A **credible set** is the minimum set of variants that contains all causal variants with probability $\alpha$. 

    Under the single-causal-variant-per-locus assumption, the credible set is calculated by:

    1. Ranking variants based on their posterior probabilities
    2. Summing these probabilities until the cumulative sum is $\geq \alpha$
    
    We usually report **95% credible sets** ($\alpha = 0.95$) for fine-mapping analysis, meaning there is a 95% probability that the true causal variant is included in the set.
    
    !!! tip "Interpreting credible sets"
        - Smaller credible sets indicate better fine-mapping resolution
        - If multiple causal variants exist, methods like SuSiE can identify multiple credible sets

!!! note "Commonly used tools for fine-mapping"
    
    **Methods assuming only one causal variant** in the locus:

    - **ABF** (Approximate Bayes Factor): Fast method for single causal variant fine-mapping
    
    **Methods assuming multiple causal variants** in the locus:

    - **SuSiE / SuSiE-RSS**: Sum of Single Effects model (works with individual-level data or summary statistics)
    - **CAVIAR, CAVIARBF, eCAVIAR**: Bayesian fine-mapping methods
    - **FINEMAP**: Bayesian fine-mapping using summary statistics
    
    **Methods assuming a small number of larger causal effects with many infinitesimal effects**:

    - **SuSiE-inf**: Extension of SuSiE for mixed effects
    - **FINEMAP-inf**: Extension of FINEMAP for mixed effects
    
    **Methods for cross-ancestry fine-mapping**:

    - **SUSIEX**: Extension of SuSiE for cross-ancestry analysis
    - **MESuSiE** (Multi-ancestry SuSiE): Uses GWAS summary statistics from multiple ancestries; models both shared and ancestry-specific causal signals; handles diverse LD patterns across ancestries; uses variational inference for scalable computation
    - **MultiSuSiE**: Extension of SuSiE to multiple ancestries that allows causal effect sizes to vary across populations; demonstrates improved power and resolution with lower computational cost in large multi-ancestry datasets
    
    For more information, check [here](https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/).

In this tutorial, we will introduce **SuSiE** as an example. SuSiE stands for "Sum of Single Effects" model.

---


### SuSiE model

The key idea behind SuSiE is to decompose the genetic effect vector as a sum of single effects:

$$b = \sum_{l=1}^L b_l $$

where:

- Each vector $b_l = (b_{l1}, …, b_{lJ})^T$ is a **single effect** vector (a vector with only one non-zero element)
- $L$ is the upper bound on the number of causal variants
- This model can be fitted using **Iterative Bayesian Stepwise Selection (IBSS)**

!!! info "Why 'Sum of Single Effects'?"
    SuSiE models the genetic effect as a sum of multiple single effects, where each single effect corresponds to one causal variant. This allows SuSiE to:

    - Identify multiple causal variants in a region
    - Account for LD between variants
    - Provide PIPs and credible sets for each causal variant

---


### SuSiE-RSS (Summary Statistics)

For fine-mapping with summary statistics using SuSiE (SuSiE-RSS), IBSS was modified (IBSS-ss) to take sufficient statistics as input. SuSiE-RSS approximates the sufficient statistics from summary statistics (effect sizes, standard errors, and LD matrix) to perform fine-mapping without requiring individual-level data. 

!!! quote "SuSiE and SuSiE-RSS references"
    For details of SuSiE and SuSiE-RSS, please check:
    
    - **SuSiE (individual-level data)**: Wang, G., Sarkar, A., Carbonetto, P., & Stephens, M. (2020). A simple new approach to variable selection in regression, with application to genetic fine mapping. *Journal of the Royal Statistical Society: Series B*, 82(5), 1273-1300.
    
    - **SuSiE-RSS (summary statistics)**: Zou, Y., Carbonetto, P., Wang, G., & Stephens, M. (2022). Fine-mapping from summary data with the "Sum of Single Effects" model. *PLoS Genetics*, 18(7), e1010299. [Link](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1010299)

---




## Preparation

!!! note "Required data and tools"

    - **Data** — frozen chapter 06 association archive distributed in `12_fine_mapping`. Extract the chapter 01 genotype ZIP in `01_Dataset` first.
    - **Outputs** — `sig_locus.tsv` and `sig_locus.snplist`, rebuilt by the script.
    - **Reference** — the chapter 01 panel, with BIM A1 matching the ALT allele in each ID.
    - **Software** — Python 3, PLINK 1.9, R and [susieR](https://stephenslab.github.io/susieR/).

!!! tip "Locus selection"
    Typically, you would:

    - Identify lead variants from GWAS (e.g., variants with $p < 5 \times 10^{-8}$)
    - Define a region around each lead variant (e.g., ±500 kb or ±1 Mb)
    - Extract summary statistics for all variants in that region

## Sample script

From `12_fine_mapping`, run the following after preparing the inputs above and installing susieR. The first command rebuilds the locus and exports genotype counts. The second computes signed LD and fits SuSiE-RSS.

```bash
bash calculate_ldr.sh && Rscript run_susie.R
```

### Rebuild the frozen example

Use the archived `1kgeas.B1.glm.firth.gz` in this folder, independent of new chapter 06 runs. The archive has 220,793 failed tests in 1,128,732 rows. The simulated causal variant `2:55620927:G:A` failed. Its absence limits causal interpretation, even with a compact credible set.

`prepare_locus.py` selects successful additive tests strictly within 500 kb of chr2:55,513,738. It aligns the 379 rows to the decompressed chapter 01 BIM file. Here the counted allele is BIM A1 (ALT). When the tested allele is REF, negate Z and log OR, invert OR and complement the allele frequency. SE and P stay unchanged. Keep the archived `Z_STAT` at its reported precision. [PLINK](https://www.cog-genomics.org/plink/2.0/formats#glm_logistic) reports a Wald Z here. Recomputing it from rounded OR and SE can introduce small differences. Do not derive Z from the P value of a different test.

## LD matrix calculation

```bash
cd 12_fine_mapping
bash calculate_ldr.sh
```

The script rebuilds the table and list, checks BIM order and alleles, and exports counted genotypes with PLINK 1.9. The R step verifies the ID and allele of every column, imputes missing dosages with column means and calculates signed correlations. This gives a common set of 504 panel samples for all pairs. Pairwise deletion can produce an indefinite matrix. The separate `sig_locus_mt_r2.ld` loses direction and is for visualization only.

The panel overlaps the simulated study but does not reproduce its QC, missingness or covariate adjustments. Prefer matched in-sample LD when possible and investigate LD–summary discrepancies before interpreting PIPs.
## Fine-mapping with summary statistics using SuSiE-R

---


### Installation

!!! example "Install SuSiE-R package"
    ```r
    # Install from CRAN
    install.packages("susieR")
    
    # Or install from GitHub for latest version
    # install.packages("devtools")
    # devtools::install_github("stephenslab/susieR")
    ```

---


### Running SuSiE-RSS

```bash
Rscript run_susie.R
```

This teaching fit uses `susie_rss(z = s$Z, R = R, n = median(s$N), L = 10, estimate_residual_variance = FALSE)`. A common N of 495 approximates 488–496 observations in a binary-trait analysis. The script refits at both extremes, reports the largest absolute PIP changes, checks convergence and writes `susie_pip.tsv`. This sensitivity check cannot resolve model or LD mismatch.

### Interpreting SuSiE results

A PIP summarizes inclusion under the fitted model and available variants. A credible set groups alternatives for a signal. Inspect purity and LD, and allow for no returned sets. The strongest tag need not be causal.

```r
# In R from 12_fine_mapping
source("run_susie.R")
plot(s$POS, fitted_rss$pip, xlab = "Position on chromosome 2", ylab = "PIP")
```

The [notebook](finemapping_susie.ipynb) runs these same steps from Python using local R and PLINK installations.

---

## Key terms

fine-mapping, posterior inclusion probability, credible set, SuSiE, SuSiE-RSS, linkage disequilibrium matrix

---

## References

---


### SuSiE method papers

- **SuSiE (individual-level data)**: Wang, G., Sarkar, A., Carbonetto, P., & Stephens, M. (2020). A simple new approach to variable selection in regression, with application to genetic fine mapping. *Journal of the Royal Statistical Society: Series B*, 82(5), 1273-1300. https://doi.org/10.1111/rssb.12388

- **SuSiE-RSS (summary statistics)**: Zou, Y., Carbonetto, P., Wang, G., & Stephens, M. (2022). Fine-mapping from summary data with the "Sum of Single Effects" model. *PLoS Genetics*, 18(7), e1010299. https://doi.org/10.1371/journal.pgen.1010299

---


### Fine-mapping reviews

- Schaid, D. J., Chen, W., & Larson, N. B. (2018). From genome-wide associations to candidate causal variants by statistical fine-mapping. *Nature Reviews Genetics*, 19(8), 491-504. https://doi.org/10.1038/s41576-018-0016-z

---


### Software and tools

- **PLINK**: Purcell, S., Neale, B., Todd-Brown, K., Thomas, L., Ferreira, M. A., Bender, D., ... & Sham, P. C. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. *The American Journal of Human Genetics*, 81(3), 559-575. https://doi.org/10.1086/519795

- **SuSiE-R documentation**: [https://stephenslab.github.io/susieR/](https://stephenslab.github.io/susieR/)

- **Fine-mapping tools catalog**: [https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/](https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/)

## Correction

- **2026-12-21 · A02** Aligned effects, odds, frequencies and signed LD to BIM A1.
- **2026-12-21 · A09** Counted failed fits and distinguished the archive from new analyses.
- **2026-12-21 · A16** Rebuilt one locus from the archived GWAS and checked marker order.
- **2026-12-21 · A17** Compared median and endpoint sample sizes in SuSiE-RSS.
- **2026-12-21 · R02, A02** Restored the runnable example and clarified the archived Wald statistic.
- **2026-12-21** Added spacing so Markdown renders the intended lists.
