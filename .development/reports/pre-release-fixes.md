# GWASTutorial 发布前修复报告

2026-12-21 · 分支 `main` · 起点 `78954b3` · [上轮复查](knowledge-review.md) · [上轮修改表](knowledge-corrections-round2.md)

本次以执行前的工作区快照为基线，包括先前未提交和未跟踪的文件。原有两轮修订未计入本轮。没有提交、推送、发布、关闭 issue 或发起付费下载。

| 范围 | 结果 |
| --- | --- |
| 列表 | 初筛 24 页的 116 段全部修复。补查增加 24 段，合计 28 页 140 段。按段计数，一段可含多个条目。 |
| 导航 | 首页和导航可进入 [非线性模型](../../docs/43_nonlinear_gwas.md) 与 [性染色体](../../docs/57_chrX.md)。两幅插图通过本地 HTTP 检查。 |
| 数据 | 仓库 ZIP 和两份公开 Zenodo 文件完成实际验证。JENGER、SMR、完整 MR 及全部 LDSC 分析仍受外部数据或环境限制。 |
| 回归 | 15 项测试通过。两种构建产物相同，77 个 HTML 页面通过检查，未计 404 页。 |
| 版本控制 | HEAD 与暂存区二进制差异均和基线一致，保留 PRS 暂存改名、大小写不同的现行页和先前报告。 |

## 文件修改表

共 105 个文件发生内容变化，含新增文件，不含本报告。源稿和同步的站点副本合列。每项保留日期与 Correction。JSON 的修订记在同目录 README。

