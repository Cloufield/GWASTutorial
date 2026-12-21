# Linear Mixed Models in GWAS

---


**On this page**

[TOC]

---


## Introduction

Linear Mixed Models (LMM) are a powerful statistical framework used in genome-wide association studies (GWAS) to account for population structure, cryptic relatedness, and other sources of confounding that can lead to spurious associations.

Unlike standard linear regression models that assume independence between individuals, LMMs incorporate both **fixed effects** (the genetic variant being tested) and **random effects** (modeling genetic relatedness through a kinship or genetic relationship matrix). This allows LMMs to properly control for population stratification and relatedness, which are common sources of false positives in GWAS.

!!! info "Why use LMM in GWAS?"
    - **Population structure**: Different ancestral backgrounds can create spurious associations
    - **Cryptic relatedness**: Unrecognized familial relationships can inflate test statistics
    - **Family studies**: Explicitly accounts for known family structures
    - **Improved power**: More accurate association testing by properly modeling covariance structure

The general LMM framework for GWAS can be written as:

$$ y=X\alpha+g\beta+Wu+\epsilon,\qquad
u\sim N(0,I_M\sigma_g^2/M),\quad \epsilon\sim N(0,I_n\sigma_e^2). $$

Here $X$ contains the intercept and covariates, $g$ is the tested dosage and $W$ contains $M$ standardized background markers in $n$ individuals. With independent random terms, $Wu$ has covariance $(WW^\top/M)\sigma_g^2$. Relatedness can invalidate naive standard errors even with unbiased coefficients. A mixed model addresses covariance but does not remove every source of confounding.

---


## Key terms

Linear mixed model (LMM), fixed effect, random effect, kinship matrix, genetic relationship matrix (GRM), population stratification, cryptic relatedness, variance component, GWAS

## Correction

- **2026-12-21 · A30** Scaled marker variance by marker count and separated fixed effects.
- **2026-12-21 · A49** Separated residual dependence from confounding.
