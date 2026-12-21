# GWAS Catalog 日本人群数据迁移与验收报告

2026-12-21 · 六章 BBJ 输入已迁移 · [上轮发布前检查](pre-release-fixes.md)

**结论**　四份 GRCh37 主数据均可下载并通过校验。脚本已同步适配字段、位点标识和样本量。原 JENGER 输入与 [Sakaue、Kanai 等人 2021 年研究](https://pubmed.ncbi.nlm.nih.gov/34594039/) 的数据版本、标识符和字段不同。这里选择 BBJ 日本人群单独分析。整个测试没有向计费资源发起请求。

## 修改一览

| 范围 | 修改内容 | 复查方式 |
| --- | --- | --- |
| `scripts/gwas_catalog.py`、`scripts/prepare_data.py`、`.gitignore` | 统一获取原始 GRCh37 数据，支持分段下载、中断重试、缓存校验和离线转换。保留旧下载，忽略新的缓存与章节输入。 | 在仓库根目录运行 `python3 scripts/prepare_data.py catalog --offline`。去掉 `--offline` 可补齐缓存。 |
| 08 LDSC | 切换 HDL-C 和 LDL-C。显式声明 A1、A2、EAF、BETA 和 N。用 GWASLab 4.1.8 重跑 `miami.ipynb`，更新[图像](../../docs/images/bbj-catalog-miami.png)。 | `bash download_data.sh --offline`。回归日志保留历史示例。 |
| 09 MAGMA | 读取 08 的 HDL-C 子集，按原始 P 格式化，基因检验 N 从 70,657 改为 74,970。 | `bash 0_format.sh`，核对 chr3 的两个输入表。 |
| 10 PRS | 转为匹配 04 章 QC 面板的 T2D 权重，保留模拟表型。 | `bash extract.sh --offline && bash clumping.sh`。 |
| 13 遗传力 | RA 使用 5,348 例和 173,268 名对照。去除旧的固定 N 和 h²。转换笔记本读取本次日志，并要求另行提供人群患病率。 | `bash download.sh --offline`。笔记本用示例日志和假设的患病率测试了计算路径。 |
| 16 MR | R 示例及笔记本读取 `GCST90018706.T2D.tsv.gz` 的 HapMap3 rsID，另行获取 KoGES BMI。 | `bash download_sumstats.sh --offline` 还需本地的 `koges_bmi.txt.gz`。 |
| 45 SMR | 将相同的 T2D 原始数据独立匹配至 01 章原始 BIM，取消 PRS 依赖。 | 在第 45 章运行 `python3 ../scripts/prepare_data.py smr --offline` 可单独准备 BBJ。完整流程另需 EAS mQTL。 |
| 站点与测试 | 更新六章教程源文件、已发布章节的 `docs/` 副本、TwoSampleMR 页面及下载笔记本、更新日志和 `tests/test_release.py`。 | 初次验收时 18 项离线测试通过。独立构建和本地预览均通过页面检查。 |

先在仓库根目录运行 `python3 scripts/prepare_data.py catalog` 可缓存全部四份 BBJ 数据和 [HapMap3 GRCh37 映射表](https://raw.githubusercontent.com/Cloufield/gwaslab/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs/hapmap3_db150_hg19.snplist.gz)。缓存目录默认为 `.gwas-data/`，可用 `GWAS_CATALOG_DIR` 指定绝对路径。映射表的 SHA-256 为 `a83f51b02e52da1ea5f8e7695b4f435971c88b691c3de6dcb4c9e1c6df26cdf5`。各章在自己的目录下运行。10、16、45 章生成的 T2D 文件采用相同的文件名，各自的 ID 和覆盖范围不同，请勿互换。

## 文件及内容核对

| 性状 | GWAS Catalog | 日本样本 N | 主文件字节数 | 总行数 | X 染色体行数 | P 为零 | variant_id 缺失 | 主文件 MD5 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| HDLC | [GCST90018736](https://www.ebi.ac.uk/gwas/studies/GCST90018736) · [原始数据](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018736/GCST90018736_buildGRCh37.tsv.gz) | 74,970 | 242,496,921 | 13,465,896 | 295,145 | 10 | 13,465,896 | 96305e218176d5cd3ad2d5db0353a69f |
| LDLC | [GCST90018741](https://www.ebi.ac.uk/gwas/studies/GCST90018741) · [原始数据](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018741/GCST90018741_buildGRCh37.tsv.gz) | 72,866 | 242,379,780 | 13,461,863 | 295,128 | 5 | 13,461,863 | 0f944939023957235394711d42e3ccd3 |
| T2D | [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) · [原始数据](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018706/GCST90018706_buildGRCh37.tsv.gz) | 177,415 | 528,942,166 | 13,429,769 | 295,012 | 0 | 13,429,769 | d220e62e31f5c68687112517f87fb858 |
| RA | [GCST90018690](https://www.ebi.ac.uk/gwas/studies/GCST90018690) · [原始数据](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018690/GCST90018690_buildGRCh37.tsv.gz) | 178,616 | 527,560,413 | 13,429,970 | 295,013 | 0 | 13,429,970 | 02000d7bf414ee34af3f76640a88f885 |

逐文件按字节区间续传。每份主文件的实算 MD5 都与同目录 md5sum.txt 及 YAML 记录的 data_file_md5sum 相符。完整解压并解析至 gzip 文件末尾。仅统计数据行，表头不计入。元数据两次列出的相同样本量只使用一次，并按研究编号、PMID、祖源及样本量对照 Catalog API。

**元数据异常**　四份 YAML 自身的 MD5 均与发布目录中 md5sum.txt 对应行不一致。独立重取均与第一次逐字节相同。原因未明，不把 YAML 自身记作校验通过。脚本固定主文件 MD5 和人工核对过的样本量，不读取 YAML。

| 性状 | YAML 实测 MD5 | md5sum.txt 中 YAML 的预期值 |
| --- | --- | --- |
| HDLC | 43869f03238fec3829a7b9cafe0130c6 | 510e0e96e0e9275b3a446f15148d4762 |
| LDLC | faf73c8aa8be7fc3ef59303008e1b4a1 | 40851d9373c489deddd1f1158f33f392 |
| T2D | ac069536a03e28a1650ce670e3ebff6a | c79a368bb64d6489c7293ad5e0a13f6d |
| RA | 116b561edd5325fb5d9d9e06624bb825 | b6d9a9f50468c80ba2afbde9ed8ad1a3 |

## 字段与等位基因

- 原文件的 variant_id 全是 NA。测试采用染色体、位置、无序等位基因对进行同组装匹配，排除多重命中。仅选择常染色体、双等位单碱基变异、有效数值、0 < P ≤ 1，保守排除回文位点。没有为零 P 值随意指定下限。
- [PheWeb Japan](https://pheweb.jp/downloads) 的文件头部抽样共 980 条，均能在 Catalog 对应片段中定位。HDL-C 的 355 条与 LDL-C 的 356 条均需对调等位基因、BETA 反号并取 1 − EAF。T2D 的 134 条和 RA 的 135 条方向相同。方向统一后频率、效应、标准误及 P 值在数值容差内一致。这里只验证前缀样本，不能推断全文件都需要统一翻转。
- Catalog 的 effect_allele 直接作为效应等位基因，other_allele 作为另一等位基因，不假定它们是参考基因组 ALT 和 REF。原表不带逐变异 N，测试使用研究总样本量。正式使用需核对研究设计及样本量口径。

## 下游验证

### 第 08、13 章

使用与固定版本逐字节一致的 GWASLab  hapmap3_db150_hg19.snplist.gz 映射 rsID，使用 w_hm3.snplist、已有的 eas_ldscores 及 PLINK-NG ldsc v0.1 测试。第 13 章沿用脚本中 chr6 位置严格大于 25 Mb、小于 34 Mb 的 HLA 排除规则，独立比较过滤输出。RA 测试按新版 178,616 人处理，不沿用旧脚本的 19,190。

| 性状 | 唯一匹配 HapMap3 | HLA 处理后进入预处理 | 有效 Z 值 | 回归变异数 | 观察尺度 h²（SE） |
| --- | ---: | ---: | ---: | ---: | ---: |
| HDLC | 1,074,098 | 1,074,098 | 1,029,482 | 1,029,063 | 0.1707 (0.0260) |
| LDLC | 1,074,015 | 1,074,015 | 1,029,488 | 1,029,065 | 0.0817 (0.0126) |
| RA | 1,073,163 | 1,070,342 | 1,026,986 | 1,026,595 | 0.0142 (0.0031) |

两份血脂数据共有 1,029,309 个方向一致的有效 Z 值。与 LD 参考及权重合并后实际用 1,028,896 个变异完成遗传相关回归，rg 为 0.01475，SE 为 0.09046。所有 Z 值都独立核对了原始 P 值、效应方向和输出舍入精度。以上数字仅供流程验收，不能作为旧版 JENGER 结果的复现。未测试原 Python 版 LDSC、分区或组织特异性分析。

### 第 09、10、16、45 章

| 流程 | 测试结果 | 适用范围 |
| --- | --- | --- |
| 09 MAGMA | 更新后的 0_format.sh 生成 75,517 条 chr3 记录，逐条核对 rsID、坐标和 P。 | 只测试 HapMap3 子集的输入。未运行 MAGMA，真实研究还需评估标记覆盖。 |
| 10 PRS | QC 面板 1,224,104 个变异，有 1,018,203 个唯一匹配。去除 155,077 个回文位点后输入 863,126 个，PLINK 1.9 聚类保留 160,494 个，PLINK 2 完成评分和五个主成分。 | 仅在临时副本测试。日志跳过 702,632 个条目，恰好等于聚类未入选数。 |
| 10 评估 | 7 份评分各含同一批 500 人，均为有限值。PRSlink 0.0.1 笔记本合并模拟表型后 498 人，其中 199 例。 | 仅证明计算链可执行，不能推断真实人群预测效果。 |
| 16 MR | 从 1,073,156 条 HapMap3 匹配的 T2D 记录中抽取 1,074 个测试 ID，教程的 R 映射函数全部匹配，BETA 和效应等位基因保持不变。 | 测试 ID 并非实际工具变量。未用真实 KoGES 暴露数据做 MR。 |
| 45 SMR | 正式转换匹配原始 BIM 上的 865,233 个位点。以 HapMap3 构造测试 ESI，得到 156,231 条可对齐记录。核对效应方向、频率、BETA、SE、P 和 1,235,116 行 BIM 顺序与等位基因。 | 仅测输入转换，未使用真实 mQTL 三件套，未运行 SMR 或 HEIDI。 |

T2D 对齐后，效应等位基因频率与面板中的对应频率相关系数为 0.9875，绝对差中位数为 0.0227。有 242 个变异的频率差超过 0.2，测试未额外删除。实际建模前应复核这些变异及等位基因方向。

| PRS 阈值 | 入选变异数 |
| --- | ---: |
| 0.001 | 1,376 |
| 0.05 | 18,356 |
| 0.1 | 31,324 |
| 0.2 | 53,184 |
| 0.3 | 72,543 |
| 0.4 | 89,188 |
| 0.5 | 104,631 |

## 验收边界

四份原始数据均先经完整下载和独立解析。正式脚本另在空目录联网重取 HDL-C 和 HapMap3，校验成功。四份原始数据均用正式脚本离线复验和转换。HDL-C、LDL-C 和去除 HLA 后的 RA 通过同一 PLINK-NG 工具生成的 `.sumstats` 与独立转换结果逐字节一致。实际回归使用本地已有的 EAS LD scores。第 08 章新图只显示映射成功的位点。

第 16 章实测 BBJ 转换后按预期因缺少本地 KoGES BMI 而停止。合成 KoGES 测试覆盖格式和压缩包损坏检查。第 45 章的 EAS mQTL 外部下载此前返回 HTTP 403，可按教程提供本地文件。GWAS Catalog 迁移只覆盖四项 BBJ GWAS 数据，其他队列、LD 参考和 mQTL 仍保留各自来源。

## 一致性复查

2026-12-21 在独立目录重建六份章节输入。使用上次已下载的四份主文件和映射表，重新计算校验值。此次没有重新请求远端数据。

| 复查项 | 发现与修改 | 复验结果 |
| --- | --- | --- |
| 08 LDSC | 补齐 LDL-C 输出索引、环境切换和当前数据来源。将本地 PLINK-NG 估计与旧版 2022 年日志分别标注。 | 两份脂质表解压后逐字节相同。页面中的 SNP 数、h² 和遗传相关与实测结果一致。 |
| 09 MAGMA | 教程与脚本的基因集路径都改用当前用户目录，移除作者个人路径。 | 两份 chr3 输入文件与上次完全相同。仍需本地 MAGMA 与配套参考文件。 |
| 10 PRS | 区分第 06 章示例与 BBJ 的输入、阈值和文件名，替换旧评分示例。 | 权重表及重新生成的七份评分文件逐字节相同。P ≤ 0.1 时为 31,324 个变异。 |
| 13 RA | 脚本优先使用第 08 章的 LDSC 安装目录，保留 PATH 搜索。 | RA 输入与上次一致。离线测试覆盖 HLA 边界，调用 LDSC 时使用替身。 |
| 16 MR | 教程补上 data.table 导入和版本检查。环境、笔记本与网页列出 R.utils。 | T2D 表与上次一致。R 实际读取 1,073,156 条 outcome 记录，1,074 个测试 ID 的等位基因与效应均吻合。KoGES 使用合成输入，未执行完整 MR。 |
| 45 SMR | 对齐第 01 章前置条件、运行脚本和输出索引。新增独立于 PRS 的验证。 | 865,233 条 T2D 记录一致。测试 ESI 产生的 BIM 和含 156,231 行数据的 MA 与上次逐字节一致。未执行 SMR 或 HEIDI。 |
| 站点与模块 | 同步源文件、网页、R 笔记本与自动生成的模块索引。另更新 07、11、12、14 章索引中的旧入口，未改这些章节的分析代码。 | 20 项离线测试通过。21 个模块索引与干净构建一致，声明的脚本均存在。干净构建与本地预览各通过 77 页、6,523 个页面内去重链接目标检查。 |

## Correction

- **2026-12-21** 记录四份 GWAS Catalog 数据的校验、六章修改及下游验证范围。
- **2026-12-21** 补充一致性复查、已修正的差异、离线回归结果和验证范围。
