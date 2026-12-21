# GWASTutorial 日文版验收报告

2026-12-22 · 英文基线 `32e7d2f` · 本地工作区

## 交付范围

日文版覆盖全部 70 个导航页面，另有 [135 条英日术语](../../docs/ja/glossary.md)。ChatGPT 根据英文原文翻译并分章复查，正文采用「です・ます」体。每页都提供翻译署名、英文原文和用语集入口。尚未经日语母语学科专家逐页审校。

| 阶段 | 实现 | 验收结果 |
| --- | --- | --- |
| 三语站点 | [日文源文件](../../ja/)、[生成脚本](../../scripts/bilingual.py)、[语言菜单](../../overrides/main.html) | 英文路径与 `/zh/` 保留，日文使用 `/ja/`。检查 70 页共 420 个跨语言跳转目标。英文、中文、日文搜索索引分别覆盖 74、71、71 页。 |
| 术语和界面 | [术语表](../../ja/glossary.yml)、[导航](../../ja/navigation.yml)、[界面文字](../../ja/interface.yml)、[数据参考页](../../docs/ja/datasets.md) | 中日词表的英文词条和缩写一致。数据参考页核对了 6 个不同的 GCST 编号、14 个不同的校验值、核对日期和 65 个不同的 Markdown 链接目标。 |
| 翻译与复查 | 首次 GWAS 路线 7 页、其余首页与命令行 21 页、其余 GWAS 准备与分析 10 页、GWAS 后续分析 16 页、专题与作业及推荐阅读 16 页 | 逐页核对 1,004 个英文标题锚点、476 个围栏代码块、629 处渲染公式。三语各有 46 个折叠目录、105 张正文表格和 599 个表格行（含表头），仅统计 70 页。 |
| 测试与交付 | [离线测试](../../tests/test_bilingual.py)、[构建检查](../scripts/check_site.py)、[维护说明](../../tests/README.md#maintaining-the-translations) | 54 项测试全部通过。独立目录连续两次构建后，`docs/` 与 `.development/kg/` 共 297 个文件的路径与 SHA-256 和构建前一致。 |

## 验收记录

- 从工作区复制版本控制文件与未忽略的新文件，不带本地研究数据缓存。在隔离目录两次执行 `bash deploy.sh --build`、`python3 scripts/bilingual.py check` 和 `python3 .development/scripts/check_site.py site`，再执行 `python3 -m unittest discover -s tests -v`。
- 检查 221 个 HTML 文件（含 5 个共享交互图，不计 404 页），逐页去重后共 21,025 个链接目标。检查站内文件、锚点、图片、iframe、菜单目标、目录和推荐阅读表格。目标总数包含外链，未批量验证站外可用性。
- 中日译文分别记录已核对的英文版本。模拟英文变更后，仅登记日文复审不会清除中文待复审状态。普通构建不会自动修改复审记录。
- 在 1440 和 375 像素宽度下抽查日文首页、质控、PCA、推荐阅读和术语表。各页未产生整页横向溢出，推荐阅读首表在两种宽度下分别为 688 和 343 像素。桌面端质控页日→中→英→日、手机端 PCA 页日→英→日均保留 `#sample-script`。质控页 28 处公式均成功渲染。
- 手机端术语表按日文「連鎖不平衡」、缩写「GWAS」、英文「heritability」筛选，分别返回 1、1、4 条。可切换到中文术语表。
- 修复搜索结果计数停留在无匹配状态和搜索框偶尔显示英文的问题。日文站内搜索「連鎖不平衡」「LDSC」「SNP 遺伝率」分别显示 46、42、44 条结果。无匹配查询后再查「遺伝率」正常显示 83 条。中文搜索「遗传力」「连锁不平衡」分别显示 60、66 条。

## 译注与范围说明

| 位置 | 处理 |
| --- | --- |
| 导论与概览 | 根据检验假设解释 P 值和 FDR。BBJ 在导论表格中约 20 万人，流程概览为 51 种疾病约 27 万人。保留两处英文原值，提示人数随数据版本和分析对象而异，未把它们当作相同口径。 |
| 命令行与质控 | 说明 wc 的默认字节计数、sed 的 d 命令和 PLINK 的 `--het`。保留英文示例与参数原貌，对描述差异加以说明。 |
| 关联分析与专题 | 区分基因型概率和剂量，注明 P 值分布的前提、非线性模型的方差尺度、IBD = 2 的含义。坐标转换示例的得分和 ID 按 [UCSC 格式说明](https://genome.ucsc.edu/goldenPath/help/chain.html)加译注。 |
| 内容和资源 | 保留代码与输出、Notebook、文献题名和原图，交互图共享英文资源。未下载全量研究数据或重跑全部教学分析。部分远程插图和 MathJax 等仍需网络。 |
| 导航边界 | 两份术语表互通，英语入口返回英文首页。`76_R_resources.md` 英文原文无标题，译文补了页标题。`27_study_design`、`80_anaconda`、`prs_legacy_example`、`prs_tutorial` 四个导航外历史页保留英文。 |

## 逐页检查

下表链接到用于核对的英文导出和日文源文件。[数据页模板](../../ja/datasets.md)和其他语言共用 [datasets.yml](../../datasets.yml)。版本列为[英文源文件 SHA-256](../../ja/translation_status.yml)前 10 位。检查列指自动检查结果。

| 批次 | 英文页面 | 日文源文件 | 锚点 | 代码块 | 公式 | 英文版本 | 检查 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| 1 | [index.md](../../docs/index.md) | [学習ガイド](../../ja/index.md) | 13 | 0 | 0 | `39d49e74de` | 通过 |
| 1 | [80_miniconda.md](../../docs/80_miniconda.md) | [Miniconda で環境を構築する](../../ja/80_miniconda.md) | 8 | 7 | 0 | `8badd3119d` | 通过 |
| 1 | [01_Dataset.md](../../docs/01_Dataset.md) | [サンプルデータ](../../ja/01_Dataset.md) | 12 | 5 | 17 | `a98a66a7f8` | 通过 |
| 1 | [04_Data_QC.md](../../docs/04_Data_QC.md) | [遺伝子型データの品質管理](../../ja/04_Data_QC.md) | 31 | 39 | 28 | `5f334b897e` | 通过 |
| 1 | [05_PCA.md](../../docs/05_PCA.md) | [サンプルの主成分分析](../../ja/05_PCA.md) | 14 | 9 | 1 | `81d635b6a2` | 通过 |
| 1 | [06_Association_tests.md](../../docs/06_Association_tests.md) | [PLINK による関連検定](../../ja/06_Association_tests.md) | 18 | 7 | 19 | `9b6d25ea5c` | 通过 |
| 1 | [Visualization.md](../../docs/Visualization.md) | [gwaslab による可視化](../../ja/Visualization.md) | 10 | 23 | 0 | `945a5c5d73` | 通过 |
| 2 | [basics.md](../../docs/basics.md) | [予備知識](../../ja/basics.md) | 15 | 0 | 0 | `eaec255d1c` | 通过 |
| 2 | [00_Introduction.md](../../docs/00_Introduction.md) | [はじめに](../../ja/00_Introduction.md) | 26 | 1 | 0 | `55f6296896` | 通过 |
| 2 | [39_overview.md](../../docs/39_overview.md) | [全体像](../../ja/39_overview.md) | 3 | 0 | 0 | `39564db7eb` | 通过 |
| 2 | [datasets.md](../../docs/datasets.md) | [データセットと参照パネル](../../ja/datasets.md) | 9 | 2 | 0 | `3807b131f3` | 通过 |
| 2 | [99_About.md](../../docs/99_About.md) | [この教材について](../../ja/99_About.md) | 5 | 0 | 0 | `f4bd6d4e02` | 通过 |
| 2 | [THIRD_PARTY_NOTICES.md](../../docs/THIRD_PARTY_NOTICES.md) | [第三者の権利に関する注意事項](../../ja/THIRD_PARTY_NOTICES.md) | 5 | 0 | 0 | `cf418bb655` | 通过 |
| 2 | [98_updatelog.md](../../docs/98_updatelog.md) | [更新履歴](../../ja/98_updatelog.md) | 9 | 0 | 0 | `2cac24daae` | 通过 |
| 2 | [89_programming.md](../../docs/89_programming.md) | [GWAS のためのプログラミング](../../ja/89_programming.md) | 10 | 0 | 0 | `7cde0fa13f` | 通过 |
| 2 | [02_Linux_basics.md](../../docs/02_Linux_basics.md) | [Linux の基礎](../../ja/02_Linux_basics.md) | 51 | 50 | 0 | `4c866921c6` | 通过 |
| 2 | [82_windows_linux_subsystem.md](../../docs/82_windows_linux_subsystem.md) | [Windows Subsystem for Linux](../../ja/82_windows_linux_subsystem.md) | 11 | 1 | 0 | `50d9f353a5` | 通过 |
| 2 | [84_ssh.md](../../docs/84_ssh.md) | [SSH によるリモート接続](../../ja/84_ssh.md) | 13 | 10 | 0 | `a9a30ff14d` | 通过 |
| 2 | [85_job_scheduler.md](../../docs/85_job_scheduler.md) | [ジョブスケジューラ](../../ja/85_job_scheduler.md) | 13 | 7 | 0 | `641f5baaf6` | 通过 |
| 2 | [60_awk.md](../../docs/60_awk.md) | [awk によるテキスト処理](../../ja/60_awk.md) | 13 | 13 | 0 | `d58415f7a3` | 通过 |
| 2 | [61_sed.md](../../docs/61_sed.md) | [sed によるテキスト処理](../../ja/61_sed.md) | 6 | 4 | 0 | `c32ecb0c23` | 通过 |
| 2 | [69_resources.md](../../docs/69_resources.md) | [Linux の学習資料](../../ja/69_resources.md) | 3 | 0 | 0 | `776d090aa3` | 通过 |
| 2 | [70_python_basics.md](../../docs/70_python_basics.md) | [Python の基礎](../../ja/70_python_basics.md) | 31 | 40 | 0 | `643af909a1` | 通过 |
| 2 | [71_python_resources.md](../../docs/71_python_resources.md) | [Python の学習資料](../../ja/71_python_resources.md) | 2 | 0 | 0 | `4e38af5f40` | 通过 |
| 2 | [81_jupyter_notebook.md](../../docs/81_jupyter_notebook.md) | [Jupyter Notebook](../../ja/81_jupyter_notebook.md) | 12 | 11 | 0 | `11f3d4512b` | 通过 |
| 2 | [75_R_basics.md](../../docs/75_R_basics.md) | [R の基礎](../../ja/75_R_basics.md) | 42 | 46 | 0 | `f253ed48f9` | 通过 |
| 2 | [76_R_resources.md](../../docs/76_R_resources.md) | [R の学習資料](../../ja/76_R_resources.md) | 0 | 0 | 0 | `60cd4c2bc9` | 通过 |
| 2 | [83_git_and_github.md](../../docs/83_git_and_github.md) | [Git と GitHub](../../ja/83_git_and_github.md) | 8 | 1 | 0 | `3caa440297` | 通过 |
| 3 | [40_1000_genome_project.md](../../docs/40_1000_genome_project.md) | [1000 ゲノムプロジェクト](../../ja/40_1000_genome_project.md) | 19 | 0 | 0 | `e3872bbc1d` | 通过 |
| 3 | [03_Data_formats.md](../../docs/03_Data_formats.md) | [データ形式](../../ja/03_Data_formats.md) | 24 | 13 | 0 | `6a9293eeb3` | 通过 |
| 3 | [plot_PCA.md](../../docs/plot_PCA.md) | [PCA の可視化](../../ja/plot_PCA.md) | 4 | 6 | 0 | `a5ccb44b2e` | 通过 |
| 3 | [Phasing.md](../../docs/Phasing.md) | [フェージング](../../ja/Phasing.md) | 13 | 10 | 0 | `85f09e7484` | 通过 |
| 3 | [Imputation.md](../../docs/Imputation.md) | [インピュテーション](../../ja/Imputation.md) | 21 | 7 | 36 | `df64e8165f` | 通过 |
| 3 | [33_linear_mixed_model.md](../../docs/33_linear_mixed_model.md) | [線形混合モデル（LMM）](../../ja/33_linear_mixed_model.md) | 4 | 0 | 8 | `17d654c475` | 通过 |
| 3 | [43_nonlinear_gwas.md](../../docs/43_nonlinear_gwas.md) | [GWAS における非線形モデル](../../ja/43_nonlinear_gwas.md) | 13 | 0 | 45 | `7f5af6fb15` | 通过 |
| 3 | [35_saddlepoint_approximation.md](../../docs/35_saddlepoint_approximation.md) | [SAIGE と鞍点近似](../../ja/35_saddlepoint_approximation.md) | 17 | 0 | 29 | `c8cd2e4c53` | 通过 |
| 3 | [32_whole_genome_regression.md](../../docs/32_whole_genome_regression.md) | [REGENIE による全ゲノム回帰](../../ja/32_whole_genome_regression.md) | 19 | 6 | 18 | `2350dd61be` | 通过 |
| 3 | [34_rare_variant.md](../../docs/34_rare_variant.md) | [希少変異の関連検定](../../ja/34_rare_variant.md) | 18 | 0 | 36 | `3b10ed71d3` | 通过 |
| 4 | [29_postgwas.md](../../docs/29_postgwas.md) | [GWAS 後の解析の概要](../../ja/29_postgwas.md) | 16 | 0 | 0 | `deb384b830` | 通过 |
| 4 | [07_Annotation.md](../../docs/07_Annotation.md) | [ANNOVAR と VEP による変異アノテーション](../../ja/07_Annotation.md) | 18 | 15 | 0 | `0fa43fed8f` | 通过 |
| 4 | [14_gcta_greml.md](../../docs/14_gcta_greml.md) | [GREML による SNP 遺伝率の推定](../../ja/14_gcta_greml.md) | 11 | 6 | 15 | `660ca778f6` | 通过 |
| 4 | [08_LDSC.md](../../docs/08_LDSC.md) | [LDSC による LD スコア回帰](../../ja/08_LDSC.md) | 22 | 14 | 24 | `81a7d2339c` | 通过 |
| 4 | [09_Gene_based_analysis.md](../../docs/09_Gene_based_analysis.md) | [MAGMA による遺伝子・遺伝子セット解析](../../ja/09_Gene_based_analysis.md) | 13 | 5 | 9 | `69c1d683eb` | 通过 |
| 4 | [12_fine_mapping.md](../../docs/12_fine_mapping.md) | [ファインマッピングの基礎](../../ja/12_fine_mapping.md) | 18 | 5 | 28 | `a1154fd81a` | 通过 |
| 4 | [finemapping_susie.md](../../docs/finemapping_susie.md) | [SuSiE の実習](../../ja/finemapping_susie.md) | 3 | 2 | 0 | `c777b4bcf0` | 通过 |
| 4 | [11_meta_analysis.md](../../docs/11_meta_analysis.md) | [メタ解析](../../ja/11_meta_analysis.md) | 24 | 7 | 67 | `478ba12064` | 通过 |
| 4 | [10_PRS.md](../../docs/10_PRS.md) | [PRS の基礎](../../ja/10_PRS.md) | 16 | 12 | 10 | `226bd1c2af` | 通过 |
| 4 | [PRS_evaluation.md](../../docs/PRS_evaluation.md) | [PRS の評価](../../ja/PRS_evaluation.md) | 10 | 1 | 37 | `822d42d0f9` | 通过 |
| 4 | [16_mendelian_randomization.md](../../docs/16_mendelian_randomization.md) | [メンデルランダム化の基礎](../../ja/16_mendelian_randomization.md) | 37 | 21 | 11 | `af68a321f6` | 通过 |
| 4 | [TwoSampleMR.md](../../docs/TwoSampleMR.md) | [TwoSampleMR の実習](../../ja/TwoSampleMR.md) | 2 | 18 | 0 | `aff551eac2` | 通过 |
| 4 | [18_Conditioning_analysis.md](../../docs/18_Conditioning_analysis.md) | [条件付き解析](../../ja/18_Conditioning_analysis.md) | 9 | 3 | 13 | `adfbfbb160` | 通过 |
| 4 | [17_colocalization.md](../../docs/17_colocalization.md) | [共局在解析](../../ja/17_colocalization.md) | 10 | 2 | 5 | `ee8bf56ada` | 通过 |
| 4 | [21_twas.md](../../docs/21_twas.md) | [FUSION による TWAS](../../ja/21_twas.md) | 12 | 9 | 12 | `5b8728222b` | 通过 |
| 4 | [25_singlecell.md](../../docs/25_singlecell.md) | [シングルセルゲノミクスとの統合](../../ja/25_singlecell.md) | 16 | 4 | 0 | `5e068e1669` | 通过 |
| 5 | [36_alleles.md](../../docs/36_alleles.md) | [アレル](../../ja/36_alleles.md) | 13 | 3 | 0 | `2ede4a2e1c` | 通过 |
| 5 | [57_chrX.md](../../docs/57_chrX.md) | [chrX、chrY、chrMT](../../ja/57_chrX.md) | 20 | 3 | 0 | `411e03c2dc` | 通过 |
| 5 | [19_ld.md](../../docs/19_ld.md) | [連鎖不平衡（LD）](../../ja/19_ld.md) | 19 | 4 | 25 | `c4dfdd2a69` | 通过 |
| 5 | [13_heritability.md](../../docs/13_heritability.md) | [遺伝率の考え方](../../ja/13_heritability.md) | 11 | 0 | 12 | `ec442d2183` | 通过 |
| 5 | [20_power_analysis.md](../../docs/20_power_analysis.md) | [検出力解析](../../ja/20_power_analysis.md) | 7 | 0 | 41 | `bd3f9fa6eb` | 通过 |
| 5 | [15_winners_curse.md](../../docs/15_winners_curse.md) | [勝者の呪い](../../ja/15_winners_curse.md) | 17 | 3 | 31 | `1818f25d99` | 通过 |
| 5 | [22_bias.md](../../docs/22_bias.md) | [バイアス](../../ja/22_bias.md) | 14 | 0 | 7 | `94b0120c8f` | 通过 |
| 5 | [28_relatedness.md](../../docs/28_relatedness.md) | [血縁関係とサンプル構成](../../ja/28_relatedness.md) | 17 | 0 | 21 | `722cb554d4` | 通过 |
| 5 | [26_normalization.md](../../docs/26_normalization.md) | [表現型の正規化](../../ja/26_normalization.md) | 8 | 0 | 11 | `6319dec454` | 通过 |
| 5 | [55_measure_of_effect.md](../../docs/55_measure_of_effect.md) | [効果の指標](../../ja/55_measure_of_effect.md) | 10 | 0 | 13 | `e9592a1b76` | 通过 |
| 5 | [38_coordinate_system.md](../../docs/38_coordinate_system.md) | [座標系](../../ja/38_coordinate_system.md) | 10 | 2 | 0 | `fcbed057fc` | 通过 |
| 5 | [37_liftover.md](../../docs/37_liftover.md) | [ゲノム座標の変換](../../ja/37_liftover.md) | 25 | 8 | 0 | `d3844ad6b3` | 通过 |
| 5 | [LiftOver.md](../../docs/LiftOver.md) | [UCSC LiftOver ツール](../../ja/LiftOver.md) | 11 | 8 | 0 | `d71ea333ef` | 通过 |
| 5 | [95_Assignment.md](../../docs/95_Assignment.md) | [1000 ゲノムプロジェクトの PCA](../../ja/95_Assignment.md) | 12 | 3 | 0 | `878ade8cdb` | 通过 |
| 5 | [96_Assignment2.md](../../docs/96_Assignment2.md) | [研究発表](../../ja/96_Assignment2.md) | 2 | 0 | 0 | `e116f915d2` | 通过 |
| 5 | [90_Recommended_Reading.md](../../docs/90_Recommended_Reading.md) | [教科書と総説](../../ja/90_Recommended_Reading.md) | 26 | 0 | 0 | `487f831001` | 通过 |
