# バイアス {#bias}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../22_bias/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


バイアスとは、推定量の期待値と真のパラメータとの**系統的なずれ（偶然によらないずれ）**です。

パラメータ $\theta$ を推定する統計量 $T$ について次のように定義します。

$$
\text{bias}(T, \theta) = E(T) - \theta
$$

記号の意味は次のとおりです。

- $T$ は $\theta$ を推定する統計量です。
- $E(T)$ は $T$ の期待値です。

**このページの目次**

[TOC]

---

## バイアスの概念的な分類 {#conceptual-classification-of-bias}

遺伝疫学や GWAS ではバイアスを大きく次のように分けられます。

1. **交絡**
2. **測定バイアス・情報バイアス**
3. **選択バイアス**
4. **解析に伴うバイアス**（モデル化や統計的な選択によるもの）

---

## 1. 交絡 {#1-confounding}

曝露とアウトカムに**共通の原因**があり、因果関係によらない関連が生じることを交絡といいます。

---


### GWAS でよく問題となる交絡要因 {#common-confounders-in-gwas}

- **集団構造**　部分集団間のアレル頻度の系統的な違いにより、遺伝子型と表現型に見かけの関連が生じることがあります。

- **潜在的な血縁**により残差が相関すると、通常の標準誤差が妥当でなくなることがあります。係数にも偏りが生じるには、遺伝子型と相関した共有環境による交絡などの仕組みが必要です。

- **同類交配**　表現型やそれと相関する形質（教育歴、社会経済的地位など）に基づく非ランダムな配偶者選択で、遺伝子型と家族の共有環境が相関し得ます。この**家族レベルの交絡（世代をまたぐ交絡）**により、遺伝子型と表現型の関連に偏りが生じ、遺伝率が過大評価され、遺伝相関が歪むことがあります。

<img width="700" alt="交絡の模式図" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/2e60f785-7486-420a-a52a-ab6929ca19c7">

---

## 2. 測定バイアス・情報バイアス {#2-measurement-information-bias}

測定（情報）バイアスは、**曝露、アウトカム、共変量の測定誤差**から生じます。

---


### GWAS での例 {#examples-in-gwas}

- **表現型の誤分類**（ICD コードや自己申告の形質など）
- 遺伝子型判定やインピュテーションの**バッチ効果**
- メタ解析でコホートによって測定誤差が異なる場合

---

## 3. 選択バイアス {#3-selection-bias}

曝露、アウトカム、またはそれらの原因に関連する要因で研究への参加が決まり、解析標本が**対象集団を代表しなくなる**と、選択バイアスが生じます。

---


### 3.1 コライダーバイアス {#31-collider-bias}

曝露とアウトカムがともに影響する**共通の変数**を条件とすると（調整変数や選択基準にすると）、コライダーバイアスが生じ得ます。

つまり、**コライダーで条件付けると、曝露とアウトカムに見かけの関連が生じることがあります**。

<img width="700" alt="コライダーバイアスの模式図" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/c763e7d1-de0f-4f3e-a56d-acd5eb12c019">

---


### 3.2 参加バイアス（抽出バイアス） {#32-participation-ascertainment-bias}

研究への参加がアウトカムと遺伝相関のある形質に依存することで生じる**選択バイアス**の一種です。

バイオバンク規模の GWAS では次の問題が生じ得ます。

- SNP と形質の関連が歪む
- 遺伝率の推定に偏りが生じる
- PRS やメンデルランダム化などの後続解析に影響する

---

## 4. 解析に伴うバイアス {#4-analysis-induced-bias}

**データ収集後**にモデルの仮定や統計的手順によって生じるバイアスです。

---


### 4.1 モデルの誤指定によるバイアス {#41-model-misspecification-bias}

仮定した統計モデルが実際のデータ生成過程と合わないことで生じます。

GWAS では次のような例があります。

- 非相加的な遺伝的効果（優性、エピスタシス）を無視する
- 適切な補正なしに二値形質に線形モデルを使う
- 混合モデルで誤った分散を仮定する

---


### 4.2 勝者の呪い {#42-winners-curse}

有意性の閾値を超えた変異で**効果量の大きさが過大に推定される偏り**を勝者の呪いといいます。

GWAS では次の理由で起こります。

- 観測された効果の大きい変異だけが選択される
- 効果量の推定値が極端な標本変動を条件とした値になる

---

## 参考文献 {#references}

- Holmberg, M. J., & Andersen, L. W. (2022). *Collider bias*. JAMA, 327(13), 1282–1283.
- Schoeler, T., Speed, D., Porcu, E., Pirastu, N., Pingault, J. B., & Kutalik, Z. (2023). *Participation bias in the UK Biobank distorts genetic associations and downstream analyses*. Nature Human Behaviour, 7(7), 1216–1227.
- Griffith, G. J., Morris, T. T., Tudball, M. J., Herbert, A., Mancano, G., Pike, L., et al. (2020). *Collider bias undermines our understanding of COVID-19 disease risk and severity*. Nature Communications, 11(1), 5749.

## 訂正履歴 {#correction}

- **2026-12-21 · A49** 残差の依存性と交絡を区別しました。
- **2026-12-21** Markdown でリストを正しく表示するため空行を追加しました。
