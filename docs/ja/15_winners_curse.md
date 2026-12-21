# 勝者の呪い {#winners-curse}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../15_winners_curse/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---

**このページの目次**

[TOC]

## はじめに {#introduction}

勝者の呪い（winner's curse）とは、遺伝的関連解析で閾値設定や選択によって遺伝的効果の大きさが系統的に過大評価される現象です。

有意性の閾値（例として $p < 5 \times 10^{-8}$）で変異を選ぶと、選ばれた変異の観測効果量は真の効果量より絶対値が大きくなりがちです。無作為な標本変動で効果が実際より大きく見えた変異ほど閾値を超えやすく、その条件を満たす変異に限って推定値を見るためにバイアスが生じます。

!!! info "オークションでの勝者の呪い"
    もともとオークションで使われた用語です。品物の価値が全入札者に等しい場合、各入札額が不偏でも、落札額は本来の価値を上回る可能性が高くなります。GWAS の閾値による選択もこれに似ており、リード変異が落札者に相当します。
    ![オークションにおける勝者の呪い](https://user-images.githubusercontent.com/40289485/219857681-e500620f-da3f-49ce-82d4-eb6191e17c7b.png)

    参考文献

    - Bazerman, M. H., & Samuelson, W. F. (1983). I won the auction but don't want the prize. Journal of conflict resolution, 27(4), 618-634.
    - Göring, H. H., Terwilliger, J. D., & Blangero, J. (2001). Large upward bias in estimation of locus-specific effects from genomewide scans. The American Journal of Human Genetics, 69(6), 1357-1369.

!!! note "勝者の呪いはなぜ問題になるのでしょうか"

    - **効果量の推定**　過大評価はポリジェニックリスクスコア（PRS）やメンデルランダム化など後続の解析を誤らせかねません。
    - **再現研究**　効果を過大評価していると、独立コホートで再現に失敗することがあります。
    - **生物学的解釈**　遺伝的関連の実際の強さを理解するには正確な効果量が重要です。
    - **検出力の計算**　推定の偏りが今後の研究の検出力計算に影響します。

---


## 数理的な枠組み {#mathematical-framework}

---


### 漸近分布（無条件） {#asymptotic-distribution-unconditional}

選択前の $\beta_{Observed}$ の無条件漸近分布は次のとおりです。

$$\beta_{Observed} \sim N(\beta_{True},\sigma^2)$$

!!! info "$\beta_{Observed}$ の分布例"
    ![観測された効果量の分布例](https://user-images.githubusercontent.com/40289485/219680828-2300b866-b64f-4141-b63c-d21f7826db87.png)

記号の意味は次のとおりです。

- $\beta_{True}$ は真の効果量です。
- $\sigma$ は効果推定値の標準誤差です。
- $c$ は有意性の閾値に対応する Z スコアの境界値です（例として $p = 5 \times 10^{-8}$ なら $c = 5.45$）。

次のようにも書けます。

$${{\beta_{Observed} - \beta_{True}}\over{\sigma}} \sim N(0,1)$$

!!! info "${{\beta_{Observed} - \beta_{True}}\over{\sigma}}$ の分布例"
    ![標準化した効果推定誤差の分布例](https://user-images.githubusercontent.com/40289485/219680536-eb20ae9c-2220-450a-95b1-9b4b6a7c91ce.png)

---


### 選択を条件とする分布（両側切断正規分布） {#selection-conditional-distribution-two-sided-truncated-normal}

有意性の閾値を超えた変異を選ぶという条件のもとでは、$\beta_{Observed}$ の分布は**両側切断正規分布**（選択を条件とする正規分布）になります。正の観測効果に相当する上側の裾と、負の観測効果に相当する下側の裾の混合です。

選択（$|\beta_{Observed}/\sigma| \geq c$）を条件とする $\beta_{Observed}$ の分布は次式で表されます。

$$f(x|\text{selected}, \beta_{True}) ={{1}\over{\sigma}} {{\phi({{{x - \beta_{True}}\over{\sigma}}})} \over {\Phi({{{\beta_{True}}\over{\sigma}}-c}) + \Phi({{{-\beta_{True}}\over{\sigma}}-c})}}$$

ただし、次の範囲を考えます。

$$|{{x}\over{\sigma}}|\geq c$$

記号の意味は次のとおりです。

- $\phi(x)$ は標準正規分布の確率密度関数です。
- $\Phi(x)$ は標準正規分布の累積分布関数です。
- 分母 $\Phi({{{\beta_{True}}\over{\sigma}}-c}) + \Phi({{{-\beta_{True}}\over{\sigma}}-c})$ は選択される確率（両裾の確率の和）です。

---


### 期待されるバイアス {#expected-bias}

選択を条件とする分布から、選ばれた変異の効果量の期待値（$E[\beta_{Observed} | \text{selected}, \beta_{True}]$）は次式で近似できます。

$$ E(\beta_{Observed}; \beta_{True}) = \beta_{True} + \sigma {{\phi({{{\beta_{True}}\over{\sigma}}-c}) - \phi({{{-\beta_{True}}\over{\sigma}}-c})} \over {\Phi({{{\beta_{True}}\over{\sigma}}-c}) + \Phi({{{-\beta_{True}}\over{\sigma}}-c})}}$$

注目すべき点

- $\beta_{Observed}$ は正の効果では上方、負の効果では下方に偏ります。
- バイアスは $\beta_{True}$、標準誤差 $\sigma$、選択の閾値 $c$ に依存します。
- 真の効果量の大きさに対して標準誤差が大きいほどバイアスが大きくなります。

!!! tip "式の導出"
    導出は次の論文の付録 A を参照してください。Ghosh, A., Zou, F., & Wright, F. A. (2008). Estimating odds ratios in genome scans: an approximate conditional likelihood approach. The American Journal of Human Genetics, 82(5), 1064-1074.

---


## 勝者の呪いの補正 {#winners-curse-correction}

!!! warning "重要　選ばれた変異だけに適用します"
    **この補正の対象は、有意性の閾値を満たして選ばれた変異に限られます。**

    補正には選択を条件とした分布（両側切断正規分布）を使います。これは有意性に基づいて変異を選んだときだけ当てはまります。選択がなければ条件付けも切断もなく、無条件分布 $N(\beta_{True}, \sigma^2)$ が適用されます。選ばれていない変異の補正は数学的に誤りで、かえって偏りを生じるおそれがあります。

変異が選ばれた条件のもとで、観測値 $\beta_{Observed}$ と標準誤差 $\sigma$ から $\beta_{True}$ を求めます。次式を満たす $\beta_{True}$ を探します。

$$E[\beta_{Observed} | \text{selected}, \beta_{True}] = \beta_{Observed}$$

期待値は選択を条件とした分布について取ります。非線形方程式を解く必要があるため、通常は数値計算法を用います。

---


### Python での実装 {#implementation-in-python}

!!! example "Python による勝者の呪いの補正関数"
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


### R での実装 {#implementation-in-r}

!!! example "R による勝者の呪いの補正関数"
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


### GWAS 要約統計量への適用 {#applying-correction-to-gwas-summary-statistics}

!!! example "GWAS 要約統計量の複数の変異を補正"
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

!!! tip "勝者の呪いの補正を検討する場面"
    - **再現研究の前**　検出力計算に使う効果量の推定精度を高めます。
    - **PRS 構築の前**　補正した効果量で PRS の精度向上を図ります。
    - **メンデルランダム化の前**　効果量の補正によって MR の推定の改善を図ります。
    - **メタ解析**　解析前に発見研究の効果量を補正します。

---


## 利用できるツールとパッケージ {#available-tools-and-packages}

勝者の呪いの補正にはいくつかのツールやパッケージがあります。

!!! note "R パッケージ"

    - **winnerscurse** は複数の補正法を提供する R パッケージです。
      - インストール　`install.packages("winnerscurse")`
      - 公式資料　https://amandaforde.github.io/winnerscurse/
      - 条件付き尤度、FDR 逆分位点変換、ブートストラップに基づく手法などを使えます。

!!! note "Python パッケージ"

    - 上の例のように `scipy` で独自に実装できます。
    - Python から `rpy2` を介して R パッケージ `winnerscurse` も使えます。

!!! tip "手法の比較"

    勝者の呪いの補正には次のような方法が開発されています。

    - **条件付き尤度法**　上記の例で用いた方法です（Zhong と Prentice、2008 年、Ghosh ら、2008 年）。
    - **FDR 逆分位点変換**　より頑健な可能性がある代替法です。
    - **ブートストラップ法**　計算負荷が高い場合がありますが、複雑な状況に対応できることがあります。

    総合的な比較は以下を参照してください。https://amandaforde.github.io/winnerscurse/articles/winners_curse_methods.html

---


## 限界と注意点 {#limitations-and-considerations}

!!! warning "重要な注意点"

    - **仮定**　漸近正規性と変異の独立性を仮定します。
    - **LD 構造**　変異間の連鎖不平衡（LD）を十分に考慮できない場合があります。
    - **多重検定**　通常は変異ごとに補正するため、多重検定への対応には追加の検討が必要な場合があります。
    - **効果の向き**　正負どちらにも適用できますが、偏りの向きが異なります。
    - **小さな効果**　真の効果の絶対値が非常に小さいと補正の信頼性が下がる場合があります。

!!! tip "実践上の推奨事項"

    - **有意性の閾値を超えた変異だけを補正します**。選択を条件とする分布は選択された変異にのみ適用できます。選択なしでは切断も条件付けもないので補正しません。
    - 選択時と同じ有意性の閾値を補正にも使います。
    - 補正後の効果の解釈では標準誤差も考慮します。
    - 可能なら独立した再現コホートで補正後の効果を検証します。

---


## 参考文献 {#references}

---


### 手法の論文 {#methodological-papers}

- **Zhong, H., & Prentice, R. L.** (2008). Bias-reduced estimators and confidence intervals for odds ratios in genome-wide association studies. *Biostatistics*, 9(4), 621-634. https://doi.org/10.1093/biostatistics/kxn001

- **Ghosh, A., Zou, F., & Wright, F. A.** (2008). Estimating odds ratios in genome scans: an approximate conditional likelihood approach. *The American Journal of Human Genetics*, 82(5), 1064-1074. https://doi.org/10.1016/j.ajhg.2008.03.002

---


### 総説と比較論文 {#review-and-comparison-papers}

- Shi J et al. (2016). Winner's Curse Correction and Variable Thresholding Improve Performance of Polygenic Risk Modeling Based on Genome-Wide Association Study Summary-Level Data. *PLoS Genetics*, 12(12), e1006493. https://doi.org/10.1371/journal.pgen.1006493

---


### ソフトウェアと資料 {#software-and-resources}

- **R パッケージ winnerscurse**　https://amandaforde.github.io/winnerscurse/
- **勝者の呪いの補正法の比較**　https://amandaforde.github.io/winnerscurse/articles/winners_curse_methods.html

## 訂正履歴 {#correction}

- **2026-12-21 · A19** 補正を選択後の Wald 統計量に限定し、スカラーの SE をブロードキャストしました。
- **2026-12-21 · A46** Shi らの引用と DOI を訂正しました。
- **2026-12-21** Markdown でリストを正しく表示するため空行を追加しました。
