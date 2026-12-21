---
module_id: 09_Gene_based_analysis
type: hands_on
title: MAGMA による遺伝子・遺伝子セット解析
prerequisites: [08_LDSC]
produces: [HDLC_chr3.magma.input.p.txt]
primary_script: 0_format.sh
tools: [magma]
concepts:
  - gene-based test
  - gene-set analysis
  - MAGMA
---

# 遺伝子解析と遺伝子セット解析 {#gene-and-gene-set-analysis}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../09_Gene_based_analysis/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア MAGMA**　バイナリを導入し、`PATH` に追加します（[MAGMA のインストール](#install-magma)）。
    - **MAGMA の参照データ**　遺伝子の位置、LD 参照パネル、必要に応じて MSigDB の遺伝子セットを使います（[参照ファイルのダウンロード](#download-reference-files)）。
    - **GWAS 要約統計量**　染色体別の SNP の *p* 値を使います（例は [08_LDSC](08_LDSC.md) の BBJ HDL-C）。

---


### MAGMA とは {#magma-introduction}

MAGMA は遺伝子単位の解析（gene-based analysis）と遺伝子セット解析（gene-set analysis）に広く使われています。

!!! info "MAGMA の概要"
    <img width="700" alt="MAGMA の解析概要" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/3b0c887b-ead4-4146-ad01-c3693b9cff2f">


MAGMA の**遺伝子単位の解析**には次の 2 種類のモデルがあります。

**1. 重回帰に基づく主成分回帰**

MAGMA は複数の主成分を用いる線形回帰と F 検定により遺伝子ごとの P 値を求めます。
主成分回帰の式は次のとおりです。

$$
Y = \alpha_{0,g} + X_g \alpha_g + W \beta_g + \epsilon_g
$$

- $X_g$ は主成分行列です。
- $\alpha_g$ は遺伝的効果です。
- $W$ は共変量行列です。
- $\beta_g$ は共変量の効果です。

遺伝子内の変異の行列を主成分に射影し、固有値の小さい主成分を除くと $X_g$ が得られます。

!!! note
    線形主成分回帰には元の遺伝子型データが必要です。

**2. SNP 単位のモデル**

SNP-wise Mean では各 SNP の関連の強さの平均を検定します。

!!! note
    SNP 単位のモデルは要約統計量と LD 参照パネルを使います。

**遺伝子セット解析**

!!! quote
競合的検定は、各セット内の遺伝子と解析対象の他の遺伝子を比較します。同梱のコマンドは第 3 染色体だけを使うため、比較対象も第 3 染色体上の他の解析対象遺伝子に限られ、パスウェイの大部分が欠けるおそれがあります。全ゲノムについて推論するには対象染色体すべてで注釈、SNP 入力、遺伝子統計量を作り直し、背景集合と遺伝子 ID をそろえて検定したセット数に応じた多重検定補正を行います。

遺伝子ごとの P 値を Z スコアに変換して遺伝子セット単位で解析します。

$$
Z = \beta_{0,S} + S_S \beta_S + \epsilon
$$

- $S_S$ は指定したセットに遺伝子が含まれるかを示す指示変数です。
- $\beta_S$ は指定したセット内外の遺伝子間の効果の差です。

---


### MAGMA のインストール {#install-magma}

[MAGMA の開発元](https://cncr.nl/research/magma/)から適切なリリースを取得し、[バージョンごとの利用条件](https://github.com/cadeleeuw/MAGMA)を確認します。実行ファイルを `PATH` に置いて `magma --version` を実行します。

### 参照ファイルのダウンロード {#download-reference-files}

座標は GRCh37 に統一します。遺伝子表のチェックサムは[データ一覧](datasets.md#annotation-resources)にあります。

1. [NCBI37.3 遺伝子位置データ](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc)の原本を `~/tools/magma/NCBI37/NCBI37.3.gene.loc` に保存するか、`MAGMA_GENE_LOC` にファイルの絶対パスを指定します。確認したリリースは 19,210 行です。第 19 章の旧ファイルは 19,427 行で、結果が異なる場合があります。
2. [1000 Genomes 東アジア人パネル](https://zenodo.org/records/24716621)を PLINK ファイルの接頭辞が `~/tools/magma/g1000_eas/g1000_eas` となるよう展開します。
3. 遺伝子セット解析では [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/) からヒトの Entrez GMT ファイルを取得し、リリースに合わせてパスを調整します。

---

### 入力ファイルの整形 {#format-input-files}
```
# From 09_Gene_based_analysis after preparing chapter 08 HDL-C
bash 0_format.sh
```

---

[第 08 章](08_LDSC.md#download-sample-summary-statistics)の [GCST90018736](https://www.ebi.ac.uk/gwas/studies/GCST90018736) のうち、第 3 染色体の HapMap3 サブセットを使います。整形時に `SNP CHR POS P` を列名で選び、rsID の一意性と未変換の確率が (0, 1] 内にあることを確認します。この例の研究全体の人数は 74,970 人です。対応付けられたマーカーに限るので、全 GWAS データを使った場合と遺伝子ごとの結果が異なることがあります。

### SNP のアノテーション {#annotate-snps}

```
bash 1_annotation.sh
```

!!! tip
    通常は制御領域の変異を含めるため、`--annotate window` で遺伝子の上流と下流に範囲を広げます。

    例えば `--annotate window=35,10` は上流 35 キロ塩基対（kb）、下流 10 kb を加えます。

---



### 遺伝子単位の解析 {#gene-based-analysis}
```
ref=~/tools/magma/g1000_eas/g1000_eas
magma \
	--bfile $ref \
	--pval ./HDLC_chr3.magma.input.p.txt N=74970 \
	--gene-annot HDLC_chr3.genes.annot \
	--out HDLC_chr3

```

---

### 遺伝子セット単位の解析 {#gene-set-level-analysis}

```
geneset=~/tools/magma/MSigDB/msigdb_v2022.1.Hs_files_to_download_locally/msigdb_v2022.1.Hs_GMTs/msigdb.v2022.1.Hs.entrez.gmt
magma \
	--gene-results HDLC_chr3.genes.raw \
	--set-annot "$geneset" \
	--out HDLC_chr3
```

---

## サンプルスクリプト {#sample-script}

各スクリプトでローカルの参照データと遺伝子セットのパスを確認します。先に `08_LDSC/GCST90018736.HDLC.tsv.gz` を準備し、リポジトリのルートで実行します。

!!! example "MAGMA の全工程の実行（MAGMA と参照データの導入後）"
    ```bash
    cd 09_Gene_based_analysis
    bash 0_format.sh && bash 1_annotation.sh && \
        bash 2_gene_based_tests.sh && bash 3_gene_set_tests.sh
    ```

スクリプトは `0_format.sh`、`1_annotation.sh`、`2_gene_based_tests.sh`、`3_gene_set_tests.sh` です。

---

## 重要用語 {#key-terms}

MAGMA、遺伝子単位の検定、遺伝子セット解析、MSigDB

---

## 参考文献 {#references}

- de Leeuw, Christiaan A., et al. "MAGMA: generalized gene-set analysis of GWAS data." PLoS computational biology 11.4 (2015): e1004219.

## 訂正履歴 {#correction}

- **2026-12-21 · A42** 第 3 染色体で競合的検定の背景集合を定義しました。
- **2026-12-21 · B02** ソースファイルとサイトで章間のリンクを修正しました。
- **2026-12-21 · R02** 存在しない MAGMA ラッパーを既存の 4 スクリプトに置き換えました。
- **2026-12-21 · B02** リポジトリでは各章のディレクトリにリンクし、サイトへの出力時にページへのリンクに変換します。
- **2026-12-21** 第 11 列を前提とした変換をやめ、P 値を列名で指定しました。
- **2026-12-21** MAGMA 用の HDL-C 入力、対象範囲、サンプルサイズを更新しました。
- **2026-12-21** 遺伝子セットのパスをホームディレクトリ以下の実習用インストール先に合わせました。
- **2026-12-21** 共通のデータ一覧にリンクしました。
- **2026-12-21** 開発元の参照ファイルにリンクし、遺伝子数の変更を記載し、入力確認を追加しました。
