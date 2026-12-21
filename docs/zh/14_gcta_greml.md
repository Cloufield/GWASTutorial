---
module_id: 14_gcta_greml
type: hands_on
title: 用 GREML 估计 SNP 遗传力
prerequisites: [04_Data_QC, 01_Dataset, 05_PCA]
produces: [1kg_eas_B1_K05.hsq]
primary_script: 3_gcta_reml.sh
tools: [gcta, plink]
concepts:
  - SNP heritability
  - GREML
  - genetic relationship matrix
---

# 使用 GCTA-GREML 估计 SNP 遗传力 {#snp-heritability-estimation-by-gcta-greml}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../14_gcta_greml/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


本教程演示如何用 GCTA-GREML（Genome-wide Complex Trait Analysis - Genome-based Restricted Maximum Likelihood，全基因组复杂性状分析中的基因组限制性最大似然法）估计单核苷酸多态性遗传力（SNP heritability）。

---


**本页目录**

[TOC]

---


## 简介 {#introduction}

GCTA-GREML 的基础是线性混合模型（linear mixed model，LMM）。

$$y = X\beta + Wu + e$$

$$ Var(y) = V = WW^{'}\delta^2_u + I \delta^2_e$$

- $X$ 为协变量矩阵。
- $W$ 为标准化基因型矩阵。

设 $W$ 中有 $M$ 个标准化标记，各标记效应相互独立且满足 $\delta_u^2=\delta_g^2/M$，定义 $A=WW^\top/M$。其中 $\delta_g^2$ 为总加性遗传方差，残差与标记效应相互独立。

因此原模型可改写为

$$y = X\beta + g + e$$

- $g$ 为总遗传效应向量。

$$ Var(y) = V = A\delta^2_g + I \delta^2_e$$

- $A$ 可视为遗传关系矩阵（genetic relationship matrix，GRM）。  
- 可用全部 SNP 通过限制性最大似然法（REML）估计 $\delta^2_g$ 和 $\delta^2_e$。

!!! quote GCTA-GREML
    详见 Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82. [链接](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3014363/)。

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件 GCTA**（`gcta64`）—— 安装并加入 `PATH`（见[下载](#download)）。
    - **PLINK 二进制基因型数据** —— [04_Data_QC/sample_data.clean](04_Data_QC.md) 和 `plink_results.prune.in`（见[构建 GRM](#make-grm)）。
    - **表型数据** —— [01_Dataset/1kgeas_binary.txt](01_Dataset.md)（见[估计](#estimation)）。
    - **协变量** —— [05_PCA](05_PCA.md) 中投影得到的主成分（`plink_results_projected.sscore`）。

---

## 下载 {#download}

在 https://yanglab.westlake.edu.cn/software/gcta/#Download 下载适合你系统的 GCTA 版本。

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
    将 GCTA 放入已加入环境变量的路径，例如 `ln -s /home/yunye/tools/gcta/gcta-1.94.1-linux-kernel-3-x86_64 /home/yunye/tools/bin/gcta`。

---


## 构建 GRM {#make-grm}

使用前几章经过质量控制的基因型，并且只保留经连锁不平衡（LD）剪枝且次要等位基因频率 MAF>0.01 的 SNP。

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

这是 GRM 与 REML 分开使用不同输出前缀之前的历史日志。更新后的分析写出 `1kg_eas_grm.*` 和 `B1.5PCs.txt`，以免覆盖归档文件。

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


## 估计 {#estimation}

```bash
bash 3_gcta_reml.sh
```

脚本去除表头，保留 B1 编码为 1 或 2 的记录，按列名提取 PC1–PC5，并将群体患病率设为 0.5。请在 `1kg_eas_B1_K05.log` 中检查 ID 与 GRM 的交集及病例数。仓库中的 `1kg_eas.log` 使用了 0.4 的患病率和不同的输入。下方患病率为 0.5 的历史片段来自另一次运行，不能作为更新主成分后的参考结果。

示例输入检查中，原有 504 人，500 人具有通过质控的基因型及主成分得分，502 人的 B1 值有效。ID 交集包括 248 名病例、250 名对照。更换任何输入后均应重新核实这些数量。

---


## 结果 {#results}

!!! warning
    此处只演示分析流程。模拟性状的设定不符合现实（效应量极大），结果没有实际意义。

    实际分析需要更大的样本量才能得到稳健估计。请参阅 [GCTA 常见问题](https://yanglab.westlake.edu.cn/software/gcta/#FAQ)。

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
    本次分析只纳入了有限的样本（<500），样本量不足。

遇到报错时可查阅 [GCTA 常见问题](https://yanglab.westlake.edu.cn/software/gcta/#FAQ)。

---

## 示例脚本 {#sample-script}

准备好第 04 和 05 章的输入后，在仓库根目录运行。

!!! example "运行完整流程"
    ```bash
    cd 14_gcta_greml
    bash 2_gcta_grm.sh
    bash 3_gcta_reml.sh
    ```

脚本为 `2_gcta_grm.sh`（GRM）和 `3_gcta_reml.sh`（REML）。

---

## 关键术语 {#key-terms}

SNP 遗传力、GREML、GCTA、遗传关系矩阵、REML、易感性尺度遗传力、观测尺度遗传力

---

## 参考文献 {#references}

- Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82.
- [https://yanglab.westlake.edu.cn/software/gcta/#Overview](https://yanglab.westlake.edu.cn/software/gcta/#Overview)

## 更正记录 {#correction}

- **2026-12-21 · A08** 按表头名称选取 PC1 至 PC5。
- **2026-12-21 · A18** 准备无表头的 GREML 输入，区分历史患病率设置。
- **2026-12-21 · A30** 按标记数缩放标记方差并单独处理固定效应。
- **2026-12-21 · B02** 修复源文件和网站的跨章链接。
- **2026-12-21 · B02** 仓库中链接到章节目录，站点导出时替换为页面链接。
