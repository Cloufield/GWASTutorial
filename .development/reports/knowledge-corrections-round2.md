# GWASTutorial 第二轮知识修订报告

**2026-12-21** · [复查报告](knowledge-review.md) · [第一轮修改表](knowledge-corrections.md) · [原始审计](knowledge-audit.md)

本轮以只读复查结束时的工作区为基线，包含上一轮尚未提交的内容。共改动 **55 个文件**，其中 42 份 Markdown、5 份 Notebook、4 个 Python 文件、4 个 Shell 文件。另新增本报告。原来的 3 份报告均保留。没有重写归档 GWAS、原始表型、基因型和历史日志，没有发布站点。

**原复查的两项失败均已通过对应回归测试。** SMR 对冲突输入的选择不再依赖行序，站点链接在项目子路径下可以到达预期页面。四项部分通过和三项新增问题均已修订。PRS 和 MR 已从静态检查推进到合成数据实跑，尚未用原研究数据复现效应估计或预测性能。

## 逐项修改与验证

| 复查项 | 原问题 | 本轮实际修改 | 验证及边界 |
|---|---|---|---|
| A58 | ESI 字典覆盖后才计数，可能保留冲突 rsID | 全表统计 rsID，面板候选键重复即作废。分别报告 ESI 重复 ID、重复匹配键和 BIM 重复键，保持 BIM 行序。 | 三行反例的 6 种排列加入一条正常对照后，均只保留 rs3。另一条冲突即使在面板外也排除。旧多等位样例仍保留 2 条，A03 的 10 行筛选仍只保留 1 条。未运行真实 SMR。 |
| B02 | 跨章正文链接在站点中越过项目目录 | 保留源码目录链接。导出时改为同级 .md，保留锚点，检查器可拒绝未转换的路径。第 07 章另将尚未生成的输出文件链接改为生成该文件的章节。 | 复查所列 22 处、另外 21 处同类链接及第 07 章的 1 处共 44 处。两版生成 HTML 均逐个解析至 `/GWASTutorial/` 内的预期目标。另核对第 19 章锚点和第 29 章 SMR 源码链接，未在线访问部署版本。 |
| R01 | chain 非对称间隙、负链偏移和 ±1 bp 容差影响归属 | 按 [UCSC chain 定义](https://genome.ucsc.edu/goldenPath/help/chain.html) 分别推进 t 和 q，负链使用 qSize−1−位置。要求精确匹配每个比对块，列出全部匹配链，删除仅凭 hg38 链头跨度重复推定归属的段落。 | 零基 t=5、6、7、8 对应空、空、16、17，负链首碱基为 89。相邻 1 bp 不匹配，间隙不归属。旧的连续两条失败原因解析仍通过。范围为 Python 报告逻辑。 |
| R02 | 08、09、12 章不符合本地入口检查 | 08 指向 0_munge.sh，09 指向 0_format.sh，正文按顺序调用现有脚本。12 恢复 Sample script，给出从基因型导出到 SuSiE 拟合的命令。 | 临时副本完成 deploy.sh 预览前步骤。交叉链接、知识图谱提取、章节检查均通过。未执行外部 LDSC 和 MAGMA 分析。 |
| R03 | 染色体选择示例无输出动作 | 增加 `--make-bed --out data_selected`，保留原数据。 | PLINK 1.9 小样本运行退出 0，生成三件套并用 PLINK 2 读取。 |
| A27 | 研究端重复位置或重复 ID 可进入 SHAPEIT2 | 两端位置均需唯一，研究 ID 不得缺失或重复，等位基因对必须匹配。逐行记录首个排除原因，说明 Eagle2 与 SHAPEIT2 的实际输入差异。 | 6 行 BIM 中剔除 2 个重复位置、2 个重复 ID 和 1 个参考端多记录位置。仅保留有效对照，拒绝清单 5 行。未实跑 SHAPEIT2。 |
| A39 | 仍称剪枝后的 SNP 相互独立 | 04、05 章统一为 LD-pruned，保留局部相关阈值与缺失配对说明。 | 检查相关正文和输出清单，去除复查指出的四处绝对化说法。 |
| A54 | PLINK 2 示例误写 `--frq` | 改为 `--freq`。 | 本机运行退出 0，.afreq 表头含 ALT_FREQS，微型示例首位点为 0.5。 |
| A13 | 两套 PRS 输入、交集和实际拟合类型缺乏运行验证 | 核对 PRSlink 0.0.1 发行包时发现浮点表型会进入连续性状分支。两份 Notebook 都改为整数 0/1。检查 IID 唯一性、每步交集、缺失与病例数，断言每个阈值的 TYPE、N 和 N_CASE。补充旧版 profile 的同面板生成命令。 | Python 3.10.20、pandas 2.3.3、PRSlink 0.0.1，使用相同的合成权重生成 PLINK 2 .sscore 与 PLINK 1.9 .profile，执行两套分析和作图。各 7 个阈值均为 B、498 人、199 例。历史 200/502 对应另一个样本集。 |
| A21 | MR 结局含坐标 ID 时直接停止 | 增加 `BBJ_RSID_MAP` 的字段、参考导出方法和 R 匹配函数。按染色体、位置及无序 SNV 对查找唯一 ID，保留 BBJ 效应方向，剔除冲突，输出流失计数。纯 rsID 输入也排除重复项。 | 合成映射 7 行保留 3 行，另测纯 rsID 重复。协调 4 个位点时剔除 1 个中频回文位点，交换等位基因的示例 β 由 0.03 变为 −0.03，频率由 0.7 变为 0.3。真实映射须按参考版本另备。 |
| A20 | 方向检验缺少可核查的患病率敏感性输出 | 接受逗号分隔的外部患病率，逐个计算两侧相关，验证 N、频率与 P 值，输出带 K 的结果表。不给真实患病率设置默认值。 | 直接加载 [TwoSampleMR](https://github.com/MRCIEU/TwoSampleMR/blob/master/R/steiger.R) 0.7.15 源码相关函数及 psych 2.6.9。合成 K=0.05、0.10、0.15 均得有限 P，K=1.2 被拦截。未执行远程 clumping 或真实 BBJ/KoGES 推断。 |
| A09 | 重跑时近似 PCA 种子不一致 | 脚本与教程固定 seed=12345，记录两线程及版本要求。 | PLINK 2.0.0-b.1.4 M1 连续两次投影文件 SHA-256 一致。新关联 1,128,732 行无错误，62 个变异 P < 5 × 10⁻⁸。`2:55620927:G:A` 的 P=2.0471 × 10⁻¹⁵。 |
| A02 | 归档 Z 与重算 β/SE 微差的归因不严谨 | 说明 [PLINK Z_STAT](https://www.cog-genomics.org/plink/2.0/formats) 的 Wald 含义、舍入影响与其他检验的区别。 | 仅更正文案。原有 379 行归档示例及等位基因方向保持不变。 |
| A29 | 2 个 BIM 位点缺少 A1 | 第 32 章 Step 2 列出并排除缺失等位基因的标记，生成 step2_missing_alleles.txt，不修改 BIM。 | 实际提取得到 `8:20484552:T:C` 和 `14:41619208:A:G`。未安装 REGENIE，未验证完整模型输出。 |

## 验证说明

- 新增的离线测试可在仓库根目录执行 `python -m unittest discover -s tests`。四组测试覆盖 SMR 行序、chain 间隙与负链、双侧位点唯一性、链接导出与锚点保留。全部通过。
- 先在隔离副本中重建 docs，再用 Zensical 0.0.31 和 0.1.3 分别构建，按正文实际 href 核对生成页。链接检查仅针对本轮涉及的目标。没有执行 GitHub Pages 部署。
- 逐个检查 55 个文件末尾的 Correction 与日期。Shell 语法、Python 解析、MR 的 18 个 R 代码单元解析、Notebook 与站点副本检查、Git 空白检查通过。测试环境的 PRSlink 对 pandas 的空表拼接给出未来兼容性提示，连续绘图出现图窗数量提示，未中断评估。
- 表中 PRS、MR 的合成测试仅用于验证实现。未使用它们替代原队列分析。实际 MR 必须核实组装、正链、每位点样本量、病例比例及患病率来源，保留各步剔除记录。

## 文件清单

同组文件在一行列出。源码中保留章节目录链接，站点页使用同级 Markdown 链接。仅更新导航记录的源码也纳入清单。

| 编号 | 本轮改动文件 | 内容 |
|---|---|---|
| A39、B02 | [`04_Data_QC/README.md`](../../04_Data_QC/README.md)<br>[`docs/04_Data_QC.md`](../../docs/04_Data_QC.md) | QC 剪枝措辞、站点链接 |
| A39、A09、B02 | [`05_PCA/README.md`](../../05_PCA/README.md)<br>[`docs/05_PCA.md`](../../docs/05_PCA.md)<br>[`05_PCA/run_pca.sh`](../../05_PCA/run_pca.sh) | PCA 措辞、固定种子、站点链接 |
| B02 | [`06_Association_tests/README.md`](../../06_Association_tests/README.md)<br>[`docs/06_Association_tests.md`](../../docs/06_Association_tests.md)<br>[`07_Annotation/README.md`](../../07_Annotation/README.md)<br>[`docs/07_Annotation.md`](../../docs/07_Annotation.md) | 关联与注释章节导航，移除对生成文件的直接链接 |
| R02 | [`08_LDSC/README.md`](../../08_LDSC/README.md)<br>[`docs/08_LDSC.md`](../../docs/08_LDSC.md) | LDSC 入口和命令顺序 |
| R02、B02 | [`09_Gene_based_analysis/README.md`](../../09_Gene_based_analysis/README.md)<br>[`docs/09_Gene_based_analysis.md`](../../docs/09_Gene_based_analysis.md) | MAGMA 入口和导航 |
| A13、B02 | [`10_PRS/README.md`](../../10_PRS/README.md)<br>[`docs/10_PRS.md`](../../docs/10_PRS.md) | PRS 环境、模型类型、流程及导航 |
| A13 | [`10_PRS/prs_tutorial.ipynb`](../../10_PRS/prs_tutorial.ipynb)<br>[`docs/prs_tutorial.ipynb`](../../docs/prs_tutorial.ipynb)<br>[`docs/prs_tutorial.md`](../../docs/prs_tutorial.md) | 主流程评分、表型、样本审计和结果校验 |
| A13 | [`docs/prs_evaluation.ipynb`](../../docs/prs_evaluation.ipynb)<br>[`docs/prs_legacy_example.md`](../../docs/prs_legacy_example.md) | 旧格式生成、评估与同口径验证 |
| B02 | [`11_meta_analysis/README.md`](../../11_meta_analysis/README.md)<br>[`docs/11_meta_analysis.md`](../../docs/11_meta_analysis.md)<br>[`14_gcta_greml/README.md`](../../14_gcta_greml/README.md)<br>[`docs/14_gcta_greml.md`](../../docs/14_gcta_greml.md)<br>[`25_singlecell/README.md`](../../25_singlecell/README.md)<br>[`docs/25_singlecell.md`](../../docs/25_singlecell.md)<br>[`29_postgwas/README.md`](../../29_postgwas/README.md)<br>[`docs/29_postgwas.md`](../../docs/29_postgwas.md) | Meta 分析、GREML、单细胞及后续分析导航 |
| A02、R02 | [`12_fine_mapping/README.md`](../../12_fine_mapping/README.md)<br>[`docs/12_fine_mapping.md`](../../docs/12_fine_mapping.md) | Wald 说明与可执行例子 |
| A20、A21 | [`16_mendelian_randomization/README.md`](../../16_mendelian_randomization/README.md)<br>[`docs/16_mendelian_randomization.md`](../../docs/16_mendelian_randomization.md)<br>[`16_mendelian_randomization/TwoSampleMR.ipynb`](../../16_mendelian_randomization/TwoSampleMR.ipynb)<br>[`docs/TwoSampleMR.ipynb`](../../docs/TwoSampleMR.ipynb)<br>[`docs/TwoSampleMR.md`](../../docs/TwoSampleMR.md) | MR 教程、Notebook 与导出页中的映射和敏感性分析 |
| A27、B02 | [`30_phasing/Phasing.md`](../../30_phasing/Phasing.md)<br>[`docs/Phasing.md`](../../docs/Phasing.md)<br>[`30_phasing/README.md`](../../30_phasing/README.md)<br>[`30_phasing/phasing_shapeit2.sh`](../../30_phasing/phasing_shapeit2.sh) | 分型交集、排除清单、正文及导航 |
| A29 | [`32_whole_genome_regression/README.md`](../../32_whole_genome_regression/README.md)<br>[`docs/32_whole_genome_regression.md`](../../docs/32_whole_genome_regression.md)<br>[`32_whole_genome_regression/run_step2.sh`](../../32_whole_genome_regression/run_step2.sh) | 第二步等位基因缺失处理 |
| A54 | [`36_alleles/README.md`](../../36_alleles/README.md)<br>[`docs/36_alleles.md`](../../docs/36_alleles.md) | PLINK 2 频率命令 |
| R01 | [`37_liftover/liftover_from_bim.py`](../../37_liftover/liftover_from_bim.py) | 按比对块精确匹配，纠正间隙及负链换算 |
| B02 | [`37_liftover/README.md`](../../37_liftover/README.md)<br>[`docs/37_liftover.md`](../../docs/37_liftover.md)<br>[`89_programming/README.md`](../../89_programming/README.md)<br>[`docs/89_programming.md`](../../docs/89_programming.md) | 坐标转换及编程页导航 |
| A58 | [`45_functional_interpretation/SMR.md`](../../45_functional_interpretation/SMR.md)<br>[`45_functional_interpretation/smr_inputs.py`](../../45_functional_interpretation/smr_inputs.py) | SMR 全 ESI 冲突检查及说明 |
| R03 | [`57_chrX/README.md`](../../57_chrX/README.md) | 染色体子集保存命令 |
| B02 | [`.development/scripts/check_crosslinks.py`](../../.development/scripts/check_crosslinks.py)<br>[`deploy.sh`](../../deploy.sh) | 导出转换和路径检查 |
| A58、R01、A27、B02 | [`tests/test_review.py`](../../tests/test_review.py) | 四组离线回归测试 |

## Correction

2026-12-21 · 第二轮修订及验证记录。更早的审计、修改与复查报告按当时状态保存。
