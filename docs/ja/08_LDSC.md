---
module_id: 08_LDSC
type: hands_on
title: LDSC による LD スコア回帰
prerequisites: [06_Association_tests]
produces: [BBJ_HDLC.sumstats.gz, BBJ_LDLC.sumstats.gz]
primary_script: 0_munge.sh
tools: [ldsc]
concepts:
  - LD score regression
  - SNP heritability
  - genetic correlation
---

# LD スコア回帰 {#ld-score-regression}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../08_LDSC/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## はじめに {#introduction}

LD スコア回帰（LD score regression、LDSC）のソフトウェアは、GWAS 要約統計量から検定統計量の膨張、遺伝率、遺伝相関、細胞種・組織特異性を推定する代表的なコマンドラインツールです。

---


### 連鎖不平衡（LD） {#ld-linkage-disequilibrium}

連鎖不平衡（linkage disequilibrium、LD）とは、ある集団で異なる座位のアレルの組み合わせがランダムでない状態です（[Wiki](https://en.wikipedia.org/wiki/Linkage_disequilibrium)）。

---


### LD スコア {#ld-score}

SNP $j$ の LD スコア $l_j$ は、この SNP と領域内の SNP との $r^2$ の総和です。

$$
l_j= \Sigma_k{r^2_{j,k}}
$$

---


### LD スコア回帰 {#ld-score-regression_1}

基本的な考え方は、原因変異と LD にある変異では検定統計量の期待値が高くなり、上昇幅は原因変異との相関の二乗（$r^2$）に比例するというものです。  

$$
E[\chi^2|l_j] = {{Nh^2l_j}\over{M}} + Na + 1
$$

- $N$ はサンプルサイズです。
- $M$ は SNP 数です。
- $h^2$ は観測尺度の遺伝率です。
- $a$ は潜在的な血縁や集団の層別化などの交絡要因による影響です。

![LD スコア回帰の例](../images/ld_score_example.jpg)

LD スコア回帰の詳細は次の文献を参照してください。

- Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.

---



## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **LDSC 環境**　Python 2 の **conda** 環境を使います（[LDSC のインストール](#install-ldsc)）。必要に応じて [Miniconda](80_miniconda.md) を導入します。
    - **LDSC の参照データ**　EAS 用の重みと分割解析用スコアは [Zenodo](https://zenodo.org/records/10515792) から、一部の実習で使う **EAS 全ゲノム LD スコア**は Google Cloud（`gsutil`）から取得します。
    - **GWAS 要約統計量**　BBJ の HDL-C と LDL-C を使います（[要約統計量の整形](#munge-sumstats)）。

---

### LDSC のインストール {#install-ldsc}

LDSC は GitHub から取得できます（GPL-3.0 ライセンス）。
[https://github.com/bulik/ldsc](https://github.com/bulik/ldsc)

従来の LDSC 環境には [Conda](80_miniconda.md) を使います。まず Python 3.10 以上の環境を有効にし、実習の入力確認用にそのパスを保存します。LDSC のクローンに含まれるファイルで環境を作り、解析用のインタープリターは別に管理します。

```Bash
export PREP_PYTHON="$(command -v python3)"
mkdir -p ~/tools
cd ~/tools

# clone the ldsc github repository
git clone https://github.com/bulik/ldsc.git

# create a virtual environment for ldsc (python2)
cd ldsc
conda env create --file environment.yml
# Activate ldsc at the analysis step below.
```

---



## データの準備 {#data-preparation}

[Sakaue, Kanai ら（2021）](https://pubmed.ncbi.nlm.nih.gov/34594039/)のバイオバンク・ジャパン（BBJ）による日本人の研究を使います。GWAS Catalog のオリジナルの GRCh37 ファイルを選びます。マイアミプロットはこの 2 研究の HapMap3 サブセットを示します。後の回帰ログには旧リリースの例が含まれるため、現在の推定値はスクリプトを再実行して求めてください。

![BBJ の HapMap3 サブセットで上に HDL-C、下に LDL-C を染色体別に示したマイアミプロット](../images/bbj-catalog-miami.png)

---


### 実習用の要約統計量のダウンロード {#download-sample-summary-statistics}

```Bash
# From 08_LDSC
bash download_data.sh
```

---


補助スクリプトは Python 3.10 以上で日本人の HDL-C と LDL-C のデータを準備し、この章に `GCST90018736.HDLC.tsv.gz` と `GCST90018741.LDLC.tsv.gz` を出力します。研究の規模、元ファイル、照合規則、キャッシュ設定は[データセットと参照パネル](datasets.md#gwas-summary-statistics)を参照してください。キャッシュがあれば `bash download_data.sh --offline` を実行します。

LDSC 用の `A1` は Catalog の効果アレル、`A2` はもう一方のアレルです。`EAF` と `BETA` は `A1` に対応し、rsID はマップから取得します。LDSC には下記のアレルリスト `w_hm3.snplist` も必要です。

### 参照ファイルのダウンロード {#download-reference-files}

**S-LDSC** 用の計算済みデータ（標準 LD スコア、baseline と baseline-LD モデル、重み、1000 Genomes Phase 3 の PLINK ファイルと頻度、HapMap3 SNP リスト、要約統計量の例、GRCh38 関連ファイル）は Zenodo の **S-LDSC reference files**（[レコード 10515792](https://zenodo.org/records/10515792)、DOI [10.5281/zenodo.10515792](https://doi.org/10.5281/zenodo.10515792)、Steven Gazal、CC BY 4.0）で公開されています。EUR・EAS の全ファイル一覧、`readme_baseline_versions.txt`、**独立した 107 件**の GWAS 要約統計量のアーカイブ `sumstats_indep107.tgz` はレコードの説明を参照してください。

**この実習**（EAS の BBJ 形質）では Zenodo の EAS アーカイブと `munge_sumstats.py` が使う HapMap3 アレルリストを取得して展開します（下記参照）。単変量解析 `--h2` や `--rg` の **EAS 全ゲノム LD スコア**および **LDSC-SEG** の Cahoy スコアはレコード 10515792 に**含まれません**。`gsutil` で Broad の**リクエスト元課金**バケットから取得します。

リポジトリのルートで次の Bash コマンドを実行します。ここでは公開ファイルだけを取得します。補助スクリプトは展開前に Zenodo の公表 MD5 値を確認し、番号付きスクリプトが参照するパスも確認します。

```bash
(
  set -e
  helper="$PWD/scripts/prepare_data.py"
  mkdir -p "$HOME/tools/ldsc/resource"
  cd "$HOME/tools/ldsc/resource"
  python3 "$helper" references
)
```

オフラインでは[公開参照データとチェックサムの一覧](datasets.md#ld-reference-panels)を使います。EAS アーカイブ 3 点と `w_hm3.snplist.gz` を `~/tools/ldsc/resource/` に置き、Python コマンドに `--offline` を追加します。ファイル名末尾の `?download=1` は取り除き、競合するファイルは別の場所に移してから再試行してください。

!!! warning "リクエスト元課金のデータの取得"
    通常の遺伝率と遺伝相関には `eas_ldscores/`、細胞種の例には `Cahoy_EAS_1000Gv3_ldscores/` が必要です。利用が認められたローカルコピーを使うか、課金条件を確認して `BILLING_PROJECT` を設定し、下記の必要なコマンドだけを実行してください。料金が発生する場合があります。

```bash
(
set -e
cd "$HOME/tools/ldsc/resource"
: "${BILLING_PROJECT:?Set an authorized billing project first}"
# EAS LD scores for standard --h2 / --rg (Google Cloud, requester-pays — not on Zenodo 10515792)
gsutil -u "$BILLING_PROJECT" cp gs://broad-alkesgroup-public-requester-pays/LDSCORE/eas_ldscores.tar.bz2 .
tar -xjf eas_ldscores.tar.bz2

# Cell-type LDSC-SEG scores (Google Cloud, requester-pays)
gsutil -u "$BILLING_PROJECT" cp gs://broad-alkesgroup-public-requester-pays/LDSCORE/LDSC_SEG_ldscores/Cahoy_EAS_1000Gv3_ldscores.tar.gz .
tar -xzf Cahoy_EAS_1000Gv3_ldscores.tar.gz
)
```

**EUR の解析**では上記 EAS ファイルの代わりに、[同じ Zenodo レコード](https://zenodo.org/records/10515792)の `1000G_Phase3_ldscores.tgz`、`1000G_Phase3_weights_hm3_no_MHC.tgz`、`1000G_Phase3_plinkfiles.tgz` と EUR の baseline / baselineLD アーカイブを使えます。

---


## 要約統計量の整形 {#munge-sumstats}

解析前に元の要約統計量を整形し、クリーニングします。

ファイルの準備後、Python 3.10 以上を有効にして `08_LDSC/` でシェルを開きます。このインタープリターをオフラインでのデータ確認用に残し、LDSC 用には従来の環境を有効にします。

```bash
export PREP_PYTHON="$(command -v python3)"
conda activate ldsc
export PATH="$HOME/tools/ldsc:$PATH"
bash 0_munge.sh
```

スクリプトは入力キャッシュを再確認し、次のコマンドと同等の処理を行います。以後の `ldsc.py` も同じシェルで実行します。

```bash
snplist=~/tools/ldsc/resource/w_hm3.snplist
munge_sumstats.py \
    --sumstats GCST90018736.HDLC.tsv.gz \
    --merge-alleles "$snplist" \
    --a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
    --chunksize 500000 --out BBJ_HDLC
munge_sumstats.py \
    --sumstats GCST90018741.LDLC.tsv.gz \
    --merge-alleles "$snplist" \
    --a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
    --chunksize 500000 --out BBJ_LDLC
```

整形後には次の 2 ファイルができます。

```
BBJ_HDLC.sumstats.gz
BBJ_LDLC.sumstats.gz
```
この 2 ファイルを LD スコア回帰に使います。

---


## LD スコア回帰 {#ld-score-regression_2}

単変量 LD スコア回帰で、ある形質の遺伝率と交絡要因（潜在的な血縁や集団の層別化）の影響を推定します。

- 参考文献　Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.

整形した要約統計量で以下を実行します。

```Bash
ldsc.py \
  --h2 BBJ_HDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_HDLC

ldsc.py \
  --h2 BBJ_LDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_LDLC

```

### GWAS Catalog の解析結果 {#gwas-catalog-results}

上記の日本人の研究データ、手元の EAS LD スコア、PLINK-NG LDSC v0.1 から次の推定値が得られました。フィルター設定やソフトウェアのバージョンで結果は変わり得ます。

| 推定対象 | 回帰に用いた SNP 数 | 推定値（標準誤差） |
| --- | ---: | ---: |
| HDL-C の SNP 遺伝率 | 1,029,063 | 0.1707 (0.0260) |
| LDL-C の SNP 遺伝率 | 1,029,065 | 0.0817 (0.0126) |
| HDL-C と LDL-C の遺伝相関 | 1,028,896 | 0.0147 (0.0905) |

### 以前の HDL-C のログ（2022 年） {#historical-hdl-c-log-2022}

旧リリースの例で出力の読み方を説明します。

```Bash
cat BBJ_HDLC.log
*********************************************************************
* LD Score Regression (LDSC)
* Version 1.0.1
* (C) 2014-2019 Brendan Bulik-Sullivan and Hilary Finucane
* Broad Institute of MIT and Harvard / MIT Department of Mathematics
* GNU General Public License v3
*********************************************************************
Call: 
./ldsc.py \
--h2 BBJ_HDLC.sumstats.gz \
--ref-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ \
--out BBJ_HDLC \
--w-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ 

Beginning analysis at Sat Dec 24 20:40:34 2022
Reading summary statistics from BBJ_HDLC.sumstats.gz ...
Read summary statistics for 1020377 SNPs.
Reading reference panel LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read reference panel LD Scores for 1208050 SNPs.
Removing partitioned LD Scores with zero variance.
Reading regression weight LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read regression weight LD Scores for 1208050 SNPs.
After merging with reference panel LD, 1012040 SNPs remain.
After merging with regression SNP LD, 1012040 SNPs remain.
Using two-step estimator with cutoff at 30.
Total Observed scale h2: 0.1583 (0.0281)
Lambda GC: 1.1523
Mean Chi^2: 1.2843
Intercept: 1.0563 (0.0114)
Ratio: 0.1981 (0.0402)
Analysis finished at Sat Dec 24 20:40:41 2022
Total time elapsed: 6.57s
```

2022 年のログの値は次のとおりです。

- 観測尺度の h2 = 0.1583
- lambda GC = 1.1523
- 切片 = 1.0563
- Ratio = 0.1981

LDSC の資料によると、Ratio は平均カイ二乗値の膨張のうち、LD スコア回帰の切片から多遺伝子性による遺伝的寄与以外の原因に帰せられる割合です。ゼロに近いことが望ましいですが、実際には 10～20% も珍しくありません。

$$
Ratio = {{intercept-1}\over{mean(\chi^2)-1}}
$$

---


## UKB の形質間での h2 と切片の分布 {#distribution-of-h2-and-intercept-across-traits-in-ukb}

Neale Lab は UKB の 4,000 件を超える主要な GWAS で LDSC により SNP 遺伝率を推定しました。以下のリンクから SNP 遺伝率と切片の推定値の分布を確認し、LD スコア回帰でどの程度の値が得られるかをつかみましょう。

https://nealelab.github.io/UKBB_ldsc/viz_h2.html

---



## 形質間 LD スコア回帰 {#cross-trait-ld-score-regression}

形質間 LD スコア回帰で 2 形質の遺伝相関を推定します。

アレルの向きをそろえた z スコアの積を LD スコアに回帰します。下の式は他に相関のある交絡がないと仮定します。

$$
E[z_{1j}z_{2j}] = {{\sqrt{N_1N_2}\rho_g}\over{M}}l_j + {{\rho N_s}\over{\sqrt{N_1N_2}}}
$$

- $z_ij$ は SNP j の形質 i に対する z スコアです。
- $N_i$ は形質 i のサンプルサイズです。
- $N_s$ は両研究に共通する人数です。
- $\rho$ はその人たちの形質間の表現型相関です。重複がなければこの項の切片への寄与はゼロです。共通の集団構造や技術的なアーティファクトも推定した切片に影響し得ます。
- $\rho_g$ は遺伝共分散です。
- $l_j$ は LD スコアです。
- $M$ は SNP 数です。

遺伝相関は次式で求めます。

$$
r_g = {{\rho_g}\over{\sqrt{h_1^2h_2^2}}}
$$

- 参考文献　Bulik-Sullivan, Brendan, et al. "An atlas of genetic correlations across human diseases and traits." Nature genetics 47.11 (2015): 1236-1241.

```Bash
ldsc.py \
  --rg BBJ_HDLC.sumstats.gz,BBJ_LDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_HDLC_LDLC

```
**以前の形質間解析ログ（2022 年）**　旧リリースでは推定値が異なりました。現在の例は [GWAS Catalog の解析結果](#gwas-catalog-results)を参照してください。

```
*********************************************************************
* LD Score Regression (LDSC)
* Version 1.0.1
* (C) 2014-2019 Brendan Bulik-Sullivan and Hilary Finucane
* Broad Institute of MIT and Harvard / MIT Department of Mathematics
* GNU General Public License v3
*********************************************************************
Call: 
./ldsc.py \
--ref-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ \
--out BBJ_HDLC_LDLC \
--rg BBJ_HDLC.sumstats.gz,BBJ_LDLC.sumstats.gz \
--w-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ 

Beginning analysis at Thu Dec 29 21:02:37 2022
Reading summary statistics from BBJ_HDLC.sumstats.gz ...
Read summary statistics for 1020377 SNPs.
Reading reference panel LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read reference panel LD Scores for 1208050 SNPs.
Removing partitioned LD Scores with zero variance.
Reading regression weight LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read regression weight LD Scores for 1208050 SNPs.
After merging with reference panel LD, 1012040 SNPs remain.
After merging with regression SNP LD, 1012040 SNPs remain.
Computing rg for phenotype 2/2
Reading summary statistics from BBJ_LDLC.sumstats.gz ...
Read summary statistics for 1217311 SNPs.
After merging with summary statistics, 1012040 SNPs remain.
1012040 SNPs with valid alleles.

Heritability of phenotype 1
---------------------------
Total Observed scale h2: 0.1054 (0.0383)
Lambda GC: 1.1523
Mean Chi^2: 1.2843
Intercept: 1.1234 (0.0607)
Ratio: 0.4342 (0.2134)

Heritability of phenotype 2/2
-----------------------------
Total Observed scale h2: 0.0543 (0.0211)
Lambda GC: 1.0833
Mean Chi^2: 1.1465
Intercept: 1.0583 (0.0335)
Ratio: 0.398 (0.2286)

Genetic Covariance
------------------
Total Observed scale gencov: 0.0121 (0.0106)
Mean z1*z2: -0.001
Intercept: -0.0198 (0.0121)

Genetic Correlation
-------------------
Genetic Correlation: 0.1601 (0.1821)
Z-score: 0.8794
P: 0.3792


Summary of Genetic Correlation Results
p1                    p2      rg      se       z       p  h2_obs  h2_obs_se  h2_int  h2_int_se  gcov_int  gcov_int_se
BBJ_HDLC.sumstats.gz  BBJ_LDLC.sumstats.gz  0.1601  0.1821  0.8794  0.3792  0.0543     0.0211  1.0583     0.0335   -0.0198       0.0121

Analysis finished at Thu Dec 29 21:02:47 2022
Total time elapsed: 10.39s
```

---



## 遺伝率を分割する LD スコア回帰 {#partitioned-ld-regression}

機能カテゴリーごとの SNP 遺伝率全体への寄与を評価します。

$$
E[\chi^2] = N \sum\limits_C \tau_C l(j,C) + Na + 1
$$

- $C$ は機能カテゴリーです。
- $l(j,C)$ はカテゴリー C に対する SNP j の LD スコアです。
- $\tau_C$ はカテゴリー C による SNP 当たりの遺伝率への寄与です。


- 参考文献　Finucane, Hilary K., et al. "Partitioning heritability by functional annotation using genome-wide association summary statistics." Nature genetics 47.11 (2015): 1228-1235.

```Bash
ldsc.py \
  --h2 BBJ_HDLC.sumstats.gz \
  --overlap-annot \
  --ref-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_baseline_v1_2_ldscores/baseline. \
  --frqfile-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_plinkfiles/1000G.EAS.QC. \
  --w-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_weights_hm3_no_MHC/weights.EAS.hm3_noMHC. \
  --out BBJ_HDLC_baseline

```

---


## 細胞種特異性の LD スコア回帰 {#celltype-specificity-ld-regression}

LDSC-SEG は特異的に発現する遺伝子を対象とする LD スコア回帰です。

遺伝率を分割する LD スコア回帰を拡張し、組織や細胞種に特異的な遺伝子でカテゴリーを定義します。

- 参考文献　Finucane, Hilary K., et al. "Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types." Nature genetics 50.4 (2018): 621-629.

```Bash
ldsc.py \
  --h2-cts BBJ_HDLC.sumstats.gz \
  --ref-ld-chr-cts ~/tools/ldsc/resource/Cahoy_EAS_1000Gv3_ldscores/Cahoy.EAS.ldcts \
  --ref-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_baseline_v1_2_ldscores/baseline. \
  --w-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_weights_hm3_no_MHC/weights.EAS.hm3_noMHC. \
  --out BBJ_HDLC_baseline_cts
```

---

## サンプルスクリプト {#sample-script}

まず [LDSC のインストール](#install-ldsc)を済ませ、両方の BBJ ファイルを準備し、番号付きスクリプト内の参照パスを確認してリポジトリのルートで実行します。

!!! example "全工程の実行"
    ```bash
    cd 08_LDSC
    export PREP_PYTHON="$(command -v python3)"
    conda activate ldsc
    bash 0_munge.sh && bash 1_ldsc_h2.sh && bash 2_ldsc_rg.sh && \
        bash 3_ldsc_partitioned.sh && bash 4_ldsc_seg.sh
    ```

番号付きの補助スクリプトは `0_munge.sh`、`1_ldsc_h2.sh`、`2_ldsc_rg.sh`、`3_ldsc_partitioned.sh`、`4_ldsc_seg.sh`、`download_data.sh` です。

---

## 重要用語 {#key-terms}

LD スコア回帰、LDSC、SNP 遺伝率、遺伝相関、遺伝率の分割、LDSC-SEG、要約統計量の整形

---

## 参考文献 {#references}
- Gazal, S. S-LDSC reference files (1000 Genomes Phase 3 LD scores, baseline/baseline-LD models, weights, plink/frequency files, HapMap3 lists, example sumstats). Zenodo (2024). https://doi.org/10.5281/zenodo.10515792
- Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.
- Bulik-Sullivan, Brendan, et al. "An atlas of genetic correlations across human diseases and traits." Nature genetics 47.11 (2015): 1236-1241.
- Finucane, Hilary K., et al. "Partitioning heritability by functional annotation using genome-wide association summary statistics." Nature genetics 47.11 (2015): 1228-1235.
- Finucane, Hilary K., et al. "Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types." Nature genetics 50.4 (2018): 621-629.
- [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/)。GWAS Catalog の日本人の要約統計量の出典です。
- Historical example only. Kanai, Masahiro, et al. "Genetic analysis of quantitative traits in the Japanese population links cell types to complex human diseases." Nature genetics 50.3 (2018): 390-400.

## 訂正履歴 {#correction}

- **2026-12-21 · A41** 形質間 LD スコア回帰の標本重複項を定義しました。
- **2026-12-21 · R02** 整形スクリプトへのリンクと LDSC の手順番号を示しました。
- **2026-12-21** Markdown でリストを正しく表示できるように空行を追加しました。
- **2026-12-21** 公開データと有料データを区別し、手元の入力とファイル名を確認するようにしました。
- **2026-12-21** 日本人の GWAS Catalog 研究に切り替え、マイアミプロット、共通キャッシュの説明、効果アレルを更新しました。
- **2026-12-21** 両脂質の出力を示し、Catalog の推定値と 2022 年のログを区別しました。
- **2026-12-21** 研究と参照データの共通ダウンロード一覧をデータセットのページに移しました。
