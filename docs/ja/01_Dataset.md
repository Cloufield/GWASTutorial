---
module_id: 01_Dataset
type: resource
title: サンプルデータ
prerequisites: []
produces:
  - 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing
  - 1kgeas_binary.txt
primary_script: download_sampledata.sh
tools: [gcta, plink]
concepts:
  - 1000 Genomes Project
  - genotype simulation
---

# サンプルデータセット {#sample-dataset}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../01_Dataset/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


1000 ゲノムプロジェクト（1KG）のフェーズ 3、バージョン 5 から、東アジア集団（EAS）の 504 人分のデータを使用します。

- CHB：中国・北京の漢民族
- JPT：日本・東京の日本人
- CHS：中国南部の漢民族
- CDX：中国・西双版納のタイ族
- KHV：ベトナム・ホーチミン市のキン族

URL [http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/](http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/)

参照ゲノムは human_g1k_v37.fasta（hg19）です。

---


**このページの目次**

[TOC]

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **データ：1KG EAS の PLINK バイナリファイル**。リポジトリに同梱されています。`download_sampledata.sh` でも取得できます（[スクリプト例](#sample-script)）。
    - **ソフトウェア：PLINK**（`plink`）。データ処理と形式変換に使います。
    - **任意のソフトウェア：GCTA**（`gcta64`）。[表現型のシミュレーション](#phenotype-simulation)に使います。

---

## 遺伝子型データの処理 {#genotype-data-processing}

- 常染色体上の変異のみを選びました。
- 多アレル変異を分割しました。
- 変異の表記を正規化しました。
- 重複する変異を除きました。
- 一塩基多型（SNP、ATCG）のみを残しました。
- 希少 SNP の 2% を抽出しました（`plink --mac 2 --max-maf 0.01 --thin 0.02`）。
- 頻度の高い SNP の 15% を抽出しました（`plink --maf 0.01 --thin 0.15`）。
- PLINK の bed 形式に変換し、1 ファイルに統合しました。
- 一部の遺伝子型をランダムに欠測としました。

---


## ダウンロード {#download}

チェックサムとシミュレーションした 2 つの形質については[データセットと参照パネル](datasets.md#individual-level-data)をご覧ください。

クローンしたリポジトリには `1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip` が含まれています。Python 3.10 以降を使える環境で、リポジトリのルートから `bash 01_Dataset/download_sampledata.sh --offline` を実行してください。リポジトリに記録された SHA-256 で ZIP を検証し、3 つの PLINK ファイルを展開します。既存の出力と内容が異なる場合は停止します。

ZIP がない場合は `--offline` を省くと、curl で Dropbox からの取得を試みます。アクセスできない場合やチェックサムが異なる場合は、問題のファイルを別の場所に移し、同じリビジョンを新たにクローンして元の ZIP を `01_Dataset/` にコピーします。オフラインで再試行すると、次のファイルが得られます。

```
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bed
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
```

初めて GWAS を行う方は[データの品質管理](04_Data_QC.md#sample-script)に進んでください。第 06 章では同梱の `1kgeas_binary.txt` を使うので、表現型のシミュレーションは省略できます。

---

## 表現型のシミュレーション {#phenotype-simulation}

[ポリジェニックリスクスコア（PRS）の実習](10_PRS.md)では、`t2d/1kgeas_t2d.txt` に保存した別の模擬形質を使います。以前の `.par` ファイルは不要です。元の重みは再配布条件が不明なため同梱していません。新たにシミュレーションする場合は使用許可のある重みを使い、別名で保存してください。[第三者の権利に関する注記](THIRD_PARTY_NOTICES.md)もご覧ください。

1KG EAS データセットを使い、GCTA で表現型をシミュレーションしました。GCTA では、実測した遺伝子型に基づいて GWAS データをシミュレーションできます。

---


### 量的形質のモデル {#quantitative-trait-model}

量的形質では、単純な相加的遺伝モデルで表現型をシミュレーションします。

$$y = Wu + \epsilon$$

各記号の意味は次のとおりです。

- $y$ は表現型のベクトルです。
- $W$ は遺伝子型行列です（効果アレルの数を 0、1、2 で表します）。
- $u$ は SNP の効果のベクトルです。
- $\epsilon$ は残差のベクトルです。

**シミュレーションの手順は次のとおりです。**

1. **原因変異の効果**。原因変異に指定した SNP の効果（$u$）を標準正規分布から生成します（$u \sim N(0, 1)$）。

2. **残差**。残差（$\epsilon$）は平均 0、分散 $\sigma^2_g(1/h^2 - 1)$ の正規分布から生成します。

    $$\epsilon \sim N(0, \sigma^2_g(1/h^2 - 1))$$
   
    ここで、各記号は次の量を表します。

    - $\sigma^2_g$ は $Wu$ の標本分散（遺伝分散）です。
    - $h^2$ はユーザーが指定する遺伝率です。

---


### 症例対照研究のモデル {#case-control-study-model}

症例対照研究では、GCTA は**発症閾値モデル**（threshold-liability model）を仮定します。

1. 量的形質と同様に、モデル $y = Wu + \epsilon$ を使って疾患への潜在的なかかりやすさ（liability）をシミュレーションします。

2. この値が閾値 $T$ を超える人を症例、それ以外の人を対照とします。

3. 正規分布の上側確率が $K$（有病率）になるように閾値 $T$ を定めます。

---


### コマンド例 {#example-command}

```Bash
gcta64 \
  --bfile 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing \
  --simu-cc 250 254  \
  --simu-causal-loci causal.snplist  \
  --simu-hsq 0.8  \
  --simu-k 0.5  \
  --seed 12345 \
  --simu-rep 1  \
  --out simulated_B1
```

展開後に `01_Dataset` ディレクトリで `bash simulate.sh` を実行します。欠測を導入した後のパネルと固定した [GCTA の乱数シード](https://yanglab.westlake.edu.cn/software/gcta/Simu.html)を使い、新しい例を `simulated_B1.txt` に生成します。以降の実習では配布時の `1kgeas_binary.txt` を使用します。再抽出で同じ結果になるとは限りません。配布ファイルでは症例 250 人、対照 252 人で、2 人の B1 が欠測（−9）です。再利用前に実際の人数を指定した 250 人と 254 人と比較してください。

```
$ cat causal.snplist
2:55620927:G:A 3
8:97094292:C:T 3
20:42758834:T:C 3
7:134326056:G:T 3
1:167562605:G:A 3
```

!!! warning
    このシミュレーションの目的は解析手順とデータ形式の説明です。効果量が極端に大きい非現実的な条件を設定しているため、結果自体に実質的な意味はありません。

    アレル頻度と効果量

    <img width="700" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5133405-290c-4436-b61e-60f8a750f194">

---

## スクリプト例 {#sample-script}

各例はリポジトリのルートから実行します。

!!! example "実習用の遺伝子型データの準備"
    ```bash
    bash 01_Dataset/download_sampledata.sh --offline
    ```

!!! example "GCTA によるシミュレーション（任意）"
    ```bash
    bash 01_Dataset/simulate.sh
    ```

その他の補助スクリプトは `recode.sh`、`add_missing.sh`、`helper/merge_to_one.sh` です。

---

## 重要用語 {#key-terms}

1000 ゲノムプロジェクト（1KG）、EAS、GRCh37、常染色体 SNP、多アレル変異、変異表記の正規化、PLINK、BED/BIM/FAM、SNP、MAF、MAC、遺伝子型の欠測、GCTA、相加的遺伝モデル、遺伝率、原因変異、症例対照研究、発症閾値モデル、有病率

---


## 参考文献 {#references}
- 1000 Genomes Project Consortium. (2015). A global reference for human genetic variation. Nature, 526(7571), 68.
- Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82.

## 訂正 {#correction}

- **2026-12-21 · A04** 欠測を含む配布パネルを使用し、乱数シードを指定したシミュレーションの出力を別にしました。
- **2026-12-21** Markdown のリスト表示を修正しました。
- **2026-12-21** チェックサムの検証、オフラインでの再利用と復旧手順を追記しました。
- **2026-12-21** 遺伝子型と模擬表現型の一覧へのリンクを追加しました。
- **2026-12-21** PRS 用の模擬形質と以前のシミュレーションの重みを区別しました。
- **2026-12-21** シミュレーションは任意と明記し、コマンドの実行場所をリポジトリのルートに統一しました。
