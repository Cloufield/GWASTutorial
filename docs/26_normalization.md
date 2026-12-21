# Phenotype normalization

Phenotype normalization is a critical preprocessing step in GWAS to ensure valid statistical inference, numerical stability, and comparability across cohorts.

**On this page**

[TOC]

---

## Raw measures

**Definition**

The phenotype is analyzed in its original measurement scale:

$$
Y_i = \text{observed phenotype for individual } i
$$

**When appropriate**

- Binary traits (case–control)
- Approximately normally distributed quantitative traits

**Pros**

- Preserves biological units and interpretability

**Cons**

- Sensitive to skewness and outliers

---

## Residual (covariate and medication adjusted)

**Definition**

The phenotype is adjusted for covariates and medication effects using regression:

$$Y_i = \alpha + \mathbf{C}_i^\top \gamma + \mathbf{M}_i^\top \delta + \varepsilon_i$$

$$
Y_i^{\text{resid}} = \hat{\varepsilon}_i
$$

where  

- $\mathbf{C}_i$: age, sex, PCs, batch, center  
- $\mathbf{M}_i$: medication indicators, dosage, or drug class  

**Medication adjustment strategies**

- Indicator-based covariate (most common)
- Dosage or drug-class covariates
- If medication alters the measured trait, justify any correction using the measurement process. Conditioning on treatment or excluding treated people can induce selection bias.

Residualization can remove modeled variation. For a linear model, equivalence to joint adjustment requires projecting both outcome and genotype off the same covariates on identical samples, with appropriate residual degrees of freedom. Adjusting only the phenotype can change estimates and power.

---

## Z score

**Definition**

Standardization to zero mean and unit variance:

$$
Z_i = \frac{Y_i - \mu_Y}{\sigma_Y}
\quad \text{or} \quad
Z_i = \frac{Y_i^{\text{resid}} - \mu_{\text{resid}}}{\sigma_{\text{resid}}}
$$

**Pros**

- Comparable effect sizes across cohorts
- Stable regression behavior

**Cons**

- Does not correct skewness
- Sensitive to outliers

---

## Rank-based inverse normal transformation (INT)

**Definition**

Rank inverse normal transformation maps ranks to normal quantiles. Use average ranks for ties and document the plotting-position convention.

$$
Y_i^{\text{INT}} = \Phi^{-1}\left( \frac{r_i - c}{n + 1 - 2c} \right)
$$

where  

- $r_i$: rank of individual $i$  
- $c = 3/8$ (Blom's transformation, commonly used; $c = 0.5$ is also used in Rankit transformation)

The transformation reduces the influence of extremes but changes the scale. Ties remain, and approximately normal marginal ranks do not guarantee normal conditional errors, equal variances or calibrated tests.

---

## Choosing a workflow

Use a binary-outcome model for binary traits. For quantitative traits compare a covariate-adjusted model on the original scale with an explicitly specified transformation. Transforming residuals may reintroduce covariate associations, so include covariates in the final model and assess calibration, power and robustness to medication handling.

---


## References

- Beasley, T. M., Erickson, S., & Allison, D. B. (2009). Rank-based inverse normal transformations are increasingly used, but are they merited? *Behavior Genetics*, 39(5), 580-595. https://doi.org/10.1007/s10519-009-9281-0 https://pubmed.ncbi.nlm.nih.gov/19526352/

## Correction

- **2026-12-21 · A25** Qualified residualization and rank normalization assumptions.
- **2026-12-21** Added spacing so Markdown renders the intended lists.
