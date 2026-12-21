# 赢家诅咒 {#winners-curse}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../15_winners_curse/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---

**本页目录**

[TOC]

## 简介 {#introduction}

赢家诅咒（winner's curse）指在遗传关联研究中，由于设定阈值或进行筛选，遗传效应大小被系统性高估的现象。

根据显著性阈值（例如 $p < 5 \times 10^{-8}$）筛选变异时，入选变异的观测效应量往往比真实值大。原因是我们只考虑了通过显著性阈值的变异，而这些变异更有可能因随机抽样波动而表现出大于真实值的效应。

!!! info "拍卖中的赢家诅咒"
    这个术语起初用于描述拍卖中的一种现象。即使所有出价都无偏（拍卖品对各竞拍者价值相同），中标价也很可能高估物品的内在价值。GWAS 的阈值筛选过程与拍卖相似，最显著变异就像中标的报价。
    ![拍卖中的赢家诅咒](https://user-images.githubusercontent.com/40289485/219857681-e500620f-da3f-49ce-82d4-eb6191e17c7b.png)

    参考文献

    - Bazerman, M. H., & Samuelson, W. F. (1983). I won the auction but don't want the prize. Journal of conflict resolution, 27(4), 618-634.
    - Göring, H. H., Terwilliger, J. D., & Blangero, J. (2001). Large upward bias in estimation of locus-specific effects from genomewide scans. The American Journal of Human Genetics, 69(6), 1357-1369.

!!! note "为什么需要关注赢家诅咒？"

    - **效应量估计**：偏大的效应量可能误导后续分析，例如多基因风险评分（PRS）或孟德尔随机化。
    - **重复验证研究**：高估效应可能导致在独立队列中验证失败。
    - **生物学解读**：要理解遗传关联的真实强度，准确估计效应量至关重要。
    - **功效计算**：有偏的效应估计会影响后续研究的统计功效计算。

---


## 数学框架 {#mathematical-framework}

---


### 渐近分布（无条件） {#asymptotic-distribution-unconditional}

筛选前，$\beta_{Observed}$ 的无条件渐近分布为

$$\beta_{Observed} \sim N(\beta_{True},\sigma^2)$$

!!! info "$\beta_{Observed}$ 的分布示例"
    ![观测效应量分布示例](https://user-images.githubusercontent.com/40289485/219680828-2300b866-b64f-4141-b63c-d21f7826db87.png)

其中，

- $\beta_{True}$ 为真实（无偏）效应量。
- $\sigma$ 为效应估计值的标准误。
- $c$ 为对应显著性阈值的 Z 分数临界值（例如 $p = 5 \times 10^{-8}$ 对应 $c = 5.45$）。

等价地，

$${{\beta_{Observed} - \beta_{True}}\over{\sigma}} \sim N(0,1)$$

!!! info "${{\beta_{Observed} - \beta_{True}}\over{\sigma}}$ 的分布示例"
    ![标准化效应估计误差的分布示例](https://user-images.githubusercontent.com/40289485/219680536-eb20ae9c-2220-450a-95b1-9b4b6a7c91ce.png)

---


### 给定入选条件的分布（双侧截断正态分布） {#selection-conditional-distribution-two-sided-truncated-normal}

以入选（即变异通过显著性阈值）为条件时，$\beta_{Observed}$ 的分布变为**双侧截断正态分布**，也称给定入选条件的正态分布。它由两侧尾部混合而成，上尾对应正效应，下尾对应负效应。

已知变异入选（即 $|\beta_{Observed}/\sigma| \geq c$）时，$\beta_{Observed}$ 的条件分布为

$$f(x|\text{selected}, \beta_{True}) ={{1}\over{\sigma}} {{\phi({{{x - \beta_{True}}\over{\sigma}}})} \over {\Phi({{{\beta_{True}}\over{\sigma}}-c}) + \Phi({{{-\beta_{True}}\over{\sigma}}-c})}}$$

其适用范围为

$$|{{x}\over{\sigma}}|\geq c$$

其中，

- $\phi(x)$ 为标准正态密度函数。
- $\Phi(x)$ 为标准正态累积分布函数。
- 分母 $\Phi({{{\beta_{True}}\over{\sigma}}-c}) + \Phi({{{-\beta_{True}}\over{\sigma}}-c})$ 表示入选概率，即两侧尾部概率之和。

---


### 预期偏倚 {#expected-bias}

根据给定入选条件的分布，可按下式近似计算入选变异的效应量期望（即 $E[\beta_{Observed} | \text{selected}, \beta_{True}]$）。

$$ E(\beta_{Observed}; \beta_{True}) = \beta_{True} + \sigma {{\phi({{{\beta_{True}}\over{\sigma}}-c}) - \phi({{{-\beta_{True}}\over{\sigma}}-c})} \over {\Phi({{{\beta_{True}}\over{\sigma}}-c}) + \Phi({{{-\beta_{True}}\over{\sigma}}-c})}}$$

主要观察结果

- $\beta_{Observed}$ 在效应为正时偏高，在效应为负时偏低。
- 偏倚取决于 $\beta_{True}$、标准误 $\sigma$ 和筛选阈值 $c$。
- 相对于真实效应量，标准误越大，偏倚也越大。

!!! tip "公式推导"
    推导见以下论文的附录 A。Ghosh, A., Zou, F., & Wright, F. A. (2008). Estimating odds ratios in genome scans: an approximate conditional likelihood approach. The American Journal of Human Genetics, 82(5), 1064-1074.

---


## 校正赢家诅咒 {#winners-curse-correction}

!!! warning "注意：只对入选变异进行校正"
    **本校正仅适用于入选的变异，即满足显著性阈值的变异。**

    校正使用给定入选条件的分布（双侧截断正态分布），仅适用于经显著性阈值筛选后入选的变异。没有筛选就没有条件化或截断，此时应使用无条件分布 $N(\beta_{True}, \sigma^2)$。对未入选的变异应用该校正在数学上不正确，且可能引入偏倚。

要校正赢家诅咒，需要在变异入选的条件下，根据观测值 $\beta_{Observed}$ 和标准误 $\sigma$ 求解 $\beta_{True}$，即找到满足下式的 $\beta_{True}$。

$$E[\beta_{Observed} | \text{selected}, \beta_{True}] = \beta_{Observed}$$

其中期望按给定入选条件的分布计算。这需要求解非线性方程，通常使用数值方法。

---


### Python 实现 {#implementation-in-python}

!!! example "用 Python 实现赢家诅咒校正函数"
    ```python
    import scipy.stats as sp
    import scipy.optimize
    import numpy as np
    
    def wc_correct(beta, se, sig_level=5e-8):
        """Correct selected two-sided Wald statistics, broadcasting scalar SE."""
        b, s = np.broadcast_arrays(np.asarray(beta, float), np.asarray(se, float))
        if not 0 < sig_level < 1 or not np.all(np.isfinite(b) & np.isfinite(s) & (s > 0)):
            raise ValueError("Check alpha, beta and SE")
        c = sp.norm.isf(sig_level / 2)
        if np.any(np.abs(b / s) <= c):
            raise ValueError("Only apply to variants passing the selection threshold")

        def solve(obs, sd):
            def residual(x):
                z = x / sd
                diff = sp.norm.pdf(z - c) - sp.norm.pdf(-z - c)
                prob = sp.norm.cdf(z - c) + sp.norm.cdf(-z - c)
                return x + sd * diff / prob - obs
            return scipy.optimize.brentq(residual, -abs(obs), abs(obs))

        result = np.vectorize(solve, otypes=[float])(b, s)
        return result.item() if result.ndim == 0 else result
    
    # Example usage
    beta_obs = 0.15
    se = 0.02
    beta_corrected = wc_correct(beta_obs, se)
    
    print(f"Observed effect: {beta_obs:.4f}")
    print(f"Corrected effect: {beta_corrected:.4f}")
    print(f"Bias: {beta_obs - beta_corrected:.4f}")
    ```

---


### R 实现 {#implementation-in-r}

!!! example "用 R 实现赢家诅咒校正函数"
    ```r
    WC_correction <- function(BETA,        # Effect size (vector)
                              SE,          # Standard Error (vector)
                              alpha=5e-8){ # Significance threshold
    
      # Calculate z-score cutpoint
      Q <- qchisq(alpha, df=1, lower.tail=FALSE)
      c <- sqrt(Q)
      stopifnot(length(BETA) == length(SE), length(SE) > 0,
                all(is.finite(BETA)), all(is.finite(SE)), all(SE > 0),
                alpha > 0, alpha < 1, all(abs(BETA / SE) > c))
      # Bias function
      bias <- function(betaTrue, betaObs, se){
        z <- betaTrue / se
        num <- dnorm(z - c) - dnorm(-z - c)
        den <- pnorm(z - c) + pnorm(-z - c)
        return(betaObs - betaTrue - se * num / den)
      }
      
      # Solve for true beta
      solveBetaTrue <- function(betaObs, se){
        result <- uniroot(
          f = function(b) bias(b, betaObs, se),
          lower = -abs(betaObs),
          upper = abs(betaObs)
        )
        return(result$root)
      }
      
      # Apply correction to all variants
      BETA_corrected <- sapply(
        seq_along(BETA),
        function(i) solveBetaTrue(BETA[i], SE[i])
      )
      
      return(BETA_corrected)
    }
    
    # Example usage
    beta_obs <- 0.15
    se <- 0.02
    beta_corrected <- WC_correction(beta_obs, se)
    
    cat("Observed effect:", beta_obs, "\n")
    cat("Corrected effect:", beta_corrected, "\n")
    cat("Bias:", beta_obs - beta_corrected, "\n")
    ```

---


### 将校正应用于 GWAS 汇总统计量 {#applying-correction-to-gwas-summary-statistics}

!!! example "校正 GWAS 汇总统计量中的多个变异"
    ```python
    import pandas as pd
    
    # Load GWAS summary statistics
    sumstats = pd.read_csv("gwas_results.tsv", sep="\t")
    
    # IMPORTANT: Filter for significant variants BEFORE applying correction
    # The correction uses the selection-conditional distribution, which only
    # applies to variants that passed the significance threshold
    significant = sumstats[sumstats["P"] < 5e-8].copy()
    
    # Apply winner's curse correction (only to selected variants)
    significant["BETA_corrected"] = wc_correct(
        significant["BETA"].values,
        significant["SE"].values,
        sig_level=5e-8
    )
    
    # Calculate the bias
    significant["Bias"] = significant["BETA"] - significant["BETA_corrected"]
    
    # Display results
    print(significant[["SNP", "BETA", "BETA_corrected", "Bias", "SE", "P"]].head())
    ```

!!! tip "何时校正赢家诅咒"
    - **重复验证研究之前**：校正效应量，为功效计算提供更准确的估计。
    - **构建 PRS 之前**：使用校正后的效应量提高多基因风险评分的准确性。
    - **孟德尔随机化之前**：校正效应量有助于改进 MR 估计。
    - **荟萃分析**：合并前校正发现阶段研究中的效应量。

---


## 可用工具和软件包 {#available-tools-and-packages}

以下工具和软件包可用于校正赢家诅咒。

!!! note "R 包"

    - **winnerscurse**：提供多种赢家诅咒校正方法的 R 包。
      - 安装：`install.packages("winnerscurse")`
      - 文档：https://amandaforde.github.io/winnerscurse/
      - 方法包括条件似然、FDR 逆分位数变换和基于自助法的方法。

!!! note "Python 包"

    - 用 `scipy` 自行实现（如上文所示）。
    - 也可在 Python 中通过 `rpy2` 使用 R 包 `winnerscurse`。

!!! tip "方法比较"

    现有多种赢家诅咒校正方法。

    - **条件似然法**：上例所用方法（Zhong 与 Prentice，2008；Ghosh 等，2008）。
    - **FDR 逆分位数变换**：一种可能更稳健的替代方法。
    - **自助法**：可能需要大量计算，但有时能更好地处理复杂情形。

    综合比较见 https://amandaforde.github.io/winnerscurse/articles/winners_curse_methods.html

---


## 局限性与注意事项 {#limitations-and-considerations}

!!! warning "重要注意事项"

    - **假设**：该校正假定渐近正态分布成立，且变异相互独立。
    - **LD 结构**：校正可能未充分考虑变异之间的连锁不平衡（LD）。
    - **多重检验**：校正通常逐个变异进行，可能需要另外考虑多重检验。
    - **效应方向**：可校正正、负效应，但二者偏倚方向不同。
    - **微小效应**：真实效应很小时，校正的可靠性可能降低。

!!! tip "推荐做法"

    - **仅校正通过显著性阈值的变异**。校正使用给定入选条件的分布，只适用于入选变异。没有筛选就没有截断或条件化，因而不应使用该校正。
    - 校正与筛选使用相同的显著性阈值。
    - 解读校正后效应时考虑标准误。
    - 尽可能在独立的重复验证队列中验证校正后的效应。

---


## 参考文献 {#references}

---


### 方法学论文 {#methodological-papers}

- **Zhong, H., & Prentice, R. L.** (2008). Bias-reduced estimators and confidence intervals for odds ratios in genome-wide association studies. *Biostatistics*, 9(4), 621-634. https://doi.org/10.1093/biostatistics/kxn001

- **Ghosh, A., Zou, F., & Wright, F. A.** (2008). Estimating odds ratios in genome scans: an approximate conditional likelihood approach. *The American Journal of Human Genetics*, 82(5), 1064-1074. https://doi.org/10.1016/j.ajhg.2008.03.002

---


### 综述与比较论文 {#review-and-comparison-papers}

- Shi J et al. (2016). Winner's Curse Correction and Variable Thresholding Improve Performance of Polygenic Risk Modeling Based on Genome-Wide Association Study Summary-Level Data. *PLoS Genetics*, 12(12), e1006493. https://doi.org/10.1371/journal.pgen.1006493

---


### 软件与资源 {#software-and-resources}

- **winnerscurse R 包**：https://amandaforde.github.io/winnerscurse/
- **赢家诅咒校正方法比较**：https://amandaforde.github.io/winnerscurse/articles/winners_curse_methods.html

## 更正记录 {#correction}

- **2026-12-21 · A19** 仅对入选的 Wald 统计量进行校正，并支持标量标准误的广播。
- **2026-12-21 · A46** 更正 Shi 等人的引文和 DOI。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
