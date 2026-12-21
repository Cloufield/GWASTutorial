---
module_id: 43_nonlinear_gwas
type: concept
title: GWAS における非線形モデル
prerequisites: [06_Association_tests, 33_linear_mixed_model]
concepts:
  - nonlinear genetic effects
  - set-based association test
  - kernel association test
  - genetic interaction
  - gene-environment interaction
  - variance component
---

# GWAS の非線形モデル {#nonlinear-models-in-gwas}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../43_nonlinear_gwas/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


非線形の遺伝効果には、**遺伝子間相互作用（GxG）**と**遺伝子・環境相互作用（GxE）**があります。両者を組み合わせた GxGxE では、環境によって遺伝子間相互作用自体が変わるかを調べます。ここでは統計的な課題がわかりやすい GxG から始め、次に変異集合を単位とする方法を紹介します。

---

**このページの目次**

[TOC]

---

[線形混合モデル（LMM）](33_linear_mixed_model.md)の枠組みで、変異 $j$ を単独で検定するモデルは次のように書けます。

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_j\beta_j + u + \boldsymbol{\epsilon},
$$

$y$ は表現型ベクトル、$C$ は測定した共変量の行列、$g_j$ は変異 $j$ のドサージベクトルです。$u$ は背景にある血縁関係を表し、$\epsilon$ は残差です。

## エピスタシス {#epistasis}

GWAS の統計モデルでいう**エピスタシス**とは、2 変異の組み合わせの効果を個々の効果の和だけでは表せないことです。ドサージベクトル $g_i$ と $g_j$ の相互作用を含むモデルは次式です。

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_i\beta_i + \mathbf{g}_j\beta_j + (\mathbf{g}_i \odot \mathbf{g}_j)\beta_{ij} + \boldsymbol{\epsilon}.
$$

$\beta_{ij}$ は共変量調整後に、選んだ表現型の尺度での相互作用を表します。式に慣れていない方は [LMM の章](33_linear_mixed_model.md)をご覧ください。

### 単一ペアを超えたモデル {#beyond-one-pair}

より柔軟なモデルには次のように高次項や非線形項を加えられます。

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_i\beta_i + \mathbf{g}_j\beta_j + \sum_{a=1}^{P}\sum_{b=1}^{P}\theta_{ab}\left(\mathbf{g}_i^{\circ a} \odot \mathbf{g}_j^{\circ b}\right) + \boldsymbol{\epsilon}.
$$

確定した遺伝子型 $g\in\{0,1,2\}$ では、恒等式 $g^3=3g^2-2g$ により高次のべきは冗長になります。各座位で独立な対比は最大 2 つ（相加ドサージとヘテロ接合性など）とし、その主効果を含めたうえで相互作用の検定前に計画行列の階数を確認します。連続ドサージでは共線性と不確実性を別途評価します。

### ゲノム全体で相互作用を探索する難しさ {#why-a-genome-wide-interaction-scan-is-difficult}

遺伝子型行列 $G$ が $n$ 人で測定した $M$ 個の変異を含むとします。全ペアを検定するには、各積 $g_i g_j$（$i<j$）を 1 列ずつ持つ相互作用の計画行列 $Z_{\mathrm{GxG}}$ が必要です。

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{G}\boldsymbol{\beta} + \mathbf{Z}_{\mathrm{GxG}}\boldsymbol{\gamma} + \boldsymbol{\epsilon},
\qquad
Z_{\mathrm{GxG}} \in \mathbb{R}^{n \times \binom{M}{2}}.
$$

