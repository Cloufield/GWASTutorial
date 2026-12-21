---
module_id: 25_singlecell
type: concept
title: 单细胞基因组学整合
prerequisites: [06_Association_tests]
related_modules: [08_LDSC, 09_Gene_based_analysis]
concepts:
  - single-cell genomics
  - cell-type enrichment
  - scDRS
---

# 从基因组学到单细胞基因组学 {#beyond-genomics-single-cell-genomics}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../25_singlecell/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


单细胞基因组学（single-cell genomics，包括 scRNA-seq、scATAC-seq、空间转录组学和多组学联合测定）
在单个细胞层面解析分子变异。将这些数据与 GWAS 整合，
可以把研究重点从“发现位点”推进到“推断细胞机制”，
把遗传风险与特定细胞类型、细胞状态、调控程序
和空间环境联系起来。

本节介绍整合 GWAS 与单细胞数据的细化框架，
以*所研究的生物学问题*和*推断的分辨率*为主线。

!!! note "所需数据和工具"

    具体需求因方法而异（见[分析方法](#approaches)）。通常需要 **GWAS 汇总统计量**（常常还需要 **LD 评分**或**参考面板**）及**对应软件**，如 [LDSC](08_LDSC.md)、[MAGMA](09_Gene_based_analysis.md)，或各小节引用的单细胞图谱和整合工具。

---

**本页目录**

[TOC]

---


## 为什么将 GWAS 与单细胞数据整合？ {#why-integrate-gwas-with-single-cell-data}

GWAS 可以可靠地识别与性状相关的位点，
但往往无法回答几个关键问题。

1. **哪些细胞类型介导遗传风险？**
2. **涉及哪些细胞状态或细胞程序？**
3. **风险在组织结构中的什么位置体现？**

单细胞数据可以从以下几方面帮助回答这些问题。

- 在细胞类型和细胞状态层面解析 GWAS 信号
- 筛选相关细胞中应优先研究的基因和调控程序
- 解析异质性组织（免疫系统、脑、肿瘤微环境）
- 研究细胞类型特异性遗传架构（如 sc-eQTL、scATAC-QTL 和状态依赖的效应）

---

## GWAS 与单细胞数据整合的方法框架 {#framework-for-gwassingle-cell-methods}

可按两个相互独立的维度对方法分类。

---


### 遗传信息的抽象层次 {#genetic-abstraction-level}

- 基于变异或遗传力
- 基于基因
- 基于细胞
- 基于空间或组织环境

---


### 生物学分辨率 {#biological-resolution}

- 细胞类型
- 细胞状态或程序
- 调控机制
- 空间生态位

---

## 分析方法 {#approaches}

---


### 1. 细胞类型遗传力与基因集富集 {#1-cell-type-heritability-and-gene-set-enrichment}
*变异或基因水平，关注群体整体信号*

**代表方法**

- LDSC-seg（分层连锁不平衡评分回归）—— [GitHub](https://github.com/bulik/ldsc)
- MAGMA（基因属性与基因集分析）—— [软件](https://cncr.nl/research/magma/)

**核心问题**
GWAS 信号是否富集于某些细胞类型特异的基因或注释中？

**基本思路**

- 从表达或染色质数据提取细胞类型特异的注释
- 划分 GWAS 遗传力（LDSC-seg）或分析基因水平关联（MAGMA）
- 在考虑 LD 和基线基因组特征的条件下检验富集

**常用输入**

- GWAS 汇总统计量
- 按细胞类型汇总的表达谱或染色质可及性图谱
- LD 参考面板

**常见输出**

- 各细胞类型或组织的富集统计量

**优点**

- 稳健、考虑 LD、易于解释
- 适合初步确定研究优先级

**局限性**

- 分辨率有限（只能到细胞类型，无法细化到单个细胞）
- 对基因与 SNP 的映射方式敏感

**分析流程**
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

### 2. 逐细胞和逐状态的疾病相关性评分 {#2-per-cell-and-per-state-disease-relevance-scoring}
*单细胞分辨率，考虑异质性*

**代表方法**

- scDRS - [GitHub](https://github.com/martinjzhang/scDRS)

**核心问题**
哪些单个细胞或细胞状态与某种疾病最相关？

**基本思路**

- 将 GWAS 汇总统计量转换为基因水平的疾病评分
- 根据疾病关联基因的协同表达为每个细胞评分
- 使用匹配的对照基因集进行校准和统计检验

**常用输入**

- 单细胞 RNA 测序（scRNA-seq）数据（细胞 × 基因表达矩阵）
- GWAS 汇总统计量或由此推算的基因评分

**常见输出**

- 每个细胞的疾病相关性评分
- 细胞簇或状态层面的汇总结果

**优点**

- 捕获同一细胞类型内的异质性
- 突出显示罕见、短暂或激活状态

**局限性**

- 基于表达，不直接对调控变异建模
- 结果只能解释为相关，不能直接解释为因果

**分析流程**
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

### 3. 连接变异、基因与细胞类型 {#3-variant-to-gene-to-cell-type-linking}
*机制和调控层面的解读*

**代表方法**

- sc-linker - [GitHub](https://github.com/karthikj89/scgenetics)

**核心问题**
哪些基因介导 GWAS 位点的作用？它们在哪些细胞类型中发挥作用？

**基本思路**

- 整合 GWAS 位点与单细胞染色质可及性和表达数据
- 将非编码变异与调控元件联系起来
- 在各细胞类型中分别将调控元件与靶基因联系起来

**常用输入**

- GWAS 汇总统计量或经精细定位的位点
- scATAC-seq 或多组学联合测定数据
- 单细胞基因表达

**常见输出**

- 各位点优先考虑的候选因果基因
- 细胞类型特异的调控联系

**优点**

- 有助于从因果角度解释结果
- 显式建模调控环境

**局限性**

- 需要高质量调控图谱
- 峰与基因的关联映射仍有较大噪声

**分析流程**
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

### 4. 遗传风险的空间定位 {#4-spatial-mapping-of-genetic-risk}
*考虑组织结构和微环境*

**代表方法**

- gsMap - [GitHub](https://github.com/JianYang-Lab/gsMap)

**核心问题**
遗传风险在组织的什么位置体现？

**基本思路**

- 用图神经网络（GNN）根据基因表达模式和空间坐标识别同质的空间点，形成微域
- 比较微域内和整个切片上的基因表达排序，计算各空间点的基因特异性评分（GSS）
- 通过距离窗口（转录起始位点上下游各 50 kb）及 SNP 与基因的关联图谱将 GSS 映射到 SNP
- 用分层 LD 评分回归（S-LDSC）检验 GSS 较高的 SNP 是否富集了性状遗传力
- 用柯西组合检验将空间点层面的关联汇总到空间区域

**常用输入**

- 空间转录组数据（含空间坐标和基因表达谱）
- GWAS 汇总统计量
- LD 参考面板
- SNP 与基因的关联图谱（如由表观基因组数据构建）
- 可选的细胞类型注释先验信息

**常见输出**

- 各空间点的富集统计量及 P 值
- 性状关联细胞或区域的空间图谱
- 区域层面的汇总关联

**优点**

- 通过微域聚合减轻空间转录组（ST）数据的稀疏性和技术噪声问题
- 在细胞分辨率下进行空间定位
- 引入解剖结构和微环境信息
- 对脑、癌症及发育研究至关重要

**局限性**

- 分辨率受空间检测技术限制（高分辨率平台可到空间点层面，传统平台可到细胞簇层面）
- 需要高质量的 SNP 与基因关联图谱
- 所需计算量随空间分辨率升高而增加

**分析流程**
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

## 方法概念汇总 {#conceptual-summary-table}

| 方法类别 | 分辨率 | 主要问题 |
|--------------|------------|------------------|
| LDSC-seg / MAGMA | 细胞类型 | 哪些细胞类型出现富集？ |
| scDRS | 单个细胞 | 哪些细胞或状态重要？ |
| sc-linker | 基因和细胞类型 | 哪些基因介导风险？ |
| gsMap | 空间区域 | 风险体现在哪里？ |

---

## 关键术语 {#key-terms}

单细胞基因组学、scRNA-seq、LDSC-SEG、MAGMA、scDRS、sc-linker、gsMap、细胞类型富集、空间转录组学

---

## 参考文献 {#references}

---


### 综述论文 {#review-papers}

- **Cuomo, A. S. E., Nathan, A., Raychaudhuri, S., MacArthur, D. G., & Powell, J. E.** (2023). Single-cell genomics meets human genetics. *Nature Reviews Genetics*, 24(8), 535–549. https://doi.org/10.1038/s41576-023-00598-6

---


### 方法论文 {#method-papers}

- **Finucane, H. K., Reshef, Y. A., Anttila, V., Slowikowski, K., Gusev, A., Byrnes, A., et al.** (2018). Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types. *Nature Genetics*, 50(4), 621–629. https://doi.org/10.1038/s41588-018-0081-4

- **de Leeuw, C. A., Mooij, J. M., Heskes, T., & Posthuma, D.** (2015). MAGMA: generalized gene-set analysis of GWAS data. *PLoS Computational Biology*, 11(4), e1004219. https://doi.org/10.1371/journal.pcbi.1004219

- **Zhang, M. J., Hou, K., Dey, K. K., et al.** (2022). Polygenic enrichment distinguishes disease associations of individual cells in single-cell RNA-seq data. *Nature Genetics*, 54(9), 1344–1350. https://doi.org/10.1038/s41588-022-01167-z (scDRS)

- **Jagadeesh, K. A., Dey, K. K., Montoro, D. T., Mohan, R., Gazal, S., Engreitz, J. M., Xavier, R. J., Price, A. L., Regev, A., et al.** (2022). Identifying disease-critical cell types and cellular processes by integrating single-cell RNA-sequencing and human genetics. *Nature Genetics*, 54(10), 1479–1492. https://doi.org/10.1038/s41588-022-01187-9 (sc-linker)

- **Song, L., Chen, W., Hou, J., Guo, M., & Yang, J.** (2025). Spatially resolved mapping of cells associated with human complex traits. *Nature*, 641, 932–941. https://doi.org/10.1038/s41586-025-08757-x (gsMap)

## 更正记录 {#correction}

- **2026-12-21 · B02** 修复源文件和网站的跨章链接。
- **2026-12-21 · B02** 仓库中链接到章节目录，站点导出时替换为页面链接。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
- **2026-12-21** 更新 MAGMA 软件链接。
