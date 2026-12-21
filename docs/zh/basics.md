# 建议掌握的预备知识 {#recommended-prerequisite-knowledge}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../basics/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


## 背景阅读 {#suggested-background-reading}

如果刚开始接触人类遗传学、群体遗传学、基因组学或统计学，可以先读一些入门材料，再学习本教程。

---


### 人类遗传学与基因组学 {#human-genetics-and-genomics}

  - **Thompson & Thompson Genetics and Genomics in Medicine**  
  人类遗传学与基因组学的经典教材，适合希望系统了解人类遗传变异、疾病遗传学和现代基因组学的读者。

- **Human Molecular Genetics** (Strachan et al.)  
  进阶教材，深入介绍基因、基因组、遗传变异和分子机制。适合已掌握基础知识、希望进一步理解核心概念的读者。

---


### 群体遗传学 {#population-genetics}
- **A Primer of Population Genetics and Genomics** (Daniel L. Hartl)  
  简明易懂的群体遗传学入门书，涵盖等位基因频率、哈迪–温伯格平衡、遗传漂变、选择和群体结构。学习 GWAS 尤其需要理解等位基因频率、连锁不平衡和群体分层，这本书有助于打好基础。

- **[EPI 511, Advanced Population and Medical Genetics](https://alkesgroup.broadinstitute.org/EPI511)** (Alkes Price, Harvard School of Public Health)  
  哈佛大学公共卫生学院的研究生课程，提供群体遗传学、统计遗传学和人类疾病遗传学相关专题的讲座与材料。

---


### 统计学 {#statistics}
- **Penn State STAT 501 course notes**  
  免费且实用的回归和统计推断入门讲义。对许多读者而言，这些基础已经足以开始学习 GWAS。

- **StatQuest**  
  通过图示和直观的例子讲解统计学核心概念的入门视频，尤其适合学习 GWAS 中常见的线性回归、逻辑回归、P 值、多重检验和主成分分析。视频有助于在分析前建立直觉，可与系统的统计学训练配合使用。

---


## 学习 GWAS 前需要了解的基本概念 {#minimal-topics-to-know-before-learning-gwas}

开始本教程前，建议先熟悉以下核心主题。

---


### 1. 分子与基因组基础 {#1-molecular-and-genome-basics}
了解分子生物学和基因组的组织方式。

- 脱氧核糖核酸（DNA）
- 核糖核酸（RNA）
- 基因（gene）
- 基因组（genome）
- 染色体（chromosome）
- 常染色体（autosome）
- 性染色体（sex chromosome）
- X染色体（X chromosome）
- Y染色体（Y chromosome）
- 线粒体DNA（mitochondrial DNA）
- 基因组区域（genomic region）
- 基因座（locus）
- 基因组位置（genomic position）

---


### 2. 遗传变异 {#2-genetic-variation}
了解遗传变异的基本形式及其描述方式。

- 变异（variant）
- 多态性（polymorphism）
- 单核苷酸多态性（SNP）
- 单核苷酸变异（SNV）
- 插入缺失（indel）
- 结构变异（structural variant）
- 突变（mutation）
- 等位基因（allele）
- 参考等位基因（reference allele）
- 替代等位基因（alternate allele）
- 参考SNP标识符（rsID）

---


### 3. 基因型与遗传 {#3-genotypes-and-inheritance}
理解基因型的组成和遗传方式。

- 基因型（genotype）
- 单倍型（haplotype）
- 二倍体（diploid）
- 单倍体（haploid）
- 纯合（homozygous）
- 杂合（heterozygous）
- 半合子（hemizygous）
- 重组（recombination）
- 连锁（linkage）

---


### 4. 性状与群体遗传学 {#4-traits-and-population-genetics}
理解性状和变异在群体中的分布及其规律。

- 表型（phenotype）
- 性状（trait）
- 二分类性状（binary trait）
- 数量性状（quantitative trait）
- 等位基因频率（allele frequency）
- 基因型频率（genotype frequency）
- 哈迪–温伯格平衡（Hardy–Weinberg equilibrium，HWE）
- 遗传力（heritability）
- 外显率（penetrance）
- 祖源（ancestry）
- 群体分层（population stratification）
- 亲缘关系（relatedness）
- 主成分分析（principal component analysis，PCA）

---


### 5. 统计学与关联分析 {#5-statistics-and-association-analysis}
熟悉 GWAS 中常用的基本统计概念。

- 均值（mean）
- 方差（variance）
- 标准差（standard deviation）
- 概率分布（probability distribution）
- 相关性（correlation）
- 线性回归（linear regression）
- 逻辑回归（logistic regression）
- 效应量（effect size）
- 标准误（standard error）
- 置信区间（confidence interval）
- 假设检验（hypothesis testing）
- P值（p-value）
- 多重检验校正（multiple testing correction）

学习目前常用的 GWAS 及其后续分析方法时，掌握以下概念也很有帮助。

- 线性混合模型（linear mixed models，LMM）
- 广义线性混合模型（generalized linear mixed models，GLMM）
- 随机效应（random effects）
- 方差组分（variance components）
- 贝叶斯统计（Bayesian statistics）
- 后验概率（posterior probability）
- 可信集（credible sets）
- 精细定位的基本概念（fine-mapping concepts）

---


### 6. 基因分型和测序技术 {#6-genotyping-and-sequencing-technologies}
了解遗传数据的产生过程。

- SNP芯片（SNP array）
- 基因分型（genotyping）
- 基因型填充（imputation）
- 新一代测序（next-generation sequencing，NGS）
- 全基因组测序（whole-genome sequencing，WGS）
- 全外显子组测序（whole-exome sequencing，WES）

---


### 7. 研究设计与数据处理 {#7-study-design-and-data-handling}
了解 GWAS 数据的组织与分析方法。

- 样本（sample）
- 变异层面的数据（variant-level data）
- 协变量（covariate）
- 病例对照研究（case-control study）
- 数量性状研究（quantitative trait study）
- 质量控制（quality control，QC）
- 缺失情况（missingness）
- 次要等位基因频率（minor allele frequency，MAF）
- 基因组版本（genome build）
- 参考基因组（reference genome）

---


### 8. 基因组参考资源及其发展 {#8-genomic-references-and-historical-resources}
熟悉人类遗传学中的主要参考资源。

- 国际人类单倍型图计划（HapMap）
- 千人基因组计划（1000 Genomes Project，1KG）
- 连锁不平衡（linkage disequilibrium，LD）
- 参考面板（reference panel）

在部分场景下，UMAP 等低维可视化方法很有用，但学习常规 GWAS 并不要求预先掌握这些方法。

## 更正 {#correction}

- **2026-12-21 · B01** 移除会被误读为 YAML 元数据的开头分隔线。
- **2026-12-21** 调整间距，使 Markdown 列表正确显示。
