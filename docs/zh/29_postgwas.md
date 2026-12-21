---
module_id: 29_postgwas
type: hub
title: 后续分析概览
prerequisites: [06_Association_tests]
related_modules:
  - 07_Annotation
  - 08_LDSC
  - 09_Gene_based_analysis
  - 10_PRS
  - 11_meta_analysis
  - 12_fine_mapping
  - 13_heritability
  - 14_gcta_greml
  - 16_mendelian_randomization
  - 17_colocalization
  - 18_Conditioning_analysis
  - 21_twas
  - 25_singlecell
  - 45_SMR
concepts:
  - post-GWAS
  - fine-mapping
  - polygenic risk score
  - Mendelian randomization
---

# GWAS 后续分析 {#post-gwas-analysis}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../29_postgwas/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


全基因组关联研究（GWAS）的汇总统计量描述了变异与性状的关联。GWAS 后续分析（post-GWAS analysis）采用多种计算和统计方法，**从关联定位进一步探究机制**，寻找因果变异、相关基因、组织和通路，揭示潜在的疾病机制，从而为统计信号提供**生物学解释**。

!!! info "为什么要开展 GWAS 后续分析？"
    GWAS 已经成功发现了许多与复杂性状和疾病相关的基因组位点，但仅靠 GWAS 仍难以解释背后的生物学机制并将研究成果用于临床。

    - 由于连锁不平衡（linkage disequilibrium，LD），最显著的变异常常只是真正因果变异的代理。因此，GWAS 信号通常只表明存在关联，不能证明因果关系。
    - GWAS 发现的变异大多位于非编码区，难以直接从关联结果推断受影响的基因、组织或调控机制。
    - 单个变异的效应通常很小，GWAS 也无法解释多个变异在生物通路或网络中如何共同发挥作用。  
    - GWAS 能揭示的情境特异性效应有限，例如细胞类型特异性、与环境的交互作用以及下游分子变化。

为应对这些局限，后续分析会优先筛选可能具有因果作用的变异和基因，整合 GWAS 结果与功能基因组及多组学数据（如表达数量性状位点 eQTL、染色质可及性和表观基因组注释），并识别相关组织、细胞类型和生物通路。从关联深入到机制，有助于理解疾病的生物学基础，支持药物靶点发现、功能验证和遗传风险预测的改进等转化应用。

---

**本页目录**

[TOC]

---


## 概述 {#overview}

发现达到全基因组显著性水平的关联后，**GWAS 后续分析**可以将 GWAS 汇总统计量与功能和多组学数据相结合，回答以下生物学与转化研究问题。

- **性状变异中有多大比例与遗传有关？** 估计单核苷酸多态性（SNP）遗传力  
- **哪些是因果变异？** 精细定位与共定位  
- **涉及哪些基因和通路？** 功能注释与通路富集  
- **变异如何影响分子功能？** 调控注释、共定位和各类分子数量性状位点（xQTL）的整合分析（SMR、COLOC）  
- **遗传效应在哪里发挥作用？** 组织和细胞类型富集  
- **性状间是否存在遗传联系？** 遗传相关与共享的遗传架构  
- **存在哪些因果关系？** 孟德尔随机化  
- **能否预测疾病风险？** 多基因风险评分  
- **不同性状是否共享遗传效应？** 多效性与跨性状分析  
- **如何转化研究发现？** 寻找药物靶点并确定优先级  

!!! note "所需数据和工具"

    本部分各章假定你已有 **GWAS 汇总统计量**（有时还需要个体水平的基因型）。各教程分别列出所需软件和参考文件。请先确保汇总统计量与参考数据的**基因组版本一致**，再按相应章节的**所需数据和工具**或**数据准备**说明操作。

---

## [遗传力估计与遗传架构](13_heritability.md) {#heritability-estimation-and-genetic-architecture}

**可以回答的生物学问题**

- 常见遗传变异能解释多少表型方差？
- 该性状具有高度多基因性，还是主要由少数位点驱动？
- 遗传力在不同基因组注释类别中如何分布？

**常用方法**

- SNP 遗传力估计（LD 评分回归、GREML）
- 按功能注释划分遗传力
- 分层 LD 评分回归
- 对多基因性和效应量分布建模

---

## [功能注释](07_Annotation.md) {#functional-annotation}

**可以回答的生物学问题**

- 哪些基因最可能介导 GWAS 发现的关联？
- 关联变异在哪些功能元件中富集？
- 变异影响编码序列、调控元件，还是二者都受影响？

**常用方法**

- 依据位置、eQTL 或染色质互作将变异映射到基因
- 功能注释（CADD、SIFT、PolyPhen、RegulomeDB）
- 基因水平关联分析（MAGMA、Pascal）
- 基因集和通路富集（GO、KEGG、Reactome、MSigDB）
- 组织特异性表达富集（GTEx、单细胞图谱）

---

## [精细定位](12_fine_mapping.md) {#fine-mapping}

**可以回答的生物学问题**

- 哪些具体变异最可能具有因果作用？
- 能解释该关联的最小可信集是什么？
- 一个位点内是否有多个独立信号？

**常用方法**

