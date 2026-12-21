---
module_id: 10_PRS_evaluation
type: hands_on
title: PRS 评估
parent: 10_PRS
prerequisites: [10_PRS]
concepts:
  - polygenic risk score
  - AUC
  - R-squared
---

# 多基因风险评分评估 {#polygenic-risk-scores-evaluation}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../PRS_evaluation/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 评估多基因风险评分（polygenic risk score，PRS）的回归模型 {#regressions-for-evaluation-of-prs}

$$Phenotype \sim PRS_{phenotype} + Covariates$$

$$logit(P) \sim PRS_{phenotype} + Covariates$$

协变量通常包括性别、年龄和前 10 个主成分。

---


## 评估 {#evaluation}

---


### ROC、AIC、AUC 和 C 指数 {#roc-aic-auc-and-c-index}

!!! info "ROC"
    ROC 即**受试者工作特征曲线（receiver operating characteristic curve）**，展示分类模型在各种阈值下的表现。

    - 纵轴为真阳性率。${{TP}\over{TP + FN}}$
    - 横轴为假阳性率。${{FP}\over{FP + TN}}$

!!! info "AUC"
    AUC 为 ROC 曲线下面积，是评估分类模型表现的常用指标。

!!! info "AIC"
    赤池信息准则（Akaike Information Criterion，AIC）用于比较不同统计模型。

    $$AIC = 2k - 2ln(\hat{L})$$

    - $k$ 为估计参数个数。
    - $\hat{L}$ 为模型似然函数的最大值。


!!! info  "C 指数"
    **C 指数**即 Harrell 一致性指数（concordance index），用于评估模型预测表现，常见于生存分析。随机抽取个体 $i$ 和 $j$，模型的预测评分分别为 $M_i$ 和 $M_j$。该指标衡量两人评分的相对排序与其真实事件时间 $T_i, T_j$ 的排序相反的概率。

    $$ C = Pr (M_j > M_i | T_j < T_i) $$

    解读时应注意，评分越高者发生疾病事件的风险应越高。

    - 参考文献：Harrell, F. E., Califf, R. M., Pryor, D. B., Lee, K. L., & Rosati, R. A. (1982). Evaluating the yield of medical tests. Jama, 247(18), 2543-2546.

    - 参考文献：Longato, E., Vettoretti, M., & Di Camillo, B. (2020). A practical perspective on the concordance index for the evaluation and selection of prognostic time-to-event models. Journal of Biomedical Informatics, 108, 103496.

---


### R² 和伪 R² {#r2-and-pseudo-r2}

!!! info "决定系数"
    $R^2$ 为决定系数，衡量回归模型能解释的方差比例。

    在线性回归中，

    $$ R^2 = 1 - {{RSS}\over{TSS}} $$

    - $RSS$ 为残差平方和。
    - $TSS$ 为总平方和。

!!! info "伪 R²（Nagelkerke）"

    在逻辑回归中，

    PRS 分析最常用的伪 R² 之一是 Nagelkerke $R^2$。

    $$R^2_{Nagelkerke} = {{1 - ({{L_0}\over{L_M}})^{2/n}}\over{1 - L_0^{2/n}}}$$

    - $L_0$ 为零模型的似然。
    - $L_M$ 为完整模型的似然。

---


### 易感性尺度上的 R²（Lee） {#r2-on-the-liability-scale-lee}

!!! info "易感性尺度上的 R²"

    经选择抽样的病例对照研究中，易感性尺度的 $R^2$ 如下。

    $$ R^2_l = {{R_o^2 C}\over{1 + R_o^2 \theta C }} $$

    - $C$ 和 $\theta$ 为校正选择抽样的因子。
    - $C = {{K(1-K)}\over{z^2}}{{K(1-K)}\over{P(1-P)}}$
    - $\theta = m {{P-K}\over{1-K}} ( m{{P-K}\over{1-K}} - t)$  

    - $K$ 为人群患病率。
    - $P$ 为样本中的病例比例。
    - $t$ 为正态分布上划分出患病比例 K 的阈值。
    - $m = z / K$ 为病例的平均易感性。
    - $z = f(t)$ 为标准正态分布概率密度函数在 t 处的值。

    参考文献：Lee, S. H., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2012). A better coefficient of determination for genetic profile analysis. Genetic epidemiology, 36(3), 214-224.

    此转换使用对二分类结局拟合线性模型得到的观测尺度 $R^2$。逻辑回归的伪 $R^2$ 定义不同。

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


## 用自助法构建 R² 的置信区间 {#bootstrap-confidence-interval-methods-for-r2}

自助法（bootstrap）是一种常用的重抽样方法。它从已知样本中反复进行有放回随机抽样，以生成抽样分布。

步骤如下。

- 有放回抽样 B 次，B 应足够大。
- 用每个自助样本估计参数。
- 得到参数估计量的近似分布。

百分位自助区间定义为自助法所得参数估计值的第 $100 \times \alpha /2$ 百分位数与第 $100 \times (1 - \alpha /2)$ 百分位数之间的区间。可用这种方法估计 $R^2$ 的自助区间。

---

## 关键术语 {#key-terms}

多基因风险评分、AUC、决定系数、Nagelkerke R²、C 指数、ROC、校准度、易感性尺度

---

## 参考文献 {#references}

- **R2 on liability scale**: Lee, S. H., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2012). A better coefficient of determination for genetic profile analysis. Genetic epidemiology, 36(3), 214-224.
- **C-index 1**: Harrell, F. E., Califf, R. M., Pryor, D. B., Lee, K. L., & Rosati, R. A. (1982). Evaluating the yield of medical tests. Jama, 247(18), 2543-2546.
- **C-index 2**: Longato, E., Vettoretti, M., & Di Camillo, B. (2020). A practical perspective on the concordance index for the evaluation and selection of prognostic time-to-event models. Journal of Biomedical Informatics, 108, 103496.

## 更正记录 {#correction}

- **2026-12-21 · A44** 实现从观测尺度的线性回归 R² 到易感性尺度的转换。
