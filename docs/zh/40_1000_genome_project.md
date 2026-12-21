# 千人基因组计划 {#1000-genomes-project}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../40_1000_genome_project/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 发展历程 {#history}

---


### HapMap 计划 {#hapmap-project}

![HapMap 计划](https://www.broadinstitute.org/files/styles/large/public/generic-pages/images/circle/031218_hapmap_300_0.png?itok=DesxJ6Fo)

*来源：[Broad Institute](https://www.broadinstitute.org/files/styles/large/public/generic-pages/images/circle/031218_hapmap_300_0.png?itok=DesxJ6Fo)*

**国际人类基因组单倍型图计划（HapMap）**于 2002 年启动，旨在通过国际合作绘制人类基因组单倍型图，识别并编目不同群体中常见的遗传变异组合（单倍型），推动关联研究。

- **HapMap 第一期**（2005 年）在 4 个群体（YRI、CEU、CHB、JPT）的 269 人中研究了约 100 万个 SNP。
- **HapMap 第二期**（2007 年）沿用这些群体，将 SNP 扩展到约 310 万个。
- **HapMap 第三期**（2010 年）扩大到 11 个群体的 1,184 人，覆盖约 160 万个 SNP，提高了全球代表性。

HapMap 在以下方面发挥了重要作用。

- 识别用于全基因组关联研究（GWAS）的标签 SNP
- 理解不同群体的连锁不平衡（LD）模式
- 提供基因型填充参考数据
- 奠定群体遗传学研究基础

---


### 千人基因组计划 {#1000-genomes-project_1}


![千人基因组计划](https://www.internationalgenome.org/sites/1000genomes.org/files/documents/1000-genomes-map_11-6-12-2_750.jpg)

*来源：[千人基因组计划 / IGSR](https://www.internationalgenome.org/sites/1000genomes.org/files/documents/1000-genomes-map_11-6-12-2_750.jpg)*

**千人基因组计划（1000 Genomes Project）**于 2008 年接续 HapMap 启动，旨在以更高分辨率建立全面的人类遗传变异目录。HapMap 主要关注常见变异，千人基因组计划则同时寻找多个人群中的常见和罕见变异。

**主要里程碑**

- **试点论文（2010 年）**包括对 3 个群体中 179 人的低深度测序。
- **第一期论文（2012 年）**报告了 14 个群体中 1,092 人的数据。
- **第三期**（2015 年）为最后阶段，覆盖 26 个群体的 2,504 人，提供了当时最全面的人类遗传变异目录。

千人基因组计划的主要贡献如下。

- 发现数百万个此前未知的变异，包括罕见变异
- 提供高质量的基因型填充参考面板
- 支持估计不同群体的变异频率
- 推动研究从 SNP 芯片向测序转变
- 提供定相后的单倍型数据，提高填充准确度

两个计划均为 GWAS 提供了重要的参考数据，可用于以下工作。

- 填充研究中未分型的变异
- 了解特定群体的等位基因频率
- 进行精细定位和功能注释
- 研究群体结构和遗传多样性

---


## 为什么使用千人基因组计划？ {#why-use-1000-genomes-project}

千人基因组计划（1KG）至今仍是遗传学研究中最常用的参考面板之一，主要原因如下。

---


### 1. **全面的变异目录** {#1-comprehensive-variant-catalog}
- 包含超过 **8,800 万个遗传变异**，包括 8,470 万个 SNP、360 万个插入缺失变异和 6 万个结构变异。
- 同时覆盖常见变异（频率 ≥1%）和罕见变异（编码区频率 0.1–0.5%）。
- 在多个群体中提供了全面的人类遗传变异目录。

---


### 2. **高质量的填充参考面板** {#2-high-quality-imputation-reference}
- **定相后的单倍型数据**可帮助准确填充 GWAS 中未分型的变异。
- 允许分析未经直接分型的变异，可显著提高统计功效。
- IMPUTE2、Minimac、Beagle 等填充软件均支持该面板。
- 更大的样本量和测序数据使填充准确度优于早期 HapMap 面板。

---


### 3. **多样的人群** {#3-population-diversity}
- 包含来自非洲、美洲、东亚、欧洲和南亚五大区域的 **26 个群体**。
- 可按群体估计等位基因频率。
- 支持研究群体结构和遗传混合。
- 可按群体分层分析并发现特定祖源的变异。

---


### 4. **公开获取，文档详尽** {#4-publicly-available-and-well-documented}
- **免费开放**，公开数据可自由使用。
- 可通过 IGSR、EBI、NCBI、AWS 等多个平台获取。
- 提供详尽文档和元数据。
- 社区支持活跃，资料定期更新。

---


### 5. **可与其他资源整合** {#5-integration-with-other-resources}
- 兼容 dbSNP、ClinVar、gnomAD 等主要数据库。
- 许多群体遗传学数据库以此为参考。
- 易于同 ENCODE、Roadmap Epigenomics 等功能基因组学数据整合。

---


### 常见用途 {#common-use-cases}

- **GWAS 填充**。填充病例对照或数量性状研究中未分型的变异。
- **群体遗传学**。研究遗传多样性、群体结构和人口历史。
- **变异注释**。确定特定群体的等位基因频率，辅助变异解读。
- **精细定位**。识别关联区域内的因果变异。
- **质量控制**。利用群体频率过滤变异，评估数据质量。
- **祖源分析**。估计遗传祖源和群体混合程度。

---


## 关键术语 {#key-terms}

HapMap、千人基因组计划（1KG）、祖源

---


## 下载数据 {#download-data}

---


### HapMap 第三期 {#hapmap-phase-3}

- **NCBI FTP（所有 HapMap 版本）** [https://ftp.ncbi.nlm.nih.gov/hapmap/](https://ftp.ncbi.nlm.nih.gov/hapmap/)
- **第三期基因型（2010 年 5 月发布）** [https://ftp.ncbi.nlm.nih.gov/hapmap/genotypes/2010-05_phaseIII/](https://ftp.ncbi.nlm.nih.gov/hapmap/genotypes/2010-05_phaseIII/)
- **概述与文档** [NCBI dbGaP / HapMap](https://www.ncbi.nlm.nih.gov/variation/research/hapmap/)

---


### 千人基因组计划（1KG） {#1000-genomes-project-1kg}

- **IGSR 样本与数据浏览** [https://www.internationalgenome.org/data](https://www.internationalgenome.org/data)
- **EBI FTP（计划文件、VCF 和面板）** [https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/)
- **NCBI FTP 镜像** [https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/](https://ftp-trace.ncbi.nih.gov/1000genomes/ftp/)

---


## 参考文献 {#references}

---


### HapMap 计划 {#hapmap-project_1}

1. **International HapMap Consortium.** A haplotype map of the human genome. *Nature* **437**, 1299-1320 (2005). [doi:10.1038/nature04226](https://doi.org/10.1038/nature04226)

2. **International HapMap Consortium.** A second generation human haplotype map of over 3.1 million SNPs. *Nature* **449**, 851-861 (2007). [doi:10.1038/nature06258](https://doi.org/10.1038/nature06258)

3. **International HapMap 3 Consortium.** Integrating common and rare genetic variation in diverse human populations. *Nature* **467**, 52-58 (2010). [doi:10.1038/nature09298](https://doi.org/10.1038/nature09298)

---


### 千人基因组计划 {#1000-genomes-project_2}

4. **1000 Genomes Project Consortium.** A map of human genome variation from population-scale sequencing. *Nature* **467**, 1061-1073 (2010). [doi:10.1038/nature09534](https://doi.org/10.1038/nature09534)

5. **1000 Genomes Project Consortium.** An integrated map of genetic variation from 1,092 human genomes. *Nature* **491**, 56-65 (2012). [doi:10.1038/nature11632](https://doi.org/10.1038/nature11632)

6. **1000 Genomes Project Consortium.** A global reference for human genetic variation. *Nature* **526**, 68-74 (2015). [doi:10.1038/nature15393](https://doi.org/10.1038/nature15393)

## 更正 {#correction}

- **2026-12-21 · A56** 区分试点论文与第一期论文。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
