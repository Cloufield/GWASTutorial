---
module_id: 09_Gene_based_analysis
type: hands_on
title: MAGMA 基因与基因集检验
prerequisites: [08_LDSC]
produces: [HDLC_chr3.magma.input.p.txt]
primary_script: 0_format.sh
tools: [magma]
concepts:
  - gene-based test
  - gene-set analysis
  - MAGMA
---

# 基因和基因集分析 {#gene-and-gene-set-analysis}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../09_Gene_based_analysis/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件 MAGMA** —— 安装二进制程序并加入 `PATH`（见[安装 MAGMA](#install-magma)）。
    - **MAGMA 参考资源** —— 基因位置、连锁不平衡（LD）参考数据和可选的 MSigDB 基因集（见[下载参考文件](#download-reference-files)）。
    - **GWAS 汇总统计量** —— 按染色体整理的 SNP *p* 值（示例采用 [08_LDSC](08_LDSC.md) 中的 BBJ HDL-C 数据）。

---


### MAGMA 简介 {#magma-introduction}

MAGMA 是基因水平分析（gene-based analysis）和基因集分析（gene-set analysis）最常用的工具之一。

!!! info "MAGMA 概览"
    <img width="700" alt="MAGMA 分析概览" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/3b0c887b-ead4-4146-ad01-c3693b9cff2f">


MAGMA 的**基因水平分析**使用两类模型。

**1. 多元线性主成分回归**

MAGMA 使用多元线性主成分回归，通过 F 检验得到基因的 P 值。
多元线性主成分回归模型如下。

$$
Y = \alpha_{0,g} + X_g \alpha_g + W \beta_g + \epsilon_g
$$

- $X_g$ 为主成分矩阵。
- $\alpha_g$ 为遗传效应。
- $W$ 为协变量矩阵。
- $\beta_g$ 为协变量效应。

将一个基因的变异矩阵投影到主成分上，再去掉特征值较小的主成分，即得到 $X_g$。

!!! note
    线性主成分回归模型需要原始基因型数据。

**2. 逐 SNP 模型**

SNP-wise Mean 模型检验 SNP 关联的平均水平。

!!! note
    逐 SNP 模型使用汇总统计量和 LD 参考面板。

**基因集分析**

!!! quote
竞争性检验将各集合内的基因与分析范围内的其他基因比较。配套命令只输入 3 号染色体数据，因此比较组是纳入分析的其余 3 号染色体基因，许多通路可能只保留很少一部分。进行全基因组推断时，应为所有目标染色体重新生成注释、SNP 输入和基因统计量，匹配背景基因集和基因 ID，并对所检验的基因集进行多重检验校正。

将各基因的 P 值转成 Z 分数后进行基因集水平分析。

$$
Z = \beta_{0,S} + S_S \beta_S + \epsilon
$$

- $S_S$ 为指示变量，表示基因是否属于指定基因集。
- $\beta_S$ 为指定集合内外基因的效应差异。

---


### 安装 MAGMA {#install-magma}

从 [MAGMA 作者网站](https://cncr.nl/research/magma/) 下载合适的版本。查看[该版本的使用条款](https://github.com/cadeleeuw/MAGMA)，将可执行程序放入 `PATH`，运行 `magma --version`。

### 下载参考文件 {#download-reference-files}

全程使用 GRCh37 坐标。[数据参考页](datasets.md#annotation-resources) 记录了基因表的校验值。

1. 将原始 [NCBI37.3 基因位置文件](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc) 下载到 `~/tools/magma/NCBI37/NCBI37.3.gene.loc`，或将 `MAGMA_GENE_LOC` 设为文件的绝对路径。已核实的版本有 19,210 行。原先第 19 章的副本有 19,427 行，因此结果可能不同。
2. 解压[千人基因组计划东亚参考面板](https://zenodo.org/records/24716621)，PLINK 文件前缀为 `~/tools/magma/g1000_eas/g1000_eas`。
3. 进行基因集分析时，从 [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/) 获取人类 Entrez GMT 文件，并按所用版本调整基因集路径。

---

### 整理输入文件格式 {#format-input-files}
```
# From 09_Gene_based_analysis after preparing chapter 08 HDL-C
bash 0_format.sh
```

---

使用[第 08 章](08_LDSC.md#download-sample-summary-statistics) 中 [GCST90018736](https://www.ebi.ac.uk/gwas/studies/GCST90018736) 的 3 号染色体 HapMap3 子集。格式转换脚本按列名选取 `SNP CHR POS P`，检查 rsID 是否唯一、原始概率是否在 (0, 1] 内。示例使用研究总样本量 74,970。仅覆盖可映射的标记，因此基因分析结果可能与完整 GWAS 不同。

### 注释 SNP {#annotate-snps}

```
bash 1_annotation.sh
```

!!! tip
    为纳入调控区变异，通常用 `--annotate window` 在基因上游和下游增加窗口。

    例如，`--annotate window=35,10` 设置上游 35 千碱基对（kb）、下游 10 kb 的窗口。

---



### 基因水平分析 {#gene-based-analysis}
```
ref=~/tools/magma/g1000_eas/g1000_eas
magma \
	--bfile $ref \
	--pval ./HDLC_chr3.magma.input.p.txt N=74970 \
	--gene-annot HDLC_chr3.genes.annot \
	--out HDLC_chr3

```

---

### 基因集水平分析 {#gene-set-level-analysis}

```
geneset=~/tools/magma/MSigDB/msigdb_v2022.1.Hs_files_to_download_locally/msigdb_v2022.1.Hs_GMTs/msigdb.v2022.1.Hs.entrez.gmt
magma \
	--gene-results HDLC_chr3.genes.raw \
	--set-annot "$geneset" \
	--out HDLC_chr3
```

---

## 示例脚本 {#sample-script}

检查各脚本中的本地参考文件及基因集路径，先准备好 `08_LDSC/GCST90018736.HDLC.tsv.gz`。在仓库根目录运行。

!!! example "运行 MAGMA 流程（需先安装 MAGMA 并准备参考文件）"
    ```bash
    cd 09_Gene_based_analysis
    bash 0_format.sh && bash 1_annotation.sh && \
        bash 2_gene_based_tests.sh && bash 3_gene_set_tests.sh
    ```

脚本包括 `0_format.sh`、`1_annotation.sh`、`2_gene_based_tests.sh` 和 `3_gene_set_tests.sh`。

---

## 关键术语 {#key-terms}

MAGMA、基因水平检验、基因集分析、MSigDB

---

## 参考文献 {#references}

- de Leeuw, Christiaan A., et al. "MAGMA: generalized gene-set analysis of GWAS data." PLoS computational biology 11.4 (2015): e1004219.

## 更正记录 {#correction}

- **2026-12-21 · A42** 明确 3 号染色体竞争性检验的背景基因集。
- **2026-12-21 · B02** 修复源文件和网站的跨章链接。
- **2026-12-21 · R02** 用四个现有脚本替代缺失的 MAGMA 封装脚本。
- **2026-12-21 · B02** 仓库中链接到章节目录，站点导出时替换为页面链接。
- **2026-12-21** 按列名读取 P 值，取消对假定第 11 列的转换。
- **2026-12-21** 更新 MAGMA 的 HDL-C 输入、覆盖范围和样本量。
- **2026-12-21** 使基因集路径与教程中用户主目录下的安装位置一致。
- **2026-12-21** 链接到本分析共用的数据参考页。
- **2026-12-21** 链接到作者提供的参考文件，记录基因数量变化并增加输入检查。
