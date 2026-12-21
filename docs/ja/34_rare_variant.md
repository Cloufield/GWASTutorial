
# 希少変異の関連検定 {#rare-variant-association-tests}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../34_rare_variant/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## はじめに {#introduction}

従来のゲノムワイド関連解析（GWAS）は主にコモン変異（通常、マイナーアレル頻度 MAF > 0.05）を扱ってきました。特に複雑形質では、希少変異（MAF < 0.01 または 0.005）も疾患リスクに寄与する可能性があります。ただし、単一変異の検定では次の理由から希少変異の関連を検出しにくくなります。

- **低いアレル頻度**。サンプル中の保有者が少数です。
- **小さな効果量**。個々の希少変異の効果は小さいことがあります。
- **多重検定の負担**。多数の希少変異を検定するには厳しい有意水準が必要です。

希少変異の関連検定では、遺伝子やゲノム領域内の複数の変異の情報をまとめてこの課題に対処します。大きく次の方法に分けられます。

- **バーデン検定**。変異を遺伝的スコアにまとめます。すべての変異の効果が同方向と仮定します。
- **適応的バーデン検定**。データに応じた重みで変異に優先順位を付けます。
- **分散成分検定**。遺伝効果の分散を検定します。リスクを下げる変異と上げる変異が混在しても構いません。
- **統合検定（オムニバス検定）**。バーデン検定と分散成分検定を組み合わせ、検出力を高めます。

!!! info "希少変異の関連検定を使う場面"
    特に次の用途で役立ちます。

    - **遺伝子単位の解析**。遺伝子やゲノム領域と形質との関連を検定します。
    - **機能アノテーションに基づく解析**。機能喪失やミスセンスなど特定の機能カテゴリーの変異を検定します。
    - **パスウェイ解析**。生物学的経路に含まれる遺伝子集合を検定します。
    - **全エクソーム・全ゲノムシーケンシング研究**。多数の希少変異を利用できます。

!!! note "希少変異解析の代表的なツール"

    - **SKAT/SKAT-O**。Sequence Kernel Association Test（R パッケージ）です。
    - **REGENIE**。バーデン検定、SKAT、ACAT に対応します。
    - **MAGMA**。GWAS 要約統計量から遺伝子単位の解析を行います。
    - **ACAT/ACAT-O**。Aggregated Cauchy Association Test です。

---


## バーデン検定 {#burden-test}

バーデン検定では、通常、各個人が持つ希少アレルの数を数えて複数の希少変異を 1 つの遺伝的スコアにまとめます。基本的には、領域内のすべての変異がリスクを上げる、またはすべてが下げると仮定します。

!!! info "基本的なバーデン検定のモデル"
    $k$ 個の希少変異を含む領域で、個人 $i$ のバーデンスコアは次式です。
    
    $$B_i = \sum_{j=1}^{k} w_j G_{ij}$$
    
    各記号の意味は次のとおりです。

    - $G_{ij}$ は個人 $i$ の変異 $j$ における遺伝子型（0、1、2）です。
    - $w_j$ は変異 $j$ の重みです。多くの場合、MAF や機能アノテーションに基づきます。
    
    表現型をバーデンスコアに回帰して関連を検定します。
    
    $$y_i = \alpha + \beta B_i + \epsilon_i$$
    
    $\beta$ はバーデンスコアが表現型に及ぼす効果です。

!!! example "よく使うバーデンスコアの計算法"

    - **単純なカウント**。全変異で $w_j = 1$ とし、希少アレル数を数えます。
    - **MAF に基づく重み** $w_j=1/\sqrt{p_j(1-p_j)}$ は、ハーディ・ワインベルグ平衡の下で遺伝子型の標準偏差に反比例します。
    - **機能に基づく重み**。機能喪失変異やミスセンス変異に大きな重みを付けます。

!!! warning "バーデン検定の限界"

    - **方向の仮定**。すべての変異の効果が同方向と仮定します。
    - **検出力の低下**。リスクを下げる変異と上げる変異が混在すると、効果が相殺される場合があります。
    - **変異の選択**。含める変異を慎重に選ぶ必要があります（MAF 閾値、機能アノテーションなど）。

!!! quote "バーデン検定の参考文献"

    - Morgenthaler, S., & Thilly, W. G. (2007). A strategy to discover genes that carry rare but relevant variants in disease association studies. *American journal of human genetics*, 80(4), 703-714.
    - Li, B., & Leal, S. M. (2008). Methods for detecting associations with rare variants for common diseases: application to analysis of sequence data. *The American Journal of Human Genetics*, 83(3), 311-321.

---


## SKAT と SKAT-O {#skat-and-skat-o}

Sequence Kernel Association Test（SKAT）は、遺伝効果の平均ではなく分散を検定する分散成分検定です。同じ領域にリスクを下げる変異と上げる変異の両方が存在してもよく、効果の方向が不明なときにバーデン検定より柔軟に対応できます。

---


