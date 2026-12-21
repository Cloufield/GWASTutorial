---
module_id: 21_twas
type: hands_on
title: FUSION による TWAS
prerequisites: [06_Association_tests]
tools: [fusion]
concepts:
  - transcriptome-wide association study
  - gene expression imputation
  - FUSION
---

# TWAS {#twas}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../21_twas/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---


**このページの目次**

[TOC]

---


## 背景 {#background}

GWAS で見つかる変異の多くは制御領域にあり、遺伝子発現を介して複雑形質に影響する可能性があります。

しかし**利用可能な試料の制約と費用の高さ**から大規模な発現測定は困難で、特に効果量が小さな発現と形質の関連は多くが未検出です。

この問題への対策として、**トランスクリプトームワイド関連解析（TWAS）**が普及しました。**発現量を直接測定していない個人でも、発現が複雑形質と有意に関連する遺伝子を同定**できる比較的簡便な手法です。     

!!! info "GWAS と TWAS"
    <img width="800" alt="GWAS と TWAS の比較" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/37ab9489-50bc-41f3-8a82-341a291b428e">

---


## 定義 {#definition}

TWAS は遺伝データや要約統計量から発現を補完して、発現と形質の有意な関連を検出する手法です。

- 個人単位の TWAS では個人の遺伝子型と表現型を用いて発現の予測と関連検定を行います（PrediXcan など）。
- 要約統計量による TWAS では GWAS 側のデータとして要約統計量のみを用いて発現の予測と関連検定を行います（FUSION、S-PrediXcan など）。

!!! info "個人単位と要約統計量による TWAS"
    <img width="800" alt="個人データと要約統計量による TWAS の比較" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/0880f9b0-4c22-48b2-86ac-2a78b8c4b41d">

---

## 準備 {#preparation}

