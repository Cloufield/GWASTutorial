# GWASTutorial 简体中文版验收报告

2026-12-21 · 英文基线 `32e7d2f` · 本地工作区

## 结论

[英文导航](../../mkdocs.yml)中的 70 页均有中文译文。另建[中英文术语表](../../docs/zh/glossary.md)，收录 135 条英文全称、缩写、中文译名和简短释义。没有通用缩写的词条留空。全部译文由 ChatGPT 完成并按章节复查，尚未经学科专家逐页审校。

| 阶段 | 交付内容 | 验收结果 |
| --- | --- | --- |
| 1. 双语站点 | [独立中文源文件](../../zh/)、[生成脚本](../../scripts/bilingual.py)、[导航翻译](../../zh/navigation.yml) | 70 对页面双向链接通过。英文路径不变，中文使用 `/GWASTutorial/zh/`，两个搜索索引分别覆盖 74 和 71 页。 |
| 2. 术语与署名 | [词表源文件](../../zh/glossary.yml)、各页署名和英文原文链接 | 70 页标明由 ChatGPT 翻译。词表标明由 ChatGPT 整理，可用中文、英文或缩写筛选。 |
| 3. 分批翻译 | 首次 GWAS 路线 7 页、首页与命令行余下 21 页、分析前准备与 GWAS 余下 10 页、后续分析 16 页、专题与作业及推荐阅读 16 页 | 1004 个英文标题锚点、476 个围栏代码块、629 处渲染公式已核对。复审记录与当前英文导出一致。 |
| 4. 验收与维护 | [离线测试](../../tests/test_bilingual.py)、[站点检查](../scripts/check_site.py)、[维护说明](../../tests/README.md#maintaining-the-chinese-edition) | 43 项测试全部通过，其中新增 6 项。隔离目录连续两次构建通过。 |

## 验收方法和边界

- 按页面核对代码块、行内代码、数学表达式的内容与出现次数，以及标题层级与 ID 顺序。中英文各有 46 个折叠目录、105 张正文表格、599 行表格（含表头）。推荐阅读另查源文件表格和渲染行数。`76_R_resources.md` 的英文正文没有标题，中文单独补了页标题。
- 在临时目录复制版本控制文件和未忽略的新文件，不带本地数据缓存。两次执行 `bash deploy.sh --build`、`python3 scripts/bilingual.py check` 和 `python3 .development/scripts/check_site.py site`。每次重建后，`docs/` 与 `.development/kg/` 共 226 个文件的路径和 SHA-256 均与重建前一致。另执行 `python3 -m unittest discover -s tests -v`，无跳过项。
- 扫描 150 个 HTML 文件（74 个英文页、71 个中文页、5 个交互图），逐页去重共 13,934 个链接目标。站内文件、锚点、图片与 iframe 检查通过。此计数包含外链，检查器跳过站外可用性验证。
- 浏览器抽查首次 GWAS 路线、中英文搜索、词表筛选及推荐阅读。1440 像素宽的质控页和 375 像素宽的 PCA 页在 `#sample-script` 切换语言后均能往返定位。质控页的 28 处公式分别渲染一次。手机端 PCA 折叠目录可展开。
- 未下载全量研究数据或执行整个教学流程。命令、输出、Notebook 文件、插图及文献原题保留原文。远程插图、MathJax 等资源仍需网络。四个导航外的历史页 `27_study_design`、`80_anaconda`、`prs_legacy_example`、`prs_tutorial` 保持英文。中文术语表的 English 链接返回英文首页。

## 需要维护者了解的差异

| 位置 | 本轮处理 |
| --- | --- |
| 导论、数据格式、关联分析 | 明确 P 值与错误发现率的解释条件、基因型概率与剂量的区别以及检验的零假设。 |
| Linux、awk、sed | 说明 wc 默认的字节计数、避免字段号被排版为公式，并注明删除命令的写法。 |
| 质控与 PCA | 在中文说明里指出英文 `-het` 所指的实际参数是 `--het`。修复英文导出时 5 个交互图的路径。英文教学源文件与脚本保持原样。 |
| 亲缘关系、坐标转换 | 译注说明 IBD = 2 的含义。chain 示例的得分和 ID 按 [UCSC 格式说明](https://genome.ucsc.edu/goldenPath/help/chain.html)调整。坐标系章节对齐表头和数据列。 |
| 千人基因组、非线性模型、性染色体 | 中文说明区分公开获取与再分发权限，按原公式解释方差尺度参数，并整理引文标点。 |
| 站点与预览 | 保留侧栏目录跟随，关闭主题自动改写地址片段，避免语言切换时跳到相邻小节。移除重复的 MathJax 加载。双语预览使用静态服务，改动后需重建并刷新。 |

## 逐页结果

英文列指向本轮比对的英文导出，中文列指向独立的翻译源文件。数据参考页使用[模板](../../zh/datasets.md)和[同一份数据登记表](../../datasets.yml)，可查看[中文导出](../../docs/zh/datasets.md)。版本列为[英文内容 SHA-256](../../zh/translation_status.yml)的前 10 位。通过表示该页满足本次自动检查，译文仍可继续审校。

| 批次 | 英文页面 | 中文源文件 | 锚点 | 代码块 | 公式 | 英文版本 | 检查 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| 1 | [index.md](../../docs/index.md) | [学习指南](../../zh/index.md) | 13 | 0 | 0 | `39d49e74de` | 通过 |
| 1 | [80_miniconda.md](../../docs/80_miniconda.md) | [Miniconda 环境配置](../../zh/80_miniconda.md) | 8 | 7 | 0 | `8badd3119d` | 通过 |
| 1 | [01_Dataset.md](../../docs/01_Dataset.md) | [示例数据集](../../zh/01_Dataset.md) | 12 | 5 | 17 | `a98a66a7f8` | 通过 |
| 1 | [04_Data_QC.md](../../docs/04_Data_QC.md) | [基因型数据质控](../../zh/04_Data_QC.md) | 31 | 39 | 28 | `5f334b897e` | 通过 |
| 1 | [05_PCA.md](../../docs/05_PCA.md) | [样本主成分分析](../../zh/05_PCA.md) | 14 | 9 | 1 | `81d635b6a2` | 通过 |
| 1 | [06_Association_tests.md](../../docs/06_Association_tests.md) | [用 PLINK 进行关联检验](../../zh/06_Association_tests.md) | 18 | 7 | 19 | `9b6d25ea5c` | 通过 |
| 1 | [Visualization.md](../../docs/Visualization.md) | [用 gwaslab 可视化](../../zh/Visualization.md) | 10 | 23 | 0 | `945a5c5d73` | 通过 |
| 2 | [basics.md](../../docs/basics.md) | [预备知识](../../zh/basics.md) | 15 | 0 | 0 | `eaec255d1c` | 通过 |
| 2 | [00_Introduction.md](../../docs/00_Introduction.md) | [导论](../../zh/00_Introduction.md) | 26 | 1 | 0 | `55f6296896` | 通过 |
| 2 | [39_overview.md](../../docs/39_overview.md) | [课程概览](../../zh/39_overview.md) | 3 | 0 | 0 | `39564db7eb` | 通过 |
| 2 | [datasets.md](../../docs/datasets.md) | [数据集与参考面板](../../zh/datasets.md) | 9 | 2 | 0 | `3807b131f3` | 通过 |
| 2 | [99_About.md](../../docs/99_About.md) | [关于本教程](../../zh/99_About.md) | 5 | 0 | 0 | `f4bd6d4e02` | 通过 |
| 2 | [THIRD_PARTY_NOTICES.md](../../docs/THIRD_PARTY_NOTICES.md) | [第三方声明](../../zh/THIRD_PARTY_NOTICES.md) | 5 | 0 | 0 | `cf418bb655` | 通过 |
| 2 | [98_updatelog.md](../../docs/98_updatelog.md) | [更新日志](../../zh/98_updatelog.md) | 9 | 0 | 0 | `2cac24daae` | 通过 |
| 2 | [89_programming.md](../../docs/89_programming.md) | [GWAS 编程入门](../../zh/89_programming.md) | 10 | 0 | 0 | `7cde0fa13f` | 通过 |
| 2 | [02_Linux_basics.md](../../docs/02_Linux_basics.md) | [Linux 基础](../../zh/02_Linux_basics.md) | 51 | 50 | 0 | `4c866921c6` | 通过 |
| 2 | [82_windows_linux_subsystem.md](../../docs/82_windows_linux_subsystem.md) | [适用于 Linux 的 Windows 子系统](../../zh/82_windows_linux_subsystem.md) | 11 | 1 | 0 | `50d9f353a5` | 通过 |
| 2 | [84_ssh.md](../../docs/84_ssh.md) | [远程登录 SSH](../../zh/84_ssh.md) | 13 | 10 | 0 | `a9a30ff14d` | 通过 |
| 2 | [85_job_scheduler.md](../../docs/85_job_scheduler.md) | [作业调度](../../zh/85_job_scheduler.md) | 13 | 7 | 0 | `641f5baaf6` | 通过 |
| 2 | [60_awk.md](../../docs/60_awk.md) | [文本处理 awk](../../zh/60_awk.md) | 13 | 13 | 0 | `d58415f7a3` | 通过 |
| 2 | [61_sed.md](../../docs/61_sed.md) | [文本处理 sed](../../zh/61_sed.md) | 6 | 4 | 0 | `c32ecb0c23` | 通过 |
| 2 | [69_resources.md](../../docs/69_resources.md) | [Linux 学习资源](../../zh/69_resources.md) | 3 | 0 | 0 | `776d090aa3` | 通过 |
| 2 | [70_python_basics.md](../../docs/70_python_basics.md) | [Python 基础](../../zh/70_python_basics.md) | 31 | 40 | 0 | `643af909a1` | 通过 |
| 2 | [71_python_resources.md](../../docs/71_python_resources.md) | [Python 学习资源](../../zh/71_python_resources.md) | 2 | 0 | 0 | `4e38af5f40` | 通过 |
| 2 | [81_jupyter_notebook.md](../../docs/81_jupyter_notebook.md) | [Jupyter Notebook](../../zh/81_jupyter_notebook.md) | 12 | 11 | 0 | `11f3d4512b` | 通过 |
| 2 | [75_R_basics.md](../../docs/75_R_basics.md) | [R 基础](../../zh/75_R_basics.md) | 42 | 46 | 0 | `f253ed48f9` | 通过 |
| 2 | [76_R_resources.md](../../docs/76_R_resources.md) | [R 学习资源](../../zh/76_R_resources.md) | 0 | 0 | 0 | `60cd4c2bc9` | 通过 |
| 2 | [83_git_and_github.md](../../docs/83_git_and_github.md) | [Git 与 GitHub](../../zh/83_git_and_github.md) | 8 | 1 | 0 | `3caa440297` | 通过 |
| 3 | [40_1000_genome_project.md](../../docs/40_1000_genome_project.md) | [千人基因组计划](../../zh/40_1000_genome_project.md) | 19 | 0 | 0 | `e3872bbc1d` | 通过 |
| 3 | [03_Data_formats.md](../../docs/03_Data_formats.md) | [数据格式](../../zh/03_Data_formats.md) | 24 | 13 | 0 | `6a9293eeb3` | 通过 |
| 3 | [plot_PCA.md](../../docs/plot_PCA.md) | [PCA 可视化](../../zh/plot_PCA.md) | 4 | 6 | 0 | `a5ccb44b2e` | 通过 |
| 3 | [Phasing.md](../../docs/Phasing.md) | [单倍型定相](../../zh/Phasing.md) | 13 | 10 | 0 | `85f09e7484` | 通过 |
| 3 | [Imputation.md](../../docs/Imputation.md) | [基因型填充](../../zh/Imputation.md) | 21 | 7 | 36 | `df64e8165f` | 通过 |
| 3 | [33_linear_mixed_model.md](../../docs/33_linear_mixed_model.md) | [线性混合模型（LMM）](../../zh/33_linear_mixed_model.md) | 4 | 0 | 8 | `17d654c475` | 通过 |
| 3 | [43_nonlinear_gwas.md](../../docs/43_nonlinear_gwas.md) | [GWAS 中的非线性模型](../../zh/43_nonlinear_gwas.md) | 13 | 0 | 45 | `7f5af6fb15` | 通过 |
| 3 | [35_saddlepoint_approximation.md](../../docs/35_saddlepoint_approximation.md) | [SAIGE 与鞍点近似](../../zh/35_saddlepoint_approximation.md) | 17 | 0 | 29 | `c8cd2e4c53` | 通过 |
| 3 | [32_whole_genome_regression.md](../../docs/32_whole_genome_regression.md) | [REGENIE 与全基因组回归](../../zh/32_whole_genome_regression.md) | 19 | 6 | 18 | `2350dd61be` | 通过 |
| 3 | [34_rare_variant.md](../../docs/34_rare_variant.md) | [罕见变异关联检验](../../zh/34_rare_variant.md) | 18 | 0 | 36 | `3b10ed71d3` | 通过 |
| 4 | [29_postgwas.md](../../docs/29_postgwas.md) | [后续分析概览](../../zh/29_postgwas.md) | 16 | 0 | 0 | `deb384b830` | 通过 |
| 4 | [07_Annotation.md](../../docs/07_Annotation.md) | [ANNOVAR 与 VEP 变异注释](../../zh/07_Annotation.md) | 18 | 15 | 0 | `0fa43fed8f` | 通过 |
| 4 | [14_gcta_greml.md](../../docs/14_gcta_greml.md) | [用 GREML 估计 SNP 遗传力](../../zh/14_gcta_greml.md) | 11 | 6 | 15 | `660ca778f6` | 通过 |
| 4 | [08_LDSC.md](../../docs/08_LDSC.md) | [LD 评分回归](../../zh/08_LDSC.md) | 22 | 14 | 24 | `81a7d2339c` | 通过 |
| 4 | [09_Gene_based_analysis.md](../../docs/09_Gene_based_analysis.md) | [MAGMA 基因与基因集检验](../../zh/09_Gene_based_analysis.md) | 13 | 5 | 9 | `69c1d683eb` | 通过 |
| 4 | [12_fine_mapping.md](../../docs/12_fine_mapping.md) | [精细定位基础](../../zh/12_fine_mapping.md) | 18 | 5 | 28 | `a1154fd81a` | 通过 |
| 4 | [finemapping_susie.md](../../docs/finemapping_susie.md) | [SuSiE 精细定位实战](../../zh/finemapping_susie.md) | 3 | 2 | 0 | `c777b4bcf0` | 通过 |
| 4 | [11_meta_analysis.md](../../docs/11_meta_analysis.md) | [荟萃分析](../../zh/11_meta_analysis.md) | 24 | 7 | 67 | `478ba12064` | 通过 |
| 4 | [10_PRS.md](../../docs/10_PRS.md) | [PRS 基础](../../zh/10_PRS.md) | 16 | 12 | 10 | `226bd1c2af` | 通过 |
| 4 | [PRS_evaluation.md](../../docs/PRS_evaluation.md) | [PRS 评估](../../zh/PRS_evaluation.md) | 10 | 1 | 37 | `822d42d0f9` | 通过 |
| 4 | [16_mendelian_randomization.md](../../docs/16_mendelian_randomization.md) | [孟德尔随机化基础](../../zh/16_mendelian_randomization.md) | 37 | 21 | 11 | `af68a321f6` | 通过 |
| 4 | [TwoSampleMR.md](../../docs/TwoSampleMR.md) | [TwoSampleMR 实战](../../zh/TwoSampleMR.md) | 2 | 18 | 0 | `aff551eac2` | 通过 |
| 4 | [18_Conditioning_analysis.md](../../docs/18_Conditioning_analysis.md) | [条件分析](../../zh/18_Conditioning_analysis.md) | 9 | 3 | 13 | `adfbfbb160` | 通过 |
| 4 | [17_colocalization.md](../../docs/17_colocalization.md) | [共定位](../../zh/17_colocalization.md) | 10 | 2 | 5 | `ee8bf56ada` | 通过 |
| 4 | [21_twas.md](../../docs/21_twas.md) | [FUSION 与全转录组关联研究](../../zh/21_twas.md) | 12 | 9 | 12 | `5b8728222b` | 通过 |
| 4 | [25_singlecell.md](../../docs/25_singlecell.md) | [单细胞基因组学整合](../../zh/25_singlecell.md) | 16 | 4 | 0 | `5e068e1669` | 通过 |
| 5 | [36_alleles.md](../../docs/36_alleles.md) | [等位基因](../../zh/36_alleles.md) | 13 | 3 | 0 | `2ede4a2e1c` | 通过 |
| 5 | [57_chrX.md](../../docs/57_chrX.md) | [chrX、chrY 和 chrMT](../../zh/57_chrX.md) | 20 | 3 | 0 | `411e03c2dc` | 通过 |
| 5 | [19_ld.md](../../docs/19_ld.md) | [连锁不平衡（LD）](../../zh/19_ld.md) | 19 | 4 | 25 | `c4dfdd2a69` | 通过 |
| 5 | [13_heritability.md](../../docs/13_heritability.md) | [遗传力的概念](../../zh/13_heritability.md) | 11 | 0 | 12 | `ec442d2183` | 通过 |
| 5 | [20_power_analysis.md](../../docs/20_power_analysis.md) | [统计功效](../../zh/20_power_analysis.md) | 7 | 0 | 41 | `bd3f9fa6eb` | 通过 |
| 5 | [15_winners_curse.md](../../docs/15_winners_curse.md) | [赢家诅咒](../../zh/15_winners_curse.md) | 17 | 3 | 31 | `1818f25d99` | 通过 |
| 5 | [22_bias.md](../../docs/22_bias.md) | [偏倚](../../zh/22_bias.md) | 14 | 0 | 7 | `94b0120c8f` | 通过 |
| 5 | [28_relatedness.md](../../docs/28_relatedness.md) | [亲缘关系与样本结构](../../zh/28_relatedness.md) | 17 | 0 | 21 | `722cb554d4` | 通过 |
| 5 | [26_normalization.md](../../docs/26_normalization.md) | [表型标准化](../../zh/26_normalization.md) | 8 | 0 | 11 | `6319dec454` | 通过 |
| 5 | [55_measure_of_effect.md](../../docs/55_measure_of_effect.md) | [效应度量](../../zh/55_measure_of_effect.md) | 10 | 0 | 13 | `e9592a1b76` | 通过 |
| 5 | [38_coordinate_system.md](../../docs/38_coordinate_system.md) | [坐标系](../../zh/38_coordinate_system.md) | 10 | 2 | 0 | `fcbed057fc` | 通过 |
| 5 | [37_liftover.md](../../docs/37_liftover.md) | [基因组坐标转换](../../zh/37_liftover.md) | 25 | 8 | 0 | `d3844ad6b3` | 通过 |
| 5 | [LiftOver.md](../../docs/LiftOver.md) | [UCSC LiftOver 工具](../../zh/LiftOver.md) | 11 | 8 | 0 | `d71ea333ef` | 通过 |
| 5 | [95_Assignment.md](../../docs/95_Assignment.md) | [千人基因组 PCA](../../zh/95_Assignment.md) | 12 | 3 | 0 | `878ade8cdb` | 通过 |
| 5 | [96_Assignment2.md](../../docs/96_Assignment2.md) | [课堂报告](../../zh/96_Assignment2.md) | 2 | 0 | 0 | `e116f915d2` | 通过 |
| 5 | [90_Recommended_Reading.md](../../docs/90_Recommended_Reading.md) | [教材与综述](../../zh/90_Recommended_Reading.md) | 26 | 0 | 0 | `487f831001` | 通过 |
