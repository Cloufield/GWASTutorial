# GWAS の検出力分析 {#power-analysis-for-gwas}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../20_power_analysis/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---

**このページの目次**

[TOC]

## 第 1 種の誤り、第 2 種の誤りと統計的検出力 {#type-i-type-ii-errors-and-statistical-power}


次の表は帰無仮説 $H_0$ の真偽と検定結果（帰無仮説 $H_0$ を棄却するかどうか）の関係を示します。

||H0 が真|H0 が偽|
|-|-|-|
|棄却しない|真陰性 $1 -  \alpha$ |第 2 種の誤り（偽陰性） $\beta$|
|棄却する|第 1 種の誤り（偽陽性） $\alpha$ |真陽性 $1 -  \beta$ |

$\alpha$ は有意水準です。

統計的検出力は**偽の帰無仮説を正しく棄却する確率**、つまり表の**真陽性**率です。

$Power = Pr ( Reject\ | H_0\ is\ False) = 1 -  \beta$

!!! info "検出力"
    <img width="800" alt="検出力の模式図" src="https://user-images.githubusercontent.com/40289485/219032691-900856fb-4f41-4892-ad31-fe61ecd37330.png">

!!! tip "検出力に影響する要因"

    - 全体のサンプルサイズ
    - 症例と対照の比
    - 変異の効果量
    - リスクアレル頻度
    - 有意水準

---


## 非心度 {#non-centrality-parameter}

非心度（NCP）は対立仮説 $H_1$ と帰無仮説 $H_0$ のもとでの値の隔たりを表します。

単回帰モデルを考えます。

$$y = \mu +\beta x + \epsilon$$

誤差項の分散は次式で表せます。

$$\sigma^2 = Var(y) - Var(x)\beta^2$$

通常、一つの SNP で説明できる表現型分散はごく小さいため、$\sigma^2$ を次のように近似できます。

$$ \sigma^2  \thickapprox Var(y)$$

ハーディ・ワインベルグ平衡のもとでは次式が成り立ちます。

$$Var(x) = 2f(1-f)$$

- $f$ はこの変異のアレル頻度です。


したがって自由度 1 の $\chi^2$ 分布の非心度（NCP）$\lambda$ は次式で求められます。

$$ \lambda = ({{\beta}\over{SE_{\beta}}})^2$$

---


### 量的形質の検出力 {#power-for-quantitative-traits}

$$ \lambda = ({{\beta}\over{SE_{\beta}}})^2 \thickapprox N \times {{Var(x)\beta^2}\over{\sigma^2}} \thickapprox N \times {{2f(1-f) \beta^2 }\over {Var(y)}}  $$

有意性の閾値は $C = CDF_{\chi^2}^{-1}(1 - \alpha,df=1)$ です。

- $CDF_{\chi^2}^{-1}(x)$ は $\chi^2$ 分布の累積分布関数の逆関数です。

$$ Power = Pr(X > C ) = 1 - CDF_{\chi^2}(C, ncp = \lambda,df=1) $$

ここで $X \sim \chi^2(df=1, ncp=\lambda)$ は対立仮説のもとでの検定統計量です。

- $CDF_{\chi^2}(x, ncp= \lambda)$ は非心度 $\lambda$ の非心 $\chi^2$ 分布の累積分布関数です。

---


## 大規模な症例対照 GWAS の検出力 {#power-for-large-scale-case-control-genome-wide-association-studies}

記号を次のように定めます。

- $P_{case}$ は症例群のリスクアレル頻度です。
- $N_{case}$ は症例数で、症例群の総アレル数は $2N_{case}$ です。
- $P_{control}$ は対照群のリスクアレル頻度です。
- $N_{control}$ は対照数で、対照群の総アレル数は $2N_{control}$ です。

帰無仮説は $P_{case} = P_{control}$ です。

両群の分散を別々に扱う大標本の Wald 近似では、以下の統計量に観測アレル頻度を使います。群内でアレルを独立な抽出と扱うため、対象者に血縁がなく、各群でおおむね HWE が成立している必要があります。

$$z = {{P_{case} - P_{control}}\over {\sqrt{ {{P_{case}(1 - P_{case})}\over{2N_{case}}} + {{P_{control}(1 - P_{control})}\over{2N_{control}}} }}}$$

有意性の閾値は $C = \Phi^{-1}(1 - \alpha / 2 )$ です。

対立仮説のもとで $Z$ の分布を平均 $\mu = \frac{P_{case} - P_{control}}{\sqrt{ \frac{P_{case}(1 - P_{case})}{2N_{case}} + \frac{P_{control}(1 - P_{control})}{2N_{control}} }}$、分散 1 の正規分布で近似します。

$$ \mathrm{Power} \approx 1-\Phi(C-\mu)+\Phi(-C-\mu) $$

計画時は各群で仮定した頻度を $\mu$ に代入します。カウントが少ない場合、HWE を逸脱する場合や共変量調整を行う場合には近似が成り立たないことがあります。そうした場合は予定する検定をシミュレーションしてください。

!!! example "GAS 検出力計算ツール"
    GAS power calculator はこの方法を実装し、[ウェブサイト](https://csg.sph.umich.edu/abecasis/cats/gas_power_calculator/index.html)で簡単に検出力を計算できます。

    ![GAS 検出力計算ツールの使用例](https://user-images.githubusercontent.com/40289485/218300614-cc36e850-e5ee-4ec8-aa41-b75d5002518a.png)

---



## 参考文献 {#references}

- Skol, A. D., Scott, L. J., Abecasis, G. R., & Boehnke, M. (2006). Joint analysis is more efficient than replication-based analysis for two-stage genome-wide association studies. Nature genetics, 38(2), 209-213.
- Johnson, J. L., & Abecasis, G. R. (2017). GAS Power Calculator: web-based power calculator for genetic association studies. BioRxiv, 164343.
- Sham, P. C., & Purcell, S. M. (2014). Statistical power and significance testing in large-scale genetic studies. Nature Reviews Genetics, 15(5), 335-346.

## 訂正履歴 {#correction}

- **2026-12-21 · A48** 症例対照研究での検出力の漸近近似の仮定を明記しました。