### SKAT (Sequence Kernel Association Test) {#skat-sequence-kernel-association-test}

SKAT は遺伝効果をランダム効果とし、その分散が 0 より大きいかを検定します。

!!! info "SKAT のモデル"
    $k$ 個の変異を含む領域で、次のモデルを仮定します。
    
    $$y_i = \alpha + \sum_{j=1}^{k} G_{ij} \beta_j + \epsilon_i$$
    
    独立な効果 $\beta_j\sim N(0,w_j^2\tau)$ の分散は変異ごとに $w_j^2\tau$ です。帰無仮説は $\tau=0$ です。
    
    SKAT の検定統計量は次式です。
    
    $$Q = (y - \hat{\mu})' K (y - \hat{\mu})$$
    
    $K = GWG'$ はカーネル行列、$G$ は遺伝子型行列、$W = diag(w_1^2, ..., w_k^2)$ は変異の重みを表す行列です。
    
    帰無仮説の下で $Q$ はカイ二乗分布の混合に従い、モーメントマッチングで近似できます。

!!! example "SKAT でよく使う重み"

    - **ベータ分布に基づく重み**。$w_j = Beta(MAF_j; 1, 25)$ により、まれな変異ほど重みを大きくします。
    - **MAF に基づく重み**。$w_j = 1/\sqrt{MAF_j(1-MAF_j)}$
    - **機能に基づく重み**。有害と予測される変異に大きな重みを付けます。

---


### SKAT-O (Optimal SKAT) {#skat-o-optimal-skat}

SKAT-O はバーデン検定と分散成分検定を最適に組み合わせる方法です。相関パラメータ $\rho$ を 0 から 1 の間で動かし、最適な組み合わせを探索します。

- $\rho = 0$ では分散成分検定（SKAT）のみ
- $\rho = 1$ ではバーデン検定のみ
- $0 < \rho < 1$ では両者の重み付きの組み合わせ

!!! info "SKAT-O の検定統計量"
    SKAT-O ではバーデン検定と SKAT の統計量の線形結合を使います。
    
    $$Q_\rho = (1-\rho) Q_{SKAT} + \rho Q_{Burden}$$
    
    あらかじめ定めた $\rho$ の候補の中で最小の P 値を使い、検定間の依存を考慮して探索の影響を補正します。最小値をそのまま使うと有意になりすぎます。

!!! tip "SKAT と SKAT-O の使い分け"

    - **SKAT**。効果が両方向に混在すると予想される場合や方向が不明な場合に使います。
    - **SKAT-O**。遺伝的構造が不明なときの標準的な選択肢として推奨されます。
    - **バーデン検定**。すべての変異の効果が同方向と考える強い事前知識がある場合に使います。

!!! quote "SKAT の参考文献"

    - Wu, M. C., Lee, S., Cai, T., Li, Y., Boehnke, M., & Lin, X. (2011). Rare-variant association testing for sequencing data with the sequence kernel association test. *The American Journal of Human Genetics*, 89(1), 82-93.
    - Lee, S., Emond, M. J., Bamshad, M. J., Barnes, K. C., Rieder, M. J., Nickerson, D. A., ... & Lin, X. (2012). Optimal unified approach for rare-variant association testing with application to small-sample case-control whole-exome sequencing studies. *The American Journal of Human Genetics*, 91(2), 224-237.

---


## ACAT（Aggregated Cauchy Association Test） {#acat-aggregated-cauchy-association-test}

ACAT は異なる変異集合やアノテーションなどに対する複数の検定の P 値を、LD 情報や相関構造を入力せずに統合できる高速で検出力の高い方法です。

!!! info "ACAT の検定統計量"
    $k$ 個の検定の P 値を $p_1, p_2, ..., p_k$、重みを $w_1, w_2, ..., w_k$ とすると、ACAT の検定統計量は次式です。
    
    $$T_{ACAT} = \sum_{i=1}^{k} w_i \tan\{(0.5 - p_i)\pi\}$$
    
    ACAT の P 値は次式で近似できます。
    
    $$p \approx \frac{1}{2} - \frac{\arctan(T_{ACAT}/w)}{\pi}$$
    
    $w = \sum_{i=1}^{k} w_i$ は重みの和です。

!!! info "ACAT の主な利点"

    - **LD が不要**。入力は P 値と重みだけです。
    - **高速な計算**。単純な演算で済み、逆行列の計算が不要です。
    - **頑健性**。検定間に相関があっても良好な性能を示します。
    - **柔軟性**。異なる種類の検定の P 値をまとめられます。

!!! example "ACAT の応用"

    - **ACAT-V**。遺伝子内の個々の変異の検定の P 値を統合します。
    - **ACAT-O**。SKAT-O と同様にバーデン検定や分散成分検定などを組み合わせます。
    - **ACAT-G**。パスウェイ内の複数遺伝子の P 値を統合します。

