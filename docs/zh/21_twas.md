---
module_id: 21_twas
type: hands_on
title: FUSION 与全转录组关联研究
prerequisites: [06_Association_tests]
tools: [fusion]
concepts:
  - transcriptome-wide association study
  - gene expression imputation
  - FUSION
---

# 全转录组关联研究（TWAS） {#twas}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../21_twas/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 背景 {#background}

GWAS 发现的变异大多位于调控区，这些遗传变异可能通过基因表达影响复杂性状。

然而，受**样本有限、成本高昂**等因素制约，难以大规模测量基因表达。因此，许多表达与性状的关联尚未被检出，尤其是效应较小的关联。

研究者提出了多种替代方法。其中，**全转录组关联研究（transcriptome-wide association study，TWAS）**是一种常用且易于开展的方法，可在**没有直接测量个体基因表达水平时，找出表达与复杂性状显著关联的基因**。     

!!! info "GWAS 与 TWAS"
    <img width="800" alt="GWAS 与 TWAS 的比较" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/37ab9489-50bc-41f3-8a82-341a291b428e">

---


## 定义 {#definition}

TWAS 利用遗传数据或汇总统计量推断基因表达，识别表达与性状之间的显著关联。

- 个体水平 TWAS 使用个体基因型和表型进行表达预测与关联检验（如 PrediXcan）。
- 汇总水平 TWAS 仅需 GWAS 汇总统计量即可结合参考数据进行表达预测和关联检验（如 FUSION、S-PrediXcan）。

