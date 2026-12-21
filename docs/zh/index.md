# GWASTutorial 中文版 {#gwastutorial}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


<a href="https://sites.google.com/edu.k.u-tokyo.ac.jp/kamatanilab/"><img width="400" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/3a188b0f-b693-4cd1-819f-50c4e9ebf816" style="float: left; margin-right: 20px; margin-bottom: 10px;"></a>


本教程是东京大学[复杂性状基因组学实验室](https://sites.google.com/edu.k.u-tokyo.ac.jp/kamatanilab/)研究生课程 `Basic Seminar II` 的实践教材。课程详情见[关于本教程](99_About.md)。如有问题或建议，欢迎在 [GitHub Issues](https://github.com/Cloufield/GWASTutorial/issues) 留言。

---

<div class="gwas-intro" markdown="1">
<div markdown="1">

## 什么是 GWAS？ {#what-is-gwas}

全基因组关联研究（Genome-Wide Association Study，GWAS）在全基因组范围内检验**遗传变异**（通常为单核苷酸多态性，即 SNP）与**性状**之间的**关联**，以发现影响复杂性状和疾病的遗传因素。

[![GWAS 词云](../images/wordcloud.png)](../images/wordcloud.png)

</div>
<div markdown="1">

## 为什么要学习 GWAS 和统计遗传学？ {#why-study-gwas-and-statistical-genetics}

GWAS 和统计遗传学正在改变我们对人类生物学和医学的认识。作为现代遗传学研究的基础，它们帮助研究者发现常见疾病的遗传风险因素、揭示生物学机制、通过多基因风险预测推动个体化医疗，并寻找新的药物靶点。

随着遗传数据量呈指数级增长、精准医疗日益普及，基因组学、医学、公共卫生和生物技术领域的研究者也越来越需要掌握这些方法。

</div>
<div markdown="1">

## AI 时代为什么还要学 GWAS？ {#why-learn-gwas-in-the-era-of-ai}

AI 已经能自动完成许多遗传分析任务。扎实的 GWAS 和统计遗传学基础有助于你判断 AI 生成的结果是否可信，了解现有方法的局限。

这些认识还能启发你开发新的 AI 方法，从改进某个分析步骤，到探索未来或许能替代整个统计遗传学分析流程的端到端模型。

</div>
</div>

---

## 学习目标 {#study-aim}

通过系统讲解和动手练习，你将学习如何开展 GWAS 和复杂性状基因组学研究。

- 理解 GWAS 的基本概念和研究方法
- 完成数据质量控制和关联检验
- 解读 GWAS 结果并绘图
- 进行遗传力估计、精细定位和多基因风险评分等 GWAS 后续分析
- 熟练使用现代遗传学研究所需的计算工具和统计方法

**第一次做 GWAS** · [配置环境](80_miniconda.md#first-gwas) → [示例数据](01_Dataset.md#download) → [质控](04_Data_QC.md#sample-script) → [PCA](05_PCA.md#sample-script) → [关联分析](06_Association_tests.md#sample-script) → [可视化](Visualization.md)

---


## 课程目录 {#contents}

<div class="gwas-map" role="navigation" aria-label="GWAS 学习路线" markdown="1">

[命令行基础](02_Linux_basics.md)

<div markdown="1">

**[GWAS 前准备](#pre-gwas)**

- [数据质控](04_Data_QC.md)
- [PCA](05_PCA.md)
- [单倍型定相](Phasing.md)
- [基因型填充](Imputation.md)

</div>
<div markdown="1">

**[GWAS](#gwas)**

- [线性模型](06_Association_tests.md#association-testing-basics)
- [可视化](Visualization.md)
- [线性混合模型](33_linear_mixed_model.md)
- [全基因组回归](32_whole_genome_regression.md)

</div>
<div markdown="1">

**[GWAS 后续分析](#post-gwas)**

- [LD 评分回归](08_LDSC.md)
- [共定位](17_colocalization.md)
- [精细定位](12_fine_mapping.md)
- [PRS](10_PRS.md)

</div>

[GWAS 专题](#topics)

</div>

<div class="course-index" markdown="1">

### 首页 {#home}

- [导论](00_Introduction.md)<br>理解 GWAS 和复杂性状基因组学所需的背景知识。
- [数据集与参考面板](datasets.md)<br>按章节查找 GWAS 汇总统计量、连锁不平衡参考面板、基因组版本和经过验证的下载资源。

### 命令行工具与 Linux {#command-line-tools-linux}

- [Linux 命令行基础](02_Linux_basics.md)<br>从未用过命令行也可以从这里开始，了解 Linux 系统及其常用命令。

### GWAS 前准备 {#pre-gwas}

- [千人基因组计划](40_1000_genome_project.md)<br>这份人类遗传变异目录为 GWAS 和基因型填充提供参考数据。
- [示例数据集](01_Dataset.md)<br>使用千人基因组计划中 504 名东亚人群参与者的数据开展练习。
- [数据格式](03_Data_formats.md)<br>分析前先熟悉数据，了解存储序列、基因型和等位基因剂量的常用格式。
- [数据质控](04_Data_QC.md)<br>原始基因型数据中常有错误、无效值或缺失值。学习用 PLINK 进行质量控制。
- [主成分分析（PCA）](05_PCA.md)<br>用主成分分析了解群体结构。
- [单倍型定相](Phasing.md)<br>判断遗传变异位于哪条单倍型上，即区分来自父母双方的染色体拷贝。
- [基因型填充](Imputation.md)<br>利用参考面板和连锁不平衡模式预测未经分型的变异。

### GWAS {#gwas}

- [关联检验](06_Association_tests.md)<br>完成质控后，用 PLINK 的逻辑回归模型对模拟的二分类性状（病例与对照）做第一次关联检验。
- [可视化](Visualization.md)<br>用 Python 包 gwaslab 将关联检验的汇总统计量绘制成曼哈顿图、分位数图和区域关联图。
- [线性混合模型（LMM）](33_linear_mixed_model.md)<br>在 GWAS 中考虑群体结构、隐性亲缘关系与混杂因素。
- [GWAS 中的非线性模型](43_nonlinear_gwas.md)<br>了解遗传交互作用和变异集合检验如何捕捉非线性效应。
- [用 REGENIE 进行全基因组回归](32_whole_genome_regression.md)<br>面向大规模多表型 GWAS 的高效全基因组回归方法。
- [罕见变异关联检验](34_rare_variant.md)<br>汇集基因或区域内多个变异的信息，检验罕见变异与性状的关联。
- [鞍点近似（SAIGE）](35_saddlepoint_approximation.md)<br>在病例与对照比例失衡时，更准确地计算二分类性状检验的 P 值。

### GWAS 后续分析 {#post-gwas}

- [用 ANNOVAR 或 VEP 注释变异](07_Annotation.md)<br>为遗传变异添加基因位置、功能后果和群体频率等信息。
- [用 GCTA-GREML 估计 SNP 遗传力](14_gcta_greml.md)<br>用线性混合模型估计全部所测 SNP 共同解释的表型方差比例。
- [用 LDSC 进行单性状、跨性状和分层 LD 评分回归](08_LDSC.md)<br>利用 GWAS 汇总统计量估计遗传力、遗传相关性和细胞类型特异性。
- [用 MAGMA 分析基因和基因集](09_Gene_based_analysis.md)<br>汇总基因内的变异信号，在基因和基因集层面检验关联。
- [用 SuSiE 进行精细定位](12_fine_mapping.md)<br>在关联显著的基因组区域内寻找最可能的一个或多个因果变异。
- [荟萃分析](11_meta_analysis.md)<br>合并多项 GWAS 的证据，提高统计功效，改进效应量估计。
- [多基因风险评分](10_PRS.md)<br>以效应量为权重，对性状相关变异的等位基因剂量加权求和，计算遗传风险评分。
- [孟德尔随机化](16_mendelian_randomization.md)<br>以遗传变异为工具变量，推断暴露与结局之间的因果关系。
- [条件分析](18_Conditioning_analysis.md)<br>将主要关联变异纳入模型后，在同一位点寻找独立关联信号。
- [共定位](17_colocalization.md)<br>检验两个性状在同一基因组区域内是否共享因果变异，为因果推断提供依据。
- [全转录组关联研究（TWAS）](21_twas.md)<br>通过预测基因表达量，找出表达与性状相关的基因。

### 专题 {#topics}

- [连锁不平衡（LD）](19_ld.md)<br>不同位点等位基因间的非随机关联，是理解 GWAS 结果的基础。
- [chrX、chrY 和 chrMT](57_chrX.md)<br>了解倍性、假常染色体区、性别核查与剂量编码。
- [遗传力的概念](13_heritability.md)<br>理解遗传变异能解释多少表型变异，区分广义遗传力与狭义遗传力。
- [GWAS 统计功效分析](20_power_analysis.md)<br>根据样本量、效应量、等位基因频率和显著性阈值计算统计功效。
- [赢家诅咒](15_winners_curse.md)<br>按显著性阈值筛选变异后，入选变异的遗传效应量往往会被系统性高估。
- [研究设计与表型定义（英文）](../27_study_design/)<br>了解病例和对照选择、协变量、性状变换及表型质控的设计原则。
- [亲缘关系与样本结构](28_relatedness.md)<br>识别有亲缘关系的样本，处理重复样本，在家系和群体 GWAS 设计之间作出选择。
- [效应度量](55_measure_of_effect.md)<br>理解比值比、相对风险和风险比等效应指标。

### 其他 {#others}

- [推荐阅读](90_Recommended_Reading.md)<br>精选教材、综述和各专题论文，供进一步学习。

</div>

---

© 2022–2026 GWASTutorial 贡献者。原创代码和文字采用 [MIT 许可协议](../LICENSE.txt)。数据、工具和插图见[第三方声明](THIRD_PARTY_NOTICES.md)。

<!-- Correction 2026-12-21 Linked the nonlinear models and chromosome chapters. -->
<!-- Correction 2026-12-21 Grouped the dataset reference under Home in the guide. -->
<!-- Correction 2026-12-21 Clarified the scope of the MIT License. -->
<!-- Correction 2026-12-21 Connected the three opening questions and linked the full-size word cloud. -->
<!-- Correction 2026-12-21 Restored the original wording of all three questions and answers while retaining the numbered layout. -->
<!-- Correction 2026-12-21 Added a one-line route through the first GWAS exercise. -->
<!-- Correction 2026-12-21 Grouped the contents by category without changing the topic descriptions. -->
<!-- Correction 2026-12-21 Kept the original color blocks and added links to the chapters in the workflow. -->