| 文件 | 对应站点文件 | 原问题和处理 | 验证 |
| --- | --- | --- | --- |
| [.devcontainer/README.md](../../.devcontainer/README.md) | — | 记录容器用途和 JSON 配置修订，附测试入口。 | 配置检查 |
| [.devcontainer/devcontainer.json](../../.devcontainer/devcontainer.json) | — | 旧容器沿用 MkDocs 名称，改用 Zensical 和 JupyterLab，固定用当前 Python 调用 pip。 | 配置检查 |
| [.devcontainer/requirements.txt](../../.devcontainer/requirements.txt) | — | 消除旧 MkDocs 插件依赖，复用 CI 版本，保留笔记本和绘图工具。 | 配置检查 |
| [.development/scripts/check_crosslinks.py](../../.development/scripts/check_crosslinks.py) | — | 导出章节图片和首页链接，验证本地脚本后转到 GitHub main 的对应源文件。 | 构建或离线测试 |
| [.development/scripts/check_site.py](../../.development/scripts/check_site.py) | — | 原有检查只看源文件，新增子路径下成品页面、列表、站内链接、片段、图片、首页和导航检查。 | 构建或离线测试 |
| [.gitignore](../../.gitignore) | — | 根目录忽略 site 和 .cache，另忽略 Python 字节码、pytest 及 Jupyter 检查点。 | Git 忽略清单 |
| [00_Introduction/README.md](../../00_Introduction/README.md) | [docs/00_Introduction.md](../../docs/00_Introduction.md) | 修复 5 段误作正文的列表。 | 站点构建与检查 |
| [01_Dataset/README.md](../../01_Dataset/README.md) | [docs/01_Dataset.md](../../docs/01_Dataset.md) | 修复 2 段误作正文的列表。说明克隆后离线提取、校验及恢复，修复残差方程嵌套。 | 站点构建与检查 |
| [01_Dataset/download_sampledata.sh](../../01_Dataset/download_sampledata.sh) | — | 移除直接覆盖式下载，改为先校验本地 ZIP，支持离线运行。 | Bash 语法，另见流程表 |
| [02_Linux_basics/README.md](../../02_Linux_basics/README.md) | [docs/02_Linux_basics.md](../../docs/02_Linux_basics.md) | 修复 7 段误作正文的列表。 | 站点构建与检查 |
| [04_Data_QC/README.md](../../04_Data_QC/README.md) | [docs/04_Data_QC.md](../../docs/04_Data_QC.md) | 修复 5 段误作正文的列表。QC 入口切换为离线解压。 | 站点构建与检查 |
| [05_PCA/README.md](../../05_PCA/README.md) | [docs/05_PCA.md](../../docs/05_PCA.md) | 修复 2 段误作正文的列表。修复高 LD 脚本链接。 | 站点构建与检查 |
| [07_Annotation/README.md](../../07_Annotation/README.md) | [docs/07_Annotation.md](../../docs/07_Annotation.md) | 修复 VEP 脚本链接。 | 站点构建与检查 |
| [08_LDSC/0_munge.sh](../../08_LDSC/0_munge.sh) | — | 在 munging 前离线检查两份脂质数据及 HapMap3 文件，引用路径加引号。 | Bash 语法，另见流程表 |
| [08_LDSC/1_ldsc_h2.sh](../../08_LDSC/1_ldsc_h2.sh) | — | 从脚本所在目录运行，任一步失败即停止，避免掩盖上游错误。 | Bash 语法，另见流程表 |
| [08_LDSC/2_ldsc_rg.sh](../../08_LDSC/2_ldsc_rg.sh) | — | 从脚本所在目录运行，任一步失败即停止，避免掩盖上游错误。 | Bash 语法，另见流程表 |
| [08_LDSC/3_ldsc_partitioned.sh](../../08_LDSC/3_ldsc_partitioned.sh) | — | 从脚本所在目录运行，任一步失败即停止，避免掩盖上游错误。 | Bash 语法，另见流程表 |
| [08_LDSC/4_ldsc_seg.sh](../../08_LDSC/4_ldsc_seg.sh) | — | 从脚本所在目录运行，任一步失败即停止，避免掩盖上游错误。 | Bash 语法，另见流程表 |
| [08_LDSC/README.md](../../08_LDSC/README.md) | [docs/08_LDSC.md](../../docs/08_LDSC.md) | 修复 2 段误作正文的列表。区分公开与计费资源，列明文件名、环境切换和手动导入。 | 站点构建与检查 |
| [08_LDSC/download_data.sh](../../08_LDSC/download_data.sh) | — | 本地优先，检查两种脂质输入，可指定 PREP_PYTHON。 | Bash 语法，另见流程表 |
| [09_Gene_based_analysis/0_format.sh](../../09_Gene_based_analysis/0_format.sh) | — | 取消对列 11 的默认负对数转换。按表头读取原始 P，核验 chr3 的唯一 rsID、坐标及概率后写入两份 MAGMA 输入。 | Bash 语法，另见流程表 |
| [09_Gene_based_analysis/README.md](../../09_Gene_based_analysis/README.md) | [docs/09_Gene_based_analysis.md](../../docs/09_Gene_based_analysis.md) | 改为调用按列名读取原始 P 的脚本。 | 站点构建与检查 |
| [10_PRS/README.md](../../10_PRS/README.md) | [docs/10_PRS.md](../../docs/10_PRS.md) | 说明原版 BBJ 权重的组装、效应方向、缺失时的处理和成功后再评分。 | 站点构建与检查 |
| [10_PRS/clumping.sh](../../10_PRS/clumping.sh) | — | 过滤 clumping 空行及表头，P 值文件不再包含标题行。 | Bash 语法，另见流程表 |
| [10_PRS/extract.py](../../10_PRS/extract.py) | — | 直接流式读取 gzip，按列名选择 SNPID、Allele2、BETA、p.value。检查 ID、位置、等位基因、重复和零交集，成功后替换输出。 | 构建或离线测试 |
| [10_PRS/extract.sh](../../10_PRS/extract.sh) | — | 校验 T2D v2 后提取权重，取消全量中间文件 t2d_plink.txt，保留 t2d_plink_reduced.txt。 | Bash 语法，另见流程表 |
| [11_meta_analysis/README.md](../../11_meta_analysis/README.md) | [docs/11_meta_analysis.md](../../docs/11_meta_analysis.md) | 修复 IVW 示例脚本链接。 | 站点构建与检查 |
| [12_fine_mapping/README.md](../../12_fine_mapping/README.md) | [docs/12_fine_mapping.md](../../docs/12_fine_mapping.md) | 修复 11 段误作正文的列表。 | 站点构建与检查 |
| [13_heritability/0_munge.sh](../../13_heritability/0_munge.sh) | — | 使用 CHR 和 POS 列名排除 chr6 上 25–34 Mb 开区间，校验后替换临时文件。 | Bash 语法，另见流程表 |
| [13_heritability/1_ldsc_h2.sh](../../13_heritability/1_ldsc_h2.sh) | — | 从脚本所在目录运行，任一步失败即停止，避免掩盖上游错误。 | Bash 语法，另见流程表 |
| [13_heritability/README.md](../../13_heritability/README.md) | [docs/13_heritability.md](../../docs/13_heritability.md) | 修复 1 段误作正文的列表。补充 RA 数据和 HLA 筛选步骤。 | 站点构建与检查 |
| [13_heritability/download.sh](../../13_heritability/download.sh) | — | 检查 RA gzip 和列名，允许指定 PREP_PYTHON。 | Bash 语法，另见流程表 |
| [15_winners_curse/README.md](../../15_winners_curse/README.md) | [docs/15_winners_curse.md](../../docs/15_winners_curse.md) | 修复 1 段误作正文的列表。 | 站点构建与检查 |
| [16_mendelian_randomization/README.md](../../16_mendelian_randomization/README.md) | [docs/16_mendelian_randomization.md](../../docs/16_mendelian_randomization.md) | 修复 1 段误作正文的列表。分开 PheWeb 与 PRS 的 T2D 版本，列明 KoGES 和 BBJ 所需字段。 | 站点构建与检查 |
| [16_mendelian_randomization/download_sumstats.sh](../../16_mendelian_randomization/download_sumstats.sh) | — | 只取预期 PheWeb ZIP 成员，校验 BBJ 和 KoGES，允许直接提供解压后的文件。 | Bash 语法，另见流程表 |
| [22_bias/README.md](../../22_bias/README.md) | [docs/22_bias.md](../../docs/22_bias.md) | 修复 4 段误作正文的列表。 | 站点构建与检查 |
| [25_singlecell/README.md](../../25_singlecell/README.md) | [docs/25_singlecell.md](../../docs/25_singlecell.md) | 修复 24 段误作正文的列表。 | 站点构建与检查 |
| [26_normalization/README.md](../../26_normalization/README.md) | [docs/26_normalization.md](../../docs/26_normalization.md) | 修复 6 段误作正文的列表。 | 站点构建与检查 |
| [28_relatedness/README.md](../../28_relatedness/README.md) | [docs/28_relatedness.md](../../docs/28_relatedness.md) | 修复 1 段误作正文的列表。 | 站点构建与检查 |
| [30_phasing/Phasing.md](../../30_phasing/Phasing.md) | [docs/Phasing.md](../../docs/Phasing.md) | 修复 1 段误作正文的列表。 | 站点构建与检查 |
| [31_imputation/Imputation.md](../../31_imputation/Imputation.md) | [docs/Imputation.md](../../docs/Imputation.md) | 修复 8 段误作正文的列表。 | 站点构建与检查 |
| [32_whole_genome_regression/README.md](../../32_whole_genome_regression/README.md) | [docs/32_whole_genome_regression.md](../../docs/32_whole_genome_regression.md) | 修复 11 段误作正文的列表。 | 站点构建与检查 |
| [34_rare_variant/README.md](../../34_rare_variant/README.md) | [docs/34_rare_variant.md](../../docs/34_rare_variant.md) | 修复 1 段误作正文的列表。 | 站点构建与检查 |
| [35_saddlepoint_approximation/README.md](../../35_saddlepoint_approximation/README.md) | [docs/35_saddlepoint_approximation.md](../../docs/35_saddlepoint_approximation.md) | 修复 10 段误作正文的列表。保持公式和定义在对应序号下。 | 站点构建与检查 |
| [37_liftover/LiftOver.md](../../37_liftover/LiftOver.md) | [docs/LiftOver.md](../../docs/LiftOver.md) | 修复 2 段误作正文的列表。 | 站点构建与检查 |
| [37_liftover/README.md](../../37_liftover/README.md) | [docs/37_liftover.md](../../docs/37_liftover.md) | 修复 3 段误作正文的列表。 | 站点构建与检查 |
| [38_coordinate_system/README.md](../../38_coordinate_system/README.md) | [docs/38_coordinate_system.md](../../docs/38_coordinate_system.md) | 修复 1 段误作正文的列表。 | 站点构建与检查 |
| [40_1000_genome_project/README.md](../../40_1000_genome_project/README.md) | [docs/40_1000_genome_project.md](../../docs/40_1000_genome_project.md) | 修复 3 段误作正文的列表。 | 站点构建与检查 |
| [43_nonlinear_gwas/README.md](../../43_nonlinear_gwas/README.md) | [docs/43_nonlinear_gwas.md](../../docs/43_nonlinear_gwas.md) | 作为概念页接入，贡献者模板收纳到折叠区，插图兼容仓库和站点。 | 站点构建与检查 |
| [45_functional_interpretation/SMR.md](../../45_functional_interpretation/SMR.md) | — | 补充离线输入位置、数据集区分、手动恢复及文件检查边界。 | 见下方验收记录 |
| [45_functional_interpretation/run_smr.sh](../../45_functional_interpretation/run_smr.sh) | — | 共用第 10 章输入校验。检查 LD 三件套，拒绝缺项、空文件或多组 mQTL 前缀。 | Bash 语法，另见流程表 |
| [57_chrX/README.md](../../57_chrX/README.md) | [docs/57_chrX.md](../../docs/57_chrX.md) | 修复 2 段误作正文的列表。接入站点并保留 GRCh38 PAR 图，增加站点副本。 | 站点构建与检查 |
| [75_R_basics/README.md](../../75_R_basics/README.md) | [docs/75_R_basics.md](../../docs/75_R_basics.md) | 修复 2 段误作正文的列表。 | 站点构建与检查 |
| [80_miniconda/README.md](../../80_miniconda/README.md) | [docs/80_miniconda.md](../../docs/80_miniconda.md) | 替换缺失环境文件和错误激活示例，分开基础、PRS 和 R 环境。 | 站点构建与检查 |
| [85_job_scheduler/README.md](../../85_job_scheduler/README.md) | [docs/85_job_scheduler.md](../../docs/85_job_scheduler.md) | 修复 1 段误作正文的列表。 | 站点构建与检查 |
| [90_Recommended_Reading/basics.md](../../90_Recommended_Reading/basics.md) | [docs/basics.md](../../docs/basics.md) | 修复 9 段误作正文的列表。 | 站点构建与检查 |
| [98_updatelog/README.md](../../98_updatelog/README.md) | [docs/98_updatelog.md](../../docs/98_updatelog.md) | 记录两章、列表及数据准备变动。 | 站点构建与检查 |
| [README.md](../../README.md) | [docs/index.md](../../docs/index.md) | 首页增加第 43、57 章入口，导出时将对应的站内章节 URL 转为相对链接。 | 站点构建与检查 |
| [deploy.sh](../../deploy.sh) | — | 加入两章，修正 Bash 入口和工作目录，失败即停。增加 --export 和 --build，保留默认预览。 | Bash 语法，另见流程表 |
| [docs/27_study_design.md](../../docs/27_study_design.md) | — | 修复 14 段误作正文的列表。 | 站点构建与检查 |
| [environment.yml](../../environment.yml) | — | 增加基础 GWAS 环境，含 PLINK 1.9、PLINK 2、BCFtools 与 Python 数值工具。 | Linux 依赖求解 |
| [environments/prs.yml](../../environments/prs.yml) | — | 单独配置 Python 3.10、pandas 2.3.3、NumPy 1.26.4、SciPy 1.15.3 和 PRSlink 0.0.1。 | Linux 依赖求解 |
| [environments/r.yml](../../environments/r.yml) | — | 单独配置 R 4.3、susieR 0.14.2 与 IRkernel。 | Linux 依赖求解 |
| [mkdocs.yml](../../mkdocs.yml) | — | 第 43 章接入 GWAS，第 57 章接入 Topics。 | 见下方验收记录 |
| [pyproject.toml](../../pyproject.toml) | — | 调整最低 Python 版本为 3.10，统一站点依赖，笔记本转换工具改为可选项，避免将章节当作 Python 包。 | 配置检查 |
| [requirements-docs.txt](../../requirements-docs.txt) | — | 保留 Zensical 0.0.31，显式声明 PyYAML。 | 见下方验收记录 |
| [scripts/prepare_data.py](../../scripts/prepare_data.py) | — | 新增公共输入检查，支持本地优先、--offline、限时 HTTPS、临时下载、指定成员提取、gzip 及表头和数值检查。 | 构建或离线测试 |
| [scripts/references.py](../../scripts/references.py) | — | 固定 Zenodo 文件名和 MD5，核验解包后的 HapMap3 表头及每条常染色体对应的参考文件，遇到本地冲突停止。 | 构建或离线测试 |
| [tests/README.md](../../tests/README.md) | — | 删除不存在的 pytest 用例和依赖清单，说明真实测试、两种构建、环境和所需的额外软件。 | 见下方验收记录 |
| [tests/test_release.py](../../tests/test_release.py) | — | 新增 11 项测试，覆盖失败、重复执行、输入验证与站点检查。 | 构建或离线测试 |

