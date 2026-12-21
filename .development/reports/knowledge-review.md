# GWASTutorial 知识修订复查报告

2026-12-21 · 只读复查 · 对照提交 `b8d36bf` 与当前未提交的工作区 · [原审计](knowledge-audit.md) · [修改报告及文件清单](knowledge-corrections.md#files)

**72 项中，64 项通过，4 项部分通过，2 项未通过，2 项无法验证。** 原审计三项 P0 的直接验收条件均通过。建议在使用 SMR 候选表前先处理 A58，在发布站点前处理 B02。另发现 3 项独立问题 R01–R03，不重复计入 72 项。

| 范围 | 通过 | 部分通过 | 未通过 | 无法验证 |
|---|---:|---:|---:|---:|
| A01–A70 学术内容与示例 | 63 | 4 | 1 | 2 |
| B01–B02 构建与导航 | 1 | 0 | 1 | 0 |

“通过”只覆盖原问题及表内写明的验证范围。公式、文字与参数纠错可由推导和静态检查判定。只有标明实算、边界或构建的环节做了相应运行。部分通过表示主体修订有效但仍有限制，未通过表示已复现与验收要求冲突的结果，无法验证表示缺少判定关键输出所需的环境或数据。

## 需要处理的项目

按对科学结论、可复现性和读者使用的影响排序。风险为本次复查意见，原审计等级在逐项表中保留。所有建议均未执行。

| 优先级 | 编号与当前位置 | 证据与影响 | 下次验收建议 |
|---|---|---|---|
| 高 | A58 · [SMR 匹配](../../45_functional_interpretation/smr_inputs.py#L63) · [教材承诺](../../45_functional_interpretation/SMR.md#L191) | 冲突 rsID 可随 ESI 行序改变而入选，可能导致后续关联错误或拒收。真实数据影响未知。 | 在按面板筛选或覆盖字典前统计完整键与 rsID 的双向关系，排除所有歧义并记录数量。打乱行序后结果应不变。 |
| 高 | R01 · [链坐标换算](../../37_liftover/liftover_from_bim.py#L255) · [归属判断](../../37_liftover/liftover_from_bim.py#L315) | 基准版本已有。非对称间隙与负链位置计算有误，可能把成功映射归给错误的 chain，或漏掉正确记录。 | 按 t、q 各自间隙推进，对零基负链坐标减一。用下文的整数坐标精确比对，重新评估 ±1 bp 容差。 |
| 高 | B02 · [PCA 页](../../05_PCA/README.md#L91) · [站点根路径](../../mkdocs.yml#L4) | 24 处修订中，22 处跨章正文链接在生成的 HTML 中越过项目根路径。两版构建均成功。 | 以站点实际发布前缀解析 HTML，验证目标页及锚点。源码与站点副本可在导出时分别生成目标路径。 |
| 中 | R02 · [章节检查](../../.development/scripts/lint_module.py#L46) · [本地入口](../../deploy.sh#L21) | 08、09、12 章导致检查退出 1，运行本地入口会在启动预览前停止。 | 为 08、09 声明实际存在的脚本，同步正文调用。为 12 恢复必需标题并保留新入口。要求 lint、交叉链接和构建分别通过。 |
| 中 | A27 · [交集生成](../../30_phasing/phasing_shapeit2.sh#L31) | legend 在 chr22:100 仅 A/G 一条，BIM 同位点有 same1 G/A、same2 A/G，实测两者都输出。唯一性只在参考端检查。 | 增加研究端坐标及 ID 唯一性检查，输出歧义清单，明确排除规则。未证明随附数据存在该冲突。 |
| 中 | A21 · [MR 输入检查](../../docs/TwoSampleMR.md#L55) | 非 rsID 输入会安全停止，但缺少从坐标到唯一 rsID 的可复算步骤。 | 随例提供匹配依据、变异流失数、回文位点处置及外部患病率敏感性结果。 |
| 中 | A54 · [等位基因](../../36_alleles/README.md#L74) | 第 58 行附近已改，后文仍使用 PLINK 2 不识别的 `--frq`。 | 统一用 `--freq`，检查 .afreq 的 ALT 频率列。 |
| 中 | R03 · [染色体选择示例](../../57_chrX/README.md#L155) | 基准版本已有。PLINK 1.9 仅给 `--bfile data --chr 1-22,X,Y,XY,MT`（实测前缀用 x） 报 No output requested，退出 10。A61 的性别推断命令已有输出动作。 | 若演示保存子集，指定 `--make-bed` 和新前缀，若仅解释参数则标为命令片段。 |
| 低 | A39 · [QC](../../04_Data_QC/README.md#L615) · [PCA](../../05_PCA/README.md#L191) | QC 第 591 行已正确说明局部阈值，后文及 PCA 第 60、191、322 行仍称独立 SNP。 | 统一用 LD-pruned SNPs。未报告的配对不能填成零，见 [PLINK LD 默认筛选](https://www.cog-genomics.org/plink/1.9/ld)。 |

## 可复核的反例

### A58 · 同一组输入，只交换两行

`prepare()` 先执行 `mapping[k] = fields[1]`，然后才对 `mapping.values()` 计数。第一个位置的 rs1 已被 rs8 覆盖，第二个位置的 rs1 就可能被当作唯一值。使用以下小样本，GWAS 以 gzip 压缩，列按空白分隔。

```text
BIM
1 x 0 1 G A
1 y 0 2 T C

ESI
1 rs1 0 1 G A
1 rs8 0 1 A G
1 rs1 0 2 T C

GWAS
CHR POS SNPID Allele1 Allele2 AF_Allele2 N BETA SE p.value
1 1 x A G .1 30 .01 .01 .05
1 2 y T C .3 30 .02 .1 .7
```

| ESI 次序 | 按排除歧义的规则应保留 | 实测 |
|---|---|---|
| 原序 | 0 行 | 1 行，`rs1 C T .3 .02 .1 .7 30` |
| 交换第 1、2 行 | 0 行 | 0 个候选，抛出 `No unambiguous overlap` |

这说明上游输入选择依赖行序。下游 A03 的 P 值过滤仍通过，不能据此判断真实 BBJ 或 mQTL 队列已发生错配。

### R01 · Python 报告的链归属

按 [UCSC chain 定义](https://genome.ucsc.edu/goldenPath/help/chain.html)，本例 t 对应 hg19、q 对应 hg38。对 `map_position_through_chain` 直接传入零基坐标，两个序列长度均取 100。与基准提交核对，出错的推进式和负链换算均未被本批修订改动。

| 构造 | 输入 t | 预期 q | 实测 q |
|---|---|---|---|
| t=[0,12)，q=[10,21)，正链。首块 size=5、dt=2、dq=1，末块 size=5 | 5、6、7、8 | 空、空、16、17 | 空、17、18、19 |
| t=[0,5)，q=[10,15)，q 负链，单块 size=5 | 0 | 100−10−1=89 | 90 |

第 271–272 行给 t 加了 dq、给 q 加了 dt，第 266 行按长度减位置时漏掉 1。第 324 行附近的容差可能掩盖部分偏移。该函数用来查找与转换结果相符的链。未据此推断外部 UCSC liftOver 的坐标有误，也不影响 A32 对未映射原因的解析测试。

### B02 与 R02 · 分开检查生成页面和本地入口

按 [CI 工作流](../../.github/workflows/deploy-docs.yml#L32)运行干净构建。[锁定版本](../../requirements-docs.txt#L2) 0.0.31 和本机 0.1.3 均成功。排除侧栏，只核对本批修订涉及的正文链接。以页面 canonical URL 为基准，`/GWASTutorial/05_PCA/` 页的 `../../04_Data_QC/#preparation` 会解析成 `/04_Data_QC/#preparation`，预期路径为 `/GWASTutorial/04_Data_QC/#preparation`。目标标题存在。

| 核查对象 | 结果 |
|---|---|
| 两个版本均越出站点目录的 22 处 | 04 章 2 处、05 章 4 处、06 章 4 处、07 章 1 处、09 章 1 处、10 章 1 处、11 章 1 处、14 章 3 处、25 章 2 处、Phasing 页 3 处。 |
| 其余 2 处 | 19 章 `#references` 可定位。29 章指向仓库 SMR 源文件，已核对链接和本地文件，未验证远端发布状态。 |
| 基准与本次章节检查 | 基准有 8 章失败，07、10、11、14、16 本次已通过。[08](../../08_LDSC/README.md#L7) 与 [09](../../09_Gene_based_analysis/README.md#L7) 仍指向不存在的 run_ldsc.sh 和 run_gene_analysis.sh。 |
| 第 12 章失败原因变化 | 原先缺 run_fine_mapping.sh，当前 [calculate_ldr.sh](../../12_fine_mapping/README.md#L7) 存在，但原有 `## Sample script` 消失，触发两条同因提示，计为一个章节问题。 |
| 两条流程 | extract_kg.py 和 check_crosslinks.py 单独运行通过。deploy.sh 会在 lint_module.py 停止。CI 直接构建，不经过该检查。本次没有部署或在线爬站。 |

## 关键复算结果

在临时副本解压并运行 QC、PCA、关联、注释输入、精细定位和可独立执行的示例。以下区分随仓库分发的历史 GWAS 压缩表与本次新运行，避免把精细定位输入当作最新关联输出。

| 项目 | 本次证据 | 解读 |
|---|---|---|
| 04 → 05 → 06 | 504 人起始，QC 与 KING 名单各 500 人。B1 全表有 502 个有效值，交集 248 例、250 对照。 | 500、502、498 分别对应不同筛选阶段。REGENIE 另表与原表逐行核对，252 个 0、250 个 1 和 2 个 NA。 |
| B1 全量关联 | PLINK 2.0.0-b.1.4 M1。1,128,732 次检验，归档成功 907,939，失败 220,793，43 个变异 P < 5 × 10⁻⁸。新运行全部成功，62 个变异过阈值。 | 62 是变异数。`2:55620927:G:A` 与 `7:134326056:G:T` 均从旧表失败变为有效。不能将差异归因于单一选项。 |
| A09 重复精度 | 前次修改报告中 chr2 该位点 P=2.04877 × 10⁻¹⁵，本次为 2.05172 × 10⁻¹⁵。[近似 PCA](../../05_PCA/run_pca.sh#L49) 两次日志种子分别为 1797829133 与 1797837525。 | 显著性结论一致。尚未分离随机性与其他因素的影响，建议保存种子、软件版本、线程和协变量快照。 |
| A02、A16、A17 | 同一窗口，历史压缩表保留 379 个变异，新运行可得 462 个。重建沿用历史表。susieR 0.14.2 在 N=495 时最高 PIP 为 0.3251935，对应 `2:55513738:C:T`。 | N 改为 488、496 时，最大 PIP 绝对变化为 0.00025973、0.00003658。模拟位点在历史表拟合失败，不能从候选集中缺席推断其无效。 |
| A02 统计量说明 | 379 行的 Z 与 β/SE 最大绝对差约 3.31 × 10⁻⁵，未发现方向错误。 | [教材](../../12_fine_mapping/README.md#L167)提到惩罚似然。[PLINK 格式文档](https://www.cog-genomics.org/plink/2.0/formats)将 Z_STAT 描述为 Wald 统计量。建议区分归档字段、P 值计算和输出精度，避免把微小差异直接归因于检验方法。 |
| A03 筛选 | 10 行，阈值 0.005。保留 1、无效 SMR 3、无效 HEIDI 3、异质性 1、未显著 2。 | 计数合计 10，P_SMR 等于阈值时不入选，P_HEIDI 等于 0.05 时通过该项。 |
| A29 参考方向 | `8:20484552:T:C` 和 `14:41619208:A:G` 的 A1 是 `.`。 | 按 [PLINK 参考等位基因约定](https://www.cog-genomics.org/plink/2.0/tutorials/pformat4)区分编码与序列验证。A2 与 ID 中 REF 一致不能证明所有 A1 都有 ALT 值。 |

## 逐项复查表

编号链接回原问题，文件链接指向本次检查的代表位置。完整改动路径见[修改报告](knowledge-corrections.md)。通过项沿用原结论，需复核的条件写在各行及上方风险表。

### P0 · 严重

| 编号 | 复查对象 | 结论 | 位置 | 方法 | 证据、限制及建议 |
|---|---|---|---|---|---|
| [A01](knowledge-audit.md#a01) | 基因型 BED 的四种二位编码有三种写错 | 通过 | [03_Data_formats](../../03_Data_formats/README.md) | 实算 | 逐字节解首位点，00、01、10、11 分别为 GG 4、缺失 2、GA 407、AA 91，与 [PLINK BED 规范](https://www.cog-genomics.org/plink/1.9/formats#bed) 和 HWE 表一致。 |
| [A02](knowledge-audit.md#a02) | 精细定位的预存效应方向不自洽 | 通过 | [12/prepare_locus.py](../../12_fine_mapping/prepare_locus.py) | 实算 | 归档重建 379 行，115 行需翻转。按 BIM A1 校准后 Z 与 β 异号 0 行，输出表与清单均与修订版一致。统计量解释见上文。 |
| [A03](knowledge-audit.md#a03) | 缺失的 HEIDI 或 SMR 结果会被计作命中 | 通过 | [45/smr_inputs.py L17](../../45_functional_interpretation/smr_inputs.py#L17) | 边界 | 打乱列顺序并混入 NA、NaN、无穷和越界 P，10 行仅 1 行入选。A58 发生在上游匹配环节，单独判定。 |

### P1 · 重要

| 编号 | 复查对象 | 结论 | 位置 | 方法 | 证据、限制及建议 |
|---|---|---|---|---|---|
| [A04](knowledge-audit.md#a04) | 模拟的基因型前缀与随附文件不一致 | 通过 | [01_Dataset/simulate.sh](../../01_Dataset/simulate.sh) | 静查 | 解压后存在同前缀三件套。脚本另存 simulated_B1，种子 12345，250/254 和 K=0.5 与说明相符。核对 [GCTA 模拟参数](https://yanglab.westlake.edu.cn/software/gcta/Simu.html)，未重生表型。 |
| [A05](knowledge-audit.md#a05) | HWE 代码块复制后无法运行 | 通过 | [04_Data_QC](../../04_Data_QC/README.md) | 实算 | 直接执行正文函数 snphwe(407,4,91) 得 4.86444459 × 10⁻⁶¹，与 PLINK 输出的舍入值一致。 |
| [A06](knowledge-audit.md#a06) | 无亲缘样本的限制没有传递到关联步骤 | 通过 | [06_Association_tests/run_association_test.sh](../../06_Association_tests/run_association_test.sh) | 实算 | 投影后再用 KING 名单筛选。500 人与表型取交集得 498 人。该面板无额外亲缘剔除，不能估计剔除的影响。 |
| [A07](knowledge-audit.md#a07) | 二项逻辑回归误加线性残差 | 通过 | [06_Association_tests](../../06_Association_tests/README.md) | 推导 | 检查条件均值 p、方差 p(1−p)、截距和每份编码等位基因的条件 OR=exp(β)，二项响应方程已自洽。 |
| [A08](knowledge-audit.md#a08) | 示例漏掉第一主成分 | 通过 | [06_Association_tests/run_association_test.sh](../../06_Association_tests/run_association_test.sh) | 实算 | 按表头提取 PC1_AVG 至 PC5_AVG，核对 500 行和 GREML 输入准备，首列 PC 未丢失。 |
| [A09](knowledge-audit.md#a09) | 大批拟合失败需要在解释关联结果前报告 | 通过 | [06_Association_tests](../../06_Association_tests/README.md) | 实算 | 归档失败 220,793 行，新运行 1,128,732 行无错误码，62 个变异过阈值。单点 P 有轻微差异，建议记录 PCA 种子。 |
| [A10](knowledge-audit.md#a10) | VEP 的默认输入并未提交 | 通过 | [07_Annotation/vep_sample.vcf](../../07_Annotation/vep_sample.vcf) | 静查 | 随附 VCF 的版本、列和首条记录与 GRCh37 示例相符，入口已可定位。未调用 VEP 注释服务。 |
| [A11](knowledge-audit.md#a11) | 评分阈值在表和图中错标十倍 | 通过 | [10_PRS/clumping.sh](../../10_PRS/clumping.sh) | 边界 | 合成权重经 PLINK 产生 7 份各 500 行的评分，首阈值 0.001。核对两份示例标签和旧图撤除情况。 |
| [A12](knowledge-audit.md#a12) | 易感性尺度的患病率与模拟设定不符 | 通过 | [10_PRS L263](../../10_PRS/README.md#L263) | 实算 | 核对 K=0.4 和病例编码。当前完整集 199/498，代码先排除缺失再换算，历史 200/502 不混用。 |
| [A13](knowledge-audit.md#a13) | 两套 PRS 评估流程的输入和分母不同 | 无法验证 | [10_PRS/prs_tutorial.ipynb](../../10_PRS/prs_tutorial.ipynb) | 实算＋静查 | 两套计分格式和分母已分开，能核到 SCORE1_AVG。缺真实权重与 PRSlink，无法核实完整评估能否从两套输入重得相应输出。建议分别保存每次合并人数及版本。 |
| [A14](knowledge-audit.md#a14) | 同一批样本的多阈值表不能直接作为泛化性能 | 通过 | [10_PRS L263](../../10_PRS/README.md#L263) | 静查 | 已说明模拟、发现和评分样本可能重叠，要求独立验证或嵌套重采样并考察校准。没有把旧阈值排名解释成样本外表现。 |
| [A15](knowledge-audit.md#a15) | METAL 示例无法按说明复现 IVW | 通过 | [11_meta_analysis/GlucoseExample/metal.txt](../../11_meta_analysis/GlucoseExample/metal.txt) | 静查 | 入口指向已存在的 metal.txt，SCHEME STDERR 在 PROCESS 前，效应、标准误和方向前提已列明。未运行 METAL。 |
| [A16](knowledge-audit.md#a16) | 教程、存档表、Notebook 使用了不同的精细定位输入 | 通过 | [12/run_susie.R L3](../../12_fine_mapping/run_susie.R#L3) | 实算 | 中心 55,513,738，严格开区间 ±500 kb。504 人均值填补后按位点同序重算相关，与 R 最大绝对差 1.13 × 10⁻¹⁴ 以内。 |
| [A17](knowledge-audit.md#a17) | SuSiE-RSS 的硬编码样本量超过所有有效位点 | 通过 | [12/run_susie.R L21](../../12_fine_mapping/run_susie.R#L21) | 实算 | 按 [SuSiE-RSS 接口](https://stephenslab.github.io/susieR/reference/susie_rss.html) 用 N=495 和两端值拟合，均收敛。样本量敏感性不能消除二元近似及参考 LD 差异。 |
| [A18](knowledge-audit.md#a18) | 随附 GREML 日志与当前教程不对应 | 通过 | [14/3_gcta_reml.sh](../../14_gcta_greml/3_gcta_reml.sh) | 实算＋静查 | 提取协变量 500 行、有效表型 502 行，交集 498。区分旧 K=0.4 与新 K=0.5 及输出前缀，未运行 GCTA 拟合。 |
| [A19](knowledge-audit.md#a19) | 校正示例包含不满足截断条件的观测 | 通过 | [15_winners_curse/py_wc_correction.ipynb](../../15_winners_curse/py_wc_correction.ipynb) | 实算 | Python 与 R 在效应 0.15、SE 0.02 时均约 0.148879。Python 拒绝未过选择阈值的 0.05、0.02。 |
| [A20](knowledge-audit.md#a20) | Steiger 方向检验的输入与输出不闭合 | 无法验证 | [docs/TwoSampleMR.md L143](../../docs/TwoSampleMR.md#L143) | 静查 | 18 个 R 单元可解析，N、两侧相关及无效 P 的停止条件已补齐。未安装 TwoSampleMR，也缺实际输入和目标患病率。须用指定版本核验 [方向检验](https://github.com/MRCIEU/TwoSampleMR/blob/master/R/steiger.R) 的返回值，暂不判因果方向。 |
| [A21](knowledge-audit.md#a21) | 暴露和结局的变异标识、链方向与患病率缺少核验 | 部分通过 | [docs/TwoSampleMR.md L55](../../docs/TwoSampleMR.md#L55) | 静查 | 去重、重叠检查、action=2 与外部 K 已写入。结局只接受 rsID，坐标 ID 会提前终止。需提供经组装与等位基因核实的映射表及排除计数。 |
| [A22](knowledge-audit.md#a22) | 单因果模型与多信号模型的输入混在一起 | 通过 | [17_colocalization](../../17_colocalization/README.md) | 静查 | 已区分单信号边际统计与多信号有符号 LD，覆盖 type、varbeta=SE²、sdY、MAF、样本量和先验。无实际共定位结论。 |
| [A23](knowledge-audit.md#a23) | 条件分析的剂量方向和样本拼接说明有误 | 通过 | [18_Conditioning_analysis](../../18_Conditioning_analysis/README.md) | 推导 | 双等位二倍体按计数等位基因决定是否用 2−DS，核对 FID、IID 唯一配对和同一完整样本要求。 |
| [A24](knowledge-audit.md#a24) | D′ 被解释为发生重组的单倍型比例 | 通过 | [19_ld](../../19_ld/README.md) | 推导 | 按 D 正负分别取可达边界的正幅度，D′ 保留方向。已区分其绝对值、r² 和重组比例。 |
| [A25](knowledge-audit.md#a25) | 秩逆正态变换和残差法被写成无条件保证 | 通过 | [26_normalization](../../26_normalization/README.md) | 推导 | 已交代协变量双侧投影、自由度、秩并列与选择机制，变换后仍要求检查校准。 |
| [A26](knowledge-audit.md#a26) | 亲缘系数公式多了一倍 | 通过 | [28_relatedness](../../28_relatedness/README.md) | 推导 | 亲子 Z₁=1、Z₂=0 代入得 φ=1/4，2φ=1/2。系数尺度与 GRM 已区分。 |
| [A27](knowledge-audit.md#a27) | SHAPEIT2 所需的位点清单未随仓库发布 | 部分通过 | [30_phasing/phasing_shapeit2.sh L31](../../30_phasing/phasing_shapeit2.sh#L31) | 边界 | 可由 legend 建清单，参考端多记录位置被排除。研究端同坐标同等位基因的两个 ID 仍会同时输出。建议双侧检查唯一性后再交给 SHAPEIT2。 |
| [A28](knowledge-audit.md#a28) | VCF 剂量导入语法错误 | 通过 | [31_imputation/Imputation.md](../../31_imputation/Imputation.md) | 边界 | 以 dosage=DS 导入，ALT 剂量 0.25 导出为 REF 计数 1.75，区别于直接读取 GT。 |
| [A29](knowledge-audit.md#a29) | REGENIE 把本数据的 ALT 指作 REF | 通过 | [32/run_step1.sh](../../32_whole_genome_regression/run_step1.sh) | 实算＋静查 | 全表 1,235,116 行 A2 均等于 ID 中 REF，已撤下反向指定。2 行 A1 为缺失标记，建议单列检查。未对 FASTA 逐条核验。 |
| [A30](knowledge-audit.md#a30) | 混合模型的方差尺度与设计矩阵不相容 | 通过 | [33_linear_mixed_model](../../33_linear_mixed_model/README.md) | 推导 | 统一 A=WWᵀ/M 与单标记方差 σ²g/M，推回随机效应协方差 σ²g A。固定效应、待测位点与背景矩阵可区分。 |
| [A31](knowledge-audit.md#a31) | 带协变量的得分检验少了投影项 | 通过 | [35_saddlepoint_approximation](../../35_saddlepoint_approximation/README.md) | 推导 | 协变量加权投影后的基因型进入得分方差，已注明信息为零及混合模型修正条件。 |
| [A32](knowledge-audit.md#a32) | liftOver 未映射原因与记录错位，另一路又重复计数 | 通过 | [37_liftover/liftover_from_bim.py](../../37_liftover/liftover_from_bim.py) | 边界 | 连续两条 unmapped 记录分别绑定 deleted_in_new 与 partially_deleted_in_new，Shell 只计数据行。另见 R01。 |
| [A33](knowledge-audit.md#a33) | 高次离散基因型项会产生精确共线性 | 通过 | [43_nonlinear_gwas](../../43_nonlinear_gwas/README.md) | 推导 | 对 g=0、1、2 逐值代入 g³=3g²−2g，确认高次项秩亏及交互项解释的限制。 |
| [A34](knowledge-audit.md#a34) | 手算杂合度时混用 PED 与 TPED | 通过 | [50_step_by_step/step_by_step.ipynb](../../50_step_by_step/step_by_step.ipynb) | 实算 | 执行相关 Notebook 单元，HG00403 有效 217,363 个，其中纯合 180,222 个，F≈0.016979。核的是 TPED 计算段。 |
| [A35](knowledge-audit.md#a35) | 将对照风险低于 10% 当成 OR 近似 RR 的充分条件 | 通过 | [55_measure_of_effect](../../55_measure_of_effect/README.md) | 推导 | 对照风险 5%、暴露风险 30% 时 RR=6、OR≈8.14，低基线风险不足以保证近似。 |
| [A36](knowledge-audit.md#a36) | 从 BED 严格掩码转到 PLINK 区间缺少边界转换 | 通过 | [95_Assignment/04_extract_strict_mask.sh](../../95_Assignment/04_extract_strict_mask.sh) | 边界 | 22 条合成染色体上 [100,101) 均只选 POS=101，输出 44 个不同 ID。重复执行提取步骤后数量不变。 |

### P2 · 一般

| 编号 | 复查对象 | 结论 | 位置 | 方法 | 证据、限制及建议 |
|---|---|---|---|---|---|
| [A37](knowledge-audit.md#a37) | 测序覆盖和孟德尔性状的描述过于绝对 | 通过 | [00_Introduction](../../00_Introduction/README.md) | 静查 | 已限定 WGS 和 WES 的覆盖、可检出范围，区分遗传结构、外显率、环境及频率。 |
| [A38](knowledge-audit.md#a38) | 下载命令可能在写完前解压 | 通过 | [01_Dataset/download_sampledata.sh](../../01_Dataset/download_sampledata.sh) | 静查 | URL 整体引用，避免 & 触发后台执行。已定位脚本目录，下载失败会停止。未实测远端可用性。 |
| [A39](knowledge-audit.md#a39) | LD 剪枝及热图需交代默认筛选 | 部分通过 | [04_Data_QC L615](../../04_Data_QC/README.md#L615) | 实算＋静查 | 10 个 SNP 的 45 对中核到 21 对，缺 24 对。正文各处仍称剪枝后为独立集合，建议统一为局部 LD 剪枝集合。 |
| [A40](knowledge-audit.md#a40) | 把祖源离群样本一概排除 | 通过 | [05_PCA](../../05_PCA/README.md) | 静查 | 现要求先检查技术批次和亲缘关系，预设目标群体与排除规则并报告敏感性结果。 |
| [A41](knowledge-audit.md#a41) | 跨性状回归截距少了样本重叠定义 | 通过 | [08_LDSC](../../08_LDSC/README.md) | 推导 | 重叠样本数与重叠人群性状相关均已定义。零重叠时该项为零，共同混杂仍可能存在。 |
| [A42](knowledge-audit.md#a42) | 染色体子集改变了竞争性通路检验的背景 | 通过 | [09_Gene_based_analysis](../../09_Gene_based_analysis/README.md) | 静查 | 明确竞争性检验仅用第 3 染色体作背景，列出扩至全基因组的注释与多重检验条件。入口问题见 R02。 |
| [A43](knowledge-audit.md#a43) | PRS 求和下标和弹性网范数含糊 | 通过 | [10_PRS](../../10_PRS/README.md) | 推导 | 逐项核实从 1 到 M 的求和、L1 与平方 L2 惩罚、截距和二分类损失。 |
| [A44](knowledge-audit.md#a44) | 易感性 R² 的 R 代码混有占位文本和数学字符 | 通过 | [10_PRS/PRS_evaluation.md](../../10_PRS/PRS_evaluation.md) | 实算 | R 最小示例给出易感性尺度 R²=0.5185035。已限定输入范围及可用的观测尺度指标。 |
| [A45](knowledge-audit.md#a45) | 遗传方差分解隐含独立性条件 | 通过 | [13_heritability](../../13_heritability/README.md) | 推导 | 展开 Var(G+E) 有 2Cov(G,E)，简式的正交条件与 SNP 遗传力对模型的依赖已写明。 |
| [A46](knowledge-audit.md#a46) | 一篇方法应用论文的作者、年份与 DOI 错配 | 通过 | [15_winners_curse](../../15_winners_curse/README.md) | 文献 | 作者、年份、期刊、文章号 e1006493 和 DOI 与 [Shi 等的论文记录](https://pubmed.ncbi.nlm.nih.gov/28036406/)一致。 |
| [A47](knowledge-audit.md#a47) | 异质性结果缺少解释 | 通过 | [16_mendelian_randomization](../../16_mendelian_randomization/README.md) | 静查 | Q=706.6579、df=27 提示显著异质性。已注明截距 P≈0.248 无法排除多效性。仅检查历史结果解读。 |
| [A48](knowledge-audit.md#a48) | 把病例对照功效近似写成精确分布 | 通过 | [20_power_analysis](../../20_power_analysis/README.md) | 推导 | 区分样本频率与设计频率，明确组内 HWE、独立性和稀疏计数限制。 |
| [A49](knowledge-audit.md#a49) | 亲缘引起的相关性与系数偏倚混为一谈 | 通过 | [22_bias](../../22_bias/README.md) | 推导 | 已分别解释误差相关对不确定度及混杂对系数估计的影响。 |
| [A50](knowledge-audit.md#a50) | 按病例状态观察到缺失不等于 MNAR | 通过 | [docs/27_study_design.md](../../docs/27_study_design.md) | 推导 | 缺失若仅依赖已观测病例状态，可符合 MAR。已加入敏感性分析建议。 |
| [A51](knowledge-audit.md#a51) | 把两种插补质量估计视作恒等 | 通过 | [31_imputation/Imputation.md](../../31_imputation/Imputation.md) | 推导 | INFO 的后验方差定义与 Rsq 近似联系的条件已区分，说明有限样本下可能不同。 |
| [A52](knowledge-audit.md#a52) | REGENIE 输出表和生存分析命令不完整 | 通过 | [32_whole_genome_regression](../../32_whole_genome_regression/README.md) | 静查 | 按 [REGENIE 选项](https://rgcgithub.github.io/regenie/options/)查两步生存流程、事件列与预测文件。明确等位基因和 LOG10P，未运行生存模型。 |
| [A53](knowledge-audit.md#a53) | 罕见变异权重和 SKAT-O 选择标准需校正 | 通过 | [34_rare_variant](../../34_rare_variant/README.md) | 推导 | 已区分权重、平方权重及其方差含义，并说明跨 ρ 网格取最小 P 后的校正。 |
| [A54](knowledge-audit.md#a54) | 把默认等位基因顺序写成固定属性 | 部分通过 | [36_alleles L74](../../36_alleles/README.md#L74) | 边界 | A1 可超过 0.5 的说明已纠正。PLINK 2 段仍写 --frq，本地退出码 8。应与 [PLINK 频率报告](https://www.cog-genomics.org/plink/2.0/basic_stats#freq) 的 --freq 一致。 |
| [A55](knowledge-audit.md#a55) | 相邻链头无法证明区间内没有比对 | 通过 | [37_liftover/EXAMPLES.md](../../37_liftover/EXAMPLES.md) | 静查 | 已限制链头附近证据的解释范围，区分跨度和实际比对块。成功记录的链归属另见 R01。 |
| [A56](knowledge-audit.md#a56) | 千人基因组早期阶段标错 | 通过 | [40_1000_genome_project](../../40_1000_genome_project/README.md) | 文献 | 2010 年先导与 2012 年 Phase 1 的分期和样本数已区分，见 [1000 Genomes 项目概览](https://internationalgenome.org/1000-genomes-summary/)。 |
| [A57](knowledge-audit.md#a57) | dbSNP 数据库版本与参考组装混用 | 通过 | [41_variant_databases](../../41_variant_databases/README.md) | 静查 | 现分别标识数据库发布号、组装、序列位置和等位基因，另提合并 rsID 追踪。 |
| [A58](knowledge-audit.md#a58) | 按位置覆盖 rsID 会丢失多等位信息 | 未通过 | [45/smr_inputs.py L63](../../45_functional_interpretation/smr_inputs.py#L63) | 边界 | 普通多等位测试通过，复合重复场景下 rsID 冲突被覆盖。交换 ESI 行序可改变是否入选，详见上文反例。 |
| [A59](knowledge-audit.md#a59) | HEIDI 结果表把未拒绝解释为确认共享机制 | 通过 | [45/SMR.md](../../45_functional_interpretation/SMR.md) | 静查 | 已区分相容、异质和不可评估，说明功效与多信号限制。筛选列与 [SMR 手册](https://yanglab.westlake.edu.cn/software/smr/download/SMR.pdf#page=2)一致。 |
| [A60](knowledge-audit.md#a60) | 离散风险与连续 Cox 风险率缺少过渡 | 通过 | [55_measure_of_effect](../../55_measure_of_effect/README.md) | 推导 | 核对瞬时风险率的极限与区间累计风险关系，基线可吸收截距，HR 与累计风险比已分开。 |
| [A61](knowledge-audit.md#a61) | 推断性别命令缺少输出动作 | 通过 | [57_chrX L201](../../57_chrX/README.md#L201) | 静查 | 推断步骤有 --impute-sex --make-bed 并另存 FAM，检查步骤在先。相邻的染色体选择命令另见 R03。 |
| [A62](knowledge-audit.md#a62) | PAR 图将 Y 染色体边界贴到两端 | 通过 | [57_chrX/draw_par.py](../../57_chrX/draw_par.py) | 静查 | 检查两套组装的 Y 区间、绘图端点和 PNG 对应标识。区间参照 [坐标资料](https://support.illumina.com.cn/content/dam/illumina-support/documents/documentation/software_documentation/wgs/fasttrack-whole-genome-sequencing-services-guide-15040892-01.pdf#page=28)。 |
| [A63](knowledge-audit.md#a63) | Python 与 R 示例不能直接读取教程中的 sumstats.txt | 通过 | [70_python_basics](../../70_python_basics/README.md) | 实算 | Python 与 R 同读原表，均为有效 99,996、无效 2、显著 0。空染色体分组对应零命中。 |
| [A64](knowledge-audit.md#a64) | 把安装器、包和授权条件混为一体 | 通过 | [80_miniconda](../../80_miniconda/README.md) | 静查 | 已拆分安装器、包源和条款，提供初始化与实际内核检查。未在空白系统重装，也未对具体机构授权作认定。 |
| [A65](knowledge-audit.md#a65) | 拆分后去重与 ID 重写逻辑不一致 | 通过 | [95_Assignment/02_normalize_remove_dup.sh](../../95_Assignment/02_normalize_remove_dup.sh) | 边界 | 22 条合成染色体的 02、03、04 脚本串行运行。坐标 101 的 G 重复被去除，C 与 G 均保留，重写后 ID 唯一。 |

### P3 · 建议

| 编号 | 复查对象 | 结论 | 位置 | 方法 | 证据、限制及建议 |
|---|---|---|---|---|---|
| [A66](knowledge-audit.md#a66) | 注释示例边界与可用变异范围需要明确 | 通过 | [07_Annotation/0_format_sumstats.sh](../../07_Annotation/0_format_sumstats.sh) | 实算 | 实跑提取得 100,000 行合格 SNV。已标明组装和 indel 边界，未运行 ANNOVAR 数据库注释。 |
| [A67](knowledge-audit.md#a67) | R 示例的导出页被标记为 Python | 通过 | [convert_notebook_to_md.py](../../convert_notebook_to_md.py) | 静查 | 核对 Notebook 内核与导出围栏，MR 的 18 个 R 单元可用 R 解析，旧版 PRS 页导出路径已分开。 |
| [A68](knowledge-audit.md#a68) | 示例阈值与输出前缀容易混淆 | 通过 | [32/run_step2.sh](../../32_whole_genome_regression/run_step2.sh) | 静查 | 两步输出前缀和预测文件能对应，lead 阈值 5 × 10⁻⁸ 与 0.01 触发值用途分开。未拟合 REGENIE。 |
| [A69](knowledge-audit.md#a69) | SSH 登录先决条件写得太绝对 | 通过 | [84_ssh](../../84_ssh/README.md) | 静查 | 已区分账号、可达性和可选认证方式，并提醒核对主机指纹、保护私钥。未连接远端。 |
| [A70](knowledge-audit.md#a70) | 调度示例没有指定 PLINK 分析任务 | 通过 | [85_job_scheduler](../../85_job_scheduler/README.md) | 静查 | 两个调度示例均有 PLINK 1.9 --freq、状态与输出核查。未提交 SLURM 或 SGE 作业。 |

### 构建与导航

| 编号 | 复查对象 | 结论 | 位置 | 方法 | 证据、限制及建议 |
|---|---|---|---|---|---|
| [B01](knowledge-corrections.md#L112) | 先修知识页被误读成空元数据 | 通过 | [90_Recommended_Reading/basics.md](../../90_Recommended_Reading/basics.md) | 构建 | 两版构建均可生成先修页，开头已为一级标题。未见空元数据错误。 |
| [B02](knowledge-corrections.md#L113) | 站点构建报告 24 处导航或锚点问题 | 未通过 | [05_PCA L91](../../05_PCA/README.md#L91) | 构建＋解析 | 24 处链接中 22 处跨章 URL 在项目路径下解析错误。#references 正确，SMR 指向仓库源文件。需按发布目录验证 HTML。 |

## 文件完整性与验证边界

- 以修改报告的 136 条实际路径逐一核对文件、编号与日期。89 组中有多份副本的组均逐字节一致。Markdown、脚本和 Notebook 依各自格式检查末尾记录。VCF 与 PNG 使用元数据，TSV 与 snplist 通过同目录 README 追溯，未向数据文件追加文本。
- 修改过的 Shell 脚本通过 bash -n，Python 脚本可解析。执行了表内标出的代码段、合成数据测试和本地构建。未逐单元重跑全部 Notebook，未对全站图片、外部下载与在线服务逐一复验。
- 未完整运行 GCTA、VEP、ANNOVAR、METAL、真实权重 PRSlink、TwoSampleMR、SHAPEIT2、REGENIE、外部 liftOver、完整 SMR 和集群作业。实算结论仅限列明的输入、软件版本和测试环节。
- 复查前记录 358 个已有文件的 SHA-256、Git HEAD 与暂存条目，复查结束时核对一致。原审计与修改报告保留，原有 PRS 文件改名的暂存状态保留。仅新增本报告。

## Correction

2026-12-21 · 本次只读复查记录。表内建议尚未应用到教材、脚本、数据或旧报告。
