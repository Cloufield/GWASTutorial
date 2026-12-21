# 数据集与参考面板

第一次做 GWAS 时，请从[示例数据集](01_Dataset.md#download)开始。开展后续分析时，可从下表选择研究，并按相应章节的说明准备数据。

**本页目录**

[TOC]

## GWAS 汇总统计量

{studies}

{cases}。

N 是研究总样本量。日本生物样本库（BBJ）的结果来自 [{bbj[release]}]({bbj[paper]})。韩国人群的体重指数（BMI）研究来自 [{koges[release]}]({koges[paper]})。[KoGES 浏览器]({koges[assembly_source]})使用 {koges[build]} 坐标。

在仓库根目录用 Python 3.10 或更高版本**缓存全部四项 BBJ 研究**和 HapMap3 映射表。四项研究的压缩文件共 {size:.2f} GB。

```bash
python3 scripts/prepare_data.py catalog
```

离线使用时，将 `.gwas-data/` 复制到新检出的仓库，或将 `GWAS_CATALOG_DIR` 设为绝对路径。在命令后加 `--offline` 即可校验缓存。[孟德尔随机化（MR）](16_mendelian_randomization.md#gwas-summary-statistics)还需单独下载 KoGES 数据。

{downloads}

??? note "变异标识符与效应等位基因"
    四份 BBJ 文件都存在 `variant_id` 缺失。准备脚本按 GRCh37 染色体、位置和无序等位基因对匹配，仅保留统计量有效且唯一匹配的常染色体单核苷酸变异（SNV），排除 A/T 和 C/G 组合及 P 值为零的记录。

    LDSC 将 `A1` 作为效应等位基因，2 型糖尿病（T2D）文件使用 `Allele2`。第 10、16 和 45 章共用同一份原始研究数据，但从不同面板选择标记。请将衍生文件分别保存在对应章节中。

**其他 GWAS 示例**

{other}

## 个体水平数据

{sample}

在原目录解压随附的 PLINK 文件。各模拟性状对应独立的练习。

```bash
bash 01_Dataset/download_sampledata.sh --offline
```

{bundled}

## 连锁不平衡（LD）参考面板

{ld}

HapMap3 映射表用于分配 rsID。LDSC 的 `--merge-alleles` 参数使用另一份等位基因列表。目录结构和命令见 [LDSC 准备步骤](08_LDSC.md#download-reference-files)。

{public}

!!! warning "请求方付费的资源"
    公开下载脚本会跳过 Broad 的 EAS 和 Cahoy LD 评分。请使用本地副本，或先确认计费安排，再按说明从云端下载。

## 注释资源

{annotation}

{gene}

## 分子数量性状位点（QTL）数据

{qtl}

{mqtl[checked]} 访问 [EAS mQTL 压缩包]({mqtl[url]})时返回 {mqtl[status]}。运行 SMR 时，请在本地提供 `{mqtl[file]}`，或将相互匹配的 `.besd`、`.esi` 和 `.epi` 文件放在 `45_functional_interpretation/EAS_mQTL/` 下。

## 参考基因组

{genome}

合并前请检查基因组版本和染色体名称，记录所用版本和任何坐标转换。

## 来源与验证

分享数据前，请阅读[第三方声明](THIRD_PARTY_NOTICES.md)，了解署名和再利用条款。

**已校验**表示已核对下载文件的校验值。**仅有清单**表示提供方已发布校验值，尚需核对完整文件。**仅检查表头**表示只核过列名。未注明检查日期的链接供手动准备时参考。第 41 和 45 章的链接会打开仓库对应目录。

本页与准备脚本共用[数据清单](https://github.com/Cloufield/GWASTutorial/blob/main/datasets.yml)。修改清单后请运行 `python3 scripts/render_datasets.py` 更新英文数据页，随后通过双语导出流程更新本页。

## 更正

- **2026-12-21** 集中列出教程数据集、面板要求与验证记录。
- **2026-12-21** 加入第三方声明、METAL 合成队列和外部 MAGMA 文件的链接。
