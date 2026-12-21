# 第三方声明 {#third-party-notices}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../THIRD_PARTY_NOTICES/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


[MIT 许可协议](../LICENSE.txt)适用于贡献者有权授权的 GWASTutorial 原创代码和文字。第三方数据、软件、图示、标志和摘录仍受各自条款约束。能够链接、公开下载或通过校验，并不代表已获准再分发文件。

## 仓库中的数据 {#data-in-this-repository}

| 材料 | 署名与再利用 |
| --- | --- |
| 千人基因组计划（1KG）东亚样本、样本名单及基于基因型的练习 | The 1000 Genomes Project Consortium，[A global reference for human genetic variation](https://doi.org/10.1038/nature15393)，Nature（2015）。教学子集经过筛选并转换为 PLINK 格式。请遵守 [IGSR 数据免责声明](https://www.internationalgenome.org/IGSR_disclaimer/)和适用的数据再利用声明，引用原始数据集并说明后续处理。 |
| 模拟性状 | 第 01 章的二分类性状基于 1KG 基因型模拟，不代表参与者的病史。以往的 2 型糖尿病（T2D）模拟采用了一组旧权重，其再分发条件尚未核实。教程保留模拟表型，移除了参数表。 |
| 第 11 章 METAL 练习 | 随附的三份队列表为 GWASTutorial 编写的虚构教学数据，不含实际研究结果。可另行从作者处获取 [METAL 血糖示例](https://github.com/statgen/METAL/tree/ab5d19155aa72cef5ca5d2876aea0dd6b9fcba0d/examples/GlucoseExample)。 |

## 汇总统计量和参考数据 {#summary-statistics-and-reference-data}

准备脚本会把外部文件下载到用户计算机上。分享下载文件或衍生数据前，请根据具体版本和用途核实提供方的条款。

| 资源 | 来源与条款 |
| --- | --- |
| BioBank Japan 汇总统计量 | [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/)。GWAS Catalog 中的 [HDL-C](https://www.ebi.ac.uk/gwas/studies/GCST90018736)、[LDL-C](https://www.ebi.ac.uk/gwas/studies/GCST90018741)、[T2D](https://www.ebi.ac.uk/gwas/studies/GCST90018706) 和 [RA](https://www.ebi.ac.uk/gwas/studies/GCST90018690) 记录均标明 [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/)。参见 [Catalog 引用指南](https://www.ebi.ac.uk/gwas/docs/citation/)。本教程按 GRCh37 坐标和等位基因匹配变异，再根据分析面板筛选。这些条款仅适用于上述四个数据版本。 |
| KoGES BMI | [Nam et al.](https://pubmed.ncbi.nlm.nih.gov/36777999/) 和 [KoGES PheWeb](https://koges.leelabsg.org/pheno/KoGES_BMI)。再利用前请查阅提供方的条款。 |
| LDSC 与 HapMap3 | Steven Gazal 的 [S-LDSC 参考文件](https://doi.org/10.5281/zenodo.10515792)和 Oliver Pain 的 [HapMap3 SNP 列表](https://doi.org/10.5281/zenodo.7773502)标明采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。分享相应材料时应注明记录中的创作者，附上来源和许可链接并说明修改。另用 [GWASLab 位置映射表](https://github.com/Cloufield/gwaslab/tree/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs)提供 rsID。Broad 的请求方付费文件另有访问和计费安排。 |
| MAGMA、MSigDB 及其他注释 | 请直接从作者处获取 [MAGMA 基因位置和 LD 面板](https://github.com/cadeleeuw/MAGMA)。第 19 章的旧副本已移除。请分别查阅 [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/)、[NCBI](https://www.ncbi.nlm.nih.gov/home/about/policies/)、[Ensembl](https://www.ensembl.org/info/about/legal/disclaimer.html) 和 [GENCODE](https://www.gencodegenes.org/) 相应版本的条款。 |
| 分子数量性状位点（QTL）及其他参考文件 | 根据具体文件或工具查阅 [GTEx](https://gtexportal.org/home/downloads)、[FUSION](https://gusevlab.org/projects/fusion/)、[SMR](https://yanglab.westlake.edu.cn/software/smr/)、[IGSR](https://www.internationalgenome.org/data/) 和 [UCSC](https://genome.ucsc.edu/license/) 的说明。不同版本的访问限制可能不同。 |

## 软件和插图 {#software-and-illustrations}

- 各章介绍的工具仍受各自许可约束。请从相应提供方安装。尤其请参阅 [MAGMA 作者针对不同版本的分发条件](https://github.com/cadeleeuw/MAGMA)和 [METAL 项目](https://github.com/statgen/METAL)。
- 站点使用 [Zensical](https://github.com/zensical/zensical)、[MathJax](https://github.com/mathjax/MathJax)、[Tablesort](https://github.com/tristen/tablesort) 和 [Plotly.js](https://github.com/plotly/plotly.js)。再分发相关代码或构建后的站点时，请保留适用的声明。
- 第 08 章的迈阿密图由 GWASLab 根据上述两项 BBJ 血脂研究生成。第 57 章的 PAR 示意图展示不同基因组版本中的坐标。若图示、截图或摘录来自其他来源，请查阅原始署名和使用条件。若署名缺失或不清楚，请联系维护者。

## 更正 {#correction}

- **2026-12-21** 记录数据来源、教程许可范围以及旧示例文件的替换情况。
