---
module_id: 10_PRS_evaluation
type: hands_on
title: Polygenic risk scores evaluation
parent: 10_PRS
prerequisites: [10_PRS]
concepts:
  - polygenic risk score
  - AUC
  - R-squared
---

# Polygenic risk scores evaluation

---


**On this page**

[TOC]

---


## Regressions for evaluation of PRS

$$Phenotype \sim PRS_{phenotype} + Covariates$$

$$logit(P) \sim PRS_{phenotype} + Covariates$$

Covariates usually include sex, age and top 10 PCs.

---


## Evaluation

---


### ROC, AIC, AUC, and C-index

!!! info "ROC"
    ROC: **receiver operating characteristic curve** shows the performance of a classification model at all thresholds.

    - y axis: True Positive rate. ${{TP}\over{TP + FN}}$
    - x axis: False Positive rate. ${{FP}\over{FP + TN}}$

!!! info "AUC"
    AUC: area under the ROC Curve, a common measure for the performance of a classification model.

!!! info "AIC"
    Akaike Information Criterion (AIC): a measure for comparison of different statistical models.

    $$AIC = 2k - 2ln(\hat{L})$$

    - $k$ : number of estimated parameters
    - $\hat{L}$ : maximum value of the model likelihood function


!!! info  "C-index"
    **C-index**: Harrell’s C-index (concordance index), which is a metric to evaluate the predictive performance of models and is commonly used in survival analysis. It is a measure of the probability that the predicted scores $M_i$ and $M_j$ by a model of two randomly selected individuals $i$ and $j$, have the reverse relative order as their true event times $T_i, T_j$.

    $$ C = Pr (M_j > M_i | T_j < T_i) $$

    Interpretation: Individuals with higher scores should have higher risks of the disease events
    
    - Reference: Harrell, F. E., Califf, R. M., Pryor, D. B., Lee, K. L., & Rosati, R. A. (1982). Evaluating the yield of medical tests. Jama, 247(18), 2543-2546.

    - Reference: Longato, E., Vettoretti, M., & Di Camillo, B. (2020). A practical perspective on the concordance index for the evaluation and selection of prognostic time-to-event models. Journal of Biomedical Informatics, 108, 103496.

---


### R2 and pseudo-R2

!!! info "Coefficient of determination"
    $R^2$ : coefficient of determination, which measures the amount of variance explained by the regression model.
    
    In linear regression:

    $$ R^2 = 1 - {{RSS}\over{TSS}} $$

    - $RSS$ : sum of squares of residuals
    - $TSS$ : total sum of squares

!!! info "Pseudo-R2 (Nagelkerke)" 

    In logistic regression, 

    One of the most commonly used Pseudo-R2 for PRS analysis is Nagelkerke's $R^2$

    $$R^2_{Nagelkerke} = {{1 - ({{L_0}\over{L_M}})^{2/n}}\over{1 - L_0^{2/n}}}$$

    - $L_0$ : Likelihood of the null model
    - $L_M$ : Likelihood of the full model

---


### R2 on the liability scale (Lee)

!!! info "R2 on liability scale"

    $R^2$ on the liability scale for ascertained case-control studies
    
    $$ R^2_l = {{R_o^2 C}\over{1 + R_o^2 \theta C }} $$

    - $C$ and $\theta$ are correcting factors for ascertainment
    - $C = {{K(1-K)}\over{z^2}}{{K(1-K)}\over{P(1-P)}}$
    - $\theta = m {{P-K}\over{1-K}} ( m{{P-K}\over{1-K}} - t)$  

    - $K$ : population disease prevalence
    - $P$ : sample disease prevalence
    - $t$: the threshold on the normal distribution truncating the proportion of disease prevalence K
    - $m = z / K$ : mean liability for cases
    - $z = f(t)$ : the value of probability density function of standard normal distribution at t 
    
    Reference : Lee, S. H., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2012). A better coefficient of determination for genetic profile analysis. Genetic epidemiology, 36(3), 214-224.

    Use the observed linear-model $R^2$ on a binary outcome for this transformation. Logistic pseudo-$R^2$ has a different definition.
    
    ```R
    liability_r2 <- function(y, g, K) {
      stopifnot(length(y) == length(g), length(K) == 1, K > 0, K < 1,
                all(is.finite(g)), all(y %in% 0:1), length(unique(g)) > 1)
      P <- mean(y)
      stopifnot(P > 0, P < 1)
      t <- qnorm(K, lower.tail = FALSE)
      z <- dnorm(t)
      a <- (z / K) * (P - K) / (1 - K)
      theta <- a * (a - t)
      C <- (K * (1 - K) / z)^2 / (P * (1 - P))
      observed <- summary(lm(y ~ g))$r.squared
      observed * C / (1 + observed * theta * C)
    }
    liability_r2(c(0, 1, 0, 1), c(-1, 0, 0.5, 2), K = 0.4)
    ```

---


## Bootstrap Confidence Interval Methods for R2

Bootstrap is a commonly used resampling method to generate a sampling distribution from the known sample dataset. It repeatedly takes random samples with replacement from the known sample dataset.

Steps:

- Sample with replacement B times. (B should be large.)
- Estimate the parameter using the bootstrap sample. 
- Obtain the approximate distribution of the parameter.

The percentile bootstrap interval is then defined as the interval between $100 \times \alpha /2$ and $100 \times (1 - \alpha /2)$ percentiles of the parameters estimated by bootstrapping. We can use this method to estimate the  bootstrap interval for $R^2$.

---

## Key terms

polygenic risk score, AUC, R-squared, Nagelkerke R2, C-index, ROC, calibration, liability scale

---

## References

- **R2 on liability scale**: Lee, S. H., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2012). A better coefficient of determination for genetic profile analysis. Genetic epidemiology, 36(3), 214-224.
- **C-index 1**: Harrell, F. E., Califf, R. M., Pryor, D. B., Lee, K. L., & Rosati, R. A. (1982). Evaluating the yield of medical tests. Jama, 247(18), 2543-2546.
- **C-index 2**: Longato, E., Vettoretti, M., & Di Camillo, B. (2020). A practical perspective on the concordance index for the evaluation and selection of prognostic time-to-event models. Journal of Biomedical Informatics, 108, 103496.

## Correction

- **2026-12-21 · A44** Implemented liability conversion from observed linear R squared.
