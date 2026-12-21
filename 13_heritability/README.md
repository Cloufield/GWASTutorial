---
module_id: 13_heritability
type: concept
title: Heritability Concepts
prerequisites: []
related_modules: [08_LDSC, 14_gcta_greml]
concepts:
  - heritability
  - SNP heritability
  - liability threshold model
  - missing heritability
---

# Heritability

Heritability is a term used in genetics to describe how much phenotypic variation can be explained by genetic variation.

For a specified population and environment, start with $P=G+E$. Include gene–environment interactions explicitly if required.

$$
\mathrm{Var}(P)=\mathrm{Var}(G)+\mathrm{Var}(E)+2\mathrm{Cov}(G,E)
$$

Only when the covariance vanishes can the two variances simply be added.

**On this page**

[TOC]

---


## Broad-sense Heritability

The **broad-sense heritability** $H^2_{broad-sense}$ is mathematically defined as :

$$
H^2_{broad-sense} = {Var(G)\over{Var(P)}}
$$

---



## Narrow-sense Heritability

Genetic variance can be partitioned into orthogonal additive, dominance and interaction components under the assumed population model. Recessive inheritance can contribute to both additive and dominance variance.

Narrow-sense heritability is defined as: 

$$
h^2_{narrow-sense} = {Var(A)\over{Var(P)}}
$$

---


## SNP Heritability

**SNP heritability** is the proportion of phenotypic variance captured by the specified marker set and model in a given population. It depends on LD, allele frequencies and the phenotype scale.

Common methods to estimate SNP heritability include:

- GCTA-GREML  (based on Genome-based  Restricted  Maximum  Likelihood)
- LDSC (based on LD score regression)

---



## Missing heritability 

**Missing heritability** refers to the gap between the heritability estimated from family and twin studies (narrow-sense heritability $h^2$) and the proportion of phenotypic variance explained by GWAS-identified variants (SNP heritability $h^2_{SNP}$).

For many complex traits, GWAS-identified variants explain only a fraction of the total heritability estimated from family studies. This discrepancy is known as the "missing heritability" problem. Potential explanations include:

- **Rare variants**: Variants with low minor allele frequency that are not well captured by standard GWAS arrays
- **Structural variants**: Large insertions, deletions, and other structural variants not well tagged by SNPs
- **Epistasis**: Gene-gene interactions that are difficult to detect in standard GWAS
- **Incomplete LD**: Some causal variants may not be in strong linkage disequilibrium with genotyped SNPs
- **Inflation of heritability estimates**: Family-based estimates may be inflated by shared environmental factors

---


## Liability and Threshold model

The **liability threshold model** is a conceptual framework used to model binary traits (e.g., disease status) by assuming an underlying continuous **liability** distribution. 

In this model:

- **Liability** is an unobserved continuous variable that represents an individual's genetic and environmental predisposition to develop a disease
- The liability distribution is typically assumed to follow a normal distribution in the population
- A **threshold** value determines disease status: individuals with liability above the threshold manifest the disease (cases), while those below remain unaffected (controls)
- The threshold is determined by the population disease prevalence

This model allows us to translate heritability estimates from the observed binary scale (0/1) to a more interpretable continuous liability scale, which is important for comparing heritability estimates across traits with different prevalences.

<img width="1004" alt="image" src="https://user-images.githubusercontent.com/40289485/211184406-be57ac1b-8074-4098-bdff-2eb55dd91b30.png">

---


## Observed-scale heritability and liability-scaled heritability

Issue for binary traits : 

!!! quote "The scale issue for binary traits"
    
    - For quantitative traits the scale of measurement is the same as the scale on which heritability is expressed. 
    - For disease traits, the phenotypes (case-control status) are measured on the 0–1 scale, but heritability is most interpretable on a scale of liability.
    - Reference: Lee, S. H., Wray, N. R., Goddard, M. E., & Visscher, P. M. (2011). Estimating missing heritability for disease from genome-wide association studies. The American Journal of Human Genetics, 88(3), 294-305.

Conversion formula (Equation 23 from Lee. 2011):

$$
h^2_{liability-scale} = h^2_{observed-scale} * {{K(1-K)}\over{Z^2}} *  {{K(1-K)}\over{P(1-P)}}
$$

- $K$ : Population disease prevalence.
- $P$ : Sample disease prevalence.
- $Z$ : The height of the standard normal probability density function at threshold T. `scipy.stats.norm.pdf(T, loc=0, scale=1)`.
- $T$ : The threshold. `scipy.stats.norm.ppf(1 - K, loc=0, scale=1)` or `scipy.stats.norm.isf(K)`.

---

### Optional RA example

In `13_heritability/` run `bash download.sh`, or `bash download.sh --offline` with the [shared cache](../docs/datasets.md#gwas-summary-statistics). The script prepares `GCST90018690.RA.tsv.gz` from [GCST90018690](https://www.ebi.ac.uk/gwas/studies/GCST90018690). The study includes 5,348 cases and 173,268 controls (N = 178,616). Use their case fraction for sample ascertainment and an external estimate for population prevalence.

Prepare the [LDSC resources](../08_LDSC/#download-reference-files) and set `export PREP_PYTHON="$(command -v python3)"` before activating the LDSC environment. Run `bash 0_munge.sh && bash 1_ldsc_h2.sh`. Both scripts look in `~/tools/ldsc/` first and then search `PATH`. The helper excludes chromosome 6 positions strictly between 25 and 34 Mb from the matched HapMap3 subset.

## Key terms

heritability, broad-sense heritability, narrow-sense heritability, SNP heritability, missing heritability, liability-scale heritability, observed-scale heritability

---

## References

- (Blog by Neale Lab) http://www.nealelab.is/blog/2017/9/13/heritability-101-what-is-heritability
- Manolio, T. A., Collins, F. S., Cox, N. J., Goldstein, D. B., Hindorff, L. A., Hunter, D. J., ... & Visscher, P. M. (2009). Finding the missing heritability of complex diseases. Nature, 461(7265), 747-753.
- Visscher, P. M., Hill, W. G., & Wray, N. R. (2008). Heritability in the genomics era—concepts and misconceptions. Nature reviews genetics, 9(4), 255-266.
- Yang, J., Zeng, J., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2017). Concepts, estimation and interpretation of SNP-based heritability. Nature genetics, 49(9), 1304-1310.
- Witte, J. S., Visscher, P. M., & Wray, N. R. (2014). The contribution of genetic variants to disease depends on the ruler. Nature Reviews Genetics, 15(11), 765-776.

## Correction

- **2026-12-21 · A45** Restored the covariance term and defined the variance components.
- **2026-12-21** Added spacing so Markdown renders the intended lists.
- **2026-12-21** Documented the RA input and HLA filter.
- **2026-12-21** Separated the outline from the sentence above it.
- **2026-12-21** Updated the RA accession, study size and case fraction for the Catalog release.
- **2026-12-21** Used the same LDSC installation as chapter 08.
- **2026-12-21** Linked the shared data reference for this analysis.