## 数据与分析验收

| 输入 | 实际联网或实物检查 | 离线与失败路径 | 边界 |
| --- | --- | --- | --- |
| 01 / 04 | 仓库 ZIP 的 SHA-256 为 `06a511a4def93248a3a6521726c3ad2453a1a3b4ea80eb68cd0928728f84c895`。Dropbox 响应头为 200、text/html。 | 重复离线解压，PLINK 1.9 读取 504 人、1,235,116 个变异并完成频率计算。缺失、错哈希、模拟超时、HTML、输出冲突均停止。 | Dropbox 未确认可取得同一 ZIP。 |
| 08 公开文件 | [Zenodo 10515792](https://zenodo.org/records/10515792) 的 EAS 权重 11,470,436 字节和 [7773502](https://zenodo.org/records/7773502) 的 w_hm3.snplist.gz 5,221,397 字节下载完成。MD5 与记录一致。 | 实际解包检查 22 条染色体权重及 SNP/A1/A2 表头。HapMap3 文件含标题共 1,217,312 行。模拟冲突文件未被覆盖。 | PLINK 和 baseline v1.2 仅核对响应头、记录校验值和压缩包起始路径。未完整下载，离线到缺少 PLINK 文件时按预期停止。 |
| 08 计费资源 | 未请求 Broad requester-pays。 | 分离计费代码块，要求已授权的 BILLING_PROJECT。 | 未执行标准 LDSC、LDSC-SEG 或分区遗传力研究。 |
| 08 / 09 / 13 | JENGER 的 HDL-C、LDL-C、RA 三条路径 HTTP 与 HTTPS 检查超时。 | 合成数据验证脂质表头、chr3 原始概率、重复及错误输入、HLA 边界和字段重排。用替身程序确认 LDSC 首次错误即停止。 | 超时不能证明永久失效。真实表头和发布版本需核对。未执行完整 MAGMA 或 RA 分析。 |
| 10 / 45 的 T2D v2 | JENGER /95/ 的 HTTP 和 HTTPS 检查超时。 | 合成压缩包验证列顺序、效应方向、重复、不匹配、非有限值、无交集及保留旧输出。用现有 QC 样本的 4,081 个变异与模拟权重实跑 PLINK。聚类后保留 4,078 个，评分跳过未入选的 3 个。生成 7 份各含 500 人的评分及 PCA。 | 未下载原始 BBJ 权重，不能推断真实预测性能。未将 MR 的 BBJ 版本替入。 |
| 16 MR | [BBJ T2D](https://pheweb.jp/download/T2D) HEAD 返回 200、ZIP、1,614,146,057 字节。[KoGES BMI](https://koges.leelabsg.org/download/KoGES_BMI) 局部读取返回 206，确认所需表头。 | 合成 ZIP 和 gzip 验证目标文件、表头与截断失败。 | 未下载完整队列、核实全部行或重跑真实 MR。 |
| 45 SMR | [EAS mQTL](https://yanglab.westlake.edu.cn/data/SMR/EAS.tar.gz) 的 HEAD 和局部读取均返回 403。 | 合成 tar 校验缺项、多组、截断及完整文件组。既有测试覆盖变异歧义和对齐。 | 只检查三件套前缀和非空，不验证 BESD 内部结构，未运行真实 SMR。 |

网络失败时，先移开损坏文件，按对应章节的原版文件名和路径放入本地副本，再用 `--offline`。本地校验不能证明来源、表型、人群、参考组装及效应方向一致。请先核对提供方元数据。下载时使用 HTTPS 和 curl，旧 JENGER 路径仅尝试 HTTPS。对无法证明等价的数据不做自动替换。

## 回归与环境

| 检查 | 结果 |
| --- | --- |
| `python3 -m unittest discover -s tests -v` | 原 4 项和新增 11 项通过。 |
| `zensical build --clean` 与 `bash deploy.sh --build` | 两份独立副本使用 Zensical 0.0.31。源稿导出后 docs 与当前目录一致，两个 site 目录逐文件无差异。21 个模块通过结构检查。 |
| `python3 .development/scripts/check_site.py site` | 77 页，链接与图片按页去重合计 6,512 个目标。未发现站内失效链接、锚点、图片或残留列表段。未对所有外部 URL 做联网校验。 |
| 既有问题与新增问题 | 基线发现第 05、07、11 章各有一个脚本链接指向站点内不存在的文件。现已验证仓库源文件并导向 GitHub main。未验证远端具体版本。第 57 章新接入时发现两段列表并已修复。 |
| HTML 对照 | 原先已有的 27 个列表页面数学表达式顺序和内容保持一致。代码和终端块仅第 01、04、08 章因下载命令更新而有差异。第 01、35 章检查了公式与子列表的层级。 |
| 本机 HTTP | [首页](http://127.0.0.1:9999/GWASTutorial/)、basics、第 43、57 章、两幅插图和 Update Log 均返回 200。 |
| 环境 | 以 Linux x86-64、glibc 2.28、Linux 5.15 为目标进行 Conda dry-run，三个环境的 Conda 部分均可求解。SciPy 1.15.3 在这次 Conda 索引中缺失，改用 pip 与 PRSlink 一同安装。未实际新建三个 Linux 环境或启动开发容器。 |
| 实机示例 | macOS 已有环境使用 Python 3.12.16、PLINK 1.9 与 2.0，R 4.3.3 和 susieR 0.14.2 通过模拟数据检验。隔离的 Python 3.10、pandas 2.3.3、PRSlink 0.0.1 跑通两份 PRS 笔记本。使用原有评分输入，7 个阈值均为二分类，N 为 498，病例 199。此项独立于本轮模拟权重运行。 |
| Git | `git diff --check` 通过。没有已跟踪文件被新增规则忽略。现有忽略项仅出现在根目录 site 和 .cache 下，分析输入、测试与报告仍可见。 |

## 列表逐项记录

行号指本轮开始时的源稿首项，方便与快照核对。初筛指多条短横线误排在同一正文段中的 116 处。补查包括编号、单项、缩进、引用及新增页面。每处均已在引导语与条目之间加入分隔并核对生成的 HTML。

| 序号 | 源稿和原行号 | 范围 | 首项摘录 | 结果与依据 |
| --- | --- | --- | --- | --- |
| 1 | `00_Introduction/README.md` L196 | 初筛 | `Increase statistical power by pooling samples` | 并列条目恢复为无序列表，保持原缩进 |
| 2 | `00_Introduction/README.md` L223 | 补查 | `Genotyping or sequencing a large number of individuals to…` | 编号步骤恢复为有序列表 |
| 3 | `00_Introduction/README.md` L269 | 初筛 | `Identify genetic variants associated with traits` | 并列条目恢复为无序列表，保持原缩进 |
| 4 | `00_Introduction/README.md` L276 | 初筛 | `Establish causality (correlation ≠ causation)` | 并列条目恢复为无序列表，保持原缩进 |
| 5 | `00_Introduction/README.md` L350 | 补查 | `Linux basics (if needed)` | 编号步骤恢复为有序列表，保持原缩进 |
| 6 | `01_Dataset/README.md` L100 | 初筛 | `$y$ is the phenotype vector` | 并列条目恢复为无序列表 |
| 7 | `01_Dataset/README.md` L113 | 补查 | `$\sigma^2_g$ is the empirical variance of $Wu$ (genetic…` | 定义列表嵌入原编号步骤 |
| 8 | `02_Linux_basics/README.md` L388 | 初筛 | `-name: search by filename (supports wildcards)` | 并列条目恢复为无序列表 |
| 9 | `02_Linux_basics/README.md` L586 | 初筛 | `Space or Page Down: move forward one page` | 并列条目恢复为无序列表 |
| 10 | `02_Linux_basics/README.md` L673 | 初筛 | `-i: case-insensitive search` | 并列条目恢复为无序列表 |
| 11 | `02_Linux_basics/README.md` L829 | 初筛 | `-h: human-readable format (KB, MB, GB)` | 并列条目恢复为无序列表 |
| 12 | `02_Linux_basics/README.md` L849 | 初筛 | `-h: human-readable format` | 并列条目恢复为无序列表 |
| 13 | `02_Linux_basics/README.md` L884 | 初筛 | `ps aux: show all processes with detailed info` | 并列条目恢复为无序列表 |
| 14 | `02_Linux_basics/README.md` L908 | 初筛 | `q: quit` | 并列条目恢复为无序列表 |
| 15 | `04_Data_QC/README.md` L97 | 初筛 | `PLINK 2 is significantly faster and uses less memory,…` | 并列条目恢复为无序列表，保持原缩进 |
| 16 | `04_Data_QC/README.md` L102 | 初筛 | `PLINK 1.9 uses Major/Minor alleles (A1/A2) - determined by…` | 并列条目恢复为无序列表，保持原缩进 |
| 17 | `04_Data_QC/README.md` L107 | 初筛 | `Most basic commands are similar, but PLINK 2 has updated…` | 并列条目恢复为无序列表，保持原缩进 |
| 18 | `04_Data_QC/README.md` L111 | 初筛 | `PLINK 2 includes KING-robust kinship estimator (more robust…` | 并列条目恢复为无序列表，保持原缩进 |
| 19 | `04_Data_QC/README.md` L116 | 初筛 | `Use PLINK 1.9 for compatibility with existing workflows and…` | 并列条目恢复为无序列表，保持原缩进 |
| 20 | `05_PCA/README.md` L347 | 初筛 | `python>3` | 并列条目恢复为无序列表 |
| 21 | `05_PCA/README.md` L363 | 补查 | `https://umap-learn.readthedocs.io/en/latest/index.html` | 并列条目恢复为无序列表 |
| 22 | `08_LDSC/README.md` L68 | 补查 | `Bulik-Sullivan, Brendan K., et al. "LD Score regression…` | 并列条目恢复为无序列表 |
| 23 | `08_LDSC/README.md` L114 | 补查 | `Kanai, Masahiro, et al. "Genetic analysis of quantitative…` | 并列条目恢复为无序列表 |
| 24 | `12_fine_mapping/README.md` L36 | 初筛 | `Causal variants: Variants that directly affect the trait` | 并列条目恢复为无序列表，保持原缩进 |
| 25 | `12_fine_mapping/README.md` L44 | 初筛 | `$y$ is the phenotype vector` | 并列条目恢复为无序列表 |
| 26 | `12_fine_mapping/README.md` L66 | 初筛 | `$O$: Observed data (genotypes and phenotypes)` | 并列条目恢复为无序列表，保持原缩进 |
| 27 | `12_fine_mapping/README.md` L77 | 补查 | `Ranking variants based on their posterior probabilities` | 编号步骤恢复为有序列表，保持原缩进 |
| 28 | `12_fine_mapping/README.md` L89 | 补查 | `ABF (Approximate Bayes Factor): Fast method for single…` | 并列条目恢复为无序列表，保持原缩进 |
| 29 | `12_fine_mapping/README.md` L92 | 初筛 | `SuSiE / SuSiE-RSS: Sum of Single Effects model (works with…` | 并列条目恢复为无序列表，保持原缩进 |
| 30 | `12_fine_mapping/README.md` L97 | 初筛 | `SuSiE-inf: Extension of SuSiE for mixed effects` | 并列条目恢复为无序列表，保持原缩进 |
| 31 | `12_fine_mapping/README.md` L101 | 初筛 | `SUSIEX: Extension of SuSiE for cross-ancestry analysis` | 并列条目恢复为无序列表，保持原缩进 |
| 32 | `12_fine_mapping/README.md` L119 | 初筛 | `Each vector $b_l = (b_{l1}, …, b_{lJ})^T$ is a single…` | 并列条目恢复为无序列表 |
| 33 | `12_fine_mapping/README.md` L125 | 初筛 | `Identify multiple causal variants in a region` | 并列条目恢复为无序列表，保持原缩进 |
| 34 | `12_fine_mapping/README.md` L159 | 初筛 | `Identify lead variants from GWAS (e.g., variants with $p <…` | 并列条目恢复为无序列表，保持原缩进 |
| 35 | `13_heritability/README.md` L90 | 初筛 | `Liability is an unobserved continuous variable that…` | 并列条目恢复为无序列表 |
| 36 | `15_winners_curse/README.md` L270 | 初筛 | `Conditional likelihood approach: Used in the examples above…` | 并列条目恢复为无序列表，保持原缩进 |
| 37 | `16_mendelian_randomization/README.md` L219 | 补查 | `Log in at OPENGWAS API and generate a token.` | 编号步骤恢复为有序列表 |
| 38 | `22_bias/README.md` L12 | 初筛 | `$T$: statistic used to estimate $\theta$` | 并列条目恢复为无序列表 |
| 39 | `22_bias/README.md` L89 | 初筛 | `Distort SNP–trait associations` | 并列条目恢复为无序列表 |
| 40 | `22_bias/README.md` L107 | 初筛 | `Ignoring non-additive genetic effects (dominance, epistasis)` | 并列条目恢复为无序列表 |
| 41 | `22_bias/README.md` L119 | 初筛 | `Only variants with large observed effects are selected` | 并列条目恢复为无序列表 |
| 42 | `25_singlecell/README.md` L90 | 初筛 | `LDSC-seg (stratified LD Score Regression) - GitHub` | 并列条目恢复为无序列表 |
| 43 | `25_singlecell/README.md` L97 | 初筛 | `Derive cell-type-specific annotations from expression or…` | 并列条目恢复为无序列表 |
| 44 | `25_singlecell/README.md` L102 | 初筛 | `GWAS summary statistics` | 并列条目恢复为无序列表 |
| 45 | `25_singlecell/README.md` L107 | 补查 | `Enrichment statistics per cell type or tissue` | 并列条目恢复为无序列表 |
| 46 | `25_singlecell/README.md` L110 | 初筛 | `Robust, LD-aware, interpretable` | 并列条目恢复为无序列表 |
| 47 | `25_singlecell/README.md` L114 | 初筛 | `Limited resolution (cell type rather than individual cells)` | 并列条目恢复为无序列表 |
| 48 | `25_singlecell/README.md` L137 | 补查 | `scDRS - GitHub` | 并列条目恢复为无序列表 |
| 49 | `25_singlecell/README.md` L143 | 初筛 | `Convert GWAS summary statistics into gene-level disease…` | 并列条目恢复为无序列表 |
| 50 | `25_singlecell/README.md` L148 | 初筛 | `scRNA-seq data (cell-by-gene expression matrix)` | 并列条目恢复为无序列表 |
| 51 | `25_singlecell/README.md` L152 | 初筛 | `Disease relevance score per cell` | 并列条目恢复为无序列表 |
| 52 | `25_singlecell/README.md` L156 | 初筛 | `Captures within–cell-type heterogeneity` | 并列条目恢复为无序列表 |
| 53 | `25_singlecell/README.md` L160 | 初筛 | `Expression-based (does not directly model regulatory…` | 并列条目恢复为无序列表 |
| 54 | `25_singlecell/README.md` L184 | 补查 | `sc-linker - GitHub` | 并列条目恢复为无序列表 |
| 55 | `25_singlecell/README.md` L190 | 初筛 | `Integrate GWAS loci with single-cell chromatin…` | 并列条目恢复为无序列表 |
| 56 | `25_singlecell/README.md` L195 | 初筛 | `GWAS summary statistics or fine-mapped loci` | 并列条目恢复为无序列表 |
| 57 | `25_singlecell/README.md` L200 | 初筛 | `Prioritized causal genes per locus` | 并列条目恢复为无序列表 |
| 58 | `25_singlecell/README.md` L204 | 初筛 | `Moves toward causal interpretation` | 并列条目恢复为无序列表 |
| 59 | `25_singlecell/README.md` L208 | 初筛 | `Requires high-quality regulatory maps` | 并列条目恢复为无序列表 |
| 60 | `25_singlecell/README.md` L232 | 补查 | `gsMap - GitHub` | 并列条目恢复为无序列表 |
| 61 | `25_singlecell/README.md` L238 | 初筛 | `Use Graph Neural Network (GNN) to identify homogeneous…` | 并列条目恢复为无序列表 |
| 62 | `25_singlecell/README.md` L245 | 初筛 | `Spatial transcriptomics data (with spatial coordinates and…` | 并列条目恢复为无序列表 |
| 63 | `25_singlecell/README.md` L252 | 初筛 | `Enrichment statistics and P-values per spatial spot` | 并列条目恢复为无序列表 |
| 64 | `25_singlecell/README.md` L257 | 初筛 | `Addresses sparsity and technical noise in ST data through…` | 并列条目恢复为无序列表 |
| 65 | `25_singlecell/README.md` L263 | 初筛 | `Resolution depends on spatial technology (spot-level in…` | 并列条目恢复为无序列表 |
| 66 | `26_normalization/README.md` L22 | 初筛 | `Binary traits (case–control)` | 并列条目恢复为无序列表 |
| 67 | `26_normalization/README.md` L26 | 补查 | `Preserves biological units and interpretability` | 并列条目恢复为无序列表 |
| 68 | `26_normalization/README.md` L29 | 补查 | `Sensitive to skewness and outliers` | 并列条目恢复为无序列表 |
| 69 | `26_normalization/README.md` L51 | 初筛 | `Indicator-based covariate (most common)` | 并列条目恢复为无序列表 |
| 70 | `26_normalization/README.md` L72 | 初筛 | `Comparable effect sizes across cohorts` | 并列条目恢复为无序列表 |
| 71 | `26_normalization/README.md` L76 | 初筛 | `Does not correct skewness` | 并列条目恢复为无序列表 |
| 72 | `28_relatedness/README.md` L124 | 初筛 | `plink2 --bfile data --make-king-table: generates KING…` | 并列条目恢复为无序列表，保持原缩进 |
| 73 | `30_phasing/Phasing.md` L303 | 初筛 | `/ (forward slash): Indicates unphased genotypes (e.g., 0/1…` | 并列条目恢复为无序列表，保持原缩进 |
| 74 | `31_imputation/Imputation.md` L7 | 初筛 | `Increase statistical power by testing more variants` | 并列条目恢复为无序列表，保持原缩进 |
| 75 | `31_imputation/Imputation.md` L132 | 初筛 | `Top panel: Each row represents a reference haplotype from…` | 并列条目恢复为无序列表，保持原缩进 |
| 76 | `31_imputation/Imputation.md` L166 | 补查 | `Prepare your VCF file` | 编号步骤恢复为有序列表，保持原缩进 |
| 77 | `31_imputation/Imputation.md` L187 | 初筛 | `Sample size: Larger cohorts take proportionally longer` | 并列条目恢复为无序列表，保持原缩进 |
| 78 | `31_imputation/Imputation.md` L227 | 初筛 | `GT: Best-guess genotypes (0/0, 0/1, 1/1)` | 并列条目恢复为无序列表，保持原缩进 |
| 79 | `31_imputation/Imputation.md` L257 | 初筛 | `Genotyping array contains > 500k markers` | 并列条目恢复为无序列表，保持原缩进 |
| 80 | `31_imputation/Imputation.md` L264 | 初筛 | `Reference panel size and ancestry match` | 并列条目恢复为无序列表，保持原缩进 |
| 81 | `31_imputation/Imputation.md` L406 | 初筛 | `GLIMPSE: Can handle low-coverage data and is used in…` | 并列条目恢复为无序列表，保持原缩进 |
| 82 | `32_whole_genome_regression/README.md` L68 | 初筛 | `For quantitative traits: $y = \alpha_1 P_{1,\lambda_1} +…` | 并列条目恢复为无序列表，保持原缩进 |
| 83 | `32_whole_genome_regression/README.md` L81 | 初筛 | `Use predictions built from chromosomes 1, 3, 4, ..., 22` | 并列条目恢复为无序列表，保持原缩进 |
| 84 | `32_whole_genome_regression/README.md` L139 | 初筛 | `Level 0: Each block is processed independently (can be…` | 并列条目恢复为无序列表，保持原缩进 |
| 85 | `32_whole_genome_regression/README.md` L143 | 初筛 | `Capture both local (within-block) and global (across-block)…` | 并列条目恢复为无序列表 |
| 86 | `32_whole_genome_regression/README.md` L165 | 初筛 | `Binary traits with highly unbalanced case-control ratios…` | 并列条目恢复为无序列表，保持原缩进 |
| 87 | `32_whole_genome_regression/README.md` L189 | 初筛 | `Uses a subset of variants (typically LD-pruned variants) to…` | 并列条目恢复为无序列表 |
| 88 | `32_whole_genome_regression/README.md` L225 | 初筛 | `Tests each variant across the genome for association with…` | 并列条目恢复为无序列表 |
| 89 | `32_whole_genome_regression/README.md` L300 | 初筛 | `Burden tests: Aggregate variants into a single burden score…` | 并列条目恢复为无序列表 |
| 90 | `32_whole_genome_regression/README.md` L307 | 补查 | `Annotation files defining gene boundaries and variant…` | 编号步骤恢复为有序列表，保持原缩进 |
| 91 | `32_whole_genome_regression/README.md` L343 | 初筛 | `Identifying independent signals at a locus` | 并列条目恢复为无序列表 |
| 92 | `32_whole_genome_regression/README.md` L358 | 初筛 | `Disease onset time` | 并列条目恢复为无序列表 |
| 93 | `34_rare_variant/README.md` L57 | 初筛 | `$G_{ij}$ is the genotype of individual $i$ at variant $j$…` | 并列条目恢复为无序列表，保持原缩进 |
| 94 | `35_saddlepoint_approximation/README.md` L45 | 初筛 | `Inflated test statistics: P-values that are too small…` | 并列条目恢复为无序列表，保持原缩进 |
| 95 | `35_saddlepoint_approximation/README.md` L52 | 初筛 | `1,000 cases and 10,000 controls (1:10 ratio)` | 并列条目恢复为无序列表，保持原缩进 |
| 96 | `35_saddlepoint_approximation/README.md` L56 | 初筛 | `Expected number of minor alleles in cases: ~2 (1,000 ×…` | 并列条目恢复为无序列表，保持原缩进 |
| 97 | `35_saddlepoint_approximation/README.md` L70 | 初筛 | `Sample sizes are large` | 并列条目恢复为无序列表 |
| 98 | `35_saddlepoint_approximation/README.md` L75 | 初筛 | `Sparse data: Few carriers in the smaller group` | 并列条目恢复为无序列表 |
| 99 | `35_saddlepoint_approximation/README.md` L98 | 初筛 | `Sample sizes are small` | 并列条目恢复为无序列表 |
| 100 | `35_saddlepoint_approximation/README.md` L106 | 初筛 | `Rare variants (MAF < 0.01)` | 并列条目恢复为无序列表，保持原缩进 |
| 101 | `35_saddlepoint_approximation/README.md` L142 | 补查 | `$w = \text{sign}(\hat{t})\sqrt{2[\hat{t}x - K_X(\hat{t})]}$` | 定义列表嵌入原编号步骤 |
| 102 | `35_saddlepoint_approximation/README.md` L172 | 初筛 | `Full GRM: Computed from all variants (memory-intensive for…` | 并列条目恢复为无序列表 |
| 103 | `35_saddlepoint_approximation/README.md` L177 | 补查 | `LD-pruning variants (e.g., $r^2 < 0.1$)` | 编号步骤恢复为有序列表，保持原缩进 |
| 104 | `37_liftover/LiftOver.md` L84 | 补查 | `Chromosome name` | 编号步骤恢复为有序列表 |
| 105 | `37_liftover/LiftOver.md` L91 | 补查 | `1-based position N → BED start: N-1, BED end: N` | 并列条目恢复为无序列表，保持原缩进 |
| 106 | `37_liftover/README.md` L341 | 补查 | `hg19 positions are 1-based single-base coordinates.` | 在引用内恢复无序列表 |
| 107 | `37_liftover/README.md` L371 | 初筛 | `hg19:pos=1000 (D in copy1) → hg38:pos=2000 (D)` | 并列条目恢复为无序列表 |
| 108 | `37_liftover/README.md` L416 | 初筛 | `Many-to-one often appears after post-liftover…` | 并列条目恢复为无序列表 |
| 109 | `38_coordinate_system/README.md` L108 | 初筛 | `0-indexed, half-open: [11, 17) → length = 17 - 11 = 6` | 并列条目恢复为无序列表，保持原缩进 |
| 110 | `40_1000_genome_project/README.md` L31 | 初筛 | `Identifying tag SNPs for genome-wide association studies` | 并列条目恢复为无序列表 |
| 111 | `40_1000_genome_project/README.md` L55 | 初筛 | `Identified millions of previously unknown variants,…` | 并列条目恢复为无序列表 |
| 112 | `40_1000_genome_project/README.md` L62 | 初筛 | `Impute untyped variants in their studies` | 并列条目恢复为无序列表 |
| 113 | `57_chrX/README.md` L26 | 补查 | `Recombine during meiosis` | 并列条目恢复为无序列表 |
| 114 | `57_chrX/README.md` L31 | 补查 | `X-specific or Y-specific` | 并列条目恢复为无序列表 |
| 115 | `75_R_basics/README.md` L74 | 初筛 | `Syntax highlighting` | 并列条目恢复为无序列表 |
| 116 | `75_R_basics/README.md` L866 | 初筛 | `data.table::fread() - Much faster for large files` | 并列条目恢复为无序列表，保持原缩进 |
| 117 | `85_job_scheduler/README.md` L7 | 初筛 | `Running long-running analyses that exceed a few minutes` | 并列条目恢复为无序列表，保持原缩进 |
| 118 | `90_Recommended_Reading/basics.md` L53 | 初筛 | `DNA` | 并列条目恢复为无序列表 |
| 119 | `90_Recommended_Reading/basics.md` L72 | 初筛 | `variant` | 并列条目恢复为无序列表 |
| 120 | `90_Recommended_Reading/basics.md` L89 | 初筛 | `genotype` | 并列条目恢复为无序列表 |
| 121 | `90_Recommended_Reading/basics.md` L104 | 初筛 | `phenotype` | 并列条目恢复为无序列表 |
| 122 | `90_Recommended_Reading/basics.md` L123 | 初筛 | `mean` | 并列条目恢复为无序列表 |
| 123 | `90_Recommended_Reading/basics.md` L138 | 初筛 | `linear mixed models (LMM)` | 并列条目恢复为无序列表 |
| 124 | `90_Recommended_Reading/basics.md` L152 | 初筛 | `SNP array` | 并列条目恢复为无序列表 |
| 125 | `90_Recommended_Reading/basics.md` L164 | 初筛 | `sample` | 并列条目恢复为无序列表 |
| 126 | `90_Recommended_Reading/basics.md` L180 | 初筛 | `HapMap` | 并列条目恢复为无序列表 |
| 127 | `docs/27_study_design.md` L12 | 初筛 | `Clinic-based recruitment for disease studies` | 并列条目恢复为无序列表 |
| 128 | `docs/27_study_design.md` L17 | 初筛 | `Document inclusion criteria and recruitment pathways` | 并列条目恢复为无序列表 |
| 129 | `docs/27_study_design.md` L26 | 初筛 | `Use consistent diagnostic criteria across sites` | 并列条目恢复为无序列表 |
| 130 | `docs/27_study_design.md` L31 | 初筛 | `Match or adjust for age, sex, ancestry, and study site` | 并列条目恢复为无序列表 |
| 131 | `docs/27_study_design.md` L39 | 初筛 | `Age, sex, study site or batch` | 并列条目恢复为无序列表 |
| 132 | `docs/27_study_design.md` L44 | 初筛 | `Use a prespecified covariate list` | 并列条目恢复为无序列表 |
| 133 | `docs/27_study_design.md` L53 | 初筛 | `Skewed quantitative traits` | 并列条目恢复为无序列表 |
| 134 | `docs/27_study_design.md` L57 | 初筛 | `Log or Box-Cox transform` | 并列条目恢复为无序列表 |
| 135 | `docs/27_study_design.md` L67 | 初筛 | `Range and unit validation` | 并列条目恢复为无序列表 |
| 136 | `docs/27_study_design.md` L72 | 初筛 | `Remove biologically implausible values` | 并列条目恢复为无序列表 |
| 137 | `docs/27_study_design.md` L80 | 初筛 | `Compare missingness across observed case status, ancestry…` | 并列条目恢复为无序列表 |
| 138 | `docs/27_study_design.md` L84 | 初筛 | `Exclude individuals with high missing phenotype rate` | 并列条目恢复为无序列表 |
| 139 | `docs/27_study_design.md` L93 | 初筛 | `Use multivariate models when traits are correlated` | 并列条目恢复为无序列表 |
| 140 | `docs/27_study_design.md` L97 | 初筛 | `Prefer mixed models with random effects` | 并列条目恢复为无序列表 |

## Correction

- **2026-12-21** 记录本轮修改、逐项清单、验收结果与尚未完成的外部实测。
