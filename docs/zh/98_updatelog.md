# 更新日志 {#update-log}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../98_updatelog/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


## 2026 年 12 月 21 日 {#21-december-2026}

新增[第三方声明](THIRD_PARTY_NOTICES.md)。[METAL 练习](11_meta_analysis.md#metal)改用合成队列，[MAGMA 教程](09_Gene_based_analysis.md#download-reference-files)提供作者发布的参考文件链接。PRS 练习继续使用模拟的 2 型糖尿病表型，不再提供原模拟权重。

在首页导航的课程概览之后新增[数据集与参考面板](datasets.md)，可按章节查找研究登录号、样本量、参考文件和下载验证信息。本页和数据准备脚本共用 `datasets.yml`。

[BBJ 示例](08_LDSC.md#download-sample-summary-statistics)改从 GWAS Catalog 下载 HDL-C、LDL-C、类风湿关节炎及 2 型糖尿病的汇总统计量。第 08、09、10、13、16 和 45 章共用已校验的 GRCh37 文件，并根据各自的参考数据匹配变异。

**本页目录**改为按需展开，可浏览编号章节和子节。侧栏仍会跟随阅读位置。

在导航中加入 [GWAS 中的非线性模型](43_nonlinear_gwas.md)和 [chrX、chrY、chrMT](57_chrX.md)。修复全站列表格式。克隆仓库后可离线使用[示例数据集](01_Dataset.md#download)。更新 LDSC、MAGMA、PRS、遗传力、MR 和 SMR 的输入检查，区分 LDSC 公开下载和计费资源。

首页新增 [AI 时代为什么还要学 GWAS？](index.md#why-learn-gwas-in-the-era-of-ai)，讨论了解现有方法的局限如何帮助研究者评价 AI 生成的结果，开发统计遗传学端到端模型。

两轮复查共涉及 70 个问题，主要影响数据准备、模型结果核查和示例解读。

- **基因型与质量控制。** 更正[数据格式](03_Data_formats.md)和[数据质控](04_Data_QC.md)中的 PLINK BED 基因型编码及哈迪–温伯格平衡检验示例。解释为什么 LD 剪枝后仍有部分 SNP 相关。
- **主成分分析与关联检验。** 在 [PCA 示例](05_PCA.md)中固定随机种子，将无亲缘关系的样本名单用于[关联检验](06_Association_tests.md)。区分因过滤而剔除的变异与检验未收敛的变异。
- **精细定位。** 按统一的等位基因和变异顺序对齐效应估计值、等位基因频率与带符号的 LD。[SuSiE-RSS 示例](12_fine_mapping.md)解释了存档 GWAS 与重新分析所得候选集合不同的原因。
- **多基因评分与孟德尔随机化。** [PRS 示例](10_PRS.md)检查模型是否将患病状态视为二分类变量，并报告每次合并后的样本量。[MR 示例](16_mendelian_randomization.md)检查变异标识符，比较不同人群患病率估计下的 Steiger 结果。
- **变异匹配。** 在参考面板辅助定相和 SMR 中加入歧义变异检查。更正 [liftOver 报告](37_liftover.md)对比对缺口和反向链坐标的处理。
- **导航与排版。** 修复跨章节链接和[赢家诅咒](15_winners_curse.md)中的三处列表。感谢 [@enriquemondragon](https://github.com/enriquemondragon) 提交 [PR #26](https://github.com/Cloufield/GWASTutorial/pull/26)。

## 2026 年 8 月 {#august-2026}

新增 [GWAS 中的非线性模型](43_nonlinear_gwas.md)，介绍遗传交互作用、全基因组交互扫描的挑战和变异集合检验。感谢 [@FBoyang](https://github.com/FBoyang) 提交 [PR #24](https://github.com/Cloufield/GWASTutorial/pull/24)。

## 2026 年 6 月 {#june-2026}

从文档站点移除外部 Polyfill.io 脚本。

## 2026 年 5 月 {#may-2026}

在实践章节中列出先修知识、所需工具、入口脚本和预期输出文件，方便读者逐步完成分析。

## 2026 年 4 月 {#april-2026}

在[数据质控](04_Data_QC.md)中加入展示样本和变异缺失率的交互图。可缩放分布图，悬停查看计数。

## 2026 年 3 月 {#march-2026}

增加涵盖遗传学、统计学和基因分型技术的预备知识指南。扩充[推荐阅读](90_Recommended_Reading.md)。

## 2026 年 2 月 {#february-2026}

在 [X 染色体教程](https://github.com/Cloufield/GWASTutorial/blob/main/57_chrX/README.md)中加入假常染色体区示意图，在阅读清单中加入单倍型定相和基因型填充综述。

<a id="202601"></a>

## 2026 年 1 月 {#january-2026}

引入大语言模型辅助编辑，改进全站排版、语言和语法，并更新多个章节的内容。

<!-- Correction 2026-12-21: Added the review summary and previously unlisted changes from February through December 2026. -->
<!-- Correction 2026-12-21 Recorded navigation, list and data preparation updates. -->
<!-- Correction 2026-12-21 Documented the new chapter outline. -->
<!-- Correction 2026-12-21 Recorded the BBJ migration to the GWAS Catalog. -->
<!-- Correction 2026-12-21 Recorded the shared dataset registry and its location under Home. -->
<!-- Correction 2026-12-21 Recorded licensing and example data changes. -->
