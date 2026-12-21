# GWASTutorial 全局知识审计报告

**2026-12-21 · [基准提交 b8d36bf](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770) · 中文维护报告**

## 优先处理的三处错误

先修正基因型编码、精细定位数据和 SMR 筛选，再更新依赖它们的示例。三处都能用仓库材料或极小输入复核。它们会改变读者得到的基因型、效应方向或候选名单。

| 定位 | 已核实的结果 | 修订验收 |
|---|---|---|
| [A01 · BED 解码](#a01) | 教材把四种编码中的三种写错 | 首位点得到 GG 4、GA 407、AA 91、缺失 2，与第 4 章 PLINK 表一致 |
| [A02 · 精细定位](#a02) | 随附 TSV 的 414 行中 177 行的 Z 与 BETA 异号 | 效应方向全部自洽，统计表与有符号 LD 逐位点同序、同向 |
| [A03 · SMR/HEIDI](#a03) | 两类缺失检验值都能通过当前过滤 | 缺失值不计作有效命中，单列无法评估的探针 |

共记录 **70 项**。按每项最主要的影响分级。同一问题出现在 README、站点页、Notebook 或图中只计一次。严重度衡量照搬示例的后果，不代表已经证实真实研究得出了错误结论。

| 优先级 | 数量 | 判断标准 |
|---|---:|---|
| [P0 严重](#p0) | 3 | 可直接产生错误的数据解释、方向或候选结果 |
| [P1 重要](#p1) | 33 | 模型、公式、关键前提或复现路径存在实质问题 |
| [P2 一般](#p2) | 29 | 条件、版本、解释或引用需要更正，影响取决于使用方式 |
| [P3 建议](#p3) | 5 | 教学示例、说明或可读性改进 |

[复算与边界](#methods) · [按章节查问题](#modules) · [图表记录](#plots) · [复核代码](#repro)

## 修订顺序与依赖

1. **先锁定数据和方向。** 统一参考组装、等位基因、表型编码和变异 ID。第 3 章文档错误不表示附带的 BED 已损坏，不应重写原始文件来迎合错误说明。
2. **接着复查关联分析。** 先修订第 5–6 章的亲缘筛选和 PC 列，核查拟合失败，再生成新的 lead、注释和精细定位结果。保留失败位点清单，解释模拟真值是否进入候选集。
3. **分别验证预测和因果解释。** 第 10 章先固定权重、阈值与患病率，再更新所有图表。第 16、17、45 章将未检验、未拒绝、支持共享信号和证明介导分开。
4. **最后同步读者可见版本。** 处理 PRS 大小写冲突，重新导出 Notebook 和图，核对摘要、示例与原始结果的一致性。报告本身不改写教材。

<a id="methods"></a>

## 覆盖范围与证据边界

以 Git 对象逐路径读取，覆盖 **67 个编号目录**、站点独有的第 27 章及首页。检查范围内有 **262 个教学文件路径，192 份不同内容**。完整基准树为 352 个文件。其余文件含样本数据、工具、模板和站点配置，按需要作为旁证，未计作 352 个独立教学单元。

| 类型 | 路径数 | 去除逐字节相同副本后 | 核查方式 |
|---|---:|---:|---|
| Markdown | 144 | 79 | 逐章核对概念、关键推导、实操步骤、引用及前后衔接，含空页 |
| Notebook | 20 | 15 | 解析全部源单元，跟踪关键中间变量与保存输出，单元号从 1 起，包含 Markdown |
| Shell、Python、METAL | 55 | 55 | 48 个 Shell 文件经 bash -n，6 个 Python 文件经 AST 解析，另核对 1 份 METAL 配置 |
| PNG、JPG | 38 | 38 | 查看本地图片缩略图，检查图意、阈值和正文对应关系 |
| Plotly HTML | 5 | 5 | 解码保存的轨迹、数组、分组与缺失格数，未运行前端交互 |

表中路径按文件类型计数。章节副本按 Git blob 去重。对于同名异文、导出页和历史表格，分别检查可见内容。未将本地显示的 `docs/PRS_evaluation.md` 修改当成第三份稿件。它的工作区内容与 Git 小写路径完全一致，归档中的大写路径则与 `10_PRS/PRS_evaluation.md` 相同。没有重置或覆盖用户工作区。

**如何复核**　 位置链接指向固定提交。每项先给出原文片段、公式或命令对应的具体问题，再给出验证或更正方法。链接指向核对的论文、软件规范或官方资料，代码和数字是否一致由仓库文件及复算判断。旧日志只代表当时运行，不能从今天的软件文档倒推出历史程序的运行结果。

**审计限制**　 这是逐章内容审查和有针对性的复算。外部论文、引用和远程插图按核心论断及风险抽查，未逐句或逐个 DOI 穷尽校验。未安装或运行完整 PLINK、GCTA、R、REGENIE、SMR、LDSC、MAGMA、相位推断及插补环境，未下载受限队列、参考面板或远程资源。没有把历史输出当成当前执行成功，也没有将未核实的外部数据问题计为已发生错误。

### 已复算的关键结果

| 对照 | 独立结果 | 对报告的意义 |
|---|---|---|
| 第 3、4 章首位点 | BED 前缀 6c 1b 01。有效样本 502，G 计数 415。固定等位基因计数的双侧 HWE 精确 P ≈ 4.86444459×10⁻⁶¹ | 第 4 章表值正确。代码缩进和纯合标签应单独改正 |
| 第 6、12 章 | 907,939 条成功，220,793 条失败。新窗口 379 条，N 为 488–496，ID 与 BIM 相对顺序一致。旧清单与 BIM 只有 77 个共同位点 | 区分跨版本不匹配与同次运行内的顺序，不能用旧表解释新图 |
| 第 8 章 | 由截距 1.0563、均值 1.2843 算得比值约 0.1980，日志为 0.1981 | 在输入显示精度下相容。该比值不是错误 SNP 的比例 |
| 第 10 章 | 固定 P=199/498，将 K 从 0.2 改为 0.4，转换因子 C 由 1.36137 变成 1.60847 | 仅比较 C，完整 R² 还有 θ 项，不能按两数比值直接缩放结果 |
| 第 11 章 | 实跑 manual_meta_ivw.py 并独立复算。第一组 βFE=0.075389、SE=0.023304、Q=1.335550、τ²=0。第二组 Q=8.929825、τ²=0.007481、βRE=0.120029、SE=0.056751 | 两组均与脚本相符。独立于 METAL 示例配置问题 |
| 第 15 章 | 运行 Notebook 第 5 单元函数。β=0.15、SE=0.02 得 0.148878。SE=0.03 时虽未过阈值仍返回 0.007527 | 应在求根前验证入选条件 |
| 第 20 章 | 按 Notebook 标准化表型、双侧 α=5×10⁻⁸，使用非中心 χ² 生存函数。频率、β、N 为 (0.5,0.2,2000) 时功效 0.825738，(0.1,0.1,20000) 时为 0.710244 | 连续表型例子的量级可重现 |
| 第 43 章 | 1,000,000 个变异共有 499,999,500,000 个无序异位点对。硬调用三次幂在 0、1、2 上均等于 3g²−2g | 组合数正确，高阶多项式另有可识别性限制 |

数值测试使用本机 Python 3，涉及 SciPy 的测试使用 Python 3.12.16、NumPy 2.3.5、SciPy 1.18.1。另扫描非重复 Markdown 中 129 个带 Python 标签、195 个带 Shell 标签的围栏。分别有 6 个及 18 个不能直接按相应解释器解析，多为 R、IPython 魔法命令、命令提示符、占位符或日志，未把这些数量直接算成知识错误。未标语言的 HWE 示例单独检查。

<a id="p0"></a>

## P0 · 严重（3 项）

<a id="a01"></a>

### A01 · 第 03 章 · 基因型 BED 的四种二位编码有三种写错

[`03_Data_formats/README.md` L341](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/03_Data_formats/README.md#L341) · [`04_Data_QC/README.md` L555-559](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/README.md#L555-L559) · [`04_Data_QC/README.md` L572-573](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/README.md#L572-L573)

按正文解码会把缺失读成杂合，把杂合读成第二等位基因纯合，把第二等位基因纯合读成缺失。第 4 章还把该例的两种纯合子标签对调。

**建议**　现代 variant-major BED 从每字节低位依次取两位。00、01、10、11 依次是 A1/A1、缺失、A1/A2、A2/A2。首位点 BIM 为 G、A，实测 GG 4、缺失 2、GA 407、AA 91。同步修改两章并加入往返测试。

**核查依据**　[PLINK 1.9 二进制规范](https://www.cog-genomics.org/plink/1.9/formats#bed) · [Wigginton 等，2005](https://pubmed.ncbi.nlm.nih.gov/15789306/)

<a id="a02"></a>

### A02 · 第 12 章 · 精细定位的预存效应方向不自洽

[`12_fine_mapping/sig_locus.tsv` L3](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/sig_locus.tsv#L3) · [`12_fine_mapping/README.md` L202-212](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/README.md#L202-L212) · [`12_fine_mapping/finemapping_susie.ipynb` 单元 19](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/finemapping_susie.ipynb)

414 条中 177 条 BETA 与 Z 异号。第 3 行 BETA 为 −0.12676477、SE 为 0.1341，商约 −0.9453，Z 却为 +0.945302。用 Z 或 BETA/SE 会得到不同的带符号输入。

**建议**　以 EA 为锚点追溯原始效应。交换等位基因时同步更新 BETA、Z、OR 和 EAF，校验与有符号 LD 一致。用各字段独立生成输入并比较。此项针对存档表，不能据此判定使用 BETA 的另一次运行已错。

**核查依据**　[SuSiE-RSS 方向诊断](https://stephenslab.github.io/susieR/articles/susierss_diagnostic.html)

<a id="a03"></a>

### A03 · 第 45 章 · 缺失的 HEIDI 或 SMR 结果会被计作命中

[`45_functional_interpretation/run_smr.sh` L55-62](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/run_smr.sh#L55-L62) · [`45_functional_interpretation/SMR.md` L225](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/SMR.md#L225) · [`45_functional_interpretation/SMR.md` L243-248](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/SMR.md#L243-L248)

条件显式放行第 20 列 NA，并把第 19 列用 +0 转为数值，随后报告 Pleiotropic hits。用原筛选式和阈值 0.0001 测试，(1e−6, NA) 和 (NA, 0.7) 都通过。未做出有效检验的探针会混入候选。

**建议**　按表头取值，先验证两列均为有限且在 [0,1] 的 P 值，再执行阈值。将 HEIDI 未评估、异质性显著、未拒绝三组分列，缺失 SMR 的行直接标为无法判定。

**核查依据**　[SMR 手册](https://yanglab.westlake.edu.cn/software/smr/download/SMR.pdf) · [SMR 多性状应用与限制](https://link.springer.com/article/10.1186/s13073-016-0338-4)

<a id="p1"></a>

## P1 · 重要（33 项）

<a id="a04"></a>

### A04 · 第 01 章 · 模拟的基因型前缀与随附文件不一致

[`01_Dataset/README.md` L75-81](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset/README.md#L75-L81) · [`01_Dataset/README.md` L135-142](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset/README.md#L135-L142) · [`01_Dataset/simulate.sh` L14-24](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset/simulate.sh#L14-L24)

ZIP 只含带 .missing 的 BED/BIM/FAM。模拟使用不带该后缀的前缀。请求 250/254 不等同于文件实得人数，B1 实测 250 例、252 对照、2 个 −9。

**建议**　标明模拟发生在加入缺失之前还是之后，提供相符输入、随机种子和病例计数。保留原始模拟记录，换输入须重新生成下游结果。

**核查依据**　[GCTA 模拟参数](https://yanglab.westlake.edu.cn/software/gcta/Simu.html)

<a id="a05"></a>

### A05 · 第 04 章 · HWE 代码块复制后无法运行

[`04_Data_QC/README.md` L497-559](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/README.md#L497-L559)

函数体与 def 同级，入口下的 print 也未缩进，解释器无法执行。独立精确计算与 PLINK 表一致，问题在示例排版。

**建议**　按 Python 层级恢复函数体和入口的缩进，增加零样本检查。以 (407,4,91) 返回约 4.86444×10⁻⁶¹ 为回归测试。

**核查依据**　[Wigginton 等，2005](https://pubmed.ncbi.nlm.nih.gov/15789306/)

<a id="a06"></a>

### A06 · 第 05/06 章 · 无亲缘样本的限制没有传递到关联步骤

[`05_PCA/run_pca.sh` L33-58](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/05_PCA/run_pca.sh#L33-L58) · [`05_PCA/README.md` L326](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/05_PCA/README.md#L326) · [`06_Association_tests/README.md` L175-176](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L175-L176) · [`06_Association_tests/run_association_test.sh` L21-30](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/run_association_test.sh#L21-L30)

KING 列表仅用于拟合 PCA，随后向所有样本投影。关联脚本以 clean 文件为输入，没有应用无亲缘名单，QC 脚本末步只额外排除了杂合度异常者。差异是流程未保证筛选，实际保留多少近亲尚未确定。

**建议**　普通回归显式传入 KING 保留名单，并核对与表型、协变量的交集和剩余亲缘对。保留相关个体时使用适合的混合模型。

**核查依据**　[PLINK 2 KING 输出](https://www.cog-genomics.org/plink/2.0/distance) · [PLINK 2 关联分析](https://www.cog-genomics.org/plink/2.0/assoc)

<a id="a07"></a>

### A07 · 第 06 章 · 二项逻辑回归误加线性残差

[`06_Association_tests/README.md` L82-86](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L82-L86)

普通模型写成 logit(p)=GβG+XβX+e。若 e 是独立残差，会变成另一种潜变量或随机效应模型。

**建议**　写 Yᵢ 服从 Bernoulli(pᵢ)，logit(pᵢ)=α+gᵢβ+Cᵢγ。说明 PLINK 1/2 表型与事件指示变量的对应，exp(β) 为每个效应等位基因的条件 OR。

**核查依据**　[Penn State 逻辑回归](https://online.stat.psu.edu/stat800/Lesson10) · [PLINK 2 关联分析](https://www.cog-genomics.org/plink/2.0/assoc)

<a id="a08"></a>

### A08 · 第 06 章 · 示例漏掉第一主成分

[`06_Association_tests/README.md` L119-122](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L119-L122) · [`06_Association_tests/README.md` L150-161](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L150-L161) · [`06_Association_tests/run_association_test.sh` L16-27](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/run_association_test.sh#L16-L27) · [`14_gcta_greml/3_gcta_reml.sh` L13](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/14_gcta_greml/3_gcta_reml.sh#L13)

第 5 列才是 PC1_AVG，6–10 选中了 PC2–PC6。第 14 章用的是 5–9。日志中的五个协变量不能证明使用了前五个 PC。

**建议**　若要校正前五个 PC，按 PC1_AVG 到 PC5_AVG 的实际表头显式指定名称并打印入模列。重算关联和下游结果，勿直接替换表头。

**核查依据**　[PLINK 2 数据输入](https://www.cog-genomics.org/plink/2.0/input)

<a id="a09"></a>

### A09 · 第 06/12 章 · 大批拟合失败需要在解释关联结果前报告

[`06_Association_tests/README.md` L195-202](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L195-L202) · [`06_Association_tests/README.md` L228-243](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L228-L243) · [`06_Association_tests/README.md` L323-333](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L323-L333) · [`12_fine_mapping/finemapping_susie.ipynb` 单元 8](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/finemapping_susie.ipynb) · [`docs/finemapping_susie.md` L857](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/finemapping_susie.md#L857)

随附压缩结果共 1,128,732 条，220,793 条 FIRTH_CONVERGE_FAIL，占 19.56%。模拟位点 2:55620927:G:A 也在其中。第 12 章已提醒，但第 6 章未量化失败率。第 196 行还把复现旧输出用的 firth-residualize 与 single-prec-cc 写成新版的必需项。官方文档把它们列为可选的加速和单精度设置。

**建议**　把成功、失败和未检验分开汇总，按频率、缺失率和区域诊断。先对失败位点用双精度、去除残差化等设置分步复核，勿预设失败原因。比较可信集时显式说明因果位点不在候选中。

**核查依据**　[PLINK 2 关联分析](https://www.cog-genomics.org/plink/2.0/assoc) · [SuSiE-RSS 方向诊断](https://stephenslab.github.io/susieR/articles/susierss_diagnostic.html)

<a id="a10"></a>

### A10 · 第 07 章 · VEP 的默认输入并未提交

[`07_Annotation/README.md` L164](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/07_Annotation/README.md#L164) · [`07_Annotation/2_vep.sh` L19-26](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/07_Annotation/2_vep.sh#L19-L26)

正文说附带 vep_sample.vcf，基准树中不存在。脚本会在启动 VEP 前终止，无法对照两种注释方法。

**建议**　提供可验证的 GRCh37 小 VCF 或从同一组 SNV 生成它，核验 CHROM、POS、REF、ALT 和组装版本。

**核查依据**　[VCF 4.3 规范](https://samtools.github.io/hts-specs/VCFv4.3.pdf)

<a id="a11"></a>

### A11 · 第 10 章 · 评分阈值在表和图中错标十倍

[`10_PRS/clumping.sh` L25-38](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/clumping.sh#L25-L38) · [`10_PRS/prs_tutorial.ipynb` 单元 3](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/prs_tutorial.ipynb) · [`docs/prs_evaluation.ipynb` 单元 3](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_evaluation.ipynb) · [`docs/prs_tutorial.md` L28](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_tutorial.md#L28) · [`docs/prs_evaluation.md` L22](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_evaluation.md#L22)

0.001 输入被命名为 0.01，两条评估路径均有此问题。ROC 图和分布图继承了错误标签，不能把相应表现归给 P≤0.01。

**建议**　由 range_list 自动生成读取路径和标签。重建结果表、ROC 及直方图，核对 0.001 与 0.01 是否作为独立阈值存在。

**核查依据**　[PLINK 2 评分](https://www.cog-genomics.org/plink/2.0/score)

<a id="a12"></a>

### A12 · 第 10 章 · 易感性尺度的患病率与模拟设定不符

[`01_Dataset/t2d/simulate.sh` L12](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset/t2d/simulate.sh#L12) · [`01_Dataset/t2d/1kgeas_t2d.log` L12-16](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset/t2d/1kgeas_t2d.log#L12-L16) · [`10_PRS/prs_tutorial.ipynb` 单元 9](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/prs_tutorial.ipynb) · [`docs/prs_evaluation.ipynb` 单元 8](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_evaluation.ipynb) · [`docs/prs_tutorial.md` L200](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_tutorial.md#L200) · [`docs/prs_evaluation.md` L156](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_evaluation.md#L156)

模拟 K=0.4、h²=0.2，评估 set_k 却为 0.2。若评估该模拟总体，易感性尺度 R² 会变。AUC 不使用这个转换。

**建议**　以 K=0.4 重算，并从各模型实际纳入者计算样本病例比例 P。若有意外推至 K=0.2，须标成敏感性分析并说明目标总体。

**核查依据**　[GCTA 模拟参数](https://yanglab.westlake.edu.cn/software/gcta/Simu.html) · [Lee 等，2012](https://pubmed.ncbi.nlm.nih.gov/22714935/)

<a id="a13"></a>

### A13 · 第 10 章 · 两套 PRS 评估流程的输入和分母不同

[`10_PRS/README.md` L223-247](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/README.md#L223-L247) · [`10_PRS/prs_tutorial.ipynb` 单元 3](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/prs_tutorial.ipynb) · [`docs/prs_evaluation.md` L16-22](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_evaluation.md#L16-L22) · [`docs/prs_evaluation.md` L198-201](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_evaluation.md#L198-L201) · [`docs/prs_tutorial.md` L274-280](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_tutorial.md#L274-L280)

主流程生成 .sscore，旧流程读取 .profile。两张表分别为 199/498、200/502。大小写不同的 PRS_evaluation.md 与 prs_evaluation.md 还会在本机落在同一文件上。

**建议**　为理论页和旧示例使用区分明确的文件名。记录版本、评分分母、样本交集、缺失处理和排除人数，旧结果需注明来源，避免当成复现结果。

**核查依据**　[PLINK 2 评分](https://www.cog-genomics.org/plink/2.0/score)

<a id="a14"></a>

### A14 · 第 10 章 · 同一批样本的多阈值表不能直接作为泛化性能

[`10_PRS/prs_tutorial.ipynb` 单元 9-13](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/prs_tutorial.ipynb) · [`docs/prs_tutorial.md` L274-280](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/prs_tutorial.md#L274-L280) · [`01_Dataset/t2d/extract.sh` L2-3](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset/t2d/extract.sh#L2-L3) · [`10_PRS/extract.sh` L2-5](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/extract.sh#L2-L5)

示例在同一数据上评估多个阈值，没有展示独立测试。表型模拟和评分还都涉及 T2D 汇总效应。若据此挑最优阈值并报告预测性能，会有选择偏差。仅凭文件名无法确定两份外部权重是否相同。

**建议**　将现有结果标为模拟演示及样本内表现。披露权重来源和重叠，调参用验证集或嵌套交叉验证，锁定后在独立样本报告区分度、校准和区间。

**核查依据**　[Choi 等，PRS 分析指南](https://pmc.ncbi.nlm.nih.gov/articles/PMC7612115/)

<a id="a15"></a>

### A15 · 第 11 章 · METAL 示例无法按说明复现 IVW

[`11_meta_analysis/README.md` L121-132](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/11_meta_analysis/README.md#L121-L132) · [`11_meta_analysis/GlucoseExample/metal.txt` L6-11](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/11_meta_analysis/GlucoseExample/metal.txt#L6-L11) · [`11_meta_analysis/GlucoseExample/metal.txt` L32-63](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/11_meta_analysis/GlucoseExample/metal.txt#L32-L63)

引用的 meta_input.txt 不存在。随附 metal.txt 将 SCHEME STDERR 注释掉，默认是按样本量加权的 Z 法。即使给出了 STDERR 列也不会自动变成逆方差加权。

**建议**　提供可运行的配置名。尺度一致时启用 SCHEME STDERR，核对每个研究的效应、SE 和等位基因。若保留原配置，说明结果为合并 Z。

**核查依据**　[METAL 权重与方案](https://csgwiki.sph.umich.edu/wiki/METAL_Documentation) · [Cochrane 第 10 章](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)

<a id="a16"></a>

### A16 · 第 12 章 · 教程、存档表、Notebook 使用了不同的精细定位输入

[`12_fine_mapping/README.md` L183-224](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/README.md#L183-L224) · [`12_fine_mapping/calculate_ldr.sh` L10-15](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/calculate_ldr.sh#L10-L15) · [`12_fine_mapping/finemapping_susie.ipynb` 单元 14](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/finemapping_susie.ipynb) · [`docs/finemapping_susie.md` L583](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/finemapping_susie.md#L583)

正文窗口下界 55,074,452，展示首行却是 54,535,206。预存清单有 414 个 ID，随附 BIM 只匹配 77 个。Notebook 以 55,513,738 为中心，生成 379 个。直接用预存清单和表会造成 77×77 对 414 的维度冲突。

**建议**　统一一个数据版本，从同一次关联重建表和清单。在拟合前按 LD 实际顺序比对 ID、EA、缺失和矩阵维度，任何一项不符即停止。将历史示例移至单独目录。

**核查依据**　[PLINK 1.9 LD](https://www.cog-genomics.org/plink/1.9/ld) · [SuSiE-RSS 方向诊断](https://stephenslab.github.io/susieR/articles/susierss_diagnostic.html)

<a id="a17"></a>

### A17 · 第 12 章 · SuSiE-RSS 的硬编码样本量超过所有有效位点

[`12_fine_mapping/README.md` L349-357](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/README.md#L349-L357) · [`12_fine_mapping/finemapping_susie.ipynb` 单元 38](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping/finemapping_susie.ipynb) · [`docs/finemapping_susie.md` L652-662](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/finemapping_susie.md#L652-L662) · [`docs/finemapping_susie.md` L756-760](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/finemapping_susie.md#L756-L760)

演示运行写死 n=503，379 个有效位点的 OBS_CT 为 488–496，LD 参考为 504 人。取首行 N 也不能消除逐位点缺失和病例对照模型差异。

**建议**　优先使用共同样本和一致协变量得到匹配统计量。若用外部 LD 或近似 n，说明二分类近似、N 的依据及敏感性，做 Z–LD 一致性诊断。

**核查依据**　[susie rss 参数](https://stephenslab.github.io/susieR/reference/susie_rss.html) · [SuSiE-RSS 方向诊断](https://stephenslab.github.io/susieR/articles/susierss_diagnostic.html)

<a id="a18"></a>

### A18 · 第 14 章 · 随附 GREML 日志与当前教程不对应

[`14_gcta_greml/1kg_eas.log` L12-26](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/14_gcta_greml/1kg_eas.log#L12-L26) · [`14_gcta_greml/3_gcta_reml.sh` L10-20](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/14_gcta_greml/3_gcta_reml.sh#L10-L20) · [`14_gcta_greml/README.md` L234-243](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/14_gcta_greml/README.md#L234-L243) · [`14_gcta_greml/README.md` L274](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/14_gcta_greml/README.md#L274)

日志为 K=0.4、201 例及 302 对照。脚本为 K=0.5，正文最终 498 人。当前 B1 文件只有 502 个有效值。无法将该日志当成当前材料的运行证据。

**建议**　按 IID 对齐后明确列出每一步的分母，重跑并存储版本、命令、输入校验值和日志。旧日志标为历史结果。

**核查依据**　[GCTA 模拟参数](https://yanglab.westlake.edu.cn/software/gcta/Simu.html) · [Yang 等，GCTA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014363/)

<a id="a19"></a>

### A19 · 第 15 章 · 校正示例包含不满足截断条件的观测

[`15_winners_curse/README.md` L102-109](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/15_winners_curse/README.md#L102-L109) · [`15_winners_curse/py_wc_correction.ipynb` 单元 11](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/15_winners_curse/py_wc_correction.ipynb) · [`15_winners_curse/py_wc_correction.ipynb` 单元 13](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/15_winners_curse/py_wc_correction.ipynb) · [`15_winners_curse/py_wc_correction.ipynb` 单元 16](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/15_winners_curse/py_wc_correction.ipynb)

文字限制为显著命中，示例却对 0.15/0.03=5 及更低 Z 执行校正。双侧 5×10⁻⁸ 的临界值约为 5.451。

**建议**　按实际选择规则过滤。函数拒绝未入选点或返回缺失，在曲线上标出可用区间。说明按区域取最大值与单纯按阈值截断不同。

**核查依据**　[Ghosh 等，2008](https://pubmed.ncbi.nlm.nih.gov/18423522/)

<a id="a20"></a>

### A20 · 第 16 章 · Steiger 方向检验的输入与输出不闭合

[`16_mendelian_randomization/README.md` L309-319](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/README.md#L309-L319) · [`16_mendelian_randomization/README.md` L540-563](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/README.md#L540-L563) · [`16_mendelian_randomization/TwoSampleMR.ipynb` 单元 3](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/TwoSampleMR.ipynb) · [`16_mendelian_randomization/TwoSampleMR.ipynb` 单元 13-14](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/TwoSampleMR.ipynb) · [`docs/TwoSampleMR.md` L67-81](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/TwoSampleMR.md#L67-L81) · [`docs/TwoSampleMR.md` L634-643](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/TwoSampleMR.md#L634-L643)

正文未读取结局频率却使用 eaf.outcome。Notebook 读取 N 却设置小写 n。导出日志提示相关系数未齐全，并警告近似计算假设为定量性状。快照中 steiger_pval 为 NA，TRUE 只表示两侧解释度的排序，不能给出显著性结论。

**建议**　显式提供两侧样本量与效应等位基因频率，核验病例数、对照数和人群患病率。对缺失 P 做失败检查，并讨论测量误差对方向的影响。

**核查依据**　[TwoSampleMR 相关转换](https://mrcieu.github.io/TwoSampleMR/reference/get_r_from_lor.html) · [directionality test](https://mrcieu.github.io/TwoSampleMR/reference/directionality_test.html) · [Hemani 等，2017](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1007081)

<a id="a21"></a>

### A21 · 第 16 章 · 暴露和结局的变异标识、链方向与患病率缺少核验

[`16_mendelian_randomization/README.md` L283-300](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/README.md#L283-L300) · [`16_mendelian_randomization/README.md` L309-328](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/README.md#L309-L328) · [`16_mendelian_randomization/README.md` L547-554](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/README.md#L547-L554)

暴露用 rsids，结局用 SNPID。同仓库 T2D 处理示例还需要将坐标映射到 rsID。action=1 假定正链。0.26 很接近 45,383/177,415，不能据此认定是人群患病率。

**建议**　先打印 ID 格式、匹配数和回文 SNP 处理记录，核验基因组版本与正链证据。给出目标人群 K 的来源并做敏感性分析。未取得两份外部原始表，不断言已经错配。

**核查依据**　[harmonise data](https://mrcieu.github.io/TwoSampleMR/reference/harmonise_data.html) · [TwoSampleMR 相关转换](https://mrcieu.github.io/TwoSampleMR/reference/get_r_from_lor.html)

<a id="a22"></a>

### A22 · 第 17 章 · 单因果模型与多信号模型的输入混在一起

[`17_colocalization/README.md` L29-31](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/17_colocalization/README.md#L29-L31) · [`17_colocalization/README.md` L35-48](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/17_colocalization/README.md#L35-L48) · [`17_colocalization/README.md` L84-90](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/17_colocalization/README.md#L84-L90)

基础 coloc.abf 不要求 LD 矩阵。只列 beta、varbeta、snp 会遗漏性状类型。SuSiE 路径才需要对齐的 LD。共定位本身不能确定表达介导了结局。

**建议**　分别给出最小输入。明确 type、varbeta=SE²、定量性状 sdY 或估计它所需的 N 和 MAF。用 check_dataset 验证。H4 解释限定在模型、区域与先验下。

**核查依据**　[coloc 数据要求](https://chr1swallace.github.io/coloc/articles/a02_data.html) · [SuSiE 共定位](https://chr1swallace.github.io/coloc/articles/a06_SuSiE.html)

<a id="a23"></a>

### A23 · 第 18 章 · 条件分析的剂量方向和样本拼接说明有误

[`18_Conditioning_analysis/README.md` L62-76](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/18_Conditioning_analysis/README.md#L62-L76)

PLINK 2 的 --export A 默认计数 REF，不能概括为 major。直接 paste 协变量和样本行在排序不同时会把别人的剂量配给受试者。

**建议**　检查 .raw 列名，需要时用 --export-allele。按 FID/IID 做一对一连接，检查重复与缺失。有截距且倍性固定时反向编码只改变条件项参数化，不能据此忽略配对。

**核查依据**　[PLINK 2 导出规则](https://www.cog-genomics.org/plink/2.0/data#export)

<a id="a24"></a>

### A24 · 第 19 章 · D′ 被解释为发生重组的单倍型比例

[`19_ld/README.md` L75-91](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/19_ld/README.md#L75-L91)

D′ 是按频率界限标准化的连锁不平衡量，不能反推重组比例。负 D 分支使用负分母，因此给出绝对值。r² 是相关系数的平方。

**建议**　标明采用绝对值还是有符号 D′、D=0 和单态边界。举例 pA=pB=0.5、pAB=0.5 时绝对 D′=1，表示完全 LD，不能解释成 100% 重组。

**核查依据**　[Slatkin，2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC5124487/)

<a id="a25"></a>

### A25 · 第 26 章 · 秩逆正态变换和残差法被写成无条件保证

[`26_normalization/README.md` L37-61](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/26_normalization/README.md#L37-L61) · [`26_normalization/README.md` L91-118](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/26_normalization/README.md#L91-L118)

边际分位数近似正态不能保证条件残差正态或 I 类错误受控。只对表型残差化后直接回归原始基因型，在基因型与协变量相关时也不等于联合拟合。

**建议**　区分直接和间接 INT，说明并列秩、协变量再调整、批次与相关结构。线性模型用联合拟合或对两侧作一致残差化并正确计算自由度。

**核查依据**　[McCaw 等，INT 模型](https://pmc.ncbi.nlm.nih.gov/articles/PMC8643141/)

<a id="a26"></a>

### A26 · 第 28 章 · 亲缘系数公式多了一倍

[`28_relatedness/README.md` L28-49](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/28_relatedness/README.md#L28-L49) · [`28_relatedness/README.md` L98](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/28_relatedness/README.md#L98) · [`04_Data_QC/README.md` L765-767](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/README.md#L765-L767) · [`28_relatedness/README.md` L110-115](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/28_relatedness/README.md#L110-L115)

正文给 φ=Z₁/2+Z₂，随后又令 r=2φ。按此亲子 φ=0.5、同卵双生 φ=1，与本章 KING 列表和第 4 章冲突。还将常用加性 GRM 直接等同于亲缘矩阵。

**建议**　对无近交常染色体对，φ=Z₁/4+Z₂/2，r=2φ，PI_HAT 估计后者。区分对角线约 1 的标准加性 GRM 与约 0.5 的亲缘矩阵，说明频率和归一化约定。

**核查依据**　[Manichaikul 等，KING 表 1](https://www.cog-genomics.org/static/pdf/Manichaikuletal2010.pdf) · [Yang 等，GCTA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014363/)

<a id="a27"></a>

### A27 · 第 30 章 · SHAPEIT2 所需的位点清单未随仓库发布

[`30_phasing/README.md` L48](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/30_phasing/README.md#L48) · [`30_phasing/Phasing.md` L227](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/30_phasing/Phasing.md#L227) · [`30_phasing/phasing_shapeit2.sh` L14-45](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/30_phasing/phasing_shapeit2.sh#L14-L45)

正文称已随附 chr22_phase1_shapeit_panel_positions.txt，Git 树中无此文件。读取失败时 awk 循环不会填充集合，仍可能产生空提取列表。

**建议**　从指定版本 legend 按列生成清单，记录坐标系。检查文件可读、交集非空、等位基因对及多等位冲突。Eagle 与 SHAPEIT 比较限于共同位点。

**核查依据**　[VCF 4.3 规范](https://samtools.github.io/hts-specs/VCFv4.3.pdf)

<a id="a28"></a>

### A28 · 第 31 章 · VCF 剂量导入语法错误

[`31_imputation/Imputation.md` L323-334](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/31_imputation/Imputation.md#L323-L334)

--dosage DS 不是 PLINK 2 的 VCF 剂量字段选择写法。仅导入 GT 也无法重现期望剂量。

**建议**　改为 plink2 --vcf imputed.vcf.gz dosage=DS --make-pgen --out imputed.dosage。检查 FORMAT/DS，选一个非整数剂量做读回测试。

**核查依据**　[PLINK 2 数据输入](https://www.cog-genomics.org/plink/2.0/input)

<a id="a29"></a>

### A29 · 第 32 章 · REGENIE 把本数据的 ALT 指作 REF

[`32_whole_genome_regression/run_step2.sh` L3-12](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/run_step2.sh#L3-L12) · [`32_whole_genome_regression/README.md` L235-251](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/README.md#L235-L251) · [`32_whole_genome_regression/Visualization_regenie.ipynb` 单元 6](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/Visualization_regenie.ipynb)

基准 BIM 的 1,235,116 行 A2 全等于变异 ID 中的 REF。--ref-first 使 A1 成为参照。第 6 单元的 1:14930:A:G 显示 EA=A。与按 ALT 计数的结果直接合并会颠倒方向。

**建议**　先以相同组装的 FASTA 核实 REF。此 BIM 按末列为 REF 使用，或保留相反编码并显式对齐 EA、BETA、频率和 OR。反向编码本身不代表检验无效。

**核查依据**　[REGENIE 参数与输出](https://rgcgithub.github.io/regenie/options/) · [PLINK 1.9 二进制规范](https://www.cog-genomics.org/plink/1.9/formats#bed)

<a id="a30"></a>

### A30 · 第 32 章 · 混合模型的方差尺度与设计矩阵不相容

[`32_whole_genome_regression/README.md` L97-103](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/README.md#L97-L103) · [`14_gcta_greml/README.md` L33-48](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/14_gcta_greml/README.md#L33-L48) · [`33_linear_mixed_model/README.md` L27-35](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/33_linear_mixed_model/README.md#L27-L35)

如果 u 的协方差是 σg²I，则 Wu 的协方差是 σg²WWᵀ。原表又除以 N，二者不能同时成立。WGR 一侧还让不同列数的 X、W 共用 β。

**建议**　令 W 有 M 个标准化标记，A=WWᵀ/M，Var(u)=σg²I/M。明确标记数与样本数，固定效应另用 α。在第 33 章纳入截距和协变量，区分显式构造 GRM 与模型本身。

**核查依据**　[Yang 等，GCTA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014363/) · [REGENIE 参数与输出](https://rgcgithub.github.io/regenie/options/)

<a id="a31"></a>

### A31 · 第 35 章 · 带协变量的得分检验少了投影项

[`35_saddlepoint_approximation/README.md` L80-89](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/35_saddlepoint_approximation/README.md#L80-L89) · [`35_saddlepoint_approximation/README.md` L158-166](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/35_saddlepoint_approximation/README.md#L158-L166)

将原始 0/1/2 剂量直接用于分母，没有扣除拟合截距和协变量的影响。即使只有截距，把所有 G 加常数也会改变该分母。

**建议**　独立二项模型令 V=diag(μᵢ(1−μᵢ))，X 含截距。计算 G̃=G−X(XᵀVX)⁻¹XᵀVG，分母用 √(G̃ᵀVG̃)，鞍点累积量也使用校正权重。混合模型另按其方差结构处理。

**核查依据**　[Dey 等，2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5501775/)

<a id="a32"></a>

### A32 · 第 37 章 · liftOver 未映射原因与记录错位，另一路又重复计数

[`37_liftover/liftover_from_bim.py` L449-476](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/37_liftover/liftover_from_bim.py#L449-L476) · [`37_liftover/liftover_chr1_example.sh` L80-86](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/37_liftover/liftover_chr1_example.sh#L80-L86) · [`37_liftover/EXAMPLES.md` L33-36](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/37_liftover/EXAMPLES.md#L33-L36)

UCSC 先写井号原因行，再写原记录。Python 遇到原因时却使用上一条坐标，首条原因会丢失，末条可能成为 unknown。Shell 的 wc -l 把原因也算入失败数。

**建议**　先缓存原因，读到下一条 BED 时绑定并清空。只计数据行。用两个不同原因连续失败的样例核查 ID、原因与总数。映射失败不能单独证明序列已删除。

**核查依据**　[UCSC liftOver 源码](https://github.com/ucscGenomeBrowser/kent/blob/master/src/hg/lib/liftOver.c)

<a id="a33"></a>

### A33 · 第 43 章 · 高次离散基因型项会产生精确共线性

[`43_nonlinear_gwas/README.md` L47-53](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/43_nonlinear_gwas/README.md#L47-L53) · [`43_nonlinear_gwas/README.md` L96-104](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/43_nonlinear_gwas/README.md#L96-L104)

对硬调用基因型 g∈{0,1,2}，恒有 g³=3g²−2g。P≥3 时给出的交互幂次列线性相关，增大样本量也不能使每个系数可识别。a=b 的平方项还含单个位点非加性成分。

**建议**　区分硬调用与连续剂量。硬调用用加性与显性基、相应主效应和满秩交互，检查设计矩阵秩。区分核整体检验和逐项系数解释，说明是否纳入对角项。

**核查依据**　[Fu 等，QuadKAST](https://pubmed.ncbi.nlm.nih.gov/39209554/)

<a id="a34"></a>

### A34 · 第 50 章 · 手算杂合度时混用 PED 与 TPED

[`50_step_by_step/step_by_step.ipynb` 单元 29](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/50_step_by_step/step_by_step.ipynb) · [`50_step_by_step/step_by_step.ipynb` 单元 51](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/50_step_by_step/step_by_step.ipynb) · [`50_step_by_step/step_by_step.ipynb` 单元 68-71](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/50_step_by_step/step_by_step.ipynb)

第 29 单元的 ped 为一位点多样本，第 51 单元载入的 tped 才是一人多位点。第 68 单元用 ped 的 IID 匹配 SNP ID，再比较性别与表型列。已存输出第 69 单元为 0。

**建议**　在 tped 按第 2 列变异 ID 取非缺失剪枝位点，比较第 5、6 列。核对 N、O(HOM)、E(HOM) 和 F，再与同一人的 --het 输出比较。

**核查依据**　[PLINK 1.9 二进制规范](https://www.cog-genomics.org/plink/1.9/formats#bed) · [PLINK 1.9 统计命令](https://www.cog-genomics.org/plink/1.9/basic_stats)

<a id="a35"></a>

### A35 · 第 55 章 · 将对照风险低于 10% 当成 OR 近似 RR 的充分条件

[`55_measure_of_effect/README.md` L75-81](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/55_measure_of_effect/README.md#L75-L81)

若对照风险 0.09、暴露风险 0.50，RR=5.56，OR=10.11。原规则在这个例子上高估约 82%。

**建议**　说明需两组风险都低或近似误差可接受。对同一未调整二乘二表，RR=OR/(1−p₀+p₀×OR)。病例对照抽样比例不能充当总体 p₀。

**核查依据**　[BMJ 对 OR 的解释](https://www.bmj.com/content/316/7136/989)

<a id="a36"></a>

### A36 · 第 95 章 · 从 BED 严格掩码转到 PLINK 区间缺少边界转换

[`95_Assignment/README.md` L121-130](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/95_Assignment/README.md#L121-L130) · [`95_Assignment/04_extract_strict_mask.sh` L9-15](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/95_Assignment/04_extract_strict_mask.sh#L9-L15) · [`38_coordinate_system/README.md` L85-93](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/38_coordinate_system/README.md#L85-L93)

直接把 BED 传给 --make-set。BED 是 0 起点半开，PLINK 1.9 需要带集合名的闭区间。原文件若只有三列还缺集合名。

**建议**　先核实文件的实际列数、组装和坐标约定。标准 BED 的 [s,e) 映射为 s+1 至 e，并加集合名。以 [100,101) 只保留 POS=101 为测试。

**核查依据**　[PLINK 1.9 集合输入](https://www.cog-genomics.org/plink/1.9/input#make_set) · [UCSC BED 规范](https://genome-blog.gi.ucsc.edu/blog/2016/12/12/the-ucsc-genome-browser-coordinate-counting-systems/)

<a id="p2"></a>

## P2 · 一般（29 项）

<a id="a37"></a>

### A37 · 第 00 章 · 测序覆盖和孟德尔性状的描述过于绝对

[`00_Introduction/README.md` L65-72](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/00_Introduction/README.md#L65-L72) · [`00_Introduction/README.md` L107-116](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/00_Introduction/README.md#L107-L116)

WGS 的目标范围不保证每个位点都可靠可调用。基因数与变异数被放进同一行比较，孟德尔遗传也可能有外显不全和可变表现。

**建议**　区分目标序列、实际覆盖与可调用区。表格分别列致因基因数、变异架构、遗传方式、外显率与环境修饰。

**核查依据**　[MedlinePlus 外显率](https://medlineplus.gov/genetics/understanding/inheritance/penetranceexpressivity/) · [千人基因组，2015](https://www.nature.com/articles/nature15393)

<a id="a38"></a>

### A38 · 第 01 章 · 下载命令可能在写完前解压

[`01_Dataset/download_sampledata.sh` L2-3](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset/download_sampledata.sh#L2-L3)

下载 URL 中未引用的 & 会让 Bash 将前一段放到后台，解压可能只看到不完整文件。

**建议**　给 URL 加引号，检查下载退出码和归档完整性。本仓库已附 ZIP，优先用本地文件复核。

**核查依据**　[Bash 异步列表](https://www.gnu.org/software/bash/manual/html_node/Lists.html)

<a id="a39"></a>

### A39 · 第 04 章 · LD 剪枝及热图需交代默认筛选

[`04_Data_QC/README.md` L605-611](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/README.md#L605-L611) · [`04_Data_QC/README.md` L908-912](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/README.md#L908-L912) · [`04_Data_QC/plot_missing_rate_interactive.py` L172-215](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/plot_missing_rate_interactive.py#L172-L215) · [`04_Data_QC/run_QC.sh` L54-58](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC/run_QC.sh#L54-L58)

滑窗阈值不能保证统计独立。图明确区分未记录，但默认 --r2 表只保留窗口中达到阈值的配对。10×10 图实测有 48 个空格，即 24 个未记录的无序配对。

**建议**　使用“降低局部相关性”的措辞。讲完整矩阵时指定同一组位点并输出 square，或显式调整窗口和 --ld-window-r2。勿将空白填成 0。

**核查依据**　[PLINK 1.9 LD](https://www.cog-genomics.org/plink/1.9/ld)

<a id="a40"></a>

### A40 · 第 05 章 · 把祖源离群样本一概排除

[`05_PCA/README.md` L68-70](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/05_PCA/README.md#L68-L70)

PC 离群可能是样本错误、批次效应，也可能是目标人群中的真实祖源。统一剔除会改变目标总体。

**建议**　先定义目标人群和 QC 标准，结合批次、亲缘及参考样本判断。说明分层、多祖源建模或排除规则，并给出敏感性分析。

**核查依据**　[Peterson 等，多祖源研究](https://pubmed.ncbi.nlm.nih.gov/31607513/)

<a id="a41"></a>

### A41 · 第 08 章 · 跨性状回归截距少了样本重叠定义

[`08_LDSC/README.md` L308-324](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/08_LDSC/README.md#L308-L324)

公式使用 Nₛ，符号表没有定义。ρ 仅写成表型相关，读者难以区分共享样本项和遗传协方差。

**建议**　注明 Nₛ 为重叠样本数，ρ 为相关假设下重叠样本的表型相关。给出无重叠且无相关混杂的特例，说明何时不宜强制截距为零。

**核查依据**　[LDSC 官方教程](https://github.com/bulik/ldsc/wiki/Heritability-and-Genetic-Correlation) · [Bulik-Sullivan 等，2015](https://pubmed.ncbi.nlm.nih.gov/26414676/)

<a id="a42"></a>

### A42 · 第 09 章 · 染色体子集改变了竞争性通路检验的背景

[`09_Gene_based_analysis/0_format.sh` L8-9](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/09_Gene_based_analysis/0_format.sh#L8-L9) · [`09_Gene_based_analysis/2_gene_based_tests.sh` L4-7](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/09_Gene_based_analysis/2_gene_based_tests.sh#L4-L7) · [`09_Gene_based_analysis/3_gene_set_tests.sh` L3-6](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/09_Gene_based_analysis/3_gene_set_tests.sh#L3-L6) · [`09_Gene_based_analysis/README.md` L76-85](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/09_Gene_based_analysis/README.md#L76-L85)

只提取 chr3 并把该基因结果送入竞争性检验，比较背景受限于可用基因。不能直接外推为全基因组富集。

**建议**　标明仅作运行演示。正式分析应预先定义全基因组背景、有效基因集合及多重校正，并记录每个集合实际纳入的基因数。

**核查依据**　[de Leeuw 等，MAGMA](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1004219)

<a id="a43"></a>

### A43 · 第 10 章 · PRS 求和下标和弹性网范数含糊

[`10_PRS/README.md` L32-35](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/README.md#L32-L35) · [`10_PRS/README.md` L275-278](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/README.md#L275-L278)

M 个位点若从 0 累加至 M 会多一项。正则项只写同一范数的一次和平方，读者可能误实现为两个 L2 项。

**建议**　改成 i=1…M。写明 λ₁∑绝对值与 λ₂∑平方，截距不惩罚。二分类拟合用相应负对数似然。

**核查依据**　[弹性网目标函数](https://sklearn.org/stable/modules/generated/sklearn.linear_model.ElasticNet.html) · [PLINK 2 评分](https://www.cog-genomics.org/plink/2.0/score)

<a id="a44"></a>

### A44 · 第 10 章 · 易感性 R² 的 R 代码混有占位文本和数学字符

[`10_PRS/PRS_evaluation.md` L93-117](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/PRS_evaluation.md#L93-L117) · [`10_PRS/PRS_evaluation.md` L123-153](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS/PRS_evaluation.md#L123-L153)

L_M 与 L_full、Z 与 z 不统一。nt = total number … 不是可运行赋值，lm(y∼g) 使用了数学符号。代码的观测尺度 R² 来自线性模型，不能默认代入上一节的 Nagelkerke 值。

**建议**　改用实际数据计算 nt、P，明确 K 来源，用 lm(y ~ g) 和一致符号，单独解释各种 R² 的定义和适用转换。

**核查依据**　[Lee 等，2012](https://pubmed.ncbi.nlm.nih.gov/22714935/) · [R 线性模型](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/lm.html)

<a id="a45"></a>

### A45 · 第 13 章 · 遗传方差分解隐含独立性条件

[`13_heritability/README.md` L18-21](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/13_heritability/README.md#L18-L21) · [`13_heritability/README.md` L45-58](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/13_heritability/README.md#L45-L58)

“任意表型”都可省略基因与环境协方差的说法不成立。显性和隐性也不应机械拆成彼此独立的方差分量。

**建议**　对 P=G+E 先写全式，加 2Cov(G,E)，交代何时简化。区分加性、显性偏差和上位性，注明 SNP 遗传力所依赖的群体、标记集合和模型。

**核查依据**　[Visscher 等，2008](https://pubmed.ncbi.nlm.nih.gov/18319743/) · [Yang 等，GCTA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014363/)

<a id="a46"></a>

### A46 · 第 15 章 · 一篇方法应用论文的作者、年份与 DOI 错配

[`15_winners_curse/README.md` L338](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/15_winners_curse/README.md#L338)

该标题对应 Shi 等 2016 年发表于 PLOS Genetics 的论文，正文却标作 Forde 与 Wade，2022，e1010173。

**建议**　按原文改为 Shi 等，12(12)，e1006493，DOI 10.1371/journal.pgen.1006493。若要引用方法比较综述，另列综述。

**核查依据**　[Shi 等，2016](https://pubmed.ncbi.nlm.nih.gov/28036406/)

<a id="a47"></a>

### A47 · 第 16 章 · 异质性结果缺少解释

[`16_mendelian_randomization/README.md` L341-345](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/README.md#L341-L345) · [`16_mendelian_randomization/README.md` L364-382](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization/README.md#L364-L382)

IVW 的 Q=706.66、df=27，异质性极强。Egger 截距 P=0.248 并不能排除多效性，也不能抵消异质性警示。

**建议**　在结果旁解释各检验的零假设、效能与局限，回查等位基因、强度及异常工具。给出不同假设下的稳健性比较后再解读方向。

**核查依据**　[BMJ MR 判读指南](https://www.bmj.com/content/362/bmj.k601)

<a id="a48"></a>

### A48 · 第 20 章 · 把病例对照功效近似写成精确分布

[`20_power_analysis/README.md` L90-105](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/20_power_analysis/README.md#L90-L105)

分母把两组等位基因计作 2N 次试验。个体内相关、亲缘、低计数和样本估计方差会改变正态近似。

**建议**　标出无关二倍体、组内基因型假设与大样本条件，区分人群参数和样本比例。调整协变量、极端不平衡及稀有变异时按计划使用的检验模拟功效。

**核查依据**　[Sham 与 Purcell，2014](https://pubmed.ncbi.nlm.nih.gov/24739678/) · [Dey 等，2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5501775/)

<a id="a49"></a>

### A49 · 第 22 章 · 亲缘引起的相关性与系数偏倚混为一谈

[`22_bias/README.md` L43](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/22_bias/README.md#L43) · [`33_linear_mixed_model/README.md` L15-23](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/33_linear_mixed_model/README.md#L15-L23)

误差相关本身不必然使 OLS 斜率有偏。若给定设计矩阵的误差期望为零，斜率仍无偏，常规独立误差标准误却可能失准。

**建议**　先解释检验校准和有效样本量，再另述未控制群体结构、共享环境与基因型相关时的混杂。

**核查依据**　[Yang 等，GCTA](https://pmc.ncbi.nlm.nih.gov/articles/PMC3014363/)

<a id="a50"></a>

### A50 · 第 27 章 · 按病例状态观察到缺失不等于 MNAR

[`docs/27_study_design.md` L77-87](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/27_study_design.md#L77-L87) · [`docs/27_study_design.md` L107](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/27_study_design.md#L107)

缺失率随已观测病例状态变化仍可能满足 MAR。仅凭观测数据一般不能确认缺失机制与未观测值无关。

**建议**　说明缺失的是表型、协变量还是基因型。区分描述性分层与机制假设，把“确认无依赖”改成报告差异和 MNAR 敏感性分析。

**核查依据**　[美国国家科学院缺失数据指南](https://www.nationalacademies.org/read/12955/chapter/6)

<a id="a51"></a>

### A51 · 第 31 章 · 把两种插补质量估计视作恒等

[`31_imputation/Imputation.md` L247-253](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/31_imputation/Imputation.md#L247-L253)

总方差分解只有在后验与总体分布相容且 Var(G)=2p(1−p) 等条件下，才把两种表达式联系起来。有限样本下两个软件输出未必相同。

**建议**　分别定义 dosage 方差与平均后验方差，注明频率来源、缺失及 HWE 条件。按实际软件字段和频率层校准阈值。

**核查依据**　[SNPTEST 信息量](https://mathgen.stats.ox.ac.uk/genetics_software/snptest/snptest)

<a id="a52"></a>

### A52 · 第 32 章 · REGENIE 输出表和生存分析命令不完整

[`32_whole_genome_regression/README.md` L265-281](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/README.md#L265-L281) · [`32_whole_genome_regression/README.md` L360-372](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/README.md#L360-L372)

默认原生结果使用 ALLELE0、ALLELE1、LOG10P，不能保证另有 P。生存示例给出列名但命令没有指定表型文件和块大小。

**建议**　附实际版本首行和效应方向，区分原生输出与解析器派生列，P=10 的 −LOG10P 次方。补齐 --phenoFile、--bsize 和对应第一步参数，按版本核对事件列。

**核查依据**　[REGENIE 参数与输出](https://rgcgithub.github.io/regenie/options/) · [REGENIE 原生输出示例](https://github.com/rgcgithub/regenie/issues/524)

<a id="a53"></a>

### A53 · 第 34 章 · 罕见变异权重和 SKAT-O 选择标准需校正

[`34_rare_variant/README.md` L69](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/34_rare_variant/README.md#L69) · [`34_rare_variant/README.md` L102-115](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/34_rare_variant/README.md#L102-L115) · [`34_rare_variant/README.md` L123-134](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/34_rare_variant/README.md#L123-L134)

1/√[p(1−p)] 与逆标准差成比例。SKAT-O 不会从一次观测直接求出真实功效最大的 ρ。

**建议**　区分权重与核中的平方权重，明确 Var(βⱼ)=wⱼ²τ。说明按候选 ρ 的最小 P 形成统计量，再按相关联合零分布校准。

**核查依据**　[Lee 等，SKAT-O](https://pubmed.ncbi.nlm.nih.gov/22863193/)

<a id="a54"></a>

### A54 · 第 36 章 · 把默认等位基因顺序写成固定属性

[`36_alleles/README.md` L58-60](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/36_alleles/README.md#L58-L60) · [`36_alleles/README.md` L140-143](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/36_alleles/README.md#L140-L143)

前文说 PLINK 1.9 的 A1 总为次要等位基因，后文又提示例外。--frq 混淆了命令和文件后缀。

**建议**　用 --freq 产生 .frq，说明 --keep-allele-order 等选项能保留非频率顺序。读取 BIM 和结果表时分别确认 A1、计数等位基因和基因组 REF。

**核查依据**　[PLINK 1.9 二进制规范](https://www.cog-genomics.org/plink/1.9/formats#bed) · [PLINK 1.9 统计命令](https://www.cog-genomics.org/plink/1.9/basic_stats)

<a id="a55"></a>

### A55 · 第 37 章 · 相邻链头无法证明区间内没有比对

[`37_liftover/EXAMPLES.md` L49-57](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/37_liftover/EXAMPLES.md#L49-L57) · [`37_liftover/EXAMPLES.md` L76](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/37_liftover/EXAMPLES.md#L76) · [`37_liftover/liftover_from_bim.py` L346-368](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/37_liftover/liftover_from_bim.py#L346-L368)

函数只找在目标前结束和在目标后开始的链。另一个横跨目标的链会被同时排除。文中所示长链的跨度已经覆盖 1,590,526，但跨度本身同样不能证明该碱基映射成功。

**建议**　逐条检查覆盖该点的链及对齐块和内部 gap。用未映射原因、重复区注释和目标 FASTA 复核，避免把链头间距解释为已证实的片段重复或删除。

**核查依据**　[UCSC liftOver 源码](https://github.com/ucscGenomeBrowser/kent/blob/master/src/hg/lib/liftOver.c)

<a id="a56"></a>

### A56 · 第 40 章 · 千人基因组早期阶段标错

[`40_1000_genome_project/README.md` L50-52](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/40_1000_genome_project/README.md#L50-L52)

2010 年的 179 人低深度部分属于试点，2012 年 1,092 人的整合发布是 Phase 1。原表依次称为 Phase 1、Phase 2。

**建议**　按 Pilot、Phase 1、Phase 3 的发布节点列时间线，保留 2015 年 2,504 人和 26 个群体，明确引用的分析子集。

**核查依据**　[2010 年试点论文](https://www.internationalgenome.org/sites/1000genomes.org/files/docs/nature09534.pdf) · [IGSR Phase 1 发布](https://www.internationalgenome.org/announcements/february-2012-updated-genotypes-integrated-phase-1-release-2012-02-14/) · [千人基因组，2015](https://www.nature.com/articles/nature15393)

<a id="a57"></a>

### A57 · 第 41 章 · dbSNP 数据库版本与参考组装混用

[`41_variant_databases/README.md` L48-49](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/41_variant_databases/README.md#L48-L49)

同一个 dbSNP build 155 在 UCSC 可分别映射至 GRCh37 和 GRCh38。只凭数据库发布号无法判断参考坐标。

**建议**　同时记录发布号、参考组装、坐标和 REF/ALT。跨版本合并时核实 rsID 合并及多等位情况。

**核查依据**　[UCSC 数据库更新](https://pmc.ncbi.nlm.nih.gov/articles/PMC10767968/)

<a id="a58"></a>

### A58 · 第 45 章 · 按位置覆盖 rsID 会丢失多等位信息

[`45_functional_interpretation/run_smr.sh` L117-119](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/run_smr.sh#L117-L119) · [`45_functional_interpretation/run_smr.sh` L137-146](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/run_smr.sh#L137-L146) · [`45_functional_interpretation/run_smr.sh` L164-171](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/run_smr.sh#L164-L171) · [`45_functional_interpretation/run_smr.sh` L185-193](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/run_smr.sh#L185-L193)

映射键只有 chr:pos。同位置多条记录会留下最后一条。--diff-freq 1 又使频率差失去常规筛查作用。这里确认为代码风险，未量化外部数据受影响数。

**建议**　统一组装后以位置和标准化双等位基因做唯一匹配。报告未匹配及冲突，保留频率差质控并记录例外原因。

**核查依据**　[SMR 手册](https://yanglab.westlake.edu.cn/software/smr/download/SMR.pdf) · [VCF 4.3 规范](https://samtools.github.io/hts-specs/VCFv4.3.pdf)

<a id="a59"></a>

### A59 · 第 45 章 · HEIDI 结果表把未拒绝解释为确认共享机制

[`45_functional_interpretation/SMR.md` L51-57](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/SMR.md#L51-L57) · [`45_functional_interpretation/SMR.md` L95-103](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/SMR.md#L95-L103) · [`45_functional_interpretation/SMR.md` L243-248](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation/SMR.md#L243-L248)

正文已区分因果与水平多效性，结果表又用“gene likely involved”。未拒绝异质性可能反映低功效，显著异质性也不足以唯一锁定两个连锁变异。

**建议**　表格改为“在模型和检验功效下与共享信号相容”“有异质性证据”“不可评估”。报告有效工具数、LD 参考和多信号敏感性。

**核查依据**　[Zhu 等，2016](https://pubmed.ncbi.nlm.nih.gov/27019110/) · [SMR 多性状应用与限制](https://link.springer.com/article/10.1186/s13073-016-0338-4)

<a id="a60"></a>

### A60 · 第 55 章 · 离散风险与连续 Cox 风险率缺少过渡

[`55_measure_of_effect/README.md` L37-43](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/55_measure_of_effect/README.md#L37-L43) · [`55_measure_of_effect/README.md` L87-96](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/55_measure_of_effect/README.md#L87-L96)

前式明示离散时间，后式切到 Cox 模型且另加 β₀。任意基线风险率都能吸收这个截距，不能单独识别。

**建议**　给出连续时间下区间条件概率除以区间长度的极限，写 h(t｜X)=h₀(t)exp(Xβ)，解释比例风险假设和 HR 与累积风险的区别。

**核查依据**　[UCLA 生存分析](https://stats.oarc.ucla.edu/wp-content/uploads/2025/02/survival_r_full.html)

<a id="a61"></a>

### A61 · 第 57 章 · 推断性别命令缺少输出动作

[`57_chrX/README.md` L195-200](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/57_chrX/README.md#L195-L200)

PLINK 1.9 的 --impute-sex 要与文件输出动作搭配，单独运行不会按文中预期改写 FAM，更不会同时生成 PSAM。

**建议**　先做 PAR 与 LD 处理并检查异常，再使用独立前缀的 --impute-sex --make-bed --out checked，保留原始记录。

**核查依据**　[PLINK 1.9 统计命令](https://www.cog-genomics.org/plink/1.9/basic_stats)

<a id="a62"></a>

### A62 · 第 57 章 · PAR 图将 Y 染色体边界贴到两端

[`57_chrX/draw_par.py` L65-74](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/57_chrX/draw_par.py#L65-L74) · [`57_chrX/README.md` L34](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/57_chrX/README.md#L34)

图以 X 区间长度在 Y 的 0 和末端放置色块。GRCh38 的 Y-PAR1 从 10,001 开始，Y-PAR2 为 56,887,903–57,217,415。图面差异小，但数值不能用于提取。

**建议**　分别存 X 和 Y 的组装坐标，绘图时统一转换。若只表达同源关系，在图注标明示意。

**核查依据**　[Ensembl PAR 边界](https://useast.ensembl.org/info/genome/genebuild/human_PARS.html)

<a id="a63"></a>

### A63 · 第 70/75 章 · Python 与 R 示例不能直接读取教程中的 sumstats.txt

[`70_python_basics/README.md` L958-981](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/70_python_basics/README.md#L958-L981) · [`75_R_basics/README.md` L961-985](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/75_R_basics/README.md#L961-L985) · [`02_Linux_basics/sumstats.txt` L1](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/02_Linux_basics/sumstats.txt#L1)

样本首字段为 #CHROM，Python 寻找 CHROM，R 默认把井号行当注释且后续要求 CHR。没有额外预处理时会丢掉表头或取错列。

**建议**　只在表头规范化字段名，R 设置 comment.char 为空并显式控制 check.names。对 P 缺失和非数值作计数与排除，测试首行和末行。

**核查依据**　[R read.table](https://stat.ethz.ch/R-manual/R-devel/library/utils/html/read.table.html) · [Python csv](https://docs.python.org/3/library/csv.html)

<a id="a64"></a>

### A64 · 第 80/81 章 · 把安装器、包和授权条件混为一体

[`80_miniconda/README.md` L10](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/80_miniconda/README.md#L10) · [`80_miniconda/README.md` L29-35](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/80_miniconda/README.md#L29-L35) · [`81_jupyter_notebook/README.md` L3-7](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/81_jupyter_notebook/README.md#L3-L7) · [`docs/80_anaconda.md` L14-26](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/80_anaconda.md#L14-L26)

不能仅用“教育机构 200 用户”判定许可，且 Miniconda 精简安装不保证带 Jupyter。旧页使用 2021.11 安装器，当前流程为静默安装后直接调用 conda。

**建议**　链接当前条款并区分安装器、渠道、机构资格与用途。标注旧页版本。首次用安装路径下的 conda 初始化，在目标环境显式安装并验证 JupyterLab 与内核。

**核查依据**　[Anaconda 现行条款](https://www.anaconda.com/legal/terms/terms-of-service) · [Miniconda 与完整发行版](https://docs.conda.io/en/latest/miniconda.html)

<a id="a65"></a>

### A65 · 第 95 章 · 拆分后去重与 ID 重写逻辑不一致

[`95_Assignment/02_normalize_remove_dup.sh` L7-10](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/95_Assignment/02_normalize_remove_dup.sh#L7-L10) · [`95_Assignment/README.md` L87-90](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/95_Assignment/README.md#L87-L90)

--rm-dup both 可能按同位置同类型折叠原本不同的 ALT。正文用 + 模式仅补缺失 ID，脚本先删 ID 再赋值，产物可不同。

**建议**　用同位多 ALT 的小 VCF 做保留测试。若目的是删除完全重复记录，用 exact 并逐项检查 REF/ALT。明确是覆盖还是补缺 ID。

**核查依据**　[bcftools norm 与 annotate](https://samtools.github.io/bcftools/bcftools.html)

<a id="p3"></a>

## P3 · 建议（5 项）

<a id="a66"></a>

### A66 · 第 07 章 · 注释示例边界与可用变异范围需要明确

[`07_Annotation/0_format_sumstats.sh` L8](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/07_Annotation/0_format_sumstats.sh#L8) · [`07_Annotation/README.md` L82](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/07_Annotation/README.md#L82)

正文含第 100000 行，脚本不含，实际差一条。把起止均设为 POS 仅对这里的单碱基替换合适。

**建议**　统一行界并记录输出数。扩展到 indel 时按 ANNOVAR 的插入、缺失规范转换，或使用标准转换工具。

**核查依据**　[ANNOVAR 输入规范](https://annovar.openbioinformatics.org/en/latest/user-guide/input/)

<a id="a67"></a>

### A67 · 第 16 章 · R 示例的导出页被标记为 Python

[`docs/TwoSampleMR.md` L18-22](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/TwoSampleMR.md#L18-L22) · [`docs/TwoSampleMR.md` L65-81](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/TwoSampleMR.md#L65-L81) · [`docs/TwoSampleMR.md` L612-630](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/TwoSampleMR.md#L612-L630)

代码含 R 赋值、数据框取列和 TwoSampleMR 函数。按导出页语言运行会报错。

**建议**　根据 Notebook 内核和单元类型输出 R 代码围栏，保留警告和运行版本，避免读者把解释器错误当成统计包故障。

**核查依据**　[directionality test](https://mrcieu.github.io/TwoSampleMR/reference/directionality_test.html)

<a id="a68"></a>

### A68 · 第 32 章 · 示例阈值与输出前缀容易混淆

[`32_whole_genome_regression/Visualization_regenie.ipynb` 单元 8](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/Visualization_regenie.ipynb) · [`32_whole_genome_regression/run_step2.sh` L20](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression/run_step2.sh#L20) · [`06_Association_tests/README.md` L294](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests/README.md#L294)

图示按 5×10⁻⁶ 提取候选，主教程常用 5×10⁻⁸。第二步文件仍叫 step1，读者不易追溯。

**建议**　标明前者是演示阈值并报告全基因组显著数。第二步使用清晰的前缀，更新可视化输入。

**核查依据**　[REGENIE 参数与输出](https://rgcgithub.github.io/regenie/options/) · [Sham 与 Purcell，2014](https://pubmed.ncbi.nlm.nih.gov/24739678/)

<a id="a69"></a>

### A69 · 第 84 章 · SSH 登录先决条件写得太绝对

[`84_ssh/README.md` L18-31](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/84_ssh/README.md#L18-L31)

把本地先生成密钥写成所有首次登录的必需步骤。实际可用认证方式由服务器及机构规定。

**建议**　将步骤限定为使用公钥认证的情形，保留私钥保护说明。

**核查依据**　[OpenSSH 认证](https://man.openbsd.org/ssh.1)

<a id="a70"></a>

### A70 · 第 85 章 · 调度示例没有指定 PLINK 分析任务

[`85_job_scheduler/README.md` L72](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/85_job_scheduler/README.md#L72) · [`85_job_scheduler/README.md` L145](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/85_job_scheduler/README.md#L145)

仅写 plink --bfile data --out results，不能检验预期分析结果是否产生。

**建议**　补一个 --freq 任务，核对退出状态、.log 和 .frq 文件，再说明调度器的完成状态。

**核查依据**　[PLINK 1.9 统计命令](https://www.cog-genomics.org/plink/1.9/basic_stats)

<a id="modules"></a>

## 逐章覆盖与索引

各行列出核查重点。序号可返回问题说明。空白项用“—”表示没有单列发现，不能理解为完成全流程验证。目录中的 README 与同内容站点页共用审计结论。

| 章节及路径数 | 核查重点与边界 | 关联发现 |
|---|---|---|
| [00_Introduction](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/00_Introduction) · 2 | 研究问题、测序范围、外显率和复杂性状分类。对照[GWAS 方法综述](https://www.nature.com/articles/s43586-021-00056-9)。 | [A37](#a37) |
| [01_Dataset](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/01_Dataset) · 9 | 样本来源、两个性状的生成参数、ZIP 内容、GCTA 日志和实际缺失值。辅助脚本只做静态检查。 | [A04](#a04) [A38](#a38) |
| [02_Linux_basics](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/02_Linux_basics) · 2 | 命令示例及样本表头。该文件使用 #CHROM，提供第 70 和 75 章的交叉测试输入。 | [A63](#a63) |
| [03_Data_formats](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/03_Data_formats) · 2 | 逐字节复核 BED 首位点。另查 PED、VCF、BGEN 和 PGEN 的概率与剂量区别。 | [A01](#a01) |
| [04_Data_QC](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/04_Data_QC) · 5 | 核查 HWE 递推、F、IBD、LD、过滤顺序。重算首位点并解码三个交互图的数据。 | [A05](#a05) [A39](#a39) [A01](#a01) |
| [05_PCA](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/05_PCA) · 8 | 检查高 LD 区、剪枝、KING、PCA 权重和全样本投影。PC 整列变号本身不判错。 | [A06](#a06) [A40](#a40) |
| [06_Association_tests](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/06_Association_tests) · 6 | 核对线性、二项、Firth、GC、显著性和四个 lead 结果的口径。逐行统计已提交的拟合错误。 | [A06](#a06) [A07](#a07) [A08](#a08) [A09](#a09) |
| [07_Annotation](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/07_Annotation) · 5 | ANNOVAR 坐标列、VEP 挂载目录、参考版本与输入。未启动 Docker 或下载注释库。 | [A10](#a10) [A66](#a66) |
| [08_LDSC](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/08_LDSC) · 9 | 对照单性状、跨性状、分层回归和 SEG。检查两个 HDL/LDL 脚本路径、Miami 图输入及日志比值。资源归档未下载。 | [A41](#a41) |
| [09_Gene_based_analysis](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/09_Gene_based_analysis) · 6 | 检查 MAGMA 的 PC 回归、汇总检验和竞争性检验背景。原始 JENGER 表的第 11 列尚需复核。 | [A42](#a42) |
| [10_PRS](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/10_PRS) · 12 | C+T、评分文件、ROC、AIC、伪 R²、易感性转换及两个大小写版本。核查图中标签和样本量。 | [A11](#a11) [A12](#a12) [A13](#a13) [A14](#a14) [A43](#a43) [A44](#a44) |
| [11_meta_analysis](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/11_meta_analysis) · 4 | 检查等位基因协调、固定效应、Q、I²、DL、METAL 配置与两组 Python 例子。未运行外部队列合并。 | [A15](#a15) |
| [12_fine_mapping](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/12_fine_mapping) · 6 | 逐行比对原始关联表、归档 TSV、清单与 BIM。核查 SuSiE 输入、LD 热图、可信集及被排除位点。 | [A02](#a02) [A09](#a09) [A16](#a16) [A17](#a17) |
| [13_heritability](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/13_heritability) · 6 | 核对广义、狭义和 SNP 遗传力，区分[Lee 2011 的遗传力转换](https://pubmed.ncbi.nlm.nih.gov/21376301/)与第 10 章的预测 R² 转换。RA 的 K 需另核来源。 | [A45](#a45) |
| [14_gcta_greml](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/14_gcta_greml) · 4 | 检查 GRM 的归一化、剪枝标记集合、固定效应、病例比例和旧日志。未重新拟合 REML。 | [A18](#a18) [A30](#a30) |
| [15_winners_curse](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/15_winners_curse) · 3 | 复核双尾截断正态和求根。运行校正函数，核对选点条件和论文元数据。 | [A19](#a19) [A46](#a46) |
| [16_mendelian_randomization](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/16_mendelian_randomization) · 6 | 对照 MR 三项核心假设、EAS clumping、协调、异质性、方向检验与导出警告。未调用外部 LD API。 | [A20](#a20) [A21](#a21) [A47](#a47) [A67](#a67) |
| [17_colocalization](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/17_colocalization) · 2 | 对照 H0–H4、H4 条件可信集和两类输入。[原始 coloc 论文](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1004383)与软件文档分别核对。 | [A22](#a22) |
| [18_Conditioning_analysis](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/18_Conditioning_analysis) · 2 | 查看个体水平条件项、剂量、COJO 输入与 LD 参考。前十个入选项不自动具备显著性。 | [A23](#a23) |
| [19_ld](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/19_ld) · 2 | 核对四种单倍型边际恒等式、D、D′、r²、LD score 与工具窗口。 | [A24](#a24) |
| [20_power_analysis](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/20_power_analysis) · 3 | 检查一、二类错误、双侧功效、非中心参数。复算 Notebook 两个模型各一点。 | [A48](#a48) |
| [21_twas](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/21_twas) · 2 | 检查 WZ 的方差归一化、训练权重、LD 和共调控限制。与 [TWAS 解释综述](https://pmc.ncbi.nlm.nih.gov/articles/PMC6777347/)一致的部分可保留。 | — |
| [22_bias](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/22_bias) · 2 | 检查偏倚定义、信息偏倚、选择偏倚和模型误设，区分相关误差与混杂。 | [A49](#a49) |
| [24_multiomics](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/24_multiomics) · 1 | README 为零字节。没有可核查的多组学论述。 | — |
| [25_singlecell](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/25_singlecell) · 2 | 比较细胞类型、单细胞、空间层面的估计对象，对照 [sc-linker](https://www.nature.com/articles/s41588-022-01187-9) 和 [gsMap](https://www.nature.com/articles/s41586-025-08757-x)。不把优先级解释为实验验证。 | — |
| [26_normalization](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/26_normalization) · 2 | 核对残差化、药物调整、标准化、Blom 秩变换及检验前提。 | [A25](#a25) |
| [27](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/27_study_design.md) · 1 | 仅站点有正文。检查病例选择、协变量和缺失机制。 | [A50](#a50) |
| [28_relatedness](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/28_relatedness) · 2 | 比较 IBD 概率、亲缘、加性关系和 KING 阈值，交叉核对第 4 章表格。 | [A26](#a26) |
| [29_postgwas](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/29_postgwas) · 2 | 按研究问题核对定位、共定位、PRS、遗传相关与 MR 的分工。相关限制随相应方法章记录。 | — |
| [30_phasing](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/30_phasing) · 6 | 检查 FASTA 对齐、JPT 子集、参考面板位点、SHAPEIT2 与 Eagle2。外部面板样本交集待核。 | [A27](#a27) |
| [31_imputation](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/31_imputation) · 3 | README 空白，另有 Imputation.md 实质内容。检查 HMM 转移行和、发射概率、DS、质量指标和格式转换。 | [A28](#a28) [A51](#a51) |
| [32_whole_genome_regression](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/32_whole_genome_regression) · 5 | 两步回归、LOCO、输入集、参考等位基因和绘图。用已存输出检查效应方向，未运行 REGENIE。 | [A29](#a29) [A30](#a30) [A52](#a52) [A68](#a68) |
| [33_linear_mixed_model](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/33_linear_mixed_model) · 2 | 与第 14、32、43 章对照随机项及固定项定义。一般模型需交代截距和协变量。 | [A30](#a30) |
| [34_rare_variant](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/34_rare_variant) · 2 | 核对 burden、SKAT、SKAT-O、ACAT 的权重、零假设和组合统计量。 | [A53](#a53) |
| [35_saddlepoint_approximation](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/35_saddlepoint_approximation) · 2 | 检查标准化得分、累积量生成函数、鞍点方程与混合模型的适用范围。未复现完整 SAIGE 算法。 | [A31](#a31) |
| [36_alleles](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/36_alleles) · 2 | 核对 major/minor、REF/ALT、风险和效应等位基因，以及 BIM 与统计表的关系。 | [A54](#a54) |
| [37_liftover](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/37_liftover) · 7 | 对照两份教程、实例、脚本与历史结果。核查 BED 转换和错误流，未下载链文件重做映射。 | [A32](#a32) [A55](#a55) |
| [38_coordinate_system](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/38_coordinate_system) · 2 | 验证单碱基 101 对应 BED [100,101)，核对 VCF 与区间边界，关联作业掩码案例。 | [A36](#a36) [A65](#a65) |
| [39_overview](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/39_overview) · 2 | 复核研究设计、QC、关联、重复验证与后续解释的顺序，局限随相应方法章记录。 | — |
| [40_1000_genome_project](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/40_1000_genome_project) · 2 | 核对 HapMap 与千人基因组历史节点、群体数与样本量口径。 | [A56](#a56) |
| [41_variant_databases](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/41_variant_databases) · 1 | 查阅 rsID、dbSNP、gnomAD、ClinVar 和资源版本表述。未逐库核对动态数据量。 | [A57](#a57) |
| [42_biobanks_cohorts_in_Japan](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/42_biobanks_cohorts_in_Japan) · 1 | 比较入组规模和可分析子集概念。未对各队列当前人数及每项数据访问规则作实时认证。 | — |
| [43_nonlinear_gwas](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/43_nonlinear_gwas) · 2 | 核查两两组合数、幂次展开、核检验及边际上位性。对照 [FastKAST](https://pubmed.ncbi.nlm.nih.gov/37582955/) 和 [FAME](https://pubmed.ncbi.nlm.nih.gov/41366086/)。 | [A33](#a33) |
| [45_functional_interpretation](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/45_functional_interpretation) · 2 | 查看 SMR 比值、HEIDI 解释、映射和过滤。对两种缺失情形做最小 awk 测试。 | [A03](#a03) [A58](#a58) [A59](#a59) |
| [50_step_by_step](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/50_step_by_step) · 1 | 顺序跟踪缺失、频率、F、GRM 和 PCA 计算。第 69 单元存档结果也显示 0。未执行整本。 | [A34](#a34) |
| [55_measure_of_effect](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/55_measure_of_effect) · 2 | 核对二乘二表、OR、RR 与 Cox HR，构造反例。 | [A35](#a35) [A60](#a60) |
| [57_chrX](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/57_chrX) · 2 | 比较 X/Y 组装边界、PAR、倍性编码和 PLINK 性别检查。 | [A61](#a61) [A62](#a62) |
| [60_awk](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/60_awk) · 2 | 检查分隔符与列号，CSV 示例中第 10 列 OR、第 13 列 P，与取对数示例相符。 | — |
| [61_sed](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/61_sed) · 2 | 检查替换、全局标志和删除表头。命令为文本演示。 | — |
| [65_regex](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/65_regex) · 1 | README 为零字节，无正则表达式正文可审。 | — |
| [69_resources](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/69_resources) · 2 | 核看工具索引及用途。外部资源未逐项运行。 | — |
| [70_python_basics](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/70_python_basics) · 2 | 检查 MAF、数值筛选和汇总表读取。示例计数 100/50/10 给出 MAF=70/320。 | [A63](#a63) |
| [71_python_resources](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/71_python_resources) · 2 | 日文 Python 课程链接，未延伸审计外部课程。 | — |
| [75_R_basics](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/75_R_basics) · 2 | 检查数据框、模型公式、线性回归输出与表格读取。未启动 R。 | [A63](#a63) |
| [76_R_resources](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/76_R_resources) · 2 | 外部 R 教材索引，无仓库内方法正文。 | — |
| [80_miniconda](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/80_miniconda) · 3 | 对照两个环境页面的安装路径、版本和条款引用。未作机构许可判定。 | [A64](#a64) |
| [81_jupyter_notebook](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/81_jupyter_notebook) · 2 | 检查 Notebook、Lab、内核安装与转发示例。未启动网络服务。 | [A64](#a64) |
| [82_windows_linux_subsystem](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/82_windows_linux_subsystem) · 2 | 核看 WSL 前提与安装流程。未在 Windows 上验证命令。 | — |
| [83_git_and_github](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/83_git_and_github) · 2 | 核看 Git、远程仓库和身份认证说明。未执行远端写入。 | — |
| [84_ssh](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/84_ssh) · 2 | 检查认证、密钥、文件传输及转发描述。未连接服务器。 | [A69](#a69) |
| [85_job_scheduler](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/85_job_scheduler) · 2 | 检查 Slurm 与 UGE 参数及任务体。未提交集群作业。 | [A70](#a70) |
| [89_programming](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/89_programming) · 2 | 核看学习路径与对 GWAS 编程技能的定位。 | — |
| [90_Recommended_Reading](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/90_Recommended_Reading) · 4 | 抽查推荐书目和基础先修材料，核对主要综述及讲解用途。未穷尽核验每条书目。 | — |
| [91_basic_statistics](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/91_basic_statistics) · 1 | 只有参考书目，无统计推导或可执行示例。 | — |
| [95_Assignment](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/95_Assignment) · 12 | 比对下载、规范化、子集、掩码、剪枝、合并和 PCA 作业。未下载整套 1KG。 | [A36](#a36) [A65](#a65) |
| [96_Assignment2](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/96_Assignment2) · 2 | 核看汇报要求与前序练习衔接。没有新增统计模型。 | — |
| [98_updatelog](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/98_updatelog) · 2 | 维护记录，用于辅助识别文档版本。 | — |
| [99_About](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/99_About) · 2 | 项目署名和联系方式，无需进行统计推断核查。 | — |
| [首页](https://github.com/cloufield/GWASTutorial/blob/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/README.md) · 2 | 对照仓库 README 与 docs/index.md。按 Git 树覆盖，未将未入导航的章节排除。 | — |

<a id="plots"></a>

## 图表记录与复核边界

- [5 个交互图](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/assets/plots)中，F 直方图和样本缺失率各含 504 个观测，SNP 缺失率各箱之和为 1,235,116。LD 热图有 48 个空格。PCA 图五组分别为 CHS 105、CDX 92、KHV 98、CHB 102、JPT 103，共 500。另一个 PCA 教学示意图为 550 点，不能用作该队列人数。
- [31 张 Notebook 导出图](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/images/notebooks)包括 3 张关联可视化、4 张精细定位、1 张 PCA、8 张旧 PRS 评估图与 15 张主 PRS 图。重点复核区域、坐标、可信集标识及图例。旧 PRS 图分布可见 N=504，评估表为 502 人。分布和评估可有不同分母，图注应解释排除规则。两个版本的 0.01 标签都需随评分输入修正。
- [其余 7 张图](https://github.com/cloufield/GWASTutorial/tree/b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770/docs/images)涵盖 PAR、上位性、LD score、统计遗传学、两张性状分类和词云。PAR 另查绘图脚本。LD score 图强调参考集合的依赖性。概念插图与词云不作为定量证据。

### 需要外部输入才能定论的事项

1. **第 8、9 章。** 对同名 BBJ_HDLC.txt.gz，Miami Notebook 按 P 取值，MAGMA 格式化脚本把第 11 列当 −log₁₀P 转换。需取得实际表头及若干记录，并与 Z 或 BETA/SE 校验。两列可以同时存在，现在不能断言发生了重复转换。
2. **第 10、13、16 章。** 保留模拟与评分用权重来源、BBJ 与 KoGES 的数据字典，以及界定人群患病率的依据。排查 ID、样本重叠和频率编码后再判断效应变化。第 16 章导出页 634–643 行已有相关系数提示和 NA，应保留警告直到原因查明。
3. **第 30、31 章。** 获取参考面板版本与样本名单，确认 JPT 目标样本是否也在参考中。若要报告准确率，应在排除重叠后做掩蔽验证。服务器选项、资源下载和远程权限未实测。
4. **第 37、45 章。** 历史 liftOver 结果只涉及按区域加抽样选出的 1,151 个位置。重新核对未映射原因、链文件版本及重复区注释。SMR 的多等位冲突数需以真实 .esi、GWAS 和 LD 面板复算。

<a id="repro"></a>

## 可复制的核心检查

在包含基准提交的仓库根目录运行下面的 Python 代码。仅使用标准库，从 Git 对象读取样本归档和结果文件，避开工作区同名冲突。输出用于复核 BED 解码、两组精细定位输入、Firth 失败计数及表型分母。此代码不调用外部统计软件。

```python
# 在仓库根目录用 Python 3 运行。只读固定提交，不解压到工作区。
from collections import Counter
import csv, gzip, io, subprocess, zipfile

rev = "b8d36bfb0848f6b04f8f3eacf5b0eb9ea889a770"
def read(path):
    return subprocess.check_output(["git", "show", rev + ":" + path])

prefix = "1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing"
locus = "12_fine_mapping/"
rows = list(csv.DictReader(read(locus+"sig_locus.tsv").decode().splitlines(), delimiter="\t"))
old = {r["SNPID"] for r in rows}
assert old == set(read(locus+"sig_locus.snplist").decode().split())
print("TSV 行数、方向冲突", len(rows), sum(float(r["Z"])*float(r["BETA"]) < 0 for r in rows))

errors, current, sample_sizes = Counter(), [], []
with gzip.open(io.BytesIO(read(locus+"1kgeas.B1.glm.firth.gz")), "rt") as fh:
    for r in csv.DictReader(fh, delimiter="\t"):
        errors[r["ERRCODE"]] += 1
        if r["ID"] == "2:55620927:G:A":
            print("模拟位点", r["ERRCODE"])
        if r["#CHROM"] == "2" and 55013738 < int(r["POS"]) < 56013738 and r["Z_STAT"] != "NA":
            current.append(r["ID"])
            sample_sizes.append(int(r["OBS_CT"]))
print(errors, len(current), min(sample_sizes), max(sample_sizes))

with zipfile.ZipFile(io.BytesIO(read("01_Dataset/"+prefix+".zip"))) as z:
    def member(ext):
        return z.open(next(name for name in z.namelist() if name.endswith("."+ext)))
    with member("fam") as f:
        n = sum(1 for _ in f)
    with member("bed") as f:
        assert f.read(3) == bytes.fromhex("6c1b01")
        raw = f.read((n+3)//4)
        print("第一个位点", Counter((raw[i//4] >> (2*(i%4))) & 3 for i in range(n)))
    overlap, ref_ok, keep, aligned = 0, 0, set(current), []
    with member("bim") as f:
        for line in f:
            chrom, snp, cm, pos, a1, a2 = line.decode().split()
            overlap += snp in old
            ref_ok += a2 == snp.split(":")[2]
            if snp in keep:
                aligned.append(snp)
    print("旧清单交集、A2 与 ID 所示 REF 一致数、新列表顺序一致", overlap, ref_ok, aligned == current)

for path in ["1kgeas_binary.txt", "t2d/1kgeas_t2d.txt"]:
    data = read("01_Dataset/"+path).decode().splitlines()[1:]
    print(path, Counter(line.split()[2] for line in data if line.strip()))
```

### SMR 缺失值回归测试

原脚本第 57 行的逻辑可以用两个合成探针复现。运行下面命令会输出两行。修订后两行均不应进入同时通过 SMR 和 HEIDI 的名单。

```sh
awk 'BEGIN {smr_t=0.0001; heidi_t=0.05}
     $19+0 < smr_t+0 && ($20 == "NA" || $20+0 >= heidi_t+0) {print $19,$20}' <<'DATA'
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 1e-6 NA
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 NA 0.7
DATA
```
