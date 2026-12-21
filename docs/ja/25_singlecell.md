---
module_id: 25_singlecell
type: concept
title: シングルセルゲノミクスとの統合
prerequisites: [06_Association_tests]
related_modules: [08_LDSC, 09_Gene_based_analysis]
concepts:
  - single-cell genomics
  - cell-type enrichment
  - scDRS
---

# ゲノム解析の先へ　シングルセルゲノミクス {#beyond-genomics-single-cell-genomics}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../25_singlecell/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


シングルセルゲノミクス（scRNA-seq、scATAC-seq、空間トランスクリプトミクス、マルチオーム解析）は、
個々の細胞で分子のばらつきを捉えます。GWAS と統合すると、
「関連領域の発見」から「細胞レベルの仕組みの推定」へと視点が広がります。
遺伝的リスクを特定の細胞種や細胞状態、制御プログラム、
空間的な位置関係と結び付けられるためです。

この節では GWAS とシングルセルデータの統合手法を、
*生物学的な問い*と*推論の解像度*に沿って整理します。

!!! note "必要なデータとツール"

    手法によって異なりますが（[手法](#approaches)参照）、通常は **GWAS 要約統計量**（多くの場合 **LD スコア**または**参照パネル**も）と**手法ごとのソフトウェア**が必要です。[LDSC](08_LDSC.md)、[MAGMA](09_Gene_based_analysis.md)、各節で紹介する単一細胞アトラスや統合ツールなどを使います。

---

**このページの目次**

[TOC]

---


## なぜ GWAS とシングルセルデータを統合するのでしょうか {#why-integrate-gwas-with-single-cell-data}

GWAS で形質に関連する座位を精度よく同定できても、
次の重要な問いが残ります。

1. **どの細胞種が遺伝的リスクを媒介しますか？**
2. **どの細胞状態やプログラムが関与しますか？**
3. **組織の構造のどこにリスクが現れますか？**

シングルセルデータにより、次のような解析が可能になります。

- GWAS シグナルを細胞種や細胞状態ごとに分解する
- 関連する細胞で遺伝子と制御プログラムに優先順位を付ける
- 不均一な組織（免疫系、脳、腫瘍微小環境）の構成を調べる
- 細胞種特異的な遺伝的構造（sc-eQTL、scATAC-QTL、状態依存の効果など）を調べる

---

## GWAS とシングルセル解析の統合手法の枠組み {#framework-for-gwassingle-cell-methods}

手法は独立した二つの軸で整理できます。

---


### 遺伝情報を扱う単位 {#genetic-abstraction-level}

- 変異・遺伝率
- 遺伝子
- 細胞
- 空間・組織の位置関係

---


### 生物学的な解像度 {#biological-resolution}

- 細胞種
- 細胞状態・プログラム
- 制御機構
- 空間的ニッチ

---

## 手法 {#approaches}

---


### 1. 細胞種別の遺伝率と遺伝子セットの濃縮解析 {#1-cell-type-heritability-and-gene-set-enrichment}
*（変異または遺伝子単位。集団全体のシグナルを扱います）*

**代表的な手法**

- LDSC-seg（層別 LD スコア回帰） [GitHub](https://github.com/bulik/ldsc)
- MAGMA（遺伝子特性・遺伝子セット解析） [ソフトウェア](https://cncr.nl/research/magma/)

**中心となる問い**
特定の細胞種に特異的な遺伝子や注釈領域に GWAS シグナルが集中していますか？

**基本的な考え方**

- 発現またはクロマチンデータから細胞種特異的な注釈を作成します。
- GWAS の遺伝率を分割するか（LDSC-seg）、遺伝子単位の関連を解析します（MAGMA）。
- LD と基本的なゲノム特性を考慮して濃縮を検定します。

**主な入力**

- GWAS 要約統計量
- 細胞種ごとに集約した発現量またはクロマチン開放性のプロファイル
- LD 参照パネル

**主な出力**

- 細胞種・組織ごとの濃縮統計量

**長所**

- LD を考慮でき、頑健で解釈しやすいです。
- 最初に候補の優先順位を付けるのに適しています。

**限界**

- 解像度は細胞種までで、個々の細胞は区別できません。
- 遺伝子と SNP の対応付けに左右されます。

**解析の流れ**
```
GWAS Summary Statistics
         ↓
    LD Reference Panels
         ↓
Cell-type Aggregated Expression/Accessibility Profiles
         ↓
    [LDSC-seg: Stratified LD Score Regression]
    [MAGMA: Gene-property Analysis]
         ↓
    Enrichment Statistics per Cell Type
```

---

### 2. 細胞・細胞状態ごとの疾患関連スコア {#2-per-cell-and-per-state-disease-relevance-scoring}
*（単一細胞の解像度で異質性を考慮します）*

**代表的な手法**

- scDRS - [GitHub](https://github.com/martinjzhang/scDRS)

**中心となる問い**
特定の疾患に最も深く関連するのはどの細胞や細胞状態ですか？

**基本的な考え方**

- GWAS 要約統計量を遺伝子単位の疾患スコアに変換します。
- 疾患関連遺伝子の協調的な発現に基づき各細胞をスコア化します。
- 特性をそろえた対照遺伝子セットを用いて較正と統計検定を行います。

**主な入力**

- scRNA-seq データ（細胞×遺伝子の発現行列）
- GWAS 要約統計量またはそれに基づく遺伝子スコア

**主な出力**

- 細胞ごとの疾患関連スコア
- クラスター・細胞状態ごとの集計

**長所**

- 同一細胞種内の異質性を捉えます。
- まれな状態、一過性の状態、活性化状態を見つけやすくなります。

**限界**

- 発現に基づくため、制御変異を直接モデル化しません。
- 解釈は相関にとどまり、因果関係を示せません。

**解析の流れ**
```
GWAS Summary Statistics
         ↓
    Gene-level Disease Scores
         ↓
    scRNA-seq Data (Cell × Gene Matrix)
         ↓
    [scDRS: Score Each Cell]
         ↓
    Disease Relevance Score per Cell
         ↓
    Cluster/State-level Summaries
```

---

### 3. 変異・遺伝子・細胞種の対応付け {#3-variant-to-gene-to-cell-type-linking}
*（機序と制御の観点から解釈します）*

**代表的な手法**

- sc-linker - [GitHub](https://github.com/karthikj89/scgenetics)

**中心となる問い**
GWAS で見つかった座位の効果を媒介する遺伝子はどれで、どの細胞種で働きますか？

**基本的な考え方**

- GWAS の座位と単一細胞のクロマチン開放性・発現を統合します。
- 非コード変異を制御要素に対応付けます。
- 細胞種ごとに制御要素と標的遺伝子を結び付けます。

**主な入力**

- GWAS 要約統計量またはファインマッピング済みの領域
- scATAC-seq またはマルチオームデータ
- 単一細胞の遺伝子発現

**主な出力**

- 座位ごとの有力な原因遺伝子候補
- 細胞種特異的な制御関係

**長所**

- 因果的な解釈に近づけます。
- 制御の背景を明示的にモデル化できます。

**限界**

- 高品質の制御マップが必要です。
- ピークと遺伝子の対応付けには依然ノイズがあります。

**解析の流れ**
```
GWAS Summary Statistics / Fine-mapped Loci
         ↓
    scATAC-seq / Multiome Data
         ↓
    Single-cell Gene Expression
         ↓
    [sc-linker: Link Variants → Regulatory Elements → Genes]
         ↓
    Prioritized Causal Genes per Locus
         ↓
    Cell-type-specific Regulatory Links
```

---

### 4. 遺伝的リスクの空間マッピング {#4-spatial-mapping-of-genetic-risk}
*（組織構造と微小環境を考慮します）*

**代表的な手法**

- gsMap - [GitHub](https://github.com/JianYang-Lab/gsMap)

**中心となる問い**
遺伝的リスクは組織のどこに現れますか？

**基本的な考え方**

- グラフニューラルネットワーク（GNN）を用い、遺伝子発現パターンと空間座標から均質なスポットの集まり（微小領域）を同定します。
- 微小領域内と切片全体で遺伝子発現の順位を比較し、各スポットの遺伝子特異性スコア（GSS）を計算します。
- 転写開始点からの距離（±50 kb）と SNP・遺伝子対応マップを使って GSS を SNP に割り当てます。
- 層別 LD スコア回帰（S-LDSC）で高 GSS の SNP に形質の遺伝率が集中するかを検定します。
- Cauchy 結合検定でスポットごとの関連を空間領域単位に集約します。

**主な入力**

- 空間トランスクリプトームデータ（空間座標と遺伝子発現プロファイル）
- GWAS 要約統計量
- LD 参照パネル
- SNP・遺伝子対応マップ（エピゲノムデータ由来など）
- 任意で細胞種の注釈に関する事前情報

**主な出力**

- 空間スポットごとの濃縮統計量と P 値
- 形質関連細胞・領域の空間マップ
- 領域単位に集約した関連

**長所**

- 微小領域に集約することで空間トランスクリプトーム（ST）データの疎性や技術的ノイズに対処できます。
- 細胞レベルの解像度で空間的な分布を示せます。
- 解剖学的な位置と微小環境を考慮できます。
- 脳、がん、発生の研究で特に重要です。

**限界**

- 解像度は測定技術に依存します（高解像度の技術ではスポット単位、従来法ではクラスター単位）。
- 高品質の SNP・遺伝子対応マップが必要です。
- 空間解像度が上がるほど計算負荷が大きくなります。

**解析の流れ**
```
Spatial Transcriptomics Data (Expression + Coordinates)
         ↓
    [GNN: Identify Homogeneous Spots / Microdomains]
         ↓
    [Compute Gene Specificity Scores (GSS) per Spot]
         ↓
    [Map GSS to SNPs via Distance & SNP-to-Gene Links]
         ↓
    GWAS Summary Statistics + LD Reference Panels
         ↓
    [S-LDSC: Test Heritability Enrichment per Spot]
         ↓
    [Cauchy Combination Test: Aggregate to Regions]
         ↓
    Spatial Maps of Trait-associated Spots/Regions
```

---

## 手法の比較 {#conceptual-summary-table}

| 手法 | 解像度 | 主な問い |
|--------------|------------|------------------|
| LDSC-seg / MAGMA | 細胞種 | どの細胞種にシグナルが集中しますか？ |
| scDRS | 個々の細胞 | どの細胞や状態が重要ですか？ |
| sc-linker | 遺伝子と細胞種 | どの遺伝子がリスクを媒介しますか？ |
| gsMap | 空間領域 | リスクはどこに現れますか？ |

---

## 重要用語 {#key-terms}

シングルセルゲノミクス、scRNA-seq、LDSC-SEG、MAGMA、scDRS、sc-linker、gsMap、細胞種別の濃縮解析、空間トランスクリプトミクス

---

## 参考文献 {#references}

---


### 総説 {#review-papers}

- **Cuomo, A. S. E., Nathan, A., Raychaudhuri, S., MacArthur, D. G., & Powell, J. E.** (2023). Single-cell genomics meets human genetics. *Nature Reviews Genetics*, 24(8), 535–549. https://doi.org/10.1038/s41576-023-00598-6

---


### 手法の論文 {#method-papers}

- **Finucane, H. K., Reshef, Y. A., Anttila, V., Slowikowski, K., Gusev, A., Byrnes, A., et al.** (2018). Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types. *Nature Genetics*, 50(4), 621–629. https://doi.org/10.1038/s41588-018-0081-4

- **de Leeuw, C. A., Mooij, J. M., Heskes, T., & Posthuma, D.** (2015). MAGMA: generalized gene-set analysis of GWAS data. *PLoS Computational Biology*, 11(4), e1004219. https://doi.org/10.1371/journal.pcbi.1004219

- **Zhang, M. J., Hou, K., Dey, K. K., et al.** (2022). Polygenic enrichment distinguishes disease associations of individual cells in single-cell RNA-seq data. *Nature Genetics*, 54(9), 1344–1350. https://doi.org/10.1038/s41588-022-01167-z (scDRS)

- **Jagadeesh, K. A., Dey, K. K., Montoro, D. T., Mohan, R., Gazal, S., Engreitz, J. M., Xavier, R. J., Price, A. L., Regev, A., et al.** (2022). Identifying disease-critical cell types and cellular processes by integrating single-cell RNA-sequencing and human genetics. *Nature Genetics*, 54(10), 1479–1492. https://doi.org/10.1038/s41588-022-01187-9 (sc-linker)

- **Song, L., Chen, W., Hou, J., Guo, M., & Yang, J.** (2025). Spatially resolved mapping of cells associated with human complex traits. *Nature*, 641, 932–941. https://doi.org/10.1038/s41586-025-08757-x (gsMap)

## 訂正履歴 {#correction}

- **2026-12-21 · B02** ソースファイルとサイトで章間のリンクを修正しました。
- **2026-12-21 · B02** リポジトリでは各章のディレクトリにリンクし、サイトへの出力時にページへのリンクに変換します。
- **2026-12-21** Markdown でリストを正しく表示するため空行を追加しました。
- **2026-12-21** MAGMA のソフトウェアへのリンクを更新しました。
