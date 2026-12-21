---
module_id: 10_PRS_evaluation
type: hands_on
title: PRS の評価
parent: 10_PRS
prerequisites: [10_PRS]
concepts:
  - polygenic risk score
  - AUC
  - R-squared
---

# ポリジェニックリスクスコアの評価 {#polygenic-risk-scores-evaluation}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../PRS_evaluation/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## ポリジェニックリスクスコア（polygenic risk score、PRS）の評価に用いる回帰モデル {#regressions-for-evaluation-of-prs}

$$Phenotype \sim PRS_{phenotype} + Covariates$$

$$logit(P) \sim PRS_{phenotype} + Covariates$$

通常、共変量には性別、年齢、上位 10 個の主成分を含めます。

---


## 評価 {#evaluation}

---


### ROC、AIC、AUC、C-index {#roc-aic-auc-and-c-index}

!!! info "ROC"
    ROC（**受信者動作特性曲線**）は分類モデルの性能をあらゆる閾値について示します。

    - 縦軸は真陽性率です。${{TP}\over{TP + FN}}$
    - 横軸は偽陽性率です。${{FP}\over{FP + TN}}$

!!! info "AUC"
    AUC は ROC 曲線下面積で、分類モデルの代表的な性能指標です。

!!! info "AIC"
    赤池情報量規準（AIC）は異なる統計モデルを比較する指標です。

    $$AIC = 2k - 2ln(\hat{L})$$

    - $k$ は推定したパラメータの数です。
    - $\hat{L}$ はモデルの尤度関数の最大値です。


!!! info  "C-index"
    **C-index**（Harrell の一致度指数）は生存時間解析でよく使う予測性能の指標です。無作為に選んだ 2 人 $i$ と $j$ について、モデルによる予測スコア $M_i$ と $M_j$ の大小関係が実際のイベント発生時間 $T_i, T_j$ の大小関係と逆になる確率を表します。

    $$ C = Pr (M_j > M_i | T_j < T_i) $$

    スコアが高い人ほど疾患イベントのリスクが高いと解釈します。

    - 参考文献　Harrell, F. E., Califf, R. M., Pryor, D. B., Lee, K. L., & Rosati, R. A. (1982). Evaluating the yield of medical tests. Jama, 247(18), 2543-2546.

    - 参考文献　Longato, E., Vettoretti, M., & Di Camillo, B. (2020). A practical perspective on the concordance index for the evaluation and selection of prognostic time-to-event models. Journal of Biomedical Informatics, 108, 103496.

---


### R² と疑似 R² {#r2-and-pseudo-r2}

!!! info "決定係数"
    $R^2$ は決定係数で、回帰モデルで説明できる分散の割合を表します。

    線形回帰では次式を用います。

    $$ R^2 = 1 - {{RSS}\over{TSS}} $$

    - $RSS$ は残差平方和です。
    - $TSS$ は総平方和です。

!!! info "疑似 R²（Nagelkerke）"

    ロジスティック回帰では疑似決定係数を用います。

    PRS 解析でよく使う疑似決定係数の一つが Nagelkerke の $R^2$ です。

    $$R^2_{Nagelkerke} = {{1 - ({{L_0}\over{L_M}})^{2/n}}\over{1 - L_0^{2/n}}}$$

    - $L_0$ は帰無モデルの尤度です。
    - $L_M$ は完全モデルの尤度です。

---


### 易罹患性尺度の R²（Lee） {#r2-on-the-liability-scale-lee}

!!! info "易罹患性尺度の R²"

    症例・対照を選択して集めた研究での易罹患性尺度の $R^2$ を示します。

    $$ R^2_l = {{R_o^2 C}\over{1 + R_o^2 \theta C }} $$

    - $C$ と $\theta$ は標本抽出の偏りを補正する係数です。
    - $C = {{K(1-K)}\over{z^2}}{{K(1-K)}\over{P(1-P)}}$
    - $\theta = m {{P-K}\over{1-K}} ( m{{P-K}\over{1-K}} - t)$  

    - $K$ は集団の有病率です。
    - $P$ は標本の症例割合です。
    - $t$ は正規分布の上側確率が有病率 K になる閾値です。
    - $m = z / K$ は症例の平均易罹患性です。
    - $z = f(t)$ は t での標準正規分布の確率密度です。

    参考文献　Lee, S. H., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2012). A better coefficient of determination for genetic profile analysis. Genetic epidemiology, 36(3), 214-224.

    この変換には二値アウトカムに線形モデルを当てはめた観測尺度の $R^2$ を使います。ロジスティック回帰の疑似 $R^2$ は定義が異なります。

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


## ブートストラップによる R² の信頼区間 {#bootstrap-confidence-interval-methods-for-r2}

ブートストラップは手元の標本から復元抽出を無作為に繰り返し、標本分布を近似する代表的な再標本化法です。

手順

- 十分大きな回数 B だけ復元抽出を繰り返します。
- 各ブートストラップ標本からパラメータを推定します。
- 推定量の近似分布を得ます。

この方法で得た推定値の $100 \times \alpha /2$ パーセンタイルと $100 \times (1 - \alpha /2)$ パーセンタイルの間がパーセンタイル法によるブートストラップ区間です。$R^2$ の区間推定にも使えます。

---

## 重要用語 {#key-terms}

ポリジェニックリスクスコア、AUC、決定係数、Nagelkerke の R²、C-index、ROC、較正、易罹患性尺度

---

## 参考文献 {#references}

- **R2 on liability scale**: Lee, S. H., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2012). A better coefficient of determination for genetic profile analysis. Genetic epidemiology, 36(3), 214-224.
- **C-index 1**: Harrell, F. E., Califf, R. M., Pryor, D. B., Lee, K. L., & Rosati, R. A. (1982). Evaluating the yield of medical tests. Jama, 247(18), 2543-2546.
- **C-index 2**: Longato, E., Vettoretti, M., & Di Camillo, B. (2020). A practical perspective on the concordance index for the evaluation and selection of prognostic time-to-event models. Journal of Biomedical Informatics, 108, 103496.

## 訂正履歴 {#correction}

- **2026-12-21 · A44** 観測尺度の線形回帰の決定係数から易罹患性尺度への変換を実装しました。
