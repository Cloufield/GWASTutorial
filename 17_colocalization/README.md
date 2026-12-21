---
module_id: 17_colocalization
type: hands_on
title: Colocalization
prerequisites: [06_Association_tests]
tools: [coloc]
concepts:
  - colocalization
  - posterior probability
  - linkage disequilibrium
---

# Colocalization

Colocalization analysis aims to determine whether two traits share the same causal variant(s) in a genomic region. This is particularly useful for understanding the relationship between molecular traits (e.g., gene expression, protein levels) and complex diseases.

---

**On this page**

[TOC]

---

## Preparation

!!! note "Required data and tools"

    - **Software: R** with **`coloc`** (and companion packages for SuSiE-/COJO-based extensions linked below).
    - **Data** — two regional datasets with harmonized SNP identifiers and effect alleles. Include dense shared coverage, even weak associations.
    - **LD** — required for the SuSiE extension. Basic `coloc.abf` can use marginal effects without LD.

---

## Coloc assuming a single causal variant

[`Coloc`](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1004383) uses the assumption of 0 or 1 causal variant in each trait, and tests for whether they share the same causal variant.

!!! note "Colocalization vs. Fine-mapping"
    Fine-mapping localizes a signal within a trait. Colocalization compares support for shared versus distinct signals across traits. A shared signal alone cannot establish mediation.

---


### Datasets used

* With estimates, supply aligned `snp`, `beta` and `varbeta = SE^2` plus `type` (`"cc"` or `"quant"`). For quantitative outcomes supply `sdY` or the MAF and N needed to estimate it. The P-value approximation needs P, MAF, N and, for case-control data, sample case fraction `s`.
* For `coloc.susie`, fine-map each trait with its own sample size and matched signed LD. Check row and column names, allele orientation and SNP order before comparing signals. Vary the prior for sharing in sensitivity analyses.

---


### Result interpretation

Basically, five configurations are calculated:

```
## PP.H0.abf PP.H1.abf PP.H2.abf PP.H3.abf PP.H4.abf 
##  1.73e-08  7.16e-07  2.61e-05  8.20e-05  1.00e+00 
## [1] "PP abf for shared variant: 100%"
```

- **$H_0$**: neither trait has a genetic association in the region
- **$H_1$**: only trait 1 has a genetic association in the region
- **$H_2$**: only trait 2 has a genetic association in the region
- **$H_3$**: both traits are associated, but with different causal variants
- **$H_4$**: both traits are associated and share a single causal variant

`PP.H4.abf` is the posterior probability of one shared causal variant conditional on the model, region, data and priors. Validate each input with `coloc::check_dataset`. The displayed 100% is rounded.

Then based on `H4` being true, a 95% credible set could be constructed (as a shared causal variant does not necessarily mean a specific variant).

!!! example "Constructing a 95% credible set"
    ```R
    o <- order(my.res$results$SNP.PP.H4,decreasing=TRUE)
    cs <- cumsum(my.res$results$SNP.PP.H4[o])
    w <- which(cs > 0.95)[1]
    my.res$results[o,][1:w,]$snp
    ```

---


## Coloc assuming multiple causal variants or multiple signals

When the single-causal variant assumption is violated, several ways could be used to relieve it.

1. **Assuming multiple causal variants** in [SuSiE-Coloc pipeline](https://chr1swallace.github.io/coloc/articles/a06_SuSiE.html).
   In this pipeline, putative causal variants are fine-mapped, then each signal is passed to the coloc engine.
   
2. **Conditioning analysis** using [GCTA-COJO-Coloc pipeline](https://www.biorxiv.org/content/10.1101/2022.08.08.503158v1.abstract).
   In this pipeline, signals are segregated, then passed to the coloc engine.

---


## Other pipelines

Many other strategies and pipelines are available for colocalization and prioritize the variants/genes/traits. For example:

* [HyPrColoc](https://www.nature.com/articles/s41467-020-20885-8): Hypothesis prioritization for colocalization analysis
* [OpenTargets](https://www.nature.com/articles/s41588-021-00945-5): Systematic integration of genomic data for target identification

---

## Key terms

colocalization, COLOC, posterior probability, credible set, SuSiE-Coloc, pleiotropy, eQTL, linkage disequilibrium

---

## References

- [Coloc: a package for colocalisation analyses](https://chr1swallace.github.io/coloc/articles/a01_intro.html)
- Giambartolomei, C., Vukcevic, D., Schadt, E. E., Franke, L., Hingorani, A. D., Wallace, C., & Plagnol, V. (2014). Bayesian test for colocalisation between pairs of genetic association studies using summary statistics. *PLoS genetics*, 10(5), e1004383.

## Correction

- **2026-12-21 · A22** Separated coloc.abf and multi-signal LD requirements.
