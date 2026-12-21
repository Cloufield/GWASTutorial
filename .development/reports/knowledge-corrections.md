# GWASTutorial 知识审计修改报告

**2026-12-21 · 基准 `b8d36bf` · [原始审计报告](knowledge-audit.md)**

原审计的 **70 项**均已修改，另修复 2 项站点构建与导航问题。下表按原编号排列，点击编号可回到原问题、证据及当时的行号。文件列列出主文件，文末的[文件清单](#files)逐一列出源码、站点副本和新增文件。

| 范围 | 本次处理 |
|---|---|
| 审计项 | P0 共 3 项，P1 共 33 项，P2 共 29 项，P3 共 5 项。B01、B02 单列，不计入 70 项。 |
| 变更规模 | 136 个实际文件路径，含 99 份 Markdown、10 份 Notebook、23 份脚本或配置及 4 份数据或图片。报告自身和改名前的旧路径不重复计数。 |
| 修订标识 | 教材和导出页末尾为 `## Correction`，Notebook 最后一格为 Markdown，脚本和 METAL 配置末尾为注释。每条含日期及对应编号。 |
| 数据格式例外 | VCF 日期在 ##Correction 元数据行。PNG 写入 Correction 元数据。TSV 与 snplist 直接供程序读取，日期和编号写在同目录 README 末尾及本表中，避免额外记录。 |
| 版本与历史 | 原始审计、归档 GWAS 压缩文件、原表型及历史日志保留。撤下输入已变化的旧 Notebook 输出与导出页图表，原有历史图片文件保留。未对旧图简单换标签。 |
| PRS 文件名 | 理论页保留 `docs/PRS_evaluation.md`。旧示例从 `docs/prs_evaluation.md` 改为 `docs/prs_legacy_example.md`，解决大小写不敏感文件系统上的冲突。旧 Notebook 仍用原名。 |

## 复算结果与限制

| 检查 | 结果 | 如何解读 |
|---|---|---|
| 首位点与 HWE | 504 人中 502 有效，Python 精确检验 P = 4.86444459 × 10⁻⁶¹ | 与 PLINK 表的 4.864 × 10⁻⁶¹ 一致。 |
| 04 → 05 → 06 | QC 后 500 人，本次 KING 名单仍有 500 人。B1 非缺失 502 人，交集为 248 例、250 对照。 | --keep 在本次运行没有再排除样本。PCA 仅在拟合时加 MAF ≥ 0.05，关联使用 MAF ≥ 0.01。 |
| B1 全量重跑 | PLINK 2.0.0-b.1.4 M1 的 1,128,732 个检验均未报错，62 个变异 P < 5 × 10⁻⁸。原归档同样行数，220,793 行失败。 | 版本、PC 与拟合选项同时改变，无法把差异归因于单一因素。62 是变异数，不能当成独立信号数。 |
| 因果位点 | 新运行的 `2:55620927:G:A` 得到 P = 2.04877 × 10⁻¹⁵。`8:97094292:C:T` 在原面板中 MAF 约 0.002，未进入本次检验。 | 五个模拟位点中四个被检验。区分过滤、拟合失败和无显著性。 |
| 12 精细定位 | **使用随仓库分发的历史压缩表**。414 行旧表存在 177 行符号冲突。新表 379 行，冲突 0，均与 BIM 及计数列同序同向。 | 使用 PLINK 1.9 导出 504 人计数基因型，均值填补后求有符号相关。历史归档缺少该模拟因果信号的有效检验，PIP 应按候选集合解释。 |
| SuSiE-RSS | susieR 0.14.2 在 N=495 的拟合中最高 PIP 约 0.3252。改为 488 和 496 后，最大绝对变化约 0.000260 和 0.0000366。 | 三次收敛。N 的敏感性检查不解决二元性状近似、参考 LD 和研究样本不完全一致的问题。 |
| SMR 与 HEIDI | 10 条边界样例产生 1 条候选、3 条无效 SMR、3 条无效 HEIDI、1 条异质性、2 条未显著。多等位测试仅保留 2 个唯一匹配。 | 在本地验证了输入及分类逻辑。没有下载外部 mQTL 数据或运行完整 SMR。 |
| PRS | 对 QC 面板使用合成权重，7 个阈值各输出 500 行，确认 `#IID` 和 `SCORE1_AVG`。 | 未以真实 BBJ 权重运行 PRSlink。199/498 和 200/502 来自两次历史演示，不能当作重算后性能。 |
| 其他数值 | TPED 手算 HG00403 为 180,222/217,363 个纯合调用，F = 0.016979。Python 与 R 同读原表，均为 99,996 个有效 P、2 个无效、0 个全基因组显著。 | 另实跑两种语言的赢家诅咒校正、R 易感性变换与 100,000 行注释输入提取。 |
| 格式与边界 | DS = 0.25 读回对应 REF 剂量 1.75。BED [100,101) 只取 POS=101。拆分去重保留 C、G 两个 ALT。连续两条未映射原因正确。 | 使用 PLINK、bcftools 及小型输入。SHAPEIT 只测 legend 交集，liftOver 只测结果解析。 |
| 未做端到端验证 | 未实跑 GCTA、ANNOVAR、VEP、METAL、TwoSampleMR、SHAPEIT2、REGENIE、完整 SMR、真实 PRS 性能评估和集群任务。 | 代码、公式或文献复核不能替代在目标软件、数据及版本上的运行。没有为这些部分填写新结果。 |
| 发布前检查 | 变更的 Shell 脚本通过 bash -n，Python 脚本可解析，MR 的 18 个 R 单元导出为 R。镜像内容比对、Git 空白检查及 Zensical 干净构建通过。 | 在隔离副本中构建，0 个站点检查问题。没有发布网站。 |

## 逐项修改

| 原编号 | 原问题 | 本次实际修改 | 主文件 | 验证范围 |
|---|---|---|---|---|
| [A01](knowledge-audit.md#a01) · P0 | 基因型 BED 的四种二位编码有三种写错 | 按 BIM 顺序解释 00、01、10、11，首位点 GG 4、GA 407、AA 91、缺失 2。 | [`03_Data_formats/README.md`](../../03_Data_formats/README.md)<br>[`04_Data_QC/README.md`](../../04_Data_QC/README.md) | BED 解码与 HWE 表互证 |
| [A02](knowledge-audit.md#a02) · P0 | 精细定位的预存效应方向不自洽 | 按 BIM A1 对齐 Z、log OR、OR、EAF。重建统计表和位点清单，保留原始压缩文件。 | [`12_fine_mapping/README.md`](../../12_fine_mapping/README.md)<br>[`12_fine_mapping/calculate_ldr.sh`](../../12_fine_mapping/calculate_ldr.sh)<br>[`12_fine_mapping/finemapping_susie.ipynb`](../../12_fine_mapping/finemapping_susie.ipynb)<br>[`12_fine_mapping/prepare_locus.py`](../../12_fine_mapping/prepare_locus.py)<br>[`12_fine_mapping/run_susie.R`](../../12_fine_mapping/run_susie.R)<br>[`12_fine_mapping/sig_locus.tsv`](../../12_fine_mapping/sig_locus.tsv)<br>[`12_fine_mapping/sig_locus.snplist`](../../12_fine_mapping/sig_locus.snplist) | 379 行方向、顺序通过 |
| [A03](knowledge-audit.md#a03) · P0 | 缺失的 HEIDI 或 SMR 结果会被计作命中 | 按列名读取两个 P 值，限定有限且在 0–1 内。按全部探针行校正，另存缺失、异质性和未显著组。 | [`45_functional_interpretation/SMR.md`](../../45_functional_interpretation/SMR.md)<br>[`45_functional_interpretation/run_smr.sh`](../../45_functional_interpretation/run_smr.sh)<br>[`45_functional_interpretation/smr_inputs.py`](../../45_functional_interpretation/smr_inputs.py) | 合成筛选 |
| [A04](knowledge-audit.md#a04) · P1 | 模拟的基因型前缀与随附文件不一致 | 用 .missing 面板和固定种子 12345 另存 simulated_B1，保留旧 B1，说明模拟输入和 250/254 设定。 | [`01_Dataset/README.md`](../../01_Dataset/README.md)<br>[`01_Dataset/simulate.sh`](../../01_Dataset/simulate.sh) | 面板与因果 ID 检查，未跑 GCTA |
| [A05](knowledge-audit.md#a05) · P1 | HWE 代码块复制后无法运行 | 重排函数、入口和计数缩进，拒绝负值和空样本，给出可执行示例。 | [`04_Data_QC/README.md`](../../04_Data_QC/README.md) | Python 实跑 |
| [A06](knowledge-audit.md#a06) · P1 | 无亲缘样本的限制没有传递到关联步骤 | 投影后重新传入 KING 白名单。小面板 PCA 拟合 MAF 提至 0.05，避免低频位点阻断执行。 | [`05_PCA/README.md`](../../05_PCA/README.md)<br>[`05_PCA/run_pca.sh`](../../05_PCA/run_pca.sh)<br>[`06_Association_tests/README.md`](../../06_Association_tests/README.md)<br>[`06_Association_tests/run_association_test.sh`](../../06_Association_tests/run_association_test.sh) | QC、PCA、关联全量 |
| [A07](knowledge-audit.md#a07) · P1 | 二项逻辑回归误加线性残差 | 改用 Bernoulli 条件分布，写明截距、条件方差与每增加一份等位基因的 OR。 | [`06_Association_tests/README.md`](../../06_Association_tests/README.md) | 公式复核 |
| [A08](knowledge-audit.md#a08) · P1 | 示例漏掉第一主成分 | 按表头选 PC1_AVG 至 PC5_AVG，删除偏移的数字列选择，GREML 同步。 | [`06_Association_tests/README.md`](../../06_Association_tests/README.md)<br>[`06_Association_tests/run_association_test.sh`](../../06_Association_tests/run_association_test.sh)<br>[`14_gcta_greml/3_gcta_reml.sh`](../../14_gcta_greml/3_gcta_reml.sh)<br>[`14_gcta_greml/README.md`](../../14_gcta_greml/README.md) | 关联和协变量提取 |
| [A09](knowledge-audit.md#a09) · P1 | 大批拟合失败需要在解释关联结果前报告 | 移除旧残差化及单精度开关，保留 A1_FREQ，按 ERRCODE 计数。标出归档失败率和缺失的模拟因果位点。 | [`06_Association_tests/README.md`](../../06_Association_tests/README.md)<br>[`06_Association_tests/run_association_test.sh`](../../06_Association_tests/run_association_test.sh)<br>[`12_fine_mapping/README.md`](../../12_fine_mapping/README.md)<br>[`12_fine_mapping/finemapping_susie.ipynb`](../../12_fine_mapping/finemapping_susie.ipynb) | 两次结果分别计数 |
| [A10](knowledge-audit.md#a10) · P1 | VEP 的默认输入并未提交 | 增加与示例首行相符的 GRCh37 VCF，移除对缺失输出文件的依赖。 使用仓库实际提供的三个脚本。 | [`07_Annotation/README.md`](../../07_Annotation/README.md)<br>[`07_Annotation/vep_sample.vcf`](../../07_Annotation/vep_sample.vcf) | bcftools 解析，未跑 VEP |
| [A11](knowledge-audit.md#a11) · P1 | 评分阈值在表和图中错标十倍 | 主流程从 range_list 读取并断言标签，旧流程使用 0.001，撤下错标的旧表和图。 | [`10_PRS/prs_tutorial.ipynb`](../../10_PRS/prs_tutorial.ipynb)<br>[`docs/prs_evaluation.ipynb`](../../docs/prs_evaluation.ipynb) | 7 个阈值合成权重实跑 |
| [A12](knowledge-audit.md#a12) · P1 | 易感性尺度的患病率与模拟设定不符 | 采用模拟 K=0.4，先过滤 1/2 编码再转 0/1，在完整样本重计病例比例。 | [`10_PRS/README.md`](../../10_PRS/README.md)<br>[`10_PRS/prs_tutorial.ipynb`](../../10_PRS/prs_tutorial.ipynb)<br>[`docs/prs_evaluation.ipynb`](../../docs/prs_evaluation.ipynb) | 模拟记录复核，未重算 PRS |
| [A13](knowledge-audit.md#a13) · P1 | 两套 PRS 评估流程的输入和分母不同 | 区分 .sscore 与 .profile、评分分母及 199/498 与 200/502。旧页独立命名，修复导出路径，PRS 的 PCA 也过滤低频位点。 新脚本入口为 extract.sh 和 clumping.sh。 | [`10_PRS/README.md`](../../10_PRS/README.md)<br>[`10_PRS/clumping.sh`](../../10_PRS/clumping.sh)<br>[`10_PRS/prs_tutorial.ipynb`](../../10_PRS/prs_tutorial.ipynb)<br>[`docs/prs_evaluation.ipynb`](../../docs/prs_evaluation.ipynb)<br>[`convert_notebook_to_md.py`](../../convert_notebook_to_md.py) | 两页独立导出 |
| [A14](knowledge-audit.md#a14) · P1 | 同一批样本的多阈值表不能直接作为泛化性能 | 阐明模拟与权重可能重叠、样本内多阈值比较的局限，给出独立验证、嵌套重采样与校准建议。 | [`10_PRS/README.md`](../../10_PRS/README.md)<br>[`10_PRS/prs_tutorial.ipynb`](../../10_PRS/prs_tutorial.ipynb)<br>[`docs/prs_evaluation.ipynb`](../../docs/prs_evaluation.ipynb) | 方法复核 |
| [A15](knowledge-audit.md#a15) · P1 | METAL 示例无法按说明复现 IVW | 改为调用 metal.txt，在 PROCESS 前指定 SCHEME STDERR，列出单位、方向、独立性和标准误前提。 | [`11_meta_analysis/GlucoseExample/metal.txt`](../../11_meta_analysis/GlucoseExample/metal.txt)<br>[`11_meta_analysis/README.md`](../../11_meta_analysis/README.md) | 三份表头检查，未跑 METAL |
| [A16](knowledge-audit.md#a16) · P1 | 教程、存档表、Notebook 使用了不同的精细定位输入 | 固定 chr2 中心 55,513,738、开区间 ±500 kb。统一脚本和 Notebook，导出计数基因型、均值填补后计算有符号 LD，r² 仅供展示。 | [`12_fine_mapping/README.md`](../../12_fine_mapping/README.md)<br>[`12_fine_mapping/calculate_ldr.sh`](../../12_fine_mapping/calculate_ldr.sh)<br>[`12_fine_mapping/finemapping_susie.ipynb`](../../12_fine_mapping/finemapping_susie.ipynb)<br>[`12_fine_mapping/prepare_locus.py`](../../12_fine_mapping/prepare_locus.py)<br>[`12_fine_mapping/run_susie.R`](../../12_fine_mapping/run_susie.R)<br>[`12_fine_mapping/sig_locus.tsv`](../../12_fine_mapping/sig_locus.tsv)<br>[`12_fine_mapping/sig_locus.snplist`](../../12_fine_mapping/sig_locus.snplist) | PLINK 与 R 实跑 |
| [A17](knowledge-audit.md#a17) · P1 | SuSiE-RSS 的硬编码样本量超过所有有效位点 | 用 N 中位数 495 近似，对 488、496 重拟合，检查收敛与 PIP 变化并说明模型及 LD 局限。 | [`12_fine_mapping/README.md`](../../12_fine_mapping/README.md)<br>[`12_fine_mapping/finemapping_susie.ipynb`](../../12_fine_mapping/finemapping_susie.ipynb)<br>[`12_fine_mapping/run_susie.R`](../../12_fine_mapping/run_susie.R) | 三次拟合 |
| [A18](knowledge-audit.md#a18) · P1 | 随附 GREML 日志与当前教程不对应 | 表型保留有效病例对照，按列名导出无表头协变量。区分旧日志 K=0.4 与当前 K=0.5，使用独立前缀并更新入口。 分离 GRM、协变量和 REML 输出，避免覆盖历史文件。 | [`14_gcta_greml/2_gcta_grm.sh`](../../14_gcta_greml/2_gcta_grm.sh)<br>[`14_gcta_greml/3_gcta_reml.sh`](../../14_gcta_greml/3_gcta_reml.sh)<br>[`14_gcta_greml/README.md`](../../14_gcta_greml/README.md) | 检查 ID 交集，未跑 REML |
| [A19](knowledge-audit.md#a19) · P1 | 校正示例包含不满足截断条件的观测 | Python 与 R 增加选入条件检查，支持 Python 标量 SE 广播，修正曲线范围、SE 和模拟 P 值。 | [`15_winners_curse/README.md`](../../15_winners_curse/README.md)<br>[`15_winners_curse/py_wc_correction.ipynb`](../../15_winners_curse/py_wc_correction.ipynb) | 两种语言实跑 |
| [A20](knowledge-audit.md#a20) · P1 | Steiger 方向检验的输入与输出不闭合 | 统一暴露 N=72282、结局 N 与 AF_Allele2，构造两侧相关，缺少有效 P 时停止并撤下旧方向判定。 | [`16_mendelian_randomization/README.md`](../../16_mendelian_randomization/README.md)<br>[`16_mendelian_randomization/TwoSampleMR.ipynb`](../../16_mendelian_randomization/TwoSampleMR.ipynb) | R 语法，未跑 MR |
| [A21](knowledge-audit.md#a21) · P1 | 暴露和结局的变异标识、链方向与患病率缺少核验 | 检查 rsID 唯一性与重叠，action=2 输出回文和排除信息，要求外部 K 与敏感性分析。 记录并排除歧义暴露 ID，更新下载入口和包版本打印。 | [`16_mendelian_randomization/README.md`](../../16_mendelian_randomization/README.md)<br>[`16_mendelian_randomization/TwoSampleMR.ipynb`](../../16_mendelian_randomization/TwoSampleMR.ipynb) | R 语法，未取得外部汇总表 |
| [A22](knowledge-audit.md#a22) · P1 | 单因果模型与多信号模型的输入混在一起 | 区分边际和多信号输入，列出 type、SE²、sdY、MAF、样本量、先验及有符号 LD 条件。 | [`17_colocalization/README.md`](../../17_colocalization/README.md) | 模型复核 |
| [A23](knowledge-audit.md#a23) · P1 | 条件分析的剂量方向和样本拼接说明有误 | 依导出列名核对 REF 剂量，说明翻转条件，按唯一双 ID 对齐并比较同一完整样本。 | [`18_Conditioning_analysis/README.md`](../../18_Conditioning_analysis/README.md) | 接口复核 |
| [A24](knowledge-audit.md#a24) · P1 | D′ 被解释为发生重组的单倍型比例 | 分正负 D 给出正分母和 D′ 的含义，区分重组比例与相关平方。 | [`19_ld/README.md`](../../19_ld/README.md) | 公式复核 |
| [A25](knowledge-audit.md#a25) · P1 | 秩逆正态变换和残差法被写成无条件保证 | 补充双侧投影、自由度、并列秩、药物与选择偏倚，说明变换后仍需校准。 | [`26_normalization/README.md`](../../26_normalization/README.md) | 方法复核 |
| [A26](knowledge-audit.md#a26) · P1 | 亲缘系数公式多了一倍 | 改为 Z1/4+Z2/2，区分两倍亲缘系数和 GRM，以亲子关系核算。 | [`28_relatedness/README.md`](../../28_relatedness/README.md) | 与第 04 章交叉核对 |
| [A27](knowledge-audit.md#a27) · P1 | SHAPEIT2 所需的位点清单未随仓库发布 | 从 GRCh37 legend 按坐标和等位基因对取唯一交集，检查表头、缺文件与空结果，明确比较范围。 | [`30_phasing/Phasing.md`](../../30_phasing/Phasing.md)<br>[`30_phasing/README.md`](../../30_phasing/README.md)<br>[`30_phasing/phasing_shapeit2.sh`](../../30_phasing/phasing_shapeit2.sh) | 小型 legend，未跑 SHAPEIT |
| [A28](knowledge-audit.md#a28) · P1 | VCF 剂量导入语法错误 | 改为 --vcf imputed.vcf.gz dosage=DS，区分 FORMAT/DS 剂量与 GT 硬调用。 | [`31_imputation/Imputation.md`](../../31_imputation/Imputation.md) | PLINK 2 剂量回读 |
| [A29](knowledge-audit.md#a29) · P1 | REGENIE 把本数据的 ALT 指作 REF | 删除 --ref-first，按本数据 BIM A2 作为参考，协变量另存副本，保留共享表头。 | [`32_whole_genome_regression/README.md`](../../32_whole_genome_regression/README.md)<br>[`32_whole_genome_regression/Visualization_regenie.ipynb`](../../32_whole_genome_regression/Visualization_regenie.ipynb)<br>[`32_whole_genome_regression/run_step1.sh`](../../32_whole_genome_regression/run_step1.sh)<br>[`32_whole_genome_regression/run_step2.sh`](../../32_whole_genome_regression/run_step2.sh) | BIM 全量核对，未跑 REGENIE |
| [A30](knowledge-audit.md#a30) · P1 | 混合模型的方差尺度与设计矩阵不相容 | 统一 M 个标记、A=WWᵀ/M 与每标记方差 σ²g/M，分开固定协变量、待测剂量和背景标记。 | [`14_gcta_greml/README.md`](../../14_gcta_greml/README.md)<br>[`32_whole_genome_regression/README.md`](../../32_whole_genome_regression/README.md)<br>[`33_linear_mixed_model/README.md`](../../33_linear_mixed_model/README.md) | 矩阵维度复核 |
| [A31](knowledge-audit.md#a31) · P1 | 带协变量的得分检验少了投影项 | 给出加权残差化基因型和有效信息，说明零方差及混合模型方差修正。 | [`35_saddlepoint_approximation/README.md`](../../35_saddlepoint_approximation/README.md) | 公式复核 |
| [A32](knowledge-audit.md#a32) · P1 | liftOver 未映射原因与记录错位，另一路又重复计数 | 缓存原因并绑定下一条 BED 后清空，Shell 只计数据行，历史示例撤去未核实的删除原因。 路径改为脚本相对路径或环境变量，按唯一 ID 匹配，无法确认时停止。 | [`37_liftover/EXAMPLES.md`](../../37_liftover/EXAMPLES.md)<br>[`37_liftover/liftover_chr1_example.sh`](../../37_liftover/liftover_chr1_example.sh)<br>[`37_liftover/liftover_from_bim.py`](../../37_liftover/liftover_from_bim.py) | 连续失败样例 |
| [A33](knowledge-audit.md#a33) · P1 | 高次离散基因型项会产生精确共线性 | 给出 g³=3g²−2g，说明主效应和交互编码、设计秩及核矩阵对角项。 | [`43_nonlinear_gwas/README.md`](../../43_nonlinear_gwas/README.md) | 枚举 0、1、2 |
| [A34](knowledge-audit.md#a34) · P1 | 手算杂合度时混用 PED 与 TPED | 使用 TPED 第 2、5、6 列，验证 ID 和非缺失，移除本机绝对路径，清理过期输出。 | [`50_step_by_step/step_by_step.ipynb`](../../50_step_by_step/step_by_step.ipynb) | HG00403 与 PLINK 一致 |
| [A35](knowledge-audit.md#a35) · P1 | 将对照风险低于 10% 当成 OR 近似 RR 的充分条件 | 给出换算及 5% 对 30% 反例，说明病例抽样比例限制。 | [`55_measure_of_effect/README.md`](../../55_measure_of_effect/README.md) | RR 6，OR 约 8.14 |
| [A36](knowledge-audit.md#a36) · P1 | 从 BED 严格掩码转到 PLINK 区间缺少边界转换 | 转换为起点加一、终点不变的四列集合，拒绝坏区间，每次重建清单并去掉集合控制行。 | [`95_Assignment/04_extract_strict_mask.sh`](../../95_Assignment/04_extract_strict_mask.sh)<br>[`95_Assignment/README.md`](../../95_Assignment/README.md) | 单碱基 PLINK 测试 |
| [A37](knowledge-audit.md#a37) · P2 | 测序覆盖和孟德尔性状的描述过于绝对 | 改写 WGS、WES 可检出范围、外显率、遗传结构、环境与频率。 | [`00_Introduction/README.md`](../../00_Introduction/README.md) | 概念复核 |
| [A38](knowledge-audit.md#a38) · P2 | 下载命令可能在写完前解压 | 引用含 & 的完整 URL，切换脚本目录，下载失败即停止。 | [`01_Dataset/download_sampledata.sh`](../../01_Dataset/download_sampledata.sh) | Shell 语法 |
| [A39](knowledge-audit.md#a39) · P2 | LD 剪枝及热图需交代默认筛选 | 限定局部 r² 剪枝含义，列出默认窗口和阈值，解释 45 对中 24 对未报告，补方阵方法。 | [`04_Data_QC/README.md`](../../04_Data_QC/README.md) | 归档图数据复核 |
| [A40](knowledge-audit.md#a40) · P2 | 把祖源离群样本一概排除 | 先排查批次和亲缘，预设目标人群、排除依据，报告人数并比较分层和联合模型。 | [`05_PCA/README.md`](../../05_PCA/README.md) | 方法复核 |
| [A41](knowledge-audit.md#a41) · P2 | 跨性状回归截距少了样本重叠定义 | 定义共享人数和重叠人群表型相关，解释无重叠与共同混杂。 | [`08_LDSC/README.md`](../../08_LDSC/README.md) | 公式复核 |
| [A42](knowledge-audit.md#a42) · P2 | 染色体子集改变了竞争性通路检验的背景 | 限定染色体 3 竞争背景，补全基因组推断所需的注释、基因集和多重检验要求。 | [`09_Gene_based_analysis/README.md`](../../09_Gene_based_analysis/README.md) | 与三份脚本对读 |
| [A43](knowledge-audit.md#a43) · P2 | PRS 求和下标和弹性网范数含糊 | 求和改为 1 到 M，区分 L1 和平方 L2，说明截距和二分类损失。 | [`10_PRS/README.md`](../../10_PRS/README.md) | 公式复核 |
| [A44](knowledge-audit.md#a44) · P2 | 易感性 R² 的 R 代码混有占位文本和数学字符 | 提供合法 R 函数、输入保护和最小示例，区分线性 R² 与逻辑回归伪 R²。 | [`10_PRS/PRS_evaluation.md`](../../10_PRS/PRS_evaluation.md) | R 实跑 |
| [A45](knowledge-audit.md#a45) · P2 | 遗传方差分解隐含独立性条件 | 补 2Cov(G,E)，声明正交分解条件和 SNP 遗传力的模型依赖性。 | [`13_heritability/README.md`](../../13_heritability/README.md) | 公式复核 |
| [A46](knowledge-audit.md#a46) · P2 | 一篇方法应用论文的作者、年份与 DOI 错配 | 更正为 Shi 等 2016 年 PLoS Genetics 12(12) e1006493，替换 DOI。 | [`15_winners_curse/README.md`](../../15_winners_curse/README.md) | 书目复核 |
| [A47](knowledge-audit.md#a47) · P2 | 异质性结果缺少解释 | 解释 IVW Q=706.6579、df=27 和截距 P≈0.248 的局限，标注历史输出及稳健性检查。 | [`16_mendelian_randomization/README.md`](../../16_mendelian_randomization/README.md)<br>[`16_mendelian_randomization/TwoSampleMR.ipynb`](../../16_mendelian_randomization/TwoSampleMR.ipynb) | 归档表复核 |
| [A48](knowledge-audit.md#a48) · P2 | 把病例对照功效近似写成精确分布 | 区分样本统计量与预设频率，补组内 HWE、独立性与稀疏计数限制。 | [`20_power_analysis/README.md`](../../20_power_analysis/README.md) | 公式复核 |
| [A49](knowledge-audit.md#a49) · P2 | 亲缘引起的相关性与系数偏倚混为一谈 | 区分残差相关导致的标准误问题与混杂造成的系数偏倚。 | [`22_bias/README.md`](../../22_bias/README.md)<br>[`33_linear_mixed_model/README.md`](../../33_linear_mixed_model/README.md) | 概念复核 |
| [A50](knowledge-audit.md#a50) · P2 | 按病例状态观察到缺失不等于 MNAR | 说明按已观测病例状态差异仍可能符合 MAR，补充敏感性检查。 | [`docs/27_study_design.md`](../../docs/27_study_design.md) | 概念复核 |
| [A51](knowledge-audit.md#a51) · P2 | 把两种插补质量估计视作恒等 | 用后验方差解释 INFO，列出与 Rsq 相关的条件及有限样本差异。 | [`31_imputation/Imputation.md`](../../31_imputation/Imputation.md) | 公式复核 |
| [A52](knowledge-audit.md#a52) · P2 | REGENIE 输出表和生存分析命令不完整 | 说明 ALLELE0/1、LOG10P 与派生 P，补两步生存表型、协变量、事件、块大小与预测文件。 | [`32_whole_genome_regression/README.md`](../../32_whole_genome_regression/README.md) | 接口复核，未跑生存分析 |
| [A53](knowledge-audit.md#a53) · P2 | 罕见变异权重和 SKAT-O 选择标准需校正 | 区分逆标准差与权重平方，说明各效应方差及跨 ρ 网格最小 P 的校正。 | [`34_rare_variant/README.md`](../../34_rare_variant/README.md) | 公式复核 |
| [A54](knowledge-audit.md#a54) · P2 | 把默认等位基因顺序写成固定属性 | 更正 --freq 选项，描述保序时 A1 可高于 0.5 和双等位 MAF 算法。 | [`36_alleles/README.md`](../../36_alleles/README.md) | 接口复核 |
| [A55](knowledge-audit.md#a55) · P2 | 相邻链头无法证明区间内没有比对 | 区分链头跨度与块覆盖，撤下凭邻近链判断结构机制的结论，程序报告按位置命名。 | [`37_liftover/EXAMPLES.md`](../../37_liftover/EXAMPLES.md)<br>[`37_liftover/liftover_from_bim.py`](../../37_liftover/liftover_from_bim.py) | 链头与示例复核 |
| [A56](knowledge-audit.md#a56) · P2 | 千人基因组早期阶段标错 | 2010 年列为先导研究，2012 年列为 Phase 1，保留对应样本数。 | [`40_1000_genome_project/README.md`](../../40_1000_genome_project/README.md) | 原文复核 |
| [A57](knowledge-audit.md#a57) · P2 | dbSNP 数据库版本与参考组装混用 | 分别记录发布号、参考组装、序列、位置、等位基因以及合并 rsID。 | [`41_variant_databases/README.md`](../../41_variant_databases/README.md) | 概念复核 |
| [A58](knowledge-audit.md#a58) · P2 | 按位置覆盖 rsID 会丢失多等位信息 | 按染色体、位置和无序 SNV 等位基因对匹配，拒绝歧义重复，保留面板行序，重建派生文件并恢复频差 0.2。 | [`45_functional_interpretation/SMR.md`](../../45_functional_interpretation/SMR.md)<br>[`45_functional_interpretation/run_smr.sh`](../../45_functional_interpretation/run_smr.sh)<br>[`45_functional_interpretation/smr_inputs.py`](../../45_functional_interpretation/smr_inputs.py) | 多等位合成例 |
| [A59](knowledge-audit.md#a59) · P2 | HEIDI 结果表把未拒绝解释为确认共享机制 | 区分相容、有异质性和不可评估，说明功效、有效工具、LD 与多信号限制。 | [`45_functional_interpretation/SMR.md`](../../45_functional_interpretation/SMR.md) | 结果表复核 |
| [A60](knowledge-audit.md#a60) · P2 | 离散风险与连续 Cox 风险率缺少过渡 | 给出连续极限与区间积分关系，基线吸收截距，区分 HR 和累计风险比。 | [`55_measure_of_effect/README.md`](../../55_measure_of_effect/README.md) | 公式复核 |
| [A61](knowledge-audit.md#a61) · P2 | 推断性别命令缺少输出动作 | 先查 PAR 和 LD，先 --check-sex 后 --impute-sex --make-bed，另存 FAM。 | [`57_chrX/README.md`](../../57_chrX/README.md) | 接口复核 |
| [A62](knowledge-audit.md#a62) · P2 | PAR 图将 Y 染色体边界贴到两端 | 录入 GRCh37/38 两段 Y 边界，修复色块与连线并重绘 GRCh38 图。 倍性表限定非 PAR Y。 | [`57_chrX/README.md`](../../57_chrX/README.md)<br>[`57_chrX/draw_par.py`](../../57_chrX/draw_par.py)<br>[`docs/images/chrXY_PAR_regions.png`](../../docs/images/chrXY_PAR_regions.png) | 坐标表和绘图 |
| [A63](knowledge-audit.md#a63) · P2 | Python 与 R 示例不能直接读取教程中的 sumstats.txt | 兼容 #CHROM、CHROM、CHR，R 保留原始列名，两种语言统一排除无效 P 并按染色体计数。 | [`70_python_basics/README.md`](../../70_python_basics/README.md)<br>[`75_R_basics/README.md`](../../75_R_basics/README.md) | 随附文件双语言实跑 |
| [A64](knowledge-audit.md#a64) · P2 | 把安装器、包和授权条件混为一体 | 区分安装器、渠道和许可，提供当前条款链接、显式初始化与 Notebook 内核验证，标注旧版本。 | [`80_miniconda/README.md`](../../80_miniconda/README.md)<br>[`81_jupyter_notebook/README.md`](../../81_jupyter_notebook/README.md)<br>[`docs/80_anaconda.md`](../../docs/80_anaconda.md) | 文档审阅，未安装 |
| [A65](knowledge-audit.md#a65) · P2 | 拆分后去重与 ID 重写逻辑不一致 | 拆分后核查参考，覆盖全部 ID，按 exact 去重，保留同位不同 ALT，可重新索引。 | [`95_Assignment/02_normalize_remove_dup.sh`](../../95_Assignment/02_normalize_remove_dup.sh)<br>[`95_Assignment/README.md`](../../95_Assignment/README.md) | bcftools 小 VCF |
| [A66](knowledge-audit.md#a66) · P3 | 注释示例边界与可用变异范围需要明确 | 按合格双等位 SNV 数截到十万，替换开头示例并写明 indel 与参考组装限制。 | [`07_Annotation/0_format_sumstats.sh`](../../07_Annotation/0_format_sumstats.sh)<br>[`07_Annotation/README.md`](../../07_Annotation/README.md) | 新关联表实跑 |
| [A67](knowledge-audit.md#a67) · P3 | R 示例的导出页被标记为 Python | 根据内核导出 R 代码围栏，保留魔法命令处理，去除转换器未使用的包依赖。 | [`16_mendelian_randomization/TwoSampleMR.ipynb`](../../16_mendelian_randomization/TwoSampleMR.ipynb)<br>[`convert_notebook_to_md.py`](../../convert_notebook_to_md.py) | 导出后 R 解析 |
| [A68](knowledge-audit.md#a68) · P3 | 示例阈值与输出前缀容易混淆 | 区分两步文件前缀，将 lead 阈值统一为 5×10⁻⁸，解释 0.01 触发值，清理旧输出。 增加显著行数输出。 | [`32_whole_genome_regression/README.md`](../../32_whole_genome_regression/README.md)<br>[`32_whole_genome_regression/Visualization_regenie.ipynb`](../../32_whole_genome_regression/Visualization_regenie.ipynb)<br>[`32_whole_genome_regression/run_step2.sh`](../../32_whole_genome_regression/run_step2.sh) | 脚本与 Notebook 对读 |
| [A69](knowledge-audit.md#a69) · P3 | SSH 登录先决条件写得太绝对 | 说明账号、网络、认证选择、指纹核对与私钥保护。 | [`84_ssh/README.md`](../../84_ssh/README.md) | 步骤审阅 |
| [A70](knowledge-audit.md#a70) · P3 | 调度示例没有指定 PLINK 分析任务 | 两种调度任务显式执行 PLINK 1.9 --freq，检查退出状态和日志、频率文件。 | [`85_job_scheduler/README.md`](../../85_job_scheduler/README.md) | 命令复核，未提交任务 |

## 构建验证中发现的附加问题

| 编号 | 原问题 | 本次实际修改 | 主文件 | 验证范围 |
|---|---|---|---|---|
| B01 | 先修知识页被误读成空元数据 | 移除先修知识页开头被当成 YAML 的分隔符，将页标题提升为一级。 | [`90_Recommended_Reading/basics.md`](../../90_Recommended_Reading/basics.md) | Zensical 构建 |
| B02 | 站点构建报告 24 处导航或锚点问题 | 统一源码与站点的跨章目录链接，修复参考文献锚点和未发布的 SMR 页面入口。 | [`04_Data_QC/README.md`](../../04_Data_QC/README.md)<br>[`05_PCA/README.md`](../../05_PCA/README.md)<br>[`06_Association_tests/README.md`](../../06_Association_tests/README.md)<br>[`07_Annotation/README.md`](../../07_Annotation/README.md)<br>[`09_Gene_based_analysis/README.md`](../../09_Gene_based_analysis/README.md)<br>[`10_PRS/README.md`](../../10_PRS/README.md)<br>[`11_meta_analysis/README.md`](../../11_meta_analysis/README.md)<br>[`14_gcta_greml/README.md`](../../14_gcta_greml/README.md)<br>[`19_ld/README.md`](../../19_ld/README.md)<br>[`25_singlecell/README.md`](../../25_singlecell/README.md)<br>[`29_postgwas/README.md`](../../29_postgwas/README.md)<br>[`30_phasing/Phasing.md`](../../30_phasing/Phasing.md) | Zensical 构建 |

<a id="files"></a>

## 文件清单

每行按相同内容归组，链接指向实际文件。末列可与上表互查。导出页由修订后的 Notebook 重新生成。

| 文件 | 同步副本 | 操作 | 对应修改 |
|---|---|---|---|
| [`00_Introduction/README.md`](../../00_Introduction/README.md) | [`docs/00_Introduction.md`](../../docs/00_Introduction.md) | 修改 | A37 |
| [`01_Dataset/README.md`](../../01_Dataset/README.md) | [`docs/01_Dataset.md`](../../docs/01_Dataset.md) | 修改 | A04 |
| [`01_Dataset/download_sampledata.sh`](../../01_Dataset/download_sampledata.sh) | — | 修改 | A38 |
| [`01_Dataset/simulate.sh`](../../01_Dataset/simulate.sh) | — | 修改 | A04 |
| [`03_Data_formats/README.md`](../../03_Data_formats/README.md) | [`docs/03_Data_formats.md`](../../docs/03_Data_formats.md) | 修改 | A01 |
| [`04_Data_QC/README.md`](../../04_Data_QC/README.md) | [`docs/04_Data_QC.md`](../../docs/04_Data_QC.md) | 修改 | A01、A05、A39、B02 |
| [`05_PCA/README.md`](../../05_PCA/README.md) | [`docs/05_PCA.md`](../../docs/05_PCA.md) | 修改 | A06、A40、B02 |
| [`05_PCA/run_pca.sh`](../../05_PCA/run_pca.sh) | — | 修改 | A06 |
| [`06_Association_tests/README.md`](../../06_Association_tests/README.md) | [`docs/06_Association_tests.md`](../../docs/06_Association_tests.md) | 修改 | A06、A07、A08、A09、B02 |
| [`06_Association_tests/run_association_test.sh`](../../06_Association_tests/run_association_test.sh) | — | 修改 | A06、A08、A09 |
| [`07_Annotation/0_format_sumstats.sh`](../../07_Annotation/0_format_sumstats.sh) | — | 修改 | A66 |
| [`07_Annotation/README.md`](../../07_Annotation/README.md) | [`docs/07_Annotation.md`](../../docs/07_Annotation.md) | 修改 | A10、A66、B02 |
| [`07_Annotation/vep_sample.vcf`](../../07_Annotation/vep_sample.vcf) | — | 新增 | A10 |
| [`08_LDSC/README.md`](../../08_LDSC/README.md) | [`docs/08_LDSC.md`](../../docs/08_LDSC.md) | 修改 | A41 |
| [`09_Gene_based_analysis/README.md`](../../09_Gene_based_analysis/README.md) | [`docs/09_Gene_based_analysis.md`](../../docs/09_Gene_based_analysis.md) | 修改 | A42、B02 |
| [`10_PRS/PRS_evaluation.md`](../../10_PRS/PRS_evaluation.md) | [`docs/PRS_evaluation.md`](../../docs/PRS_evaluation.md) | 修改 | A44 |
| [`10_PRS/README.md`](../../10_PRS/README.md) | [`docs/10_PRS.md`](../../docs/10_PRS.md) | 修改 | A12、A13、A14、A43、B02 |
| [`10_PRS/clumping.sh`](../../10_PRS/clumping.sh) | — | 修改 | A13 |
| [`10_PRS/prs_tutorial.ipynb`](../../10_PRS/prs_tutorial.ipynb) | [`docs/prs_tutorial.ipynb`](../../docs/prs_tutorial.ipynb) | 修改 | A11、A12、A13、A14 |
| [`11_meta_analysis/GlucoseExample/metal.txt`](../../11_meta_analysis/GlucoseExample/metal.txt) | — | 修改 | A15 |
| [`11_meta_analysis/README.md`](../../11_meta_analysis/README.md) | [`docs/11_meta_analysis.md`](../../docs/11_meta_analysis.md) | 修改 | A15、B02 |
| [`12_fine_mapping/README.md`](../../12_fine_mapping/README.md) | [`docs/12_fine_mapping.md`](../../docs/12_fine_mapping.md) | 修改 | A02、A09、A16、A17 |
| [`12_fine_mapping/calculate_ldr.sh`](../../12_fine_mapping/calculate_ldr.sh) | — | 修改 | A02、A16 |
| [`12_fine_mapping/finemapping_susie.ipynb`](../../12_fine_mapping/finemapping_susie.ipynb) | [`docs/finemapping_susie.ipynb`](../../docs/finemapping_susie.ipynb) | 修改 | A02、A09、A16、A17 |
| [`12_fine_mapping/prepare_locus.py`](../../12_fine_mapping/prepare_locus.py) | — | 新增 | A02、A16 |
| [`12_fine_mapping/run_susie.R`](../../12_fine_mapping/run_susie.R) | — | 新增 | A02、A16、A17 |
| [`12_fine_mapping/sig_locus.snplist`](../../12_fine_mapping/sig_locus.snplist) | — | 重建 | A02、A16 |
| [`12_fine_mapping/sig_locus.tsv`](../../12_fine_mapping/sig_locus.tsv) | — | 重建 | A02、A16 |
| [`13_heritability/README.md`](../../13_heritability/README.md) | [`docs/13_heritability.md`](../../docs/13_heritability.md) | 修改 | A45 |
| [`14_gcta_greml/2_gcta_grm.sh`](../../14_gcta_greml/2_gcta_grm.sh) | — | 修改 | A18 |
| [`14_gcta_greml/3_gcta_reml.sh`](../../14_gcta_greml/3_gcta_reml.sh) | — | 修改 | A08、A18 |
| [`14_gcta_greml/README.md`](../../14_gcta_greml/README.md) | [`docs/14_gcta_greml.md`](../../docs/14_gcta_greml.md) | 修改 | A08、A18、A30、B02 |
| [`15_winners_curse/README.md`](../../15_winners_curse/README.md) | [`docs/15_winners_curse.md`](../../docs/15_winners_curse.md) | 修改 | A19、A46 |
| [`15_winners_curse/py_wc_correction.ipynb`](../../15_winners_curse/py_wc_correction.ipynb) | — | 修改 | A19 |
| [`16_mendelian_randomization/README.md`](../../16_mendelian_randomization/README.md) | [`docs/16_mendelian_randomization.md`](../../docs/16_mendelian_randomization.md) | 修改 | A20、A21、A47 |
| [`16_mendelian_randomization/TwoSampleMR.ipynb`](../../16_mendelian_randomization/TwoSampleMR.ipynb) | [`docs/TwoSampleMR.ipynb`](../../docs/TwoSampleMR.ipynb) | 修改 | A20、A21、A47、A67 |
| [`17_colocalization/README.md`](../../17_colocalization/README.md) | [`docs/17_colocalization.md`](../../docs/17_colocalization.md) | 修改 | A22 |
| [`18_Conditioning_analysis/README.md`](../../18_Conditioning_analysis/README.md) | [`docs/18_Conditioning_analysis.md`](../../docs/18_Conditioning_analysis.md) | 修改 | A23 |
| [`19_ld/README.md`](../../19_ld/README.md) | [`docs/19_ld.md`](../../docs/19_ld.md) | 修改 | A24、B02 |
| [`20_power_analysis/README.md`](../../20_power_analysis/README.md) | [`docs/20_power_analysis.md`](../../docs/20_power_analysis.md) | 修改 | A48 |
| [`22_bias/README.md`](../../22_bias/README.md) | [`docs/22_bias.md`](../../docs/22_bias.md) | 修改 | A49 |
| [`25_singlecell/README.md`](../../25_singlecell/README.md) | [`docs/25_singlecell.md`](../../docs/25_singlecell.md) | 修改 | B02 |
| [`26_normalization/README.md`](../../26_normalization/README.md) | [`docs/26_normalization.md`](../../docs/26_normalization.md) | 修改 | A25 |
| [`28_relatedness/README.md`](../../28_relatedness/README.md) | [`docs/28_relatedness.md`](../../docs/28_relatedness.md) | 修改 | A26 |
| [`29_postgwas/README.md`](../../29_postgwas/README.md) | [`docs/29_postgwas.md`](../../docs/29_postgwas.md) | 修改 | B02 |
| [`30_phasing/Phasing.md`](../../30_phasing/Phasing.md) | [`docs/Phasing.md`](../../docs/Phasing.md) | 修改 | A27、B02 |
| [`30_phasing/README.md`](../../30_phasing/README.md) | — | 修改 | A27 |
| [`30_phasing/phasing_shapeit2.sh`](../../30_phasing/phasing_shapeit2.sh) | — | 修改 | A27 |
| [`31_imputation/Imputation.md`](../../31_imputation/Imputation.md) | [`docs/Imputation.md`](../../docs/Imputation.md) | 修改 | A28、A51 |
| [`32_whole_genome_regression/README.md`](../../32_whole_genome_regression/README.md) | [`docs/32_whole_genome_regression.md`](../../docs/32_whole_genome_regression.md) | 修改 | A29、A30、A52、A68 |
| [`32_whole_genome_regression/Visualization_regenie.ipynb`](../../32_whole_genome_regression/Visualization_regenie.ipynb) | — | 修改 | A29、A68 |
| [`32_whole_genome_regression/run_step1.sh`](../../32_whole_genome_regression/run_step1.sh) | — | 修改 | A29 |
| [`32_whole_genome_regression/run_step2.sh`](../../32_whole_genome_regression/run_step2.sh) | — | 修改 | A29、A68 |
| [`33_linear_mixed_model/README.md`](../../33_linear_mixed_model/README.md) | [`docs/33_linear_mixed_model.md`](../../docs/33_linear_mixed_model.md) | 修改 | A30、A49 |
| [`34_rare_variant/README.md`](../../34_rare_variant/README.md) | [`docs/34_rare_variant.md`](../../docs/34_rare_variant.md) | 修改 | A53 |
| [`35_saddlepoint_approximation/README.md`](../../35_saddlepoint_approximation/README.md) | [`docs/35_saddlepoint_approximation.md`](../../docs/35_saddlepoint_approximation.md) | 修改 | A31 |
| [`36_alleles/README.md`](../../36_alleles/README.md) | [`docs/36_alleles.md`](../../docs/36_alleles.md) | 修改 | A54 |
| [`37_liftover/EXAMPLES.md`](../../37_liftover/EXAMPLES.md) | — | 修改 | A32、A55 |
| [`37_liftover/liftover_chr1_example.sh`](../../37_liftover/liftover_chr1_example.sh) | — | 修改 | A32 |
| [`37_liftover/liftover_from_bim.py`](../../37_liftover/liftover_from_bim.py) | — | 修改 | A32、A55 |
| [`40_1000_genome_project/README.md`](../../40_1000_genome_project/README.md) | [`docs/40_1000_genome_project.md`](../../docs/40_1000_genome_project.md) | 修改 | A56 |
| [`41_variant_databases/README.md`](../../41_variant_databases/README.md) | — | 修改 | A57 |
| [`43_nonlinear_gwas/README.md`](../../43_nonlinear_gwas/README.md) | [`docs/43_nonlinear_gwas.md`](../../docs/43_nonlinear_gwas.md) | 修改 | A33 |
| [`45_functional_interpretation/SMR.md`](../../45_functional_interpretation/SMR.md) | — | 修改 | A03、A58、A59 |
| [`45_functional_interpretation/run_smr.sh`](../../45_functional_interpretation/run_smr.sh) | — | 修改 | A03、A58 |
| [`45_functional_interpretation/smr_inputs.py`](../../45_functional_interpretation/smr_inputs.py) | — | 新增 | A03、A58 |
| [`50_step_by_step/step_by_step.ipynb`](../../50_step_by_step/step_by_step.ipynb) | — | 修改 | A34 |
| [`55_measure_of_effect/README.md`](../../55_measure_of_effect/README.md) | [`docs/55_measure_of_effect.md`](../../docs/55_measure_of_effect.md) | 修改 | A35、A60 |
| [`57_chrX/README.md`](../../57_chrX/README.md) | — | 修改 | A61、A62 |
| [`57_chrX/draw_par.py`](../../57_chrX/draw_par.py) | — | 修改 | A62 |
| [`70_python_basics/README.md`](../../70_python_basics/README.md) | [`docs/70_python_basics.md`](../../docs/70_python_basics.md) | 修改 | A63 |
| [`75_R_basics/README.md`](../../75_R_basics/README.md) | [`docs/75_R_basics.md`](../../docs/75_R_basics.md) | 修改 | A63 |
| [`80_miniconda/README.md`](../../80_miniconda/README.md) | [`docs/80_miniconda.md`](../../docs/80_miniconda.md) | 修改 | A64 |
| [`81_jupyter_notebook/README.md`](../../81_jupyter_notebook/README.md) | [`docs/81_jupyter_notebook.md`](../../docs/81_jupyter_notebook.md) | 修改 | A64 |
| [`84_ssh/README.md`](../../84_ssh/README.md) | [`docs/84_ssh.md`](../../docs/84_ssh.md) | 修改 | A69 |
| [`85_job_scheduler/README.md`](../../85_job_scheduler/README.md) | [`docs/85_job_scheduler.md`](../../docs/85_job_scheduler.md) | 修改 | A70 |
| [`90_Recommended_Reading/basics.md`](../../90_Recommended_Reading/basics.md) | [`docs/basics.md`](../../docs/basics.md) | 修改 | B01 |
| [`95_Assignment/02_normalize_remove_dup.sh`](../../95_Assignment/02_normalize_remove_dup.sh) | — | 修改 | A65 |
| [`95_Assignment/04_extract_strict_mask.sh`](../../95_Assignment/04_extract_strict_mask.sh) | — | 修改 | A36 |
| [`95_Assignment/README.md`](../../95_Assignment/README.md) | [`docs/95_Assignment.md`](../../docs/95_Assignment.md) | 修改 | A36、A65 |
| [`convert_notebook_to_md.py`](../../convert_notebook_to_md.py) | — | 修改 | A13、A67 |
| [`docs/27_study_design.md`](../../docs/27_study_design.md) | — | 修改 | A50 |
| [`docs/80_anaconda.md`](../../docs/80_anaconda.md) | — | 修改 | A64 |
| [`docs/TwoSampleMR.md`](../../docs/TwoSampleMR.md) | — | 重建 | A20、A21、A47、A67 |
| [`docs/finemapping_susie.md`](../../docs/finemapping_susie.md) | — | 重建 | A02、A09、A16、A17 |
| [`docs/images/chrXY_PAR_regions.png`](../../docs/images/chrXY_PAR_regions.png) | — | 重建 | A62 |
| [`docs/prs_evaluation.ipynb`](../../docs/prs_evaluation.ipynb) | — | 修改 | A11、A12、A13、A14 |
| [`docs/prs_legacy_example.md`](../../docs/prs_legacy_example.md) | — | 改名并重导 | A11、A12、A13、A14 |
| [`docs/prs_tutorial.md`](../../docs/prs_tutorial.md) | — | 重建 | A11、A12、A13、A14 |

## Correction

- **2026-12-21**　记录 A01–A70 的实际修订、验证边界及 B01–B02 的站点修复。
