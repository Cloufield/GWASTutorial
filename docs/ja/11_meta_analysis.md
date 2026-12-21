---
module_id: 11_meta_analysis
type: hands_on
title: メタ解析
prerequisites: [06_Association_tests]
produces: [synthetic_ivw_1.tbl]
primary_script: GlucoseExample/metal.txt
tools: [metal]
concepts:
  - meta-analysis
  - fixed effects
  - random effects
---

# メタ解析 {#meta-analysis}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../11_meta_analysis/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## 目的 {#aims}

メタ解析は、複数の研究のエビデンスを一つの結果に統合する代表的な統計手法です。

!!! note "小規模なゲノムワイド関連解析で起こり得る問題"
    - 対象となるマーカーや遺伝的多様性の範囲が限られる
    - 効果量の推定精度が低い
    - 統計的検出力が低い

こうした問題に対し、複数の GWAS 要約統計量を統合するメタ解析が有効です。要約統計量の公開が進む中、標本数を増やして検出力を高められます。

!!! note "メタ解析で期待できること"

    - [x] GWAS の検出力を高めます。
    - [x] 効果量の推定精度が向上し、後続の解析（PRS や MR など）に役立ちます。
    - [x] 有病率が低い疾患や研究の少ない疾患を調べる機会が増えます。
    - [x] 研究間で結果を相互に検証できます。

---


## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **GWAS 要約統計量**　コホートごとに CHR、POS、BETA、SE、P、N、アレル、EAF をそろえます（[データの統一と QC](#harmonization-and-qc-for-gwa-meta-analysis)）。
    - **ソフトウェア METAL**　固定効果の例で [METAL](#metal) を、ランダム効果の節で R の `metafor` を使います。

---

## メタ解析の一般的な流れ {#a-typical-workflow-of-meta-analysis}

<img width="450" alt="メタ解析の流れ" src="https://user-images.githubusercontent.com/40289485/218293217-d6a50f73-98f7-4957-82a3-d10a85bed8dc.png">

---


## GWAS メタ解析のためのデータの統一と QC {#harmonization-and-qc-for-gwa-meta-analysis}

どの種類のメタ解析でも、予期しないエラーや異質性を避けるため、必要な情報がそろっていることを確認し、品質管理（QC）とデータの統一を行います。

!!! info "データセット選定の要点"
    - [x] **最低限必要なデータ項目**（CHR、POS、BETA、SE、P、N、EA、NEA、EAF など）
    - [x] **表現型の定義**
    - [x] 研究デザイン
    - [x] **標本の重複**（独立した集団か）
    - [x] 適切な引用文献（研究デザイン、表現型の定義、QC の詳細を確認できるか）
    - [x] データの完全性（md5sum で確認）
    - [x] 祖先集団（共通の祖先集団か）
    - [x] 一次配布元からの入手（なるべく二次配布を避ける）

!!! info "品質管理の要点"
    - [x] マイナーアレル頻度が低すぎる変異を除く
    - [x] 多アレル変異を除く
    - [x] 重複変異を除く
    - [x] コピー数変異を除く
    - [x] 挿入・欠失を正規化する
    - [x] 表記を統一する
    - [x] 効果量が極端な変異を除く
    - [x] インピュテーション精度の低い変異を除く

!!! info "データ統一の要点"
    - [x] ゲノム座標をそろえる
    - [x] 鎖の向きをそろえる（通常は順鎖）
    - [x] 回文型 SNP に注意する

---


## 固定効果メタ解析 {#fixed-effects-meta-analysis}

ここでいう固定効果とは、簡単に言えば研究間分散がゼロということです。固定効果モデルでは、ある SNP の効果量は研究間で共通と仮定します。

!!! info "固定効果モデル"
    $$ \bar{\beta_{ij}} = {{\sum_{i=1}^{k} {w_{ij} \beta_{ij}}}\over{\sum_{i=1}^{k} {w_{ij}}}} $$

    - $w_{ij} = 1 / Var(\beta_{ij})$

---


### 異質性検定 {#heterogeneity-test}

!!! info "Cochran の Q 検定と $I^2$"

    $$ Q = \sum_{i=1}^{k} {w_i (\beta_i - \bar{\beta})^2} $$

    $$ I_j^2 =  {{Q_j - df_j}\over{Q_j}}\times 100% =  {{Q - (k - 1)}\over{Q}}\times 100% $$

    $Q \le (k-1)$ のとき、$I^2$ は通常 **0%** と報告します（標本誤差を超える異質性は見られません）。

---


### METAL {#metal}

[METAL](https://github.com/statgen/METAL) は標本数と分散の逆数による重み付けに対応します。実習では同じ標準化形質を測った架空の 3 コホートを統合します。入力表はすべて同梱されています。[開発元の血糖値の実習](https://github.com/statgen/METAL/tree/ab5d19155aa72cef5ca5d2876aea0dd6b9fcba0d/examples/GlucoseExample)では別のファイルと専用の制御スクリプトを使います。

!!! example "同梱の METAL 制御ファイルによる固定効果逆分散重み付け法（IVW）"

    ```bash
    cd 11_meta_analysis/GlucoseExample

    metal metal.txt
    ```

    `synthetic_ivw_1.tbl` で `toy1` を確認します。コホート B の G 当たりの効果は −0.20 です。A 当たりにそろえると 3 つの効果は 0.10、0.20、0.30 です。重みが 400、400、100 なので、統合した効果は 0.1667（SE 0.0333）です。

<span id="the-bundled-control-file-selects-scheme-stderr-before-processing-any-study-check-allele-alignment-comparable-trait-transformations-and-units-independent-samples-and-positive-standard-errors-before-combining-effects-with-weights-1se2-investigate-heterogeneity-separately"></span>
同梱の制御ファイルは各研究の処理前に `SCHEME STDERR` を選択します。重み $1/SE^2$ で統合する前に、アレルの整合、形質の変換と単位の比較可能性、標本の独立性、標準誤差が正であることを確認してください。異質性は別途調べます。

---


## ランダム効果メタ解析 {#random-effects-meta-analysis}

ランダム効果モデルでは、ある SNP の真の効果量が研究によって異なり得ると仮定し、ゼロとは限らない研究間分散をモデル化します。

効果に異質性がある場合、固定効果推定での分散の過小評価を補うために研究間分散を考慮します。  

---


### GWAMA {#gwama}

!!! quote "ランダム効果モデル"
    ランダム効果の分散成分は次式で推定できます。

    $$ r_j^2 = max\left(0, {{Q_j - (N_j -1)}\over{\sum_iw_{ij} - ({{\sum_iw_{ij}^2} \over {\sum_iw_{ij}}})}}\right)$$

    SNP j の効果量は次式で得られます。

    $$ \bar{\beta_j}^* = {{\sum_{i=1}^{k} {w_{ij}^* \beta_i}}\over{\sum_{i=1}^{k} {w_{ij}^*}}} $$

    重みは次式で推定します。

    $$w_{ij}^* = {{1}\over{r_j^2 + Var(\beta_{ij})}} $$

ランダム効果モデルは、広く使われるもう一つの GWAS メタ解析ツール GWAMA に実装されています。公式資料は[こちら](https://genomics.ut.ee/en/tools)です。

!!! example "GWAMA によるランダム効果メタ解析の最小構成例"

    GWAMA の入力ファイルに各要約統計量のパスを記載します。列名は統一してください。

    ```txt title="GWAMA_script.in"
    Pop1.txt
    Pop2.txt
    Pop3.txt
    ```

    ```bash
    GWAMA \
        -i GWAMA_script.in \
        --random \
        -o myresults
    ```

---


### Python で計算する固定効果 IVW とランダム効果 DL {#manual-calculation-in-python-ivw-fixed-and-dl-random-effects}

スクリプト [`manual_meta_ivw.py`](https://github.com/cloufield/GWASTutorial/blob/main/11_meta_analysis/manual_meta_ivw.py) では **numpy** と **scipy** だけを使い、**逆分散重み付け固定効果法**（[固定効果メタ解析](#fixed-effects-meta-analysis)や METAL と同じ IVW）、**Cochran の Q と I²**、**DerSimonian–Laird ランダム効果法**を順に計算します。研究間分散の扱いは上記の GWAMA の $r_j^2$ と $w_{ij}^*$ と同じです。

最初に**架空の 3 研究の例**（異質性が低く $\tau^2=0$）を出力します。**二つ目の例**は研究間のばらつきが大きく、$\tau^2>0$ となり、ランダム効果の標準誤差は固定効果より大きくなります。

!!! example "学習用スクリプトの実行"

    ```bash
    cd 11_meta_analysis
    pip install numpy scipy   # if needed
    python3 manual_meta_ivw.py
    ```

    `main()` 関数の配列 `beta` と `se` を変更すると、自分でそろえた 1 変異の要約統計量でも試せます。

!!! note "ゲノム全体への適用"

    GWAS のメタ解析ではデータ統一後に**各 SNP** でこの計算を繰り返します。数百万変異の処理には METAL や GWAMA などコンパイル済みのツールを使います。この Python ファイルは実データの大規模処理には向かず、**統計の仕組みを理解する**ためのものです。

---

## 祖先集団横断メタ解析 {#cross-ancestry-meta-analysis}

---


### MANTRA {#mantra}

MANTRA（Meta-ANalysis of Transethnic Association studies）は、祖先集団横断メタ解析の異質性に取り組んだ初期の手法です。

MANTRA は類似性の事前モデルに基づいて GWAS を祖先集団ごとのクラスターに分類するベイズ分割モデルを用います。マルコフ連鎖モンテカルロ（MCMC）法でパラメータの事後分布を近似するため計算負荷が高いことがあります。さまざまな異質性モデルで、ランダム効果メタ解析よりも検出力とマッピング解像度の向上が報告されています。

---


### MR-MEGA {#mr-mega}

MR-MEGA はメタ回帰で祖先集団間の効果量の異質性をモデル化します。公式資料は[こちら](https://genomics.ut.ee/en/tools)です（筆頭著者は GWAMA と同じです）。


!!! quote "MR-MEGA のメタ回帰"
    まず常染色体変異を用いて GWAS 間のペアごとのユークリッド距離行列 $D$ を作ります。変異 $j$ の研究 k でのアレル頻度を $p_{kj}$ とすると、研究ペアに対応する行列 D の要素 $d_{k'k}$ は次のように書けます。

    $$d_{k'k} = {{\sum_jI_j(p_{kj}-p_{k'j})^2}\over{\sum_jI_j}}$$

    - $I$ は $j$ 番目の変異を含めるかを示す指示変数です。

    次に多次元尺度構成法（MDS）で遺伝的変異の T 本の軸（研究 k の座標は $x_k$）を求めます。

    各変異 j の参照アレルの効果量を次の線形回帰でモデル化できます。

    $$E[\beta_{kj}] = \beta_j + \sum_{t=1}^T\beta_{tj}x_{kj}$$

    - $\beta_j$ は切片です。
    - $\beta_{tj}$ は変異 $j$ に対する遺伝的変異の第 $t$ 軸の効果量です。

!!! example "MR-MEGA によるメタ解析の最小構成例"

    GWAMA と同様、MR-MEGA の入力ファイルに各要約統計量のパスを記載し、列名を統一します。

    ```txt title="MRMEGA_script.in"
    Pop1.txt.gz
    Pop2.txt.gz
    Pop3.txt.gz
    Pop4.txt.gz
    Pop5.txt.gz
    Pop6.txt.gz
    Pop7.txt.gz
    Pop8.txt.gz
    ```

    ```bash
    MR-MEGA \
        -i MRMEGA_script.in \
        --pc 4 \
        -o myresults
    ```

---


## 希少変異のメタ解析 {#rare-variant-meta-analysis}

希少変異の関連解析では、個々の SNP の独立な検定に加えて、通常は**変異セット、領域、遺伝子単位**の検定（バーデン、SKAT、SKAT-O、ACAT など）を行います。**コホート間のメタ解析**でもこの構造に合わせ、**集約単位を統一**し（同じ遺伝子・領域、変異マスク、重み、整合するアレルの符号化）、検定に適した統計量で統合します。*単一研究内の希少変異検定*は[希少変異の関連検定](34_rare_variant.md)を参照してください。

!!! info "基本式　コホート間のスコア統計量の統合"

    固定したマスクの変異 $j$ について、コホート $k$ が**帰無モデルのスコア** $S_{jk}$ とその**分散** $V_{jk}$ を提供するとします（二値形質では SPA などで補正済みの場合があります）。コホートが独立なら、通常は次式でスコアと分散を**統合**します。

    $$ S_j^* = \sum_{k=1}^{K} S_{jk}, \qquad V_j^* = \sum_{k=1}^{K} V_{jk}. $$

    $m$ 個の変異の**集合**で $S^* = (S_1^*,\ldots,S_m^*)^\top$、$V^* = \mathrm{diag}(V_1^*,\ldots,V_m^*)$ とします。一般的な**サンドイッチ型**の共分散行列は、集合内の遺伝子型相関 $\mathrm{Cor}(G)$（LD や交差積から計算）と統合した分散を用います。

    $$ \mathrm{Cov}(S^*) \approx V^{*1/2}\, \mathrm{Cor}(G)\, V^{*1/2}. $$

    ソフトウェアは合計と $\mathrm{Cov}(S^*)$ の構築の前に $V_{jk}$ を補正します（SPA や Meta-SAIGE の遺伝子型カウントに基づく SPA など）。詳細は実装によります。

---


### 高頻度 SNP のメタ解析との違い {#how-it-differs-from-common-variant-snp-meta-analysis}

| 項目 | 高頻度変異の GWAS メタ解析（METAL など） | 希少変異のメタ解析 |
|--------|----------------------------------------|-------------------|
| 解析単位 | 通常は SNP ごと | **遺伝子・領域・変異セット**（バーデンや SKAT のウィンドウ）単位が多い |
| 研究ごとの出力 | 統一後の SNP ごとの $\beta$ と SE（または $Z$ と $N$） | セット内の**スコア統計量**と、SKAT 系では**スコアの共分散**。統一したバーデンの $\beta$ と SE の場合もある |
| 変異の対応付け | EA/NEA、鎖の向き、位置を統一 | **集約単位**をそろえ、同じマスク、同じ機能フィルター（LoF など）、整合したアレルの符号化を使用。通常は頻度の閾値や重み付けも比較可能にする |
| 異質性 | Cochran の $Q$、ランダム効果 | 同じく重要。特に**マスクの違い**、祖先集団固有の頻度差、研究ごとの利用可能な変異の違いに敏感 |

!!! note "単純な SNP メタ解析ツールだけでは不十分な理由"

    通常の**変異ごと**の逆分散法は各研究で同じ検定を仮定します。**SKAT** と **SKAT-O** は変異ごとのスコアと集合内の共分散を使います。各コホートの遺伝子や変異セットの最終 *p* 値だけを Fisher 法でまとめても、一般に適切なスコアに基づく希少変異メタ解析と**同等にはならず**、検出力も低くなりがちです。

---


### スコアに基づくメタ解析（RAREMETAL） {#score-based-meta-analysis-raremetal}

**RAREMETAL** は最終的なセット単位の *p* 値だけでなく、各研究の**スコア統計量**と、分散成分検定では**変異間のスコア共分散**を統合します。各研究でメタ解析ソフトウェアが求める統計量を出力する互換性のある手順を使います。個人単位の遺伝子型をまとめられない場合の標準的な方法です。

!!! info "基本式　統合スコアのバーデン検定と SKAT 系検定"

    対象セットの $m$ 変異の**統合スコア**を $S^* = (S_1^*,\ldots,S_m^*)^\top$ とし、$\Sigma^* = \mathrm{Cov}(S^*)$ とします。$w = (w_1,\ldots,w_m)^\top$ は**重みベクトル**（MAF に基づくベータ分布の重みなど）とし、$W = \mathrm{diag}(w_1^2,\ldots,w_m^2)$ と定義します。

    **バーデン検定（方向性を考慮）の統計量**は次の二次形式です。通常の近似では自由度は 1 です。

    $$ Q_{\mathrm{burden}} = \frac{\bigl(w^\top S^*\bigr)^2}{w^\top \Sigma^* w}. $$

    **SKAT（分散成分）の統計量は以下のとおりです。**

    $$ Q_{\mathrm{SKAT}} = S^{*\top} W\, S^*. $$

    $H_0$ のもとで $Q_{\mathrm{SKAT}}$ は、$W^{1/2} \Sigma^* W^{1/2}$ の固有値で決まる **$\chi^2_1$ の重み付き和**で近似するのが一般的です（ソフトウェアでは Davies 法などで *p* 値を算出します）。

    **SKAT-O** は混合パラメータ $\rho \in [0,1]$ を探索し、バーデンと SKAT の成分を一つの包括的検定にまとめます（Lee らの最適統合法）。

!!! info "統計的な枠組みを学ぶ文献"

    基本は各コホートの**帰無モデルのスコア統計量**を研究間で足し、その分散と共分散を用いてバーデンや SKAT 系のメタ解析を行うことです。Feng ら（Bioinformatics 2014）と Liu ら（Nature Genetics 2014）を参照してください。

他のソフトウェアやパイプライン（R の **seqMeta** など）も同様の**スコア統合**でバーデンや SKAT 系の検定を行います。各ツールの入力形式を確認し、コホートごとの解析で**血縁のある標本**、**変異間相関**、**集合の定義**を一貫して扱っているか確認してください。

---


### 他の希少変異スコア統合ツール（Meta-SAIGE、MetaSKAT、MetaSTAAR） {#other-rare-variant-score-meta-tools-meta-saige-metaskat-metastaar}

[**Meta-SAIGE**](https://www.nature.com/articles/s41588-025-02403-y) は **SAIGE-GENE+** を**要約統計量**の統合に拡張します。各コホートの変異ごとの**スコア**、分散、**疎な LD** を使い、遺伝子・セット単位で**バーデン**、**SKAT**、**SKAT-O** を行います。超希少変異の集約、マスク間の **Cauchy** 法による統合、症例対照比が偏った二値形質での **SPA** に対応し、コホートごとの LD を別の表現型にも使えます。

[**MetaSKAT**](https://doi.org/10.1016/j.ajhg.2013.05.010) は**シーケンシング**研究の希少変異の**遺伝子・セット**単位のメタ解析を行う初期の**汎用的な枠組み**で、**R** パッケージ **MetaSKAT** を使います。各コホートから変異ごとの**スコア統計量**と**検定対象セット内のスコア共分散**を出力し、個人単位の遺伝子型なしで**バーデン**、**SKAT**、**SKAT-O** を統合します。

[**MetaSTAAR**](https://www.nature.com/articles/s41588-022-01225-6) は**バイオバンク規模の WGS/WES** メタ解析向けです。研究ごとの統計量を**疎な形式**で保存して大規模な統合を可能にし、**複数の機能アノテーション**で**コード**・**非コード**領域のマスク内の変異を重み付けします。**血縁**、**集団構造**を考慮でき、**量的形質**と**二値形質**に対応します。

---


### 統一されたバーデン要約統計量の逆分散メタ解析 {#inverse-variance-meta-of-harmonized-burden-summaries}

各研究が**同一の事前定義済みバーデン**（同じ変異、重み、バーデンと効果アレルの符号化）について**単一の効果量**と**標準誤差**を報告する場合、そのスカラー値に通常の固定効果またはランダム効果の逆分散法を使えます。全コホートが同じ**解析計画**に沿ってバーデンを構成した場合に特に妥当です。

!!! info "基本式　統一した単一バーデン（スカラー）の逆分散メタ解析"

    $K$ 件の研究の統一されたバーデン推定値 $\beta_k$ と $\mathrm{SE}_k$ から $w_k = 1 / \mathrm{SE}_k^2$ と置きます。**固定効果**の統合推定値は[固定効果メタ解析](#fixed-effects-meta-analysis)と一致します。

    $$ \bar{\beta} = \frac{\sum_{k=1}^{K} w_k\, \beta_k}{\sum_{k=1}^{K} w_k}, \qquad \mathrm{SE}(\bar{\beta}) = \frac{1}{\sqrt{\sum_{k=1}^{K} w_k}}. $$

    **ランダム効果**メタ解析（例として $\beta_k$ と重み $w_k$ で DerSimonian–Laird の $\tau^2$ を求め、重みを $w_k^* = 1/(\tau^2 + \mathrm{SE}_k^2)$ に更新）は [GWAMA](#gwama) や [Python での計算](#manual-calculation-in-python-ivw-fixed-and-dl-random-effects)と同じ式を使います。

!!! warning "データ統一と妥当性"

    バーデンの $\beta$ と SE の IVW メタ解析は、研究間で**バーデンの構成**が一致するときに限り適切です。異なる変異マスク、MAF の閾値、機能アノテーション、重み付けを再処理せずに混ぜないでください。

---

## Global Biobank Meta-analysis Initiative (GBMI) {#global-biobank-meta-analysis-initiative-gbmi}

大規模メタ解析で疾患の理解が深まった近年の成功例に GBMI があります。

詳細は[こちら](https://www.globalbiobankmeta.org/)を参照してください。

---


## サンプルスクリプト {#sample-script}

!!! example "解析の流れ"
    ```bash
    cd 11_meta_analysis/GlucoseExample
    metal metal.txt
    ```

データ統一、METAL、ランダム効果メタ解析のコマンドは README の該当箇所を参照してください。

---

## 重要用語 {#key-terms}

メタ解析、固定効果、ランダム効果、異質性、METAL、ゲノムワイド関連解析

---

## 参考文献 {#references}

- **総説**　 Zeggini, E., & Ioannidis, J. P. (2009). Meta-analysis in genome-wide association studies.
- **総説**　 Evangelou, E., & Ioannidis, J. P. (2013). Meta-analysis methods for genome-wide association studies and beyond. Nature Reviews Genetics, 14(6), 379-389.
- **metal** : Willer, C. J., Li, Y., & Abecasis, G. R. (2010). METAL: fast and efficient meta-analysis of genomewide association scans. Bioinformatics, 26(17), 2190-2191.
- **gwama** : Mägi, R., & Morris, A. P. (2010). GWAMA: software for genome-wide association meta-analysis. BMC bioinformatics, 11, 1-6.
- **mantra**: Morris, A. P. (2011). Transethnic meta‐analysis of genomewide association studies. Genetic epidemiology, 35(8), 809-822.
- **mr-mega** :Mägi, R., Horikoshi, M., Sofer, T., Mahajan, A., Kitajima, H., Franceschini, N., ... & Morris, A. P. (2017). Trans-ethnic meta-regression of genome-wide association studies accounting for ancestry increases power for discovery and improves fine-mapping resolution. Human molecular genetics, 26(18), 3639-3650.
- **GBMI** : Zhou, W., Kanai, M., Wu, K. H. H., Rasheed, H., Tsuo, K., Hirbo, J. B., ... & Study, C. O. H. (2022). Global Biobank Meta-analysis Initiative: Powering genetic discovery across human disease. Cell Genomics, 2(10), 100192.
- **rare-variant meta (framework)** : Liu, D. J., Peloso, G. M., Zhan, X., Holmen, O. L., Zawistowski, M., ... & Abecasis, G. R. (2014). Meta-analysis of gene-level tests for rare variant association. *Nature Genetics*, 46(2), 155–165.
- **raremetal** : Feng, S., Liu, D., Zhan, X., Wing, M. K., & Abecasis, G. R. (2014). RAREMETAL: fast and powerful meta-analysis of rare variants. *Bioinformatics*, 30(19), 2828–2829.
- **meta-saige** : Park, E., Nam, K., Jeong, S., ... Zhou, W., & Lee, S. (2025). Scalable and accurate rare variant meta-analysis with Meta-SAIGE. *Nature Genetics*, 57, 3185–3192. [https://doi.org/10.1038/s41588-025-02403-y](https://www.nature.com/articles/s41588-025-02403-y)
- **metaskat** : Lee, S., Teslovich, T. M., Boehnke, M., & Lin, X. (2013). General framework for meta-analysis of rare variants in sequencing association studies. *American Journal of Human Genetics*, 93(1), 42–53. [https://doi.org/10.1016/j.ajhg.2013.05.010](https://doi.org/10.1016/j.ajhg.2013.05.010)
- **metastaar** : Li, X., Quick, C., Zhou, H., Gaynor, S., Liu, Y., Chen, H., ... & Lin, X. (2022). Powerful, scalable and resource-efficient meta-analysis of rare variant associations in large whole genome sequencing studies. *Nature Genetics*, 55(1), 154–164. [https://doi.org/10.1038/s41588-022-01225-6](https://www.nature.com/articles/s41588-022-01225-6)
- **cauchy-combination** : Liu, Y., & Xie, J. (2020). Cauchy combination test: a powerful test with analytic p-value calculation under arbitrary dependency structures. *Journal of the American Statistical Association*, 115(529), 393–402.
- **skat-o** : Lee, S., Wu, M. C., & Lin, X. (2012). Optimal unified approach for rare-variant association testing with application to small-sample case-control whole-exome sequencing studies. *American Journal of Human Genetics*, 91(2), 224–237.

## 訂正履歴 {#correction}

- **2026-12-21 · A15** 配布する METAL ファイルで逆分散重み付けを有効にしました。
- **2026-12-21 · B02** ソースファイルとサイトで章間のリンクを修正しました。
- **2026-12-21 · B02** リポジトリでは各章のディレクトリにリンクし、サイトへの出力時にページへのリンクに変換します。
- **2026-12-21** サイト出力時に補助スクリプトをリポジトリ内のファイルにリンクしました。
- **2026-12-21** 説明文を目次から外し、元のリンクを維持しました。
- **2026-12-21** 血糖値研究のファイルを架空の 3 コホートとアレル整合の計算例に置き換えました。
