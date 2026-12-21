# SAIGE と鞍点近似による精度の高い P 値の計算 {#saige-saddlepoint-approximation-for-accurate-p-values}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../35_saddlepoint_approximation/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## はじめに {#introduction}

SAIGE（Scalable and Accurate Implementation of Generalized mixed model）は、大規模データやバイオバンクでゲノムワイド関連解析（GWAS）を行うための R パッケージです。GWAS の重要な課題を 2 つ扱います。

1. **症例数と対照数の不均衡**。症例対照比が 1:10 など極端に偏ると、通常のロジスティック回帰の P 値に偏りが生じる場合があります。
2. **サンプル間の血縁関係**。一般化線形混合モデル（GLMM）で血縁関係と集団構造を考慮します。

SAIGE は**鞍点近似（SPA）**を使って二値形質の P 値を精度よく計算します。特に希少変異や症例対照比の偏りのため、標準的な漸近近似が不正確になる場合に有用です。

!!! quote "SAIGE の概要"
    SAIGE は大規模データやバイオバンクでのゲノムワイド関連検定のために Rcpp で開発された R パッケージです。症例対照比の不均衡とサンプル間の血縁関係に効率よく対処します。
    
    参考資料 [SAIGE のドキュメント](https://saigegit.github.io/SAIGE-doc/)

---


## 症例数と対照数の不均衡 {#case-control-imbalance}

---


### 何が問題か {#the-problem}

症例対照 GWAS で通常のロジスティック回帰を用いるとき、標準化した検定統計量の漸近正規性を利用します。ただし次の場合には正規近似が不正確になります。

1. **症例対照比の不均衡**。症例数が対照数よりはるかに少ない場合です（1:10、1:100、さらに極端な比など）。
2. **希少変異**。マイナーアレル頻度が低く（MAF < 0.01）、特に少数群でアレルがまれな場合です。
3. **小さなサンプルサイズ**。不均衡により実効サンプルサイズが小さい場合です。

!!! warning "症例対照比の不均衡がもたらす影響"
    症例対照比が大きく偏ると、通常のロジスティック回帰で次の問題が起こり得ます。

    - **検定統計量の膨張**。P 値が小さくなりすぎ、有意と判定しやすくなります。
    - **効果の推定値の偏り**。最尤推定値に偏りが生じたり、無限大に発散したりします。
    - **第 1 種の過誤の増加**。偽陽性率が期待より高くなります。
    - **較正の不良**。帰無仮説の下で P 値が期待される一様分布に従いません。

!!! example "症例対照比が偏った例"
    次の研究を考えます。

    - 症例 1,000 人、対照 10,000 人（1:10）
    - MAF = 0.001 の希少変異を検定
    
    この場合、次のようになります。

    - 症例のマイナーアレル数の期待値は約 2（1,000 × 0.001 × 2）です。
    - 対照のマイナーアレル数の期待値は約 20（10,000 × 0.001 × 2）です。
    - 症例に保有者が少なく、通常のロジスティック回帰では推定に失敗するか、P 値の信頼性が低くなる場合があります。

---


### 標準的な方法がうまくいかない理由 {#why-standard-methods-fail}

通常のロジスティック回帰では、漸近理論に基づく**スコア検定**や **Wald 検定**を用います。

$$Z = \frac{\hat{\beta}}{SE(\hat{\beta})} \sim N(0, 1)$$

次の条件ではこの近似がよく機能します。

- サンプル数が多い
- 症例対照比が 1:1 に近い
- 変異の頻度が極端に低くない

これらの条件が崩れると、次のような問題から正規近似が不正確になります。

- **データの疎性**。人数の少ない群に変異保有者がほとんどいません。
- **境界の影響**。推定値がパラメータ空間の境界付近にあります。
- **非正規性**。検定統計量の分布が正規分布から外れます。

!!! info "数式で見る考え方"
    独立な観測について、切片を含むフルランクの共変量行列 $X$ で帰無ロジスティックモデルを当てはめます。$W=\mathrm{diag}(\hat\mu_i(1-\hat\mu_i))$ とし、この重みを使ってドサージ $G$ から共変量の影響を除きます。

    $$\tilde G=G-X(X^\top W X)^{-1}X^\top W G,\qquad
    S=\frac{\tilde G^\top(y-\hat\mu)}{\sqrt{\tilde G^\top W\tilde G}}.$$

    帰無モデルの最尤推定値では $X^\top(y-\hat\mu)=0$ なので、元のドサージでも分子は同じです。ただし分散には共変量の係数を推定した影響を反映させます。残差の分散が 0 なら対象から除きます。疎なデータや偏りのあるデータでは正規近似による裾確率が不正確になり得ます。

---


## 鞍点近似（SPA） {#saddlepoint-approximation-spa}

---


### 概要 {#overview}

**鞍点近似（SPA）**は、モーメント母関数（MGF）の逆変換を利用して確率変数の分布を近似する方法です。正規近似が難しい次の状況でも、条件が整えば裾確率を精度よく計算できます。

- サンプル数が少ない
- データが疎である
- 分布が歪んでいる、または裾が重い

SAIGE は特に希少変異や症例対照比が偏った場合に、ロジスティック回帰のスコア検定の P 値を SPA で精度よく計算します。

!!! info "SPA の主な利点"
    適切な条件では、SPA は**二次の精度**（相対誤差 $O(n^{-1})$）を持ち、正規近似（相対誤差 $O(n^{-1/2})$）に比べて次の場合に特に役立ちます。

    - 希少変異（MAF < 0.01）
    - 症例と対照の人数の不均衡
    - 実効サンプルサイズが小さい場合

---


### 数学的基礎 {#mathematical-foundation}

鞍点近似の手順を見てみましょう。

1. **モーメント母関数（MGF）**。確率変数 $X$ の MGF は次式です。
   
    $$M_X(t) = E[e^{tX}]$$

2. **キュムラント母関数（CGF）**。MGF の自然対数です。
   
    $$K_X(t) = \log M_X(t)$$

3. **鞍点方程式**。次の方程式を解いて鞍点 $\hat{t}$ を求めます。
   
    $$K'_X(\hat{t}) = x$$
   
    $K'_X(t)$ は CGF の一階導関数です。

4. **鞍点近似**。確率密度関数（PDF）を次式で近似します。
   
    $$f_X(x) \approx \frac{1}{\sqrt{2\pi K''_X(\hat{t})}} \exp\{K_X(\hat{t}) - \hat{t}x\}$$
   
    $K''_X(\hat{t})$ は鞍点で評価した CGF の二階導関数です。

5. **裾確率**。累積分布関数（CDF）を次式で近似できます。
   
    $$P(X \leq x) \approx \Phi(w) + \phi(w)\left(\frac{1}{w} - \frac{1}{v}\right)$$
   
    各記号は次のとおりです。

    - $w = \text{sign}(\hat{t})\sqrt{2[\hat{t}x - K_X(\hat{t})]}$
    - $v = \hat{t}\sqrt{K''_X(\hat{t})}$
    - $\Phi$ と $\phi$ はそれぞれ標準正規分布の CDF と PDF です。

!!! note "「鞍点」と呼ぶ理由"
    CGF を複素数に拡張すると、$K'_X(\hat{t}) = x$ を満たす点 $\hat{t}$ が逆変換の複素平面上の鞍点に対応します。この点の近傍を利用して裾確率を近似します。

---


### GWAS への応用 {#application-to-gwas}

SAIGE はロジスティック混合モデルを帰無モデルとして当てはめ、通常は推定した分散比を用いて血縁関係に応じてスコアの分散を調整します。上の独立な観測の式は共変量調整の例です。SPA には対応する調整後のスコアと分散の尺度を使います。

主な手順は以下のとおりです。

1. **CGF の計算**。帰無仮説の下でスコア統計量 $S$ のキュムラント母関数を計算します。
2. **鞍点の探索**。観測した検定統計量について鞍点方程式を解きます。
3. **P 値の計算**。鞍点近似で裾確率を計算します。

---


### 血縁関係の扱い {#handling-relatedness}

SAIGE は GLMM のランダム効果 $u_i$ を通して血縁関係を考慮します。

$$Var(\mathbf{u}) = \sigma_g^2 \mathbf{K}$$

$\mathbf{K}$ は $N \times N$ の遺伝的関係行列（GRM）です。次の形式があります。

- **完全な GRM**。全変異から計算します。大規模データでは多くのメモリが必要です。
- **疎な GRM**。プルーニングした変異の部分集合から計算し、疎行列化してメモリを節約します。

!!! info "SAIGE の疎な GRM"
    SAIGE では次のように疎な GRM を使えます。

    1. 変異の LD プルーニングを行います（例 $r^2 < 0.1$）。
    2. 残した変異から GRM を計算します。
    3. 小さな要素を 0 に置き換えます（疎行列化）。
    
    血縁関係の調整精度を保ちつつ、メモリ消費を抑えることが目的です。

---



### 出力の解釈 {#output-interpretation}

SAIGE の手順 2 の出力には通常、次の項目が含まれます。

- **CHR**　染色体
- **POS**　ゲノム上の位置
- **SNPID**　変異 ID
- **Allele1**　参照アレル
- **Allele2**　代替アレル
- **AF_Allele2**　Allele2 のアレル頻度
- **N**　サンプル数
- **BETA**　効果量の推定値（二値形質では対数オッズ比）
- **SE**　標準誤差
- **Tstat**　検定統計量
- **p.value**　P 値（SPA で計算）
- **p.value.NA**　比較用の正規近似による P 値
- **Is.converge**　SPA の計算が収束したかどうか

!!! tip "SAIGE 出力の読み方"
    - `p.value`（SPA）と `p.value.NA`（正規近似）を比較して SPA の影響を確認します。
    - `Is.converge` で SPA の計算の収束を確認します。
    - 希少変異では通常 `p.value`（SPA）の方が `p.value.NA` より正確です。

---


## 参考文献 {#references}

---


### SAIGE の手法に関する論文 {#saige-method-papers}

- **SAIGE (main method)**: Zhou W, Nielsen JB, Fritsche LG, Dey R, Gabrielsen ME, Wolford BN, LeFaive J, VandeHaar P, Gagliano SA, Gifford A, Bastarache LA, Wei WQ, Denny JC, Lin M, Hveem K, Kang HM, Abecasis GR, Willer CJ, Lee S. Efficiently controlling for case-control imbalance and sample relatedness in large-scale genetic association studies. *Nature Genetics*. 2018 Sep;50(9):1335-1341. doi: [10.1038/s41588-018-0184-y](https://doi.org/10.1038/s41588-018-0184-y). PMID: 30104761.

- **SAIGE-GENE (set-based tests)**: Zhou W*, Zhao Z*, Nielsen JB, Fritsche LG, LeFaive J, Gagliano Taliun SA, Bi W, Gabrielsen ME, Daly MJ, Neale BM, Hveem K, Abecasis GR, Willer CJ, Lee S. Scalable generalized linear mixed model for region-based association tests in large biobanks and cohorts. *Nature Genetics*. 2020 Jun;52(6):634-639. doi: [10.1038/s41588-020-0621-6](https://doi.org/10.1038/s41588-020-0621-6). PMID: 32424355.

- **SAIGE-GENE+ (enhanced set-based tests)**: Wei Zhou*, Wenjian Bi*, Zhangchen Zhao*, Kushal K. Dey, Karthik A. Jagadeesh, Konrad J. Karczewski, Mark J. Daly, Benjamin M. Neale, Seunggeun Lee. Set-based rare variant association tests for biobank scale sequencing data sets. *medRxiv* 2021.07.12.21260400. doi: [10.1101/2021.07.12.21260400](https://doi.org/10.1101/2021.07.12.21260400).

---


### 鞍点近似 {#saddlepoint-approximation}

- **Classical reference**: Daniels HE. Saddlepoint approximations in statistics. *The Annals of Mathematical Statistics*. 1954;25(4):631-650.

- **Application to score tests**: Dey R, Lee S. A note on the use of saddlepoint approximation for testing in generalized linear mixed models. *Biometrika*. 2019;106(4):987-992. doi: [10.1093/biomet/asz040](https://doi.org/10.1093/biomet/asz040).

- **Saddlepoint approximation in genetics**: Dey R, Schmidt EM, Abecasis GR, Lee S. A fast and accurate algorithm to test for binary phenotypes and its application to PheWAS. *The American Journal of Human Genetics*. 2017;101(1):37-49. doi: [10.1016/j.ajhg.2017.05.014](https://doi.org/10.1016/j.ajhg.2017.05.014).

---


### 症例対照比の不均衡と希少変異 {#case-control-imbalance-and-rare-variants}

- **Firth correction**: Firth D. Bias reduction of maximum likelihood estimates. *Biometrika*. 1993;80(1):27-38. doi: [10.1093/biomet/80.1.27](https://doi.org/10.1093/biomet/80.1.27).

- **Rare variant testing**: Lee S, Abecasis GR, Boehnke M, Lin X. Rare-variant association analysis: study designs and statistical tests. *The American Journal of Human Genetics*. 2014;95(1):5-23. doi: [10.1016/j.ajhg.2014.06.009](https://doi.org/10.1016/j.ajhg.2014.06.009).

---


### ソフトウェアと資料 {#software-and-documentation}

- **SAIGE のドキュメント** [https://saigegit.github.io/SAIGE-doc/](https://saigegit.github.io/SAIGE-doc/)
- **SAIGE の GitHub** [https://github.com/weizhouUMICH/SAIGE](https://github.com/weizhouUMICH/SAIGE)
- **連絡先**　saige.genetics@gmail.com

## 訂正 {#correction}

- **2026-12-21 · A31** 当てはめた共変量の影響を遺伝子型スコアから取り除きました。
- **2026-12-21** Markdown のリスト表示を修正しました。