!!! quote "ACAT の参考文献"
    ACAT の特徴は、P 値と重みだけを入力とし、コーシー分布を使って P 値を精度よく近似できることです。ゲノム領域内の連鎖不平衡（LD）の情報も、集合単位の検定統計量の相関構造も、ACAT の P 値の計算には必要ありません。
    
    Liu, Y., Chen, S., Li, Z., Morrison, A. C., Boerwinkle, E., & Lin, X. (2019). ACAT: a fast and powerful p value combination method for rare-variant analysis in sequencing studies. *The American Journal of Human Genetics*, 104(3), 410-421.

---


## 実践上の注意点 {#practical-considerations}

---


### 変異の選択とアノテーション {#variant-selection-and-annotation}

希少変異の検定前に次の点を決めます。

**変異集合の定義**。どの変異を含めますか。
   
   - MAF の閾値（MAF < 0.01 または 0.005 など）
   - 機能アノテーション（機能喪失、ミスセンス、調節領域など）
   - 品質フィルター（コール率、ハーディ・ワインベルグ平衡など）

**領域の定義**。遺伝子の範囲、調節領域、または独自の区間を指定します。

**重みの設定**。各変異にどのような重みを付けますか。

   - MAF に基づく重み（まれな変異を重視）
   - 機能に基づく重み（有害と予測される変異を重視）
   - 等しい重み

!!! tip "よく使う MAF 閾値"

    - **超希少変異**。MAF < 0.0001（標本数によりシングルトンやダブルトンなど）
    - **希少変異**。MAF < 0.001
    - **低頻度変異**。MAF < 0.01
    - **低頻度変異まで含める場合**。MAF < 0.05

---


### 多重検定の補正 {#multiple-testing-correction}

複数の遺伝子や領域を検定する場合は多重検定を補正します。

- **Bonferroni 補正**。有意水準を検定数で割ります。
- **偽発見率（FDR）**。有意とした結果に占める偽陽性の割合の期待値を制御します。
- **置換法**。データの並べ替えに基づく経験的な P 値を使います。

---


### ソフトウェア {#software-tools}

!!! note "希少変異解析の代表的なツール"

    - **SKAT の R パッケージ**。`SKAT`、`SKATBinary`、`SKATBinary.SSD.All` 関数があります。
    - **REGENIE**。バーデン検定、SKAT、ACAT に対応するコマンドラインツールです。
    - **MAGMA**。GWAS 要約統計量から遺伝子単位の解析を行います。
    - **ACAT の R パッケージ**。`ACAT` 関数で P 値を統合します。

---


## 重要用語 {#key-terms}

希少変異、マイナーアレル頻度（MAF）、バーデン検定、SKAT、SKAT-O、分散成分検定、オムニバス検定、カーネル行列、ACAT、遺伝子単位の解析、機能アノテーション、機能喪失変異、変異の重み、多重検定補正、Bonferroni 補正、偽発見率（FDR）、全エクソームシーケンシング、全ゲノムシーケンシング

---


## 参考文献 {#references}

---


### 希少変異解析全般 {#general-rare-variant-analysis}
- Lee, S., Abecasis, G. R., Boehnke, M., & Lin, X. (2014). Rare-variant association analysis: study designs and statistical tests. *The American Journal of Human Genetics*, 95(1), 5-23.
- Auer, P. L., & Lettre, G. (2015). Rare variant association studies: considerations, challenges and opportunities. *Genome medicine*, 7(1), 1-11.

---


### バーデン検定 {#burden-tests}
- Morgenthaler, S., & Thilly, W. G. (2007). A strategy to discover genes that carry rare but relevant variants in disease association studies. *American journal of human genetics*, 80(4), 703-714.
- Li, B., & Leal, S. M. (2008). Methods for detecting associations with rare variants for common diseases: application to analysis of sequence data. *The American Journal of Human Genetics*, 83(3), 311-321.

---


### SKAT と SKAT-O {#skat-and-skat-o_1}
- Wu, M. C., Lee, S., Cai, T., Li, Y., Boehnke, M., & Lin, X. (2011). Rare-variant association testing for sequencing data with the sequence kernel association test. *The American Journal of Human Genetics*, 89(1), 82-93.
- Lee, S., Emond, M. J., Bamshad, M. J., Barnes, K. C., Rieder, M. J., Nickerson, D. A., ... & Lin, X. (2012). Optimal unified approach for rare-variant association testing with application to small-sample case-control whole-exome sequencing studies. *The American Journal of Human Genetics*, 91(2), 224-237.

---


### ACAT {#acat}
- Liu, Y., Chen, S., Li, Z., Morrison, A. C., Boerwinkle, E., & Lin, X. (2019). ACAT: a fast and powerful p value combination method for rare-variant analysis in sequencing studies. *The American Journal of Human Genetics*, 104(3), 410-421.

## 訂正 {#correction}

- **2026-12-21 · A53** 希少変異の重みの尺度と SKAT-O の探索を明確にしました。
- **2026-12-21** Markdown のリスト表示を修正しました。
