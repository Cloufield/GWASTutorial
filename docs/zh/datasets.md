# 数据集与参考面板 {#datasets-reference-panels}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../datasets/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


第一次做 GWAS 时，请从[示例数据集](01_Dataset.md#download)开始。开展后续分析时，可从下表选择研究，并按相应章节的说明准备数据。

**本页目录**

[TOC]

## GWAS 汇总统计量 {#gwas-summary-statistics}

| 性状 | 队列 | N | 基因组版本 | 研究 | 章节 |
| --- | --- | --- | --- | --- | --- |
| HDL-C | BBJ | 74,970 | GRCh37 | [GCST90018736](https://www.ebi.ac.uk/gwas/studies/GCST90018736) | [08](08_LDSC.md) · [09](09_Gene_based_analysis.md) |
| LDL-C | BBJ | 72,866 | GRCh37 | [GCST90018741](https://www.ebi.ac.uk/gwas/studies/GCST90018741) | [08](08_LDSC.md) |
| 2 型糖尿病 | BBJ | 177,415 | GRCh37 | [GCST90018706](https://www.ebi.ac.uk/gwas/studies/GCST90018706) | [10](10_PRS.md) · [16](16_mendelian_randomization.md) · [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |
| 类风湿关节炎 | BBJ | 178,616 | GRCh37 | [GCST90018690](https://www.ebi.ac.uk/gwas/studies/GCST90018690) | [13](13_heritability.md) |
| BMI | KoGES | 72,282 | GRCh37 | [PheWeb](https://koges.leelabsg.org/pheno/KoGES_BMI) | [16](16_mendelian_randomization.md) |

2 型糖尿病 **45,383** 例病例和 **132,032** 例对照 · 类风湿关节炎 **5,348** 例病例和 **173,268** 例对照。

N 是研究总样本量。日本生物样本库（BBJ）的结果来自 [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/)。韩国人群的体重指数（BMI）研究来自 [Nam et al. (2022)](https://pubmed.ncbi.nlm.nih.gov/36777999/)。[KoGES 浏览器](https://koges.leelabsg.org/about)使用 GRCh37 坐标。

在仓库根目录用 Python 3.10 或更高版本**缓存全部四项 BBJ 研究**和 HapMap3 映射表。四项研究的压缩文件共 1.54 GB。

```bash
python3 scripts/prepare_data.py catalog
```

离线使用时，将 `.gwas-data/` 复制到新检出的仓库，或将 `GWAS_CATALOG_DIR` 设为绝对路径。在命令后加 `--offline` 即可校验缓存。[孟德尔随机化（MR）](16_mendelian_randomization.md#gwas-summary-statistics)还需单独下载 KoGES 数据。

??? info "GWAS 下载与验证日期"
    - **[HDL-C](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018736/GCST90018736_buildGRCh37.tsv.gz)** · MD5 已校验 · 2026-12-21
      <br>`GCST90018736_buildGRCh37.tsv.gz`
      <br>MD5 `96305e218176d5cd3ad2d5db0353a69f`
    - **[LDL-C](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018741/GCST90018741_buildGRCh37.tsv.gz)** · MD5 已校验 · 2026-12-21
      <br>`GCST90018741_buildGRCh37.tsv.gz`
      <br>MD5 `0f944939023957235394711d42e3ccd3`
    - **[2 型糖尿病](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018706/GCST90018706_buildGRCh37.tsv.gz)** · MD5 已校验 · 2026-12-21
      <br>`GCST90018706_buildGRCh37.tsv.gz`
      <br>MD5 `d220e62e31f5c68687112517f87fb858`
    - **[类风湿关节炎](https://ftp.ebi.ac.uk/pub/databases/gwas/summary_statistics/GCST90018001-GCST90019000/GCST90018690/GCST90018690_buildGRCh37.tsv.gz)** · MD5 已校验 · 2026-12-21
      <br>`GCST90018690_buildGRCh37.tsv.gz`
      <br>MD5 `02000d7bf414ee34af3f76640a88f885`
    - **[BMI](https://koges.leelabsg.org/download/KoGES_BMI)** · 仅检查表头 · 2026-12-21
      <br>`koges_bmi.txt.gz`

??? note "变异标识符与效应等位基因"
    四份 BBJ 文件都存在 `variant_id` 缺失。准备脚本按 GRCh37 染色体、位置和无序等位基因对匹配，仅保留统计量有效且唯一匹配的常染色体单核苷酸变异（SNV），排除 A/T 和 C/G 组合及 P 值为零的记录。

    LDSC 将 `A1` 作为效应等位基因，2 型糖尿病（T2D）文件使用 `Allele2`。第 10、16 和 45 章共用同一份原始研究数据，但从不同面板选择标记。请将衍生文件分别保存在对应章节中。

**其他 GWAS 示例**

| 资源 | 使用说明 | 章节 |
| --- | --- | --- |
| [精神分裂症](https://data.broadinstitute.org/alkesgroup/FUSION/SUM/PGC2.SCZ.sumstats) | PGC2 · FUSION 示例 | [21](21_twas.md) |
| [METAL 合成示例](11_meta_analysis.md#metal) | 三个虚构队列 · 随附 TSV 文件 | [11](11_meta_analysis.md) |

## 个体水平数据 {#individual-level-data}

| 资源 | 使用说明 | 章节 |
| --- | --- | --- |
| [1KG 东亚基因型](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip) · [论文](https://pubmed.ncbi.nlm.nih.gov/26432245/) | 504 名东亚参与者 · 1,235,116 个常染色体变异 · GRCh37 | [01](01_Dataset.md) · [04](04_Data_QC.md) · [05](05_PCA.md) · [06](06_Association_tests.md) · [10](10_PRS.md) · [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |
| [模拟 B1](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1kgeas_binary.txt) | 质控前 504 行 · 1kgeas_binary.txt | [01](01_Dataset.md) · [06](06_Association_tests.md) |
| [模拟 T2D](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/t2d/1kgeas_t2d.txt) | 质控前 504 行 · t2d/1kgeas_t2d.txt | [10](10_PRS.md) |

在原目录解压随附的 PLINK 文件。各模拟性状对应独立的练习。

```bash
bash 01_Dataset/download_sampledata.sh --offline
```

??? info "随附文件与 SHA-256 校验值"
    - **[1KG 东亚基因型](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip)** · 随附压缩包已校验 · 2026-12-21
      <br>`1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip`
      <br>SHA256 `06a511a4def93248a3a6521726c3ad2453a1a3b4ea80eb68cd0928728f84c895`
    - **[模拟 B1](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/1kgeas_binary.txt)** · 已检查随附文件 · 2026-12-21
      <br>`1kgeas_binary.txt`
      <br>SHA256 `28075b9eb821eeea997898064f2d7571428430b4848bc545b549a237faeb4859`
    - **[模拟 T2D](https://github.com/Cloufield/GWASTutorial/blob/main/01_Dataset/t2d/1kgeas_t2d.txt)** · 已检查随附文件 · 2026-12-21
      <br>`t2d/1kgeas_t2d.txt`
      <br>SHA256 `9315525289551818e13094b167695c2e8a8dbbb6e413138462d63cd170614899`

## 连锁不平衡（LD）参考面板 {#ld-reference-panels}

| 资源 | 使用说明 | 章节 |
| --- | --- | --- |
| [HapMap3 rsID 映射表](https://raw.githubusercontent.com/Cloufield/gwaslab/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs/hapmap3_db150_hg19.snplist.gz) | GWASLab · dbSNP 150 · GRCh37 坐标与等位基因 | [08](08_LDSC.md) · [09](09_Gene_based_analysis.md) · [13](13_heritability.md) · [16](16_mendelian_randomization.md) |
| [HapMap3 等位基因列表](https://zenodo.org/records/7773502) | w_hm3.snplist · LDSC 等位基因对齐 | [08](08_LDSC.md) · [13](13_heritability.md) |
| [东亚人群（EAS）回归权重](https://zenodo.org/records/10515792) | 千人基因组计划第三阶段 · 去除 MHC 区域的 HapMap3 | [08](08_LDSC.md) |
| [EAS PLINK 文件](https://zenodo.org/records/10515792) | 千人基因组计划第三阶段 · 等位基因频率 | [08](08_LDSC.md) |
| [EAS 基线模型 v1.2](https://zenodo.org/records/10515792) | 千人基因组计划第三阶段 · 分层 LD 评分 | [08](08_LDSC.md) |
| [EAS LD 评分](08_LDSC.md#download-reference-files) | 常规 LDSC · Broad · 请求方付费 | [08](08_LDSC.md) · [13](13_heritability.md) |
| [Cahoy EAS LD 评分](08_LDSC.md#download-reference-files) | 细胞类型特异性 LDSC · Broad · 请求方付费 | [08](08_LDSC.md) |
| [MAGMA 东亚面板](https://zenodo.org/records/24716621) | g1000_eas · 与 NCBI37 基因位置配套 | [09](09_Gene_based_analysis.md) |
| [FUSION LD 面板](https://data.broadinstitute.org/alkesgroup/FUSION/LDREF.tar.bz2) | LDREF · 需匹配 GWAS 人群祖源 | [21](21_twas.md) |
| [SHAPEIT2 参考数据](https://mathgen.stats.ox.ac.uk/genetics_software/shapeit/shapeit.html) | 定相 · 确保已定相的单倍型和遗传图谱均对应 GRCh37 | [30](Phasing.md) |
| [基因型填充面板](https://imputationserver.sph.umich.edu/) | Michigan Imputation Server · 确认面板、基因组组装版本和访问条款 | [31](Imputation.md) |

HapMap3 映射表用于分配 rsID。LDSC 的 `--merge-alleles` 参数使用另一份等位基因列表。目录结构和命令见 [LDSC 准备步骤](08_LDSC.md#download-reference-files)。

??? info "公开参考数据下载与校验值"
    - **[HapMap3 rsID 映射表](https://raw.githubusercontent.com/Cloufield/gwaslab/ef4508d9a3f22b811f771db7ce4d6ef7ccb49a62/src/gwaslab/data/hapmap3_SNPs/hapmap3_db150_hg19.snplist.gz)** · SHA-256 已校验 · 2026-12-21
      <br>`hapmap3_db150_hg19.snplist.gz`
      <br>SHA256 `a83f51b02e52da1ea5f8e7695b4f435971c88b691c3de6dcb4c9e1c6df26cdf5`
    - **[HapMap3 等位基因列表](https://zenodo.org/records/7773502/files/w_hm3.snplist.gz?download=1)** · MD5 已校验 · 2026-12-21
      <br>`w_hm3.snplist.gz`
      <br>MD5 `153ecc2bcfa740afafe656e6a384d769`
    - **[东亚人群（EAS）回归权重](https://zenodo.org/records/10515792/files/1000G_Phase3_EAS_weights_hm3_no_MHC.tgz?download=1)** · MD5 已校验 · 2026-12-21
      <br>`1000G_Phase3_EAS_weights_hm3_no_MHC.tgz`
      <br>MD5 `1afefdf921b918633fd1aab21455e21a`
    - **[EAS PLINK 文件](https://zenodo.org/records/10515792/files/1000G_Phase3_EAS_plinkfiles.tgz?download=1)** · 仅有清单 · 2026-12-21
      <br>`1000G_Phase3_EAS_plinkfiles.tgz`
      <br>MD5 `abf52fba6416622ea0757ca9aca51a87`
    - **[EAS 基线模型 v1.2](https://zenodo.org/records/10515792/files/1000G_Phase3_EAS_baseline_v1.2_ldscores.tgz?download=1)** · 仅有清单 · 2026-12-21
      <br>`1000G_Phase3_EAS_baseline_v1.2_ldscores.tgz`
      <br>MD5 `f82465c27af47f662ea39e4637dbc10d`

!!! warning "请求方付费的资源"
    公开下载脚本会跳过 Broad 的 EAS 和 Cahoy LD 评分。请使用本地副本，或先确认计费安排，再按说明从云端下载。

## 注释资源 {#annotation-resources}

| 资源 | 使用说明 | 章节 |
| --- | --- | --- |
| [dbSNP](https://www.ncbi.nlm.nih.gov/snp/) | 变异标识符 · 同时记录 dbSNP 和基因组组装版本 | [07](07_Annotation.md) · [41](https://github.com/Cloufield/GWASTutorial/blob/main/41_variant_databases/README.md) |
| [Ensembl VEP](https://ftp.ensembl.org/pub/release-115/variation/indexed_vep_cache/) | 人类数据缓存 · 匹配 VEP 版本和 GRCh37 FASTA | [07](07_Annotation.md) |
| [GENCODE v19](https://www.gencodegenes.org/human/release_19.html) | 可选的转录本注释 · GRCh37.p13 | [07](07_Annotation.md) |
| [MSigDB](https://www.gsea-msigdb.org/gsea/msigdb/) | 人类 v2022.1 · Entrez GMT · 可能需要注册 | [09](09_Gene_based_analysis.md) |
| [MAGMA 基因位置](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc) | GRCh37 · 19,210 行 · 从作者处下载 | [09](09_Gene_based_analysis.md) |

??? info "基因位置校验值"
    - **[MAGMA 基因位置](https://github.com/cadeleeuw/MAGMA/blob/main/auxiliary/NCBI37.3.gene.loc)** · 已校验 · 2026-12-21
      <br>`NCBI37.3.gene.loc`
      <br>SHA256 `127b4db8f965ab55553c0cb5201633d9f695434076dd85bc1bdf4be5bd127255`

## 分子数量性状位点（QTL）数据 {#molecular-qtl-data}

| 资源 | 使用说明 | 章节 |
| --- | --- | --- |
| [GTEx 顺式 eQTL](https://gtexportal.org/home/downloads) | 匹配变异之前先选择组织、数据版本和基因组组装版本 | [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |
| [GTEx 全血](https://data.broadinstitute.org/alkesgroup/FUSION/WGT/GTEx.Whole_Blood.tar.bz2) | 用于 TWAS 的 FUSION 表达预测权重 | [21](21_twas.md) |
| [东亚人群血液 mQTL](https://yanglab.westlake.edu.cn/software/smr/) · [论文](https://pubmed.ncbi.nlm.nih.gov/38548728/) | Hatton 等（2024） · 向提供方确认基因组组装版本 | [45](https://github.com/Cloufield/GWASTutorial/blob/main/45_functional_interpretation/SMR.md) |

2026-12-21 访问 [EAS mQTL 压缩包](https://yanglab.westlake.edu.cn/data/SMR/EAS.tar.gz)时返回 HTTP 403。运行 SMR 时，请在本地提供 `EAS.tar.gz`，或将相互匹配的 `.besd`、`.esi` 和 `.epi` 文件放在 `45_functional_interpretation/EAS_mQTL/` 下。

## 参考基因组 {#genome-references}

| 资源 | 使用说明 | 章节 |
| --- | --- | --- |
| [千人基因组计划 FASTA](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.gz) · [索引](https://ftp.1000genomes.ebi.ac.uk/vol1/ftp/technical/reference/human_g1k_v37.fasta.fai) | human_g1k_v37 · GRCh37 | [30](Phasing.md) |
| [UCSC liftOver 链文件](https://hgdownload.soe.ucsc.edu/goldenPath/hg19/liftOver/hg19ToHg38.over.chain.gz) | hg19 → hg38 · 此文件仅适用于该方向 | [37](LiftOver.md) |

合并前请检查基因组版本和染色体名称，记录所用版本和任何坐标转换。

## 来源与验证 {#sources-and-verification}

分享数据前，请阅读[第三方声明](THIRD_PARTY_NOTICES.md)，了解署名和再利用条款。

**已校验**表示已核对下载文件的校验值。**仅有清单**表示提供方已发布校验值，尚需核对完整文件。**仅检查表头**表示只核过列名。未注明检查日期的链接供手动准备时参考。第 41 和 45 章的链接会打开仓库对应目录。

本页与准备脚本共用[数据清单](https://github.com/Cloufield/GWASTutorial/blob/main/datasets.yml)。修改清单后请运行 `python3 scripts/render_datasets.py` 更新英文数据页，随后通过双语导出流程更新本页。

## 更正 {#correction}

- **2026-12-21** 集中列出教程数据集、面板要求与验证记录。
- **2026-12-21** 加入第三方声明、METAL 合成队列和外部 MAGMA 文件的链接。