!!! info "个体水平和汇总水平 TWAS"
    <img width="800" alt="个体水平和汇总水平 TWAS 的比较" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/0880f9b0-4c22-48b2-86ac-2a78b8c4b41d">

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件 FUSION** —— 脚本、**1000G LDREF**、安装了 `optparse`、`RColorBrewer` 和 **plink2R** 的 **R**（≥ 4.0）（见[安装](#installation)）。
    - **GWAS 汇总统计量** —— **LDSC / FUSION** 格式（rsID、等位基因、Z 或 beta/SE），见[示例](#example)。
    - **预计算的表达权重** —— 从 [FUSION 资源页](http://gusevlab.org/projects/fusion/) 获取目标组织或队列的权重。

---

## FUSION {#fusion}

本教程介绍 FUSION，这是利用汇总水平数据开展 TWAS 最常用的工具之一。

网址：[http://gusevlab.org/projects/fusion/](http://gusevlab.org/projects/fusion/)

FUSION 为功能或分子表型中的遗传成分训练预测模型，再利用 GWAS 汇总统计量预测该成分并检验其与疾病的关联。目标是发现 GWAS 表型与仅在参考数据中测量的功能表型之间的关联。(http://gusevlab.org/projects/fusion/)

!!! quote
    Gusev, A., Ko, A., Shi, H., Bhatia, G., Chung, W., Penninx, B. W., ... & Pasaniuc, B. (2016). Integrative approaches for large-scale transcriptome-wide association studies. Nature genetics, 48(3), 245-252.

---


### 结合 GWAS 汇总统计量推断表达的算法 {#algorithm-for-imputing-expression-into-gwas-summary-statistics}

扩展 ImpG-Summary 算法，推断表达的顺式遗传成分对应的 Z 分数。

!!! info "FUSION 统计模型"

    $Z$ 为给定位点内 SNP 对目标性状的标准化效应量（z 分数）向量。

    用权重 $W$ 对 $Z$ 的各元素进行线性组合，推断表达与性状关联的 Z 分数。

    $$
    W = \Sigma_{e,s}\Sigma_{s,s}^{-1}
    $$

    - $\Sigma_{e,s}$ 为所有 SNP 与基因表达间的协方差矩阵。

    - $\Sigma_{s,s}$ 为所有 SNP 间的协方差矩阵（LD）。

    $\Sigma_{e,s}$ 和 $\Sigma_{s,s}$ 均由参考数据集估计。

    $$
    Z \sim N(0, \Sigma_{s,s} )
    $$

    $WZ$（表达与性状关联的推断 z 分数）的方差

    $$
    Var(WZ) = W\Sigma_{s,s}W^t 
    $$

    推断的 Z 分数可按下式计算。

    $$
    \frac{WZ}{(W\Sigma_{s,s}W^t)^{1/2}}
    $$

!!! quote "ImpG-Summary 算法"
    Pasaniuc, B., Zaitlen, N., Shi, H., Bhatia, G., Gusev, A., Pickrell, J., ... & Price, A. L. (2014). Fast and accurate imputation of summary statistics enhances evidence of functional enrichment. Bioinformatics, 30(20), 2906-2914.

---



### 安装 {#installation}

从 GitHub 下载并安装 FUSION

```
wget https://github.com/gusevlab/fusion_twas/archive/master.zip
unzip master.zip
cd fusion_twas-master
```

下载并解压 LD 参考数据（千人基因组计划）
```
wget https://data.broadinstitute.org/alkesgroup/FUSION/LDREF.tar.bz2
tar xjvf LDREF.tar.bz2
```

下载并解压 plink2R
```
wget https://github.com/gabraham/plink2R/archive/master.zip
unzip master.zip
```

安装 R 包
```
# R >= 4.0
R

install.packages(c('optparse','RColorBrewer'))
install.packages('plink2R-master/plink2R/',repos=NULL)
```

---


### 示例 {#example}

!!! info "FUSION 框架"
    <img width="800" alt="FUSION 分析框架" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/9a98c0bb-a302-41e8-8ede-a1a39636fa0b">

输入

1. GWAS 汇总统计量（LDSC 格式）
2. 预先计算的基因表达权重（来源见 http://gusevlab.org/projects/fusion/ ）

!!! info "GWAS 输入汇总统计量的格式"
    1. SNP（rsID）
    2. A1（效应等位基因）
    3. A2（非效应等位基因）
    4. Z（Z 分数）

    示例
    ```
    SNP	A1	A2	N	CHISQ	Z
    rs6671356	C	T	70100.0	0.172612905312	0.415467092935
    rs6604968	G	A	70100.0	0.291125788806	0.539560736902
    rs4970405	A	G	70100.0	0.102204513891	0.319694407037
    rs12726255	G	A	70100.0	0.312418295691	0.558943911042
    rs4970409	G	A	70100.0	0.0524226849517	0.228960007319
    ```

获取示例汇总统计量和权重

```
wget https://data.broadinstitute.org/alkesgroup/FUSION/SUM/PGC2.SCZ.sumstats

mkdir WEIGHTS
cd WEIGHTS
wget https://data.broadinstitute.org/alkesgroup/FUSION/WGT/GTEx.Whole_Blood.tar.bz2
tar xjf GTEx.Whole_Blood.tar.bz2
```

!!! info "权重（WEIGHTS）"


!!! info "各 WEIGHTS 文件夹中的文件"
    每种组织中各基因的 RDat 权重文件
    ```
    GTEx.Whole_Blood.ENSG00000002549.8.LAP3.wgt.RDat         GTEx.Whole_Blood.ENSG00000166394.10.CYB5R2.wgt.RDat
    GTEx.Whole_Blood.ENSG00000002822.11.MAD1L1.wgt.RDat      GTEx.Whole_Blood.ENSG00000166435.11.XRRA1.wgt.RDat
    GTEx.Whole_Blood.ENSG00000002919.10.SNX11.wgt.RDat       GTEx.Whole_Blood.ENSG00000166436.11.TRIM66.wgt.RDat
    GTEx.Whole_Blood.ENSG00000002933.3.TMEM176A.wgt.RDat     GTEx.Whole_Blood.ENSG00000166444.13.ST5.wgt.RDat
    GTEx.Whole_Blood.ENSG00000003137.4.CYP26B1.wgt.RDat      GTEx.Whole_Blood.ENSG00000166471.6.TMEM41B.wgt.RDat
    ...
    ``` 

表达填充
```
Rscript FUSION.assoc_test.R \
--sumstats PGC2.SCZ.sumstats \
--weights ./WEIGHTS/GTEx.Whole_Blood.pos \
--weights_dir ./WEIGHTS/ \
--ref_ld_chr ./LDREF/1000G.EUR. \
--chr 22 \
--out PGC2.SCZ.22.dat
```

结果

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

输出说明（引自 http://gusevlab.org/projects/fusion/ ）

|列号|列名|值|用途|
|-|-|-|-|
|1|FILE|…|所用参考权重文件的完整路径|
|2|ID|FAM109B|特征或基因标识符，取自 --weights 文件|
|3|CHR|22|染色体|
|4|P0|42470255|基因起点（来自 --weights）|
|5|P1|42475445|基因终点（来自 --weights）|
|6|HSQ|0.0447|基因表达的遗传力|
|7|BEST.GWAS.ID|rs1023500|位点内 GWAS 最显著 SNP 的 rsID|
|8|BEST.GWAS.Z|-5.94|位点内 GWAS 最显著 SNP 的 Z 分数|
|9|EQTL.ID|rs5758566|位点内最强 eQTL 的 rsID|
|10|EQTL.R2|0.058680|位点内最强 eQTL 的交叉验证 R²|
|11|EQTL.Z|-5.16|位点内最强 eQTL 的 Z 分数|
|12|EQTL.GWAS.Z|-5.0835|该 eQTL 的 GWAS Z 分数|
|13|NSNP|327|位点内 SNP 数量|
|14|MODEL|lasso|表现最佳的模型|
|15|MODELCV.R2|0.058870|最佳模型的交叉验证 R²|
|16|MODELCV.PV|3.94e-06|最佳模型的交叉验证 P 值|
|17|TWAS.Z|5.1100|TWAS Z 分数（主要关注的统计量）|
|18|TWAS.P|3.22e-07|TWAS P 值|

---



## 局限性 {#limitations}

1. TWAS 发现的显著位点也可能包含多个与性状相关的基因。GWAS 常检出多个存在 LD 的变异，TWAS 同样常在一个位点内检出多个基因。

2. 共同调控可能产生假阳性。正如 LD 使 SNP 之间存在相关性，基因表达也常因共同调控而相关。

3. 即使没有捕获共同调控效应，不同表达预测模型中共享的变异或彼此处于强 LD 的变异有时也可能导致假阳性。

4. 预测表达仅能解释基因总表达的一小部分。除了顺式 eQTL 等遗传成分，环境和技术等因素也影响总表达。

5. 其他因素也可能影响关联结果，例如选择变异时的窗口大小。

---


## 对方法的质疑 {#criticism}

TWAS 旨在检验表型与基因表达遗传成分的关系。但在这里讨论的框架下，TWAS 只检验表型与**预测的**基因表达之间的关系，没有考虑预测的不确定性。关键在于分析忽略了基因表达数据本身也来自抽样这一事实。

“因此，对该预测遗传成分与表型之间关联的检验，最终仅相当于**对这些 SNP 与表型的联合关联进行（加权）检验**，因而无法据此推断群体水平上基因表达与表型之间的遗传关系。”

!!! quote
    de Leeuw, C., Werme, J., Savage, J. E., Peyrot, W. J., & Posthuma, D. (2021). On the interpretation of transcriptome-wide association studies. bioRxiv, 2021-08.

---


---

## 关键术语 {#key-terms}

全转录组关联研究、TWAS、FUSION、表达填充、eQTL、PrediXcan、汇总水平 TWAS

---

## 参考文献 {#references}

- **(FUSION)** Gusev, A., Ko, A., Shi, H., Bhatia, G., Chung, W., Penninx, B. W., ... & Pasaniuc, B. (2016). Integrative approaches for large-scale transcriptome-wide association studies. Nature genetics, 48(3), 245-252.
- **（TWAS 综述）** Wainberg, M., Sinnott-Armstrong, N., Mancuso, N., Barbeira, A. N., Knowles, D. A., Golan, D., ... & Kundaje, A. (2019). Opportunities and challenges for transcriptome-wide association studies. Nature genetics, 51(4), 592-599.
- **(PrediXcan)** Gamazon, E. R., Wheeler, H. E., Shah, K. P., Mozaffari, S. V., Aquino-Michaels, K., Carroll, R. J., ... & Im, H. K. (2015). A gene-based association method for mapping traits using reference transcriptome data. Nature genetics, 47(9), 1091-1098.
- **(S-PrediXcan)** Barbeira, A. N., Dickinson, S. P., Bonazzola, R., Zheng, J., Wheeler, H. E., Torres, J. M., ... & Genome Browser Data Integration & Visualization—EBI Flicek Paul 108 Juettemann Thomas 108 Ruffier Magali 108 Sheppard Dan 108 Taylor Kieron 108 Trevanion Stephen J. 108 Zerbino Daniel R. 108. (2018). Exploring the phenotypic consequences of tissue specific gene expression variation inferred from GWAS summary statistics. Nature communications, 9(1), 1825.
- **(Criticism of current TWAS framework)** de Leeuw, C., Werme, J., Savage, J. E., Peyrot, W. J., & Posthuma, D. (2021). On the interpretation of transcriptome-wide association studies. bioRxiv, 2021-08