$M=1{,}000{,}000$ 個の変異では、高次項を加える前にペアの列だけで約 $5\times10^{11}$ 本になります。計算量、多重検定の負担、相互作用項間の相関により、網羅的な推定では検出力が低く、効果の識別も難しくなります。[Hivert ら（2021）](https://doi.org/10.1016/j.ajhg.2021.02.014)は、UK Biobank の血縁のない 254,679 人の 70 形質を調べ、エピスタシスによる分散の有意な推定値を得られませんでした。

目隠しをした人々が 1 頭のゾウの異なる部分に触れるように、エピスタシスを調べる研究者も、どの側面に注目するかを選ぶ必要があります。

![目隠しをした人々がゾウの異なる部分に触れ、エピスタシスの相補的な見方を示す図](../images/epistasis_concept.png)

*図　各検定はエピスタシスのシグナルの一部を捉えます。結果の解釈では、検定の問いと分解能を意識する必要があります。*



### 変異集合を単位とするエピスタシス検定 {#set-based-epistasis-testing}

例えば遺伝子やゲノム上の一定のウィンドウなど、あらかじめ範囲を限定した変異集合にエピスタシスのシグナルがあるかを検定できます。[希少変異の関連検定](34_rare_variant.md)で紹介する SKAT の線形モデルを見てみましょう。

!!! info "SKAT のモデル"
    $k$ 個の変異を含む領域について、SKAT では次のモデルを仮定します。
    
    $$y_i = \alpha + \sum_{j=1}^{k} G_{ij} \beta_j + \epsilon_i$$
    
    $\beta_j \sim N(0, w_j^2 \tau)$ はランダム効果で、$\tau$ は分散の尺度を決める共通パラメータです。帰無仮説は $H_0: \tau = 0$（関連なし）です。
    
    SKAT の検定統計量は次のとおりです。
    
    $$Q = (y - \hat{\mu})' K (y - \hat{\mu})$$
    
    $K = GWG'$ はカーネル行列、$G$ は遺伝子型行列、$W = diag(w_1^2, ..., w_k^2)$ は変異の重みを表す行列です。

この線形カーネルは集合内の相加効果をまとめます。以下のカーネルでは同じ考え方をさまざまな非相加効果に拡張します。

#### 二次カーネルによる集合内のペア間エピスタシス {#quadratic-kernel-pairwise-epistasis-within-a-set}

[QuadKAST](https://genome.cshlp.org/content/34/9/1294) は小～中規模の変異集合内のペア間相互作用（二次効果）に注目します。各ペアを個別に検定する代わりに、ペアの積で構成したカーネルを使います。

$$
\mathbf{K}_{\mathrm{quad}} = \mathbf{Z}_{\mathrm{quad}}\mathbf{Z}_{\mathrm{quad}}^{\mathsf T},
\qquad
\mathbf{Z}_{\mathrm{quad}} = \left[\mathbf{g}_a \odot \mathbf{g}_b\right]_{a \leq b,\; a,b\in S}.
$$

対角の積は座位内の曲率、非対角の積は座位間の相互作用を表します。実装で含める項と主効果の射影方法を確認してください。集合単位の結果だけでは特定のペアを同定できません。

!!! quote "二次カーネルの参考文献"
    - Fu, B., Anand, P., Anand, A., Mefford, J., & Sankararaman, S. (2024). [A scalable adaptive quadratic kernel method for interpretable epistasis analysis in complex traits](https://doi.org/10.1101/gr.279140.124). *Genome Research*, 34(9), 1294–1303. QuadKAST.

#### 平行移動不変な RKHS カーネルによる幅広い非線形性の検出 {#shift-invariant-rkhs-kernels-broader-nonlinearity}

[FastKAST](https://github.com/sriramlab/FastKAST) は再生核ヒルベルト空間（RKHS）の平行移動不変なカーネルを使い、二次効果を超えた集合検定を行います。例えば動径基底関数（RBF）カーネルは、集合内の 2 人の遺伝子型ベクトル $\mathbf{z}_i$ と $\mathbf{z}_j$ を次のように比較します。

$$
k(\mathbf{z}_i, \mathbf{z}_j) = \exp\left(-\gamma\frac{\lVert\mathbf{z}_i - \mathbf{z}_j\rVert^2}{2}\right).
$$

二次カーネルより広い範囲の滑らかな非線形関係を表せます。FastKAST はランダム特徴量による近似を使い、バイオバンク規模の量的形質解析でこの検定を可能にします。

!!! quote "平行移動不変カーネルの参考文献"
    - Fu, B., Pazokitoroudi, A., Sudarshan, M., Liu, Z., Subramanian, L., & Sankararaman, S. (2023). [Fast kernel-based association testing of non-linear genetic effects for biobank-scale data](https://doi.org/10.1038/s41467-023-40346-2). *Nature Communications*, 14, 4936. FastKAST.

!!! warning "非線形性が必ずしもエピスタシスを意味しない理由"
    非線形の集合検定が有意であれば、選んだカーネルと調整法の下で当てはめた相加モデルからのずれが示されます。特定の相互作用 SNP ペアを同定したり、生物学的機序を証明したりしたことにはなりません。今後の GxG の章ではペア単位、周辺、集合単位で主張できることを区別します。

### 周辺エピスタシス {#marginal-epistasis}

相補的な方法として、注目する変異 $t$ を固定し、その効果が遺伝的背景全体によって変わるかを調べます。どの変異が相互作用するかを事前に知る必要はありません。ペア間の相互作用に基づく周辺エピスタシスのモデルは次式です。

$$
\mathbf{y}
= \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_t\beta_t + \mathbf{G}_{-t}\boldsymbol{\beta}_{-t}
+ \left(\mathbf{g}_t \odot \mathbf{G}_{-t}\right)\boldsymbol{\gamma}_t
+ \boldsymbol{\epsilon}.
$$

$\mathbf{G}_{-t}$ は $t$ 以外の全変異を含む行列です。$\mathbf{g}_t \odot \mathbf{G}_{-t}$ はその各行に対象変異のドサージベクトルの対応する要素を掛ける操作で、$\boldsymbol{\gamma}_t$ は対象変異の相互作用効果を含みます。MAPIT と FAME は各要素を個別に推定せず、相互作用効果全体の分散が 0 でないかを検定します。

!!! quote "周辺エピスタシスの参考文献"
    - Crawford, L., Zeng, P., Mukherjee, S., & Zhou, X. (2017). [Detecting epistasis with the marginal epistasis test in genetic mapping studies of quantitative traits](https://doi.org/10.1371/journal.pgen.1006869). *PLOS Genetics*, 13, e1006869. MAPIT.
    - Fu, B. *et al.* (2025). [A biobank-scale test of marginal epistasis reveals genome-wide signals of polygenic interaction effects](https://doi.org/10.1038/s41588-025-02411-y). *Nature Genetics*, 57, 3175–3184. FAME.



## 関連章の構成と範囲 {#module-map-and-scope}

| 下位の章 | 主な検定単位 | 主な問い | 状況 |
|---|---|---|---|
| GxG：遺伝子間相互作用 | SNP ペア、注目する SNP、変異集合 | 遺伝効果は遺伝的背景に依存するか | 計画中。ページと実装は未作成 |
| GxE：遺伝子・環境相互作用 | 変異、集合、測定した曝露 | 遺伝効果は環境や曝露によって変わるか | 計画中。ページと実装は未作成 |

予定している GxG の章では、相補的な 3 つの水準で推論を扱えます。

1. **ペア間相互作用**。特定の積 $g_j g_k$ を検定し、ペアを同定できます。ただし全ゲノムの探索では多重検定と計算の負担が大きくなります。
2. **周辺エピスタシス**。注目する変異と残りの遺伝的背景全体との相互作用を調べます。MAPIT がこの考え方を確立し、FAME がバイオバンク規模での実用化を可能にしました。
3. **集合単位の非線形性**。指定した座位、ウィンドウ、遺伝子の全体としての非線形な寄与を調べます。最初に FastKAST を取り上げる予定です。

!!! tip "各章に含める内容"
    各章では、解析単位、モデルと帰無仮説、共変量と相加効果の調整、ゲノム上の集合の定義、多重検定の対象範囲、出力項目、根拠のある解釈の限界を明記します。共通の構成にすると、異なる手法を使う GxG と今後の GxE の章を比較しやすくなります。

## 研究デザインと解釈の確認事項 {#design-and-interpretation-checks}

- **形質に合ったモデルを使います。** 最初の FastKAST 論文は量的形質が対象です。二値形質、生存時間、家系、複数の祖先集団の解析に、その較正法や実装がそのまま使えるとは限りません。
- **研究デザインを尊重します。** 線形検定を超える場合も集団構造、血縁関係、バッチ効果、表現型変換、遺伝子型の QC は重要です。
- **発見と説明を分けます。** カーネルのシグナルは追跡する集合の優先順位付けに使えます。相互作用ペアの特定、機能的な証拠、再現性の確認はそれぞれ別の問いに答えます。
- **検定群を事前に定義します。** 検定する集合数と形質数に応じて補正し、探索的解析か対象を絞った検定かを明記します。

??? note "執筆者向け　GxG・GxE 手法の追加"
    手法を追加する前に次の仕様をまとめてください。

    1. **問いと単位**。検定対象はペア、注目する変異、領域、遺伝子、経路、曝露、遺伝子型と曝露のペアのどれですか。
    2. **モデル**。固定効果、ランダム効果、カーネルや相互作用の項はどれですか。各記号の次元と意味を示してください。
    3. **帰無仮説と対立仮説**。$H_0$ の下でどの係数や分散成分が 0 になりますか。
    4. **調整**。どの共変量、相加的遺伝効果、血縁関係の項、局所 LD の調整を含めますか。
    5. **推論**。統計量、較正法、多重検定の対象範囲は何ですか。
    6. **出力と解釈**。有意な結果から何がわかり、何がわからないのでしょうか。
    7. **実習**。上記が決まってから、インストール、データ準備、再現可能なスクリプト、期待される出力を追加します。


## 重要用語 {#key-terms}

非線形遺伝効果、集合単位の関連検定、カーネル、カーネル行列、分散成分、ランダム特徴量による近似、遺伝的相互作用、エピスタシス、周辺エピスタシス、遺伝子・環境相互作用（GxE）、遺伝的関係行列（GRM）、FastKAST

## 参考文献 {#references}

- Crawford, L. *et al.* [Detecting epistasis with the marginal epistasis test in genetic mapping studies of quantitative traits](https://doi.org/10.1371/journal.pgen.1006869). *PLOS Genetics* 13, e1006869 (2017). MAPIT.
- Hivert, V. *et al.* [Estimation of non-additive genetic variance in human complex traits from a large sample of unrelated individuals](https://doi.org/10.1016/j.ajhg.2021.02.014). *The American Journal of Human Genetics* 108, 786–798 (2021).
- Fu, B., Anand, P., Anand, A., Mefford, J., & Sankararaman, S. [A scalable adaptive quadratic kernel method for interpretable epistasis analysis in complex traits](https://doi.org/10.1101/gr.279140.124). *Genome Research* 34, 1294–1303 (2024). QuadKAST.
- Fu, B. *et al.* [Fast kernel-based association testing of non-linear genetic effects for biobank-scale data](https://doi.org/10.1038/s41467-023-40346-2). *Nature Communications* 14, 4936 (2023). FastKAST.
- Fu, B. *et al.* [A biobank-scale test of marginal epistasis reveals genome-wide signals of polygenic interaction effects](https://doi.org/10.1038/s41588-025-02411-y). *Nature Genetics* 57, 3175–3184 (2025). FAME.

## 訂正 {#correction}

- **2026-12-21 · A33** 確定した遺伝子型の高次のべきの冗長性とモデルの階数を説明しました。
- **2026-12-21** 手法のチェックリストを執筆者用の折りたたみ欄に残し、リポジトリの図にリンクしました。
