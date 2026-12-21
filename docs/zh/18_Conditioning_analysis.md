---
module_id: 18_Conditioning_analysis
type: hands_on
title: 条件分析
prerequisites: [06_Association_tests]
tools: [plink2, gcta]
concepts:
  - conditional analysis
  - GCTA-COJO
  - independent signals
---

# 条件分析 {#conditioning-analysis}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../18_Conditioning_analysis/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


一个位点内可能存在多个关联信号，区域关联图中连锁不平衡（LD）结构复杂时尤其如此。
条件分析（conditional analysis）将其中一个信号作为条件，从而分离出独立信号。

---

**本页目录**

[TOC]

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件 PLINK 2**（`plink2`）—— 导出剂量或基因型，将最显著变异作为协变量（见[将最显著变异加入协变量](#adding-the-lead-variant-to-the-covariates)）。
    - **软件 GCTA** —— 使用 **COJO**，结合**汇总统计量**与外部 **LD** 进行逐步条件分析（见 [GCTA-COJO](#gcta-cojo)）。
    - **数据**：视流程而定，使用个体水平基因型和表型，**或** GWAS 汇总统计量及 LD 参考数据。

---

## 统计模型 {#statistical-model}

常规 GWAS 关联检验中，表型 $Y$ 的模型如下。

$$ Y = \mu + \beta_1 G_1 + \epsilon $$

其中 $G_1$ 是目标变异的基因型，$\beta_1$ 是其效应量，$\epsilon$ 是误差项。

以最显著变异 $G_2$ 为条件时，将其作为协变量纳入回归模型。

$$ Y = \mu + \beta_1 G_1 + \beta_2 G_2 + \epsilon $$

这样就能控制 $G_2$ 的效应，检验 $G_1$ 与 $Y$ 的关联，从而消除 $G_2$ 的影响，识别独立关联信号。

条件分析有以下几种做法。

- 逐步将最显著变异加入协变量并重新运行关联检验。
- [使用 GWAS 汇总统计量进行条件与联合关联分析（GCTA-COJO）](https://www.nature.com/articles/ng.2213)。

---


## 将最显著变异加入协变量 {#adding-the-lead-variant-to-the-covariates}

先提取个体基因型（剂量）并写入文本文件，再将其加入协变量。

```sh
plink2 \
  --pfile chr1.dose.Rsq0.3 vzs \
  --extract chr1.list \
  --threads 1 \
  --export A \
  --out genotype/chr1
```

导出格式见[导出非 PLINK 2 格式的文件集](https://www.cog-genomics.org/plink/2.0/data#export)。

从 `.raw` 的各列名读取计数等位基因。PLINK 2 的 `--export A` 通常对 REF 计数。核实暂定的 REF 指派，需要指定其他等位基因时使用 `--export-allele`。对二倍体双等位基因型，在含截距的模型中用 $2-g$ 替换 $g$，系数会反号且截距改变，但拟合的校正效果不变。

以唯一的 FID 和 IID 组合合并数据，检查两边未匹配的 ID，恢复分析顺序，明确如何处理缺失剂量。切勿假设文件顺序一致。核实资料完整的样本数，在相同的样本集上重新运行边际模型。

!!! note
    有些关联检验软件也提供条件分析选项。例如在 PLINK 中可以使用 `--condition <variant ID> `，只需提供变异 ID 列表即可运行条件分析。

---


## GCTA-COJO {#gcta-cojo}

如果没有原始基因型和表型，GCTA-COJO 可以用汇总统计量和外部 LD 参考数据进行条件分析。

`cojo-top-SNPs 10` 会逐步选择模型，选出 10 个独立关联 SNP（包括未达显著性的 SNP）。

```
gcta \
  --bfile chr1 \
  --chr 1 \
  --maf 0.001 \
  --cojo-file chr1_cojo.input \
  --cojo-top-SNPs 10 \
  --extract-region-bp 1 152383617 5000 \
  --out chr1_cojo.output
```

!!! note
    `bfile` 用于计算 LD。建议使用[超过 4000 个无亲缘关系的样本](https://yanglab.westlake.edu.cn/software/gcta/#COJO)。GCTA 根据确定型基因型（hard call）估计 LD。

`less chr1_cojo.input` 的输入文件格式如下。
```
ID      ALLELE1 ALLELE0 A1FREQ  BETA    SE      P       N
chr1:11171:CCTTG:C      C       CCTTG   0.0831407       -0.0459889      0.0710074       0.5172  180590
chr1:13024:G:A  A       G       1.63957e-05     -3.2714 3.26302 0.3161  180590
```
此处 `A1` 是效应等位基因。

然后可用 `--cojo-cond` 生成以上述入选变异为条件的新汇总统计量。

---



## 条件分析与精细定位 {#conditional-analysis-vs-fine-mapping}

两种方法都用于解析位点内的关联信号，但关注的问题和采用的方法有所不同。

| 比较维度 | 条件分析 | 精细定位 |
|--------|---------------------|--------------|
| **主要目标** | 识别位点内的**独立关联信号** | 找出位点内的**因果变异** |
| **研究问题** | 控制最显著变异后还有多个独立信号吗？ | 哪些具体变异可能具有因果作用？ |
| **方法** | 回归法，将变异作为协变量，检验剩余关联 | 贝叶斯法，估计后验纳入概率（PIP） |
| **输出** | 独立关联的 P 值 | 候选因果变异的 PIP 和可信集 |
| **侧重点** | **信号分离**，区分独立信号与相关信号 | **因果推断**，区分因果变异与存在 LD 的标签变异 |
| **适用场景** | 希望识别所有独立关联信号 | 希望确定最可能的因果变异 |

!!! tip "相辅相成的方法"
    - 通常先用**条件分析**确定区域内有多少个独立信号。
    - 再对各独立信号做**精细定位**，找出信号内的因果变异。
    - 两者结合有助于全面理解位点的遗传架构。

---

## 关键术语 {#key-terms}

条件分析、GCTA-COJO、独立信号、精细定位、最显著变异、连锁不平衡

---

## 参考文献 {#references}

- https://www.cog-genomics.org/plink/1.9/assoc
- Yang, J., Ferreira, T., Morris, A. P., Medland, S. E., Genetic Investigation of ANthropometric Traits (GIANT) Consortium, DIAbetes Genetics Replication And Meta-analysis (DIAGRAM) Consortium, ... & Visscher, P. M. (2012). Conditional and joint multiple-SNP analysis of GWAS summary statistics identifies additional variants influencing complex traits. Nature genetics, 44(4), 369-375.

## 更正记录 {#correction}

- **2026-12-21 · A23** 核实计数等位基因并要求按样本键合并。