- 贝叶斯精细定位（FINEMAP、SuSiE、CAVIAR）
- 条件分析与联合分析
- 利用注释信息进行精细定位
- 多性状精细定位

---

## 共定位与 xQTL 整合分析 {#colocalization-and-xqtl-integration}

**可以回答的生物学问题**

- GWAS 和分子 QTL 信号是否共享因果变异？
- 哪些基因或蛋白质介导了性状关联？
- 关联源于多效性（共享变异），还是连锁（不同变异之间存在 LD）？
- 这些效应出现在哪些组织或细胞类型中？

**常用方法**

- [共定位分析](17_colocalization.md) —— 用贝叶斯方法检验是否共享因果变异（COLOC、eCAVIAR、HyPrColoc）
- [SMR 与 HEIDI](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) —— 基于孟德尔随机化（MR）检验 xQTL 与性状之间的多效性关联，并用异质性检验区分多效性与连锁
- eQTL、sQTL、pQTL 和 mQTL 的共定位分析（GTEx、eQTLGen）
- 染色质互作数据（Hi-C、启动子捕获 Hi-C）

---

## [通路和网络分析](09_Gene_based_analysis.md) {#pathway-and-network-analysis}

**可以回答的生物学问题**

- 哪些生物过程和通路受到扰动？
- 相关基因在分子网络中如何相互作用？
- 关联信号是否富集于特定网络模块？

**常用方法**

- 基因集富集分析（GSEA、MAGMA、PASCAL）
- 通路数据库（KEGG、Reactome、WikiPathways）
- 蛋白质相互作用网络和调控网络
- 网络传播与模块识别

---

## [组织和细胞类型富集](25_singlecell.md) {#tissue-and-cell-type-enrichment}

**可以回答的生物学问题**

- 遗传效应表现在哪些组织或细胞类型中？
- 效应是否具有细胞类型特异性或依赖于特定情境？
- 不同发育阶段的调控机制是否有差异？

**常用方法**

- 组织特异性 eQTL 富集
- 单细胞 RNA-seq 与 ATAC-seq 整合分析
- 按细胞类型划分遗传力
- 染色质可及性和表观基因组富集

---

## [遗传相关与跨性状遗传架构](08_LDSC.md) {#genetic-correlation-and-cross-trait-architecture}

**可以回答的生物学问题**

- 不同性状有共同的遗传基础吗？
- 性状间共享的遗传效应占多大比例？
- 共享关联由多效性还是因果关系驱动？

**常用方法**

- 遗传相关估计（LD 评分回归）
- 跨性状荟萃分析
- 多元 GWAS
- 共享遗传力的划分

---

## [孟德尔随机化](16_mendelian_randomization.md) {#mendelian-randomization}

**可以回答的生物学问题**

- 暴露与结局的关系是否为因果关系？
- 效应方向和大小如何？
- 观察到的关联是否受到多效性干扰？

**常用方法**

- 使用 GWAS 汇总统计量的双样本 MR
- 多变量 MR
- 稳健方法（MR-Egger、加权中位数法）
- 敏感性分析和反向因果分析

---

## [多基因风险评分](10_PRS.md) {#polygenic-risk-scores}

**可以回答的生物学问题**

- 汇总遗传风险能否预测疾病易感性？
- 如何综合数千个微效变异的作用？
- 多基因风险评分（PRS）能否为风险分层或预防策略提供依据？

**常用方法**

- 构建 PRS（LD 聚类加阈值筛选、LDpred、PRS-CS）
- 跨祖源评估 PRS
- 独立队列验证
- PRS 与环境的交互作用分析

---

## 多效性与跨性状分析 {#pleiotropy-and-cross-trait-analysis}
**可以回答的生物学问题**

- 变异是否影响多个性状？
- 效应是否由共享的生物通路介导？
- 多效性能否解释共病模式？

**常用方法**

- 多效性的检测与建模
- 多元关联检验
- 跨表型风险预测
- 根据共享遗传基础对性状聚类

---

## 药物靶点发现与成果转化 {#drug-target-identification-and-translation}

**可以回答的生物学问题**

- 哪些基因可作为能干预的治疗靶点？
- 现有药物能否用于新的适应证？
- 遗传证据如何指导药物开发？

**常用方法**

- 整合药物与基因相互作用数据库
- 利用遗传证据确定靶点优先级
- 基于通路寻找药物新用途
- 整合临床试验和药物基因组学证据

---

## 关键术语 {#key-terms}

GWAS 后续分析、精细定位、共定位、SNP 遗传力、多基因风险评分、孟德尔随机化、基因集分析、荟萃分析、功能注释

---

## 参考文献 {#references}

- Bulik-Sullivan, B. K., et al. (2015). LD Score regression distinguishes confounding from polygenicity in genome-wide association studies. *Nature Genetics*, 47(3), 291–295.
- Yang, J., et al. (2011). GCTA: a tool for genome-wide complex trait analysis. *AJHG*, 88(1), 76–82.

## 更正记录 {#correction}

- **2026-12-21 · B02** 修复源文件和网站的跨章链接。
- **2026-12-21 · B02** 仓库中链接到章节目录，站点导出时替换为页面链接。
