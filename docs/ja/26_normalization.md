# 表現型の正規化 {#phenotype-normalization}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../26_normalization/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


表現型の正規化は、GWAS で妥当な統計的推論、数値的な安定性、コホート間の比較可能性を確保するための重要な前処理です。

**このページの目次**

[TOC]

---

## 測定値をそのまま使う方法 {#raw-measures}

**定義**

表現型を測定時の尺度で解析します。

$$
Y_i = \text{observed phenotype for individual } i
$$

**適した対象**

- 二値形質（症例・対照）
- ほぼ正規分布に従う量的形質

**長所**

- 生物学的な単位が保たれ、解釈しやすいです。

**短所**

- 分布の歪みや外れ値の影響を受けやすいです。

---

## 残差（共変量・服薬の調整後） {#residual-covariate-and-medication-adjusted}

**定義**

回帰によって表現型から共変量と服薬の影響を取り除きます。

$$Y_i = \alpha + \mathbf{C}_i^\top \gamma + \mathbf{M}_i^\top \delta + \varepsilon_i$$

$$
Y_i^{\text{resid}} = \hat{\varepsilon}_i
$$

記号は次のとおりです。  

- $\mathbf{C}_i$ には年齢、性別、主成分、バッチ、施設を含めます。  
- $\mathbf{M}_i$ には服薬の有無、投与量、薬剤の分類などを含めます。  

**服薬の調整方法**

- 服薬の有無を示す指示変数を共変量にする（最も一般的）
- 投与量や薬剤の分類を共変量にする
- 薬剤が測定形質に影響する場合は、測定過程に照らして補正の根拠を示します。治療による条件付けや治療中の人の除外は選択バイアスを招き得ます。

残差を用いると、モデルで説明した変動を除けます。線形モデルで同時調整と等価にするには、同じ標本でアウトカムと遺伝子型の両方から同じ共変量への射影を差し引き、適切な残差自由度を使います。表現型だけの調整では推定値や検出力が変わり得ます。

---

## Z スコア {#z-score}

**定義**

平均をゼロ、分散を 1 に標準化します。

$$
Z_i = \frac{Y_i - \mu_Y}{\sigma_Y}
\quad \text{or} \quad
Z_i = \frac{Y_i^{\text{resid}} - \mu_{\text{resid}}}{\sigma_{\text{resid}}}
$$

**長所**

- コホート間で効果量を比較できます。
- 回帰計算が安定します。

**短所**

- 分布の歪みは直せません。
- 外れ値に敏感です。

---

## 順位に基づく逆正規変換（INT） {#rank-based-inverse-normal-transformation-int}

**定義**

順位を正規分布の分位点に対応付けます。同順位には平均順位を使い、プロット位置の計算規則を記録します。

$$
Y_i^{\text{INT}} = \Phi^{-1}\left( \frac{r_i - c}{n + 1 - 2c} \right)
$$

記号は次のとおりです。  

- $r_i$ は個人 $i$ の順位です。  
- $c = 3/8$ はよく使う Blom 変換の設定です。Rankit 変換では $c = 0.5$ も使います。

極端な値の影響を抑えますが、尺度が変わり、同順位は残ります。変換後の周辺分布がほぼ正規でも、条件付き誤差の正規性、等分散性、検定の適切な較正は保証されません。

---

## 解析手順の選択 {#choosing-a-workflow}

二値形質には二値アウトカム用のモデルを用います。量的形質では元の尺度で共変量を調整したモデルと、明示した変換を用いたモデルを比較します。残差の変換で共変量との関連が再び生じることがあるため、最終モデルにも共変量を含め、検定の較正、検出力、服薬の扱いに対する頑健性を評価します。

---


## 参考文献 {#references}

- Beasley, T. M., Erickson, S., & Allison, D. B. (2009). Rank-based inverse normal transformations are increasingly used, but are they merited? *Behavior Genetics*, 39(5), 580-595. https://doi.org/10.1007/s10519-009-9281-0 https://pubmed.ncbi.nlm.nih.gov/19526352/

## 訂正履歴 {#correction}

- **2026-12-21 · A25** 残差化と順位に基づく正規化の前提を明記しました。
- **2026-12-21** Markdown でリストを正しく表示するため空行を追加しました。