!!! note "必要なデータとツール"

    - **ソフトウェア FUSION**　スクリプト、**1000G LDREF**、**R**（4.0 以上）、`optparse`、`RColorBrewer`、**plink2R** が必要です（[インストール](#installation)）。
    - **GWAS 要約統計量**　**LDSC / FUSION** 形式（rsID、アレル、Z または beta/SE）を使います（[実例](#example)）。
    - **計算済み発現重み**　対象組織やコホートに対応する重みを [FUSION の資料ページ](http://gusevlab.org/projects/fusion/)から取得します。

---

## FUSION {#fusion}

ここでは要約統計量による TWAS に広く使われている FUSION を紹介します。

URL　[http://gusevlab.org/projects/fusion/](http://gusevlab.org/projects/fusion/)

FUSION は機能的・分子的な表現型の遺伝成分を予測するモデルを学習し、GWAS 要約統計量でその成分を予測して疾患との関連を検定します。参照データでしか測定されていない機能的な表現型と GWAS の表現型との関連を同定するのが目的です（出典 http://gusevlab.org/projects/fusion/ ）

!!! quote
    Gusev, A., Ko, A., Shi, H., Bhatia, G., Chung, W., Penninx, B. W., ... & Pasaniuc, B. (2016). Integrative approaches for large-scale transcriptome-wide association studies. Nature genetics, 48(3), 245-252.

---


### GWAS 要約統計量から発現との関連を補完するアルゴリズム {#algorithm-for-imputing-expression-into-gwas-summary-statistics}

ImpG-Summary を拡張し、発現のシス遺伝成分の Z スコアを補完します。

!!! info "FUSION の統計モデル"

    $Z$ はある座位の SNP の対象形質に対する標準化効果量（z スコア）のベクトルです。

    発現と形質の関連の Z スコアを、重み $W$ による $Z$ の各要素の線形結合として補完します。

    $$
    W = \Sigma_{e,s}\Sigma_{s,s}^{-1}
    $$

    - $\Sigma_{e,s}$ は全 SNP と遺伝子発現との共分散行列です。

    - $\Sigma_{s,s}$ は全 SNP 間の共分散（LD）です。

    $\Sigma_{e,s}$ と $\Sigma_{s,s}$ はいずれも参照データから推定します。

    $$
    Z \sim N(0, \Sigma_{s,s} )
    $$

    $WZ$（発現と形質の関連について補完した z スコア）の分散

    $$
    Var(WZ) = W\Sigma_{s,s}W^t 
    $$

    補完した Z スコアは次式で求めます。

    $$
    \frac{WZ}{(W\Sigma_{s,s}W^t)^{1/2}}
    $$

!!! quote "ImpG-Summary アルゴリズム"
    Pasaniuc, B., Zaitlen, N., Shi, H., Bhatia, G., Gusev, A., Pickrell, J., ... & Price, A. L. (2014). Fast and accurate imputation of summary statistics enhances evidence of functional enrichment. Bioinformatics, 30(20), 2906-2914.

---



### インストール {#installation}

GitHub から FUSION を取得して導入します。

```
wget https://github.com/gusevlab/fusion_twas/archive/master.zip
unzip master.zip
cd fusion_twas-master
```

LD 参照データ（1000 Genomes）を取得・展開します。
```
wget https://data.broadinstitute.org/alkesgroup/FUSION/LDREF.tar.bz2
tar xjvf LDREF.tar.bz2
```

plink2R を取得・展開します。
```
wget https://github.com/gabraham/plink2R/archive/master.zip
unzip master.zip
```

R パッケージを導入します。
```
# R >= 4.0
R

install.packages(c('optparse','RColorBrewer'))
install.packages('plink2R-master/plink2R/',repos=NULL)
```

---


### 実例 {#example}

!!! info "FUSION の仕組み"
    <img width="800" alt="FUSION の解析手順" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/9a98c0bb-a302-41e8-8ede-a1a39636fa0b">

入力

1. GWAS 要約統計量（LDSC 形式）
2. 計算済み遺伝子発現重み（入手先 http://gusevlab.org/projects/fusion/ ）

!!! info "GWAS 要約統計量の入力形式"
    1. SNP（rsID）
    2. A1（効果アレル）
    3. A2（非効果アレル）
    4. Z（Z スコア）

    例
    ```
    SNP	A1	A2	N	CHISQ	Z
    rs6671356	C	T	70100.0	0.172612905312	0.415467092935
    rs6604968	G	A	70100.0	0.291125788806	0.539560736902
    rs4970405	A	G	70100.0	0.102204513891	0.319694407037
    rs12726255	G	A	70100.0	0.312418295691	0.558943911042
    rs4970409	G	A	70100.0	0.0524226849517	0.228960007319
    ```

実習用の要約統計量と重みの取得

```
wget https://data.broadinstitute.org/alkesgroup/FUSION/SUM/PGC2.SCZ.sumstats

mkdir WEIGHTS
cd WEIGHTS
wget https://data.broadinstitute.org/alkesgroup/FUSION/WGT/GTEx.Whole_Blood.tar.bz2
tar xjf GTEx.Whole_Blood.tar.bz2
```

!!! info "WEIGHTS"


!!! info "各 WEIGHTS フォルダーのファイル"
    組織内の遺伝子ごとの重みを収めた RDat ファイル
    ```
    GTEx.Whole_Blood.ENSG00000002549.8.LAP3.wgt.RDat         GTEx.Whole_Blood.ENSG00000166394.10.CYB5R2.wgt.RDat
    GTEx.Whole_Blood.ENSG00000002822.11.MAD1L1.wgt.RDat      GTEx.Whole_Blood.ENSG00000166435.11.XRRA1.wgt.RDat
    GTEx.Whole_Blood.ENSG00000002919.10.SNX11.wgt.RDat       GTEx.Whole_Blood.ENSG00000166436.11.TRIM66.wgt.RDat
    GTEx.Whole_Blood.ENSG00000002933.3.TMEM176A.wgt.RDat     GTEx.Whole_Blood.ENSG00000166444.13.ST5.wgt.RDat
    GTEx.Whole_Blood.ENSG00000003137.4.CYP26B1.wgt.RDat      GTEx.Whole_Blood.ENSG00000166471.6.TMEM41B.wgt.RDat
    ...
    ``` 

発現の補完
```
Rscript FUSION.assoc_test.R \
--sumstats PGC2.SCZ.sumstats \
--weights ./WEIGHTS/GTEx.Whole_Blood.pos \
--weights_dir ./WEIGHTS/ \
--ref_ld_chr ./LDREF/1000G.EUR. \
--chr 22 \
--out PGC2.SCZ.22.dat
```

結果

```
head PGC2.SCZ.22.dat
PANEL	FILE	ID	CHR	P0	P1	HSQ	BEST.GWAS.ID	BEST.GWAS.Z	EQTL.ID	EQTL.R2	EQTL.Z	EQTL.GWAS.Z	NSNP	NWGT	MODEL	MODELCV.R2	MODELCV.PV	TWAS.Z	TWAS.P
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000273311.1.DGCR11.wgt.RDat	DGCR11	22	19033675	19035888	0.0551	rs2238767	-2.98	rs2283641	 0.013728	  4.33	 2.5818	408	 1	top1	0.014	0.018	 2.5818	9.83e-03
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000100075.5.SLC25A1.wgt.RDat	SLC25A1	22	19163095	19166343	0.0740	rs2238767	-2.98	rs762523	 0.080367	  5.36	-1.8211	406	 1	top1	0.08	7.2e-08	-1.8216	6.86e-02
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000070371.11.CLTCL1.wgt.RDat	CLTCL1	22	19166986	19279239	0.1620	rs4819843	 3.04	rs809901	 0.072193	  5.53	-1.9928	456	19	enet	0.085	2.8e-08	-1.8806	6.00e-02
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000232926.1.AC000078.5.wgt.RDat	AC000078.5	22	19874812	19875493	0.2226	rs5748555	-3.15	rs13057784	 0.052796	  5.60	-0.1652	514	44	enet	0.099	2e-09	0.0524	9.58e-01
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000185252.13.ZNF74.wgt.RDat	ZNF74	22	20748405	20762745	0.1120	rs595272	 4.09	rs1005640	 0.001422	  3.44	-1.3677	301	 8	enet	0.008	0.054	-0.8550	3.93e-01
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000099940.7.SNAP29.wgt.RDat	SNAP29	22	21213771	21245506	0.1286	rs595272	 4.09	rs4820575	 0.061763	  5.94	-1.1978	416	27	enet	0.079	9.4e-08	-1.0354	3.00e-01
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000272600.1.AC007308.7.wgt.RDat	AC007308.7	22	21243494	21245502	0.2076	rs595272	 4.09	rs165783	 0.100625	  6.79	-0.8871	408	12	lasso	0.16	5.4e-11	-1.2049	2.28e-01
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000183773.11.AIFM3.wgt.RDat	AIFM3	22	21319396	21335649	0.0676	rs595272	 4.09	rs565979	 0.036672	  4.50	-0.4474	362	 1	top1	0.037	0.00024	-0.4474	6.55e-01
NA	../WEIGHTS//GTEx.Whole_Blood/GTEx.Whole_Blood.ENSG00000230513.1.THAP7-AS1.wgt.RDat	THAP7-AS1	22	21356175	21357118	0.2382	rs595272	 4.09	rs2239961	 0.105307	 -7.04	-0.3783	347	 5	lasso	0.15	7.6e-11	0.2292	8.19e-01

```

出力の説明（http://gusevlab.org/projects/fusion/ より引用）

|列番号|列名|値|説明|
|-|-|-|-|
|1	|FILE|	…	|参照重みファイルのフルパス|
|2	|ID|	FAM109B	|--weights ファイルの特徴量・遺伝子 ID|
|3	|CHR|	22	|染色体|
|4	|P0|	42470255	|遺伝子開始位置（--weights）|
|5	|P1|	42475445	|遺伝子終了位置（--weights）|
|6	|HSQ|	0.0447	|遺伝子発現の遺伝率|
|7	|BEST.GWAS.ID|	rs1023500	|領域内で GWAS の P 値が最小の SNP の rsID|
|8	|BEST.GWAS.Z|	-5.94	|同 SNP の Z スコア|
|9	|EQTL.ID|	rs5758566	|領域内で最も強い eQTL の rsID|
|10	|EQTL.R2|	0.058680	|同 eQTL の交差検証 R2|
|11	|EQTL.Z|	-5.16	|同 eQTL の Z スコア|
|12	|EQTL.GWAS.Z|	-5.0835	|同 eQTL の GWAS Z スコア|
|13	|NSNP	|327	|領域内の SNP 数|
|14	|MODEL	|lasso	|最も性能の良いモデル|
|15	|MODELCV.R2	|0.058870	|同モデルの交差検証 R2|
|16	|MODELCV.PV	|3.94e-06	|同モデルの交差検証 P 値|
|17	|TWAS.Z	|5.1100	|TWAS の Z スコア（主な検定統計量）|
|18	|TWAS.P	|3.22e-07	|TWAS の P 値|

---



## 限界 {#limitations}

1. TWAS の有意な領域には形質と関連する遺伝子が複数含まれることがあります。GWAS が LD にある複数の変異を同定しやすいのと同様、TWAS でも一つの座位で複数の遺伝子が見つかりがちです。

2. 共制御は偽陽性の原因になり得ます。LD で SNP 同士が相関するように、共制御で遺伝子の発現量同士が相関するためです。

3. 共制御を捉えていなくても、異なる発現予測モデルが変異を共有したり、強い LD にある変異を用いたりすると偽陽性が生じることがあります。

4. 予測発現量は実際の発現量の一部しか説明できません。全発現量は cis-eQTL などの遺伝要因以外に環境要因や技術的要因の影響も受けます。

5. 他にも、変異選択のウィンドウ幅などが関連解析の結果に影響し得ます。

---


## 解釈をめぐる批判 {#criticism}

TWAS は表現型と遺伝子発現の遺伝成分との関連を検定するのが目的です。しかしこの枠組みでは、予測の不確実性を考慮せずに表現型と**予測した**発現量との関連だけを検定します。遺伝子発現データ自体も標本抽出で得られたという点が解析から抜け落ちているのが問題です。

「したがって、予測された遺伝成分と表現型との関連検定は結局、**複数の SNP と表現型との同時関連を調べる（重み付きの）検定**に帰着し、母集団レベルでの遺伝子発現と表現型の遺伝的関係を推論するためには使えません。」

!!! quote
    de Leeuw, C., Werme, J., Savage, J. E., Peyrot, W. J., & Posthuma, D. (2021). On the interpretation of transcriptome-wide association studies. bioRxiv, 2021-08.

---


---

## 重要用語 {#key-terms}

トランスクリプトームワイド関連解析、TWAS、FUSION、発現の補完、eQTL、PrediXcan、要約統計量による TWAS

---

## 参考文献 {#references}

- **(FUSION)** Gusev, A., Ko, A., Shi, H., Bhatia, G., Chung, W., Penninx, B. W., ... & Pasaniuc, B. (2016). Integrative approaches for large-scale transcriptome-wide association studies. Nature genetics, 48(3), 245-252.
- **(review of TWAS)** Wainberg, M., Sinnott-Armstrong, N., Mancuso, N., Barbeira, A. N., Knowles, D. A., Golan, D., ... & Kundaje, A. (2019). Opportunities and challenges for transcriptome-wide association studies. Nature genetics, 51(4), 592-599.
- **(PrediXcan)** Gamazon, E. R., Wheeler, H. E., Shah, K. P., Mozaffari, S. V., Aquino-Michaels, K., Carroll, R. J., ... & Im, H. K. (2015). A gene-based association method for mapping traits using reference transcriptome data. Nature genetics, 47(9), 1091-1098.
- **(S-PrediXcan)** Barbeira, A. N., Dickinson, S. P., Bonazzola, R., Zheng, J., Wheeler, H. E., Torres, J. M., ... & Genome Browser Data Integration & Visualization—EBI Flicek Paul 108 Juettemann Thomas 108 Ruffier Magali 108 Sheppard Dan 108 Taylor Kieron 108 Trevanion Stephen J. 108 Zerbino Daniel R. 108. (2018). Exploring the phenotypic consequences of tissue specific gene expression variation inferred from GWAS summary statistics. Nature communications, 9(1), 1825.
- **(Criticism of current TWAS framework)** de Leeuw, C., Werme, J., Savage, J. E., Peyrot, W. J., & Posthuma, D. (2021). On the interpretation of transcriptome-wide association studies. bioRxiv, 2021-08
