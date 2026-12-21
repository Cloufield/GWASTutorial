---
module_id: 14_gcta_greml
type: hands_on
title: GREML による SNP 遺伝率の推定
prerequisites: [04_Data_QC, 01_Dataset, 05_PCA]
produces: [1kg_eas_B1_K05.hsq]
primary_script: 3_gcta_reml.sh
tools: [gcta, plink]
concepts:
  - SNP heritability
  - GREML
  - genetic relationship matrix
---

# GCTA-GREML による SNP 遺伝率の推定 {#snp-heritability-estimation-by-gcta-greml}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../14_gcta_greml/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


ここでは GCTA-GREML（Genome-wide Complex Trait Analysis - Genome-based Restricted Maximum Likelihood）で SNP に基づく遺伝率を推定します。

---


**このページの目次**

[TOC]

---


## はじめに {#introduction}

GCTA-GREML の基本モデルは線形混合モデル（LMM）です。

$$y = X\beta + Wu + e$$

$$ Var(y) = V = WW^{'}\delta^2_u + I \delta^2_e$$

- $X$ は共変量行列です。
- $W$ は標準化した遺伝子型行列です。

$W$ に含まれる $M$ 個の標準化マーカーについて、効果は互いに独立で $\delta_u^2=\delta_g^2/M$ を満たすとし、$A=WW^\top/M$ と定義します。$\delta_g^2$ は相加的遺伝分散の総和で、残差はマーカー効果と独立です。

したがって、元のモデルは次のように書けます。

$$y = X\beta + g + e$$

- $g$ は遺伝的効果の総和を表すベクトルです。

$$ Var(y) = V = A\delta^2_g + I \delta^2_e$$

- $A$ は遺伝的関係行列（GRM）と見なせます。  
- 全 SNP を用いた制限付き最尤法（REML）で $\delta^2_g$ と $\delta^2_e$ を推定できます。

!!! quote GCTA-GREML
    詳細は Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82. [原著](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3014363/)を参照してください。

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア GCTA**（`gcta64`）をインストールし、`PATH` に追加します（[ダウンロード](#download)）。
    - **PLINK バイナリ形式の遺伝子型**　[04_Data_QC/sample_data.clean](04_Data_QC.md) と `plink_results.prune.in` を使います（[GRM の作成](#make-grm)）。
    - **表現型**　[01_Dataset/1kgeas_binary.txt](01_Dataset.md) を使います（[推定](#estimation)）。
    - **共変量**　[05_PCA](05_PCA.md) の投影した主成分（`plink_results_projected.sscore`）を使います。

---

## ダウンロード {#download}

利用環境に合う GCTA を次のサイトからダウンロードします。https://yanglab.westlake.edu.cn/software/gcta/#Download

!!! example

    ```bash
    wget https://yanglab.westlake.edu.cn/software/gcta/bin/gcta-1.94.1-linux-kernel-3-x86_64.zip
    unzip gcta-1.94.1-linux-kernel-3-x86_64.zip
    cd gcta-1.94.1-linux-kernel-3-x86_64

    ./gcta-1.94.1
    *******************************************************************
    * Genome-wide Complex Trait Analysis (GCTA)
    * version v1.94.1 Linux
    * Built at Nov 15 2022 21:14:25, by GCC 8.5
    * (C) 2010-present, Yang Lab, Westlake University
    * Please report bugs to Jian Yang <jian.yang@westlake.edu.cn>
    *******************************************************************
    Analysis started at 12:22:19 JST on Sun Jan 15 2023.
    Hostname: Home-Desktop
    
    Error: no analysis has been launched by the option(s)
    Please see online documentation at https://yanglab.westlake.edu.cn/software/gcta/
    ```

!!! tip
    `ln -s /home/yunye/tools/gcta/gcta-1.94.1-linux-kernel-3-x86_64 /home/yunye/tools/bin/gcta` など、環境変数 PATH に登録済みの場所に GCTA を追加します。

---


## GRM の作成 {#make-grm}

前の章で品質管理（QC）を終えた遺伝子型から、LD プルーニング後の MAF>0.01 の SNP だけを使います。

```bash
#!/bin/bash
plinkFile="../04_Data_QC/sample_data.clean"
prunedSNP="../04_Data_QC/plink_results.prune.in"

gcta \
  --bfile ${plinkFile} \
  --extract ${prunedSNP} \
  --autosome \
  --maf 0.01 \
  --make-grm \
  --out 1kg_eas_grm
```

以下は GRM と REML の出力名を分ける前のログです。現在は保存済みファイルの上書きを避け、`1kg_eas_grm.*` と `B1.5PCs.txt` を出力します。

```
*******************************************************************
* GCTA (Genome-wide Complex Trait Analysis)
* Version v1.94.1 Mac
* (C) 2010-present, Yang Lab, Westlake University
* Please report bugs to Jian Yang jian.yang@westlake.edu.cn
* MIT License
*******************************************************************
Analysis started at 10:30:35 JST on Fri Oct 25 2024.
Hostname: Yunyes-MacBook-Air.local

Options: 
 
--bfile ../04_Data_QC/sample_data.clean 
--extract ../04_Data_QC/plink_results.prune.in 
--autosome 
--maf 0.01 
--make-grm 
--out 1kg_eas 

Note: GRM is computed using the SNPs on the autosomes.
Reading PLINK FAM file from [../04_Data_QC/sample_data.clean.fam]...
500 individuals to be included from FAM file.
500 individuals to be included. 0 males, 0 females, 500 unknown.
Reading PLINK BIM file from [../04_Data_QC/sample_data.clean.bim]...
1224104 SNPs to be included from BIM file(s).
Get 218959 SNPs from list [../04_Data_QC/plink_results.prune.in].
After extracting SNP, 218950 SNPs remain.
Threshold to filter variants: MAF > 0.010000.
Computing the genetic relationship matrix (GRM) v2 ...
Subset 1/1, no. subject 1-500
  500 samples, 218950 markers, 125250 GRM elements
IDs for the GRM file have been saved in the file [1kg_eas.grm.id]
Computing GRM...
  100% finished in 1.3 sec
218950 SNPs have been processed.
  Used 218895 valid SNPs.
The GRM computation is completed.
Saving GRM...
GRM has been saved in the file [1kg_eas.grm.bin]
Number of SNPs in each pair of individuals has been saved in the file [1kg_eas.grm.N.bin]

Analysis finished at 10:30:37 JST on Fri Oct 25 2024
Overall computational time: 2.31 sec.


```

---


## 推定 {#estimation}

```bash
bash 3_gcta_reml.sh
```

スクリプトはヘッダーを除去し、B1 のコード 1/2 を残し、列名で PC1～PC5 を抽出して集団の有病率を 0.5 に設定します。GRM と共通の ID と `1kg_eas_B1_K05.log` の症例数を確認してください。リポジトリの `1kg_eas.log` は以前の異なる入力と有病率 0.4 を使っています。以下の有病率 0.5 のログは別の実行例で、更新した主成分の参照結果には使えません。

入力の確認例では元の 504 人中、QC 後の遺伝子型と主成分得点がそろうのは 500 人、B1 が有効なのは 502 人です。共通 ID は症例 248 人、対照 250 人です。入力を変えるたびに人数を確認してください。

---


## 結果 {#results}

!!! warning
    ここでは解析の流れだけを示します。極端に大きな効果量という非現実的な設定で形質をシミュレートしたため、結果自体に意味はありません。

    実際の解析では安定した推定のためにより大きな標本が必要です。[GCTA の FAQ](https://yanglab.westlake.edu.cn/software/gcta/#FAQ) を参照してください。

```bash
*******************************************************************
* GCTA (Genome-wide Complex Trait Analysis)
* Version v1.94.1 Mac
* (C) 2010-present, Yang Lab, Westlake University
* Please report bugs to Jian Yang jian.yang@westlake.edu.cn
* MIT License
*******************************************************************
Analysis started at 10:30:39 JST on Fri Oct 25 2024.
Hostname: Yunyes-MacBook-Air.local

Accepted options:
--grm 1kg_eas
--pheno ../01_Dataset/1kgeas_binary.txt
--prevalence 0.5
--qcovar 5PCs.txt
--reml
--out 1kg_eas

Note: This is a multi-thread program. You could specify the number of threads by the --thread-num option to speed up the computation if there are multiple processors in your machine.

Reading IDs of the GRM from [1kg_eas.grm.id].
500 IDs are read from [1kg_eas.grm.id].
Reading the GRM from [1kg_eas.grm.bin].
GRM for 500 individuals are included from [1kg_eas.grm.bin].
Reading phenotypes from [../01_Dataset/1kgeas_binary.txt].
Non-missing phenotypes of 503 individuals are included from [../01_Dataset/1kgeas_binary.txt].
Reading quantitative covariate(s) from [5PCs.txt].
5 quantitative covariate(s) of 501 individuals are included from [5PCs.txt].
Assuming a disease phenotype for a case-control study: 248 cases and 250 controls 
5 quantitative variable(s) included as covariate(s).
498 individuals are in common in these files.

Performing  REML analysis ... (Note: may take hours depending on sample size).
498 observations, 6 fixed effect(s), and 2 variance component(s)(including residual variance).
Calculating prior values of variance components by EM-REML ...
Updated prior values:  0.12507 0.125103
logL: 94.8795
Running AI-REML algorithm ...
Iter.	logL	V(G)	V(e)	
1	94.88	0.11602	0.13397	
2	94.88	0.09717	0.15242	
3	94.89	0.09868	0.15093	
4	94.89	0.09856	0.15105	
5	94.89	0.09857	0.15104	
Log-likelihood ratio converged.

Calculating the logLikelihood for the reduced model ...
(variance component 1 is dropped from the model)
Calculating prior values of variance components by EM-REML ...
Updated prior values: 0.24901
logL: 94.78258
Running AI-REML algorithm ...
Iter.	logL	V(e)	
1	94.79	0.24900	
2	94.79	0.24899	
Log-likelihood ratio converged.

Summary result of REML analysis:
Source	Variance	SE
V(G)	0.098572	0.229001
V(e)	0.151038	0.227241
Vp	0.249609	0.016025
V(G)/Vp	0.394903	0.914119
The estimate of variance explained on the observed scale is transformed to that on the underlying liability scale:
(Proportion of cases in the sample = 0.497992; User-specified disease prevalence = 0.500000)
V(G)/Vp_L	0.620322	1.435918

Sampling variance/covariance of the estimates of variance components:
5.244129e-02	-5.191137e-02	
-5.191137e-02	5.163826e-02	

Summary result of REML analysis has been saved in the file [1kg_eas.hsq].

Analysis finished at 10:30:39 JST on Fri Oct 25 2024
Overall computational time: 0.08 sec.
```

!!! warning
    この解析の標本は 500 人未満で、十分な人数がありません。

エラーが出たら [GCTA の FAQ](https://yanglab.westlake.edu.cn/software/gcta/#FAQ) を確認すると役立ちます。

---

## サンプルスクリプト {#sample-script}

第 04 章と第 05 章の入力を準備し、リポジトリのルートで実行します。

!!! example "全工程の実行"
    ```bash
    cd 14_gcta_greml
    bash 2_gcta_grm.sh
    bash 3_gcta_reml.sh
    ```

使用するスクリプトは `2_gcta_grm.sh`（GRM）、`3_gcta_reml.sh`（REML）です。

---

## 重要用語 {#key-terms}

SNP 遺伝率、GREML、GCTA、遺伝的関係行列、REML、易罹患性尺度の遺伝率、観測尺度の遺伝率

---

## 参考文献 {#references}

- Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82.
- [https://yanglab.westlake.edu.cn/software/gcta/#Overview](https://yanglab.westlake.edu.cn/software/gcta/#Overview)

## 訂正履歴 {#correction}

- **2026-12-21 · A08** 列名で PC1 から PC5 までを指定しました。
- **2026-12-21 · A18** GREML 用のヘッダーなしの入力を準備し、以前の有病率設定と区別しました。
- **2026-12-21 · A30** マーカー数でマーカー効果の分散を調整し、固定効果を分けました。
- **2026-12-21 · B02** ソースファイルとサイトで章間のリンクを修正しました。
- **2026-12-21 · B02** リポジトリでは各章のディレクトリにリンクし、サイトへの出力時にページへのリンクに変換します。
