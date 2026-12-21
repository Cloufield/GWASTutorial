# chrX、chrY 和 chrMT {#chrx-chry-and-chrmt}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../57_chrX/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


在全基因组关联研究（GWAS）中，**倍性随性别和基因组区域而异**，因此性染色体需要特殊处理。本节以 PLINK 和 regenie 的分析流程为主，概述相关符号、假常染色体区、性别核查和剂量尺度转换。

---


**本页目录**

[TOC]

---



## 假常染色体区和非假常染色体区 {#par-and-non-par}

---


### 什么是 PAR？ {#what-is-par}

**假常染色体区（Pseudoautosomal Regions，PAR）** 是 **chrX 和 chrY** 共有的同源区域，具有以下特点。

- 在减数分裂时发生重组。
- 遗传行为类似于常染色体。
- **男性和女性均为二倍体**。

**非假常染色体区（非 PAR 区）** 的特点如下。

- X 染色体或 Y 染色体特有的区域
- **不同性别的倍性不同**

![chrX 和 chrY 上的假常染色体区](../images/chrXY_PAR_regions.png)

<span id="the-figure-uses-grch38-assembly-specific-par-intervals-on-chry-are-100012781479-and-5688790357217415-on-grch38-and-100012649520-and-5903405059363566-on-grch37-1-based-inclusive-centromeres-are-schematic"></span>
图中使用 GRCh38。chrY 上的 [PAR 区间随组装版本而异](https://support.illumina.com.cn/content/dam/illumina-support/documents/documentation/software_documentation/wgs/fasttrack-whole-genome-sequencing-services-guide-15040892-01.pdf#page=28)，在 GRCh38 上为 10,001–2,781,479 和 56,887,903–57,217,415，在 GRCh37 上为 10,001–2,649,520 和 59,034,050–59,363,566（从 1 开始计数，含两端）。着丝粒的位置仅作示意。

---

### 基因组坐标 {#genomic-coordinates}

#### hg19 {#hg19}

| 区域 | 坐标 |
|------|------------|
| PAR1 | chrX: 60,001 – 2,699,520 |
| PAR2 | chrX: 154,931,044 – 155,260,560 |

#### hg38 {#hg38}

| 区域 | 坐标 |
|------|------------|
| PAR1 | chrX: 10,001 – 2,781,479 |
| PAR2 | chrX: 155,701,383 – 156,030,895 |

chrX 上 **PAR1 和 PAR2 以外**的所有区域合称 **chrX 非 PAR 区**。

---

### 对实际分析的影响 {#practical-implications}

| 区域 | 男性倍性 | 女性倍性 | 处理方式 |
|------|-------------|---------------|----------|
| PAR | 2 | 2 | 按常染色体处理 |
| chrX 非 PAR 区 | 1 | 2 | 根据性别处理 |
| chrY 非 PAR 区 | 1 | 0 | 分析携带 Y 染色体的参与者 |
| chrMT | 可变 | 可变 | 特殊处理 |

---

### 在 PLINK 2 中拆分和合并 PAR {#splitting-and-merging-par-in-plink-2}

PLINK 2 用染色体代码 **PAR1** 和 **PAR2** 表示假常染色体区，取代 PLINK 1.x 中的 `XY`。使用 `--split-par` 可以将 chrX 上位于 PAR 的变异拆分出来。

```bash
# Using build code (recommended)
plink2 --bfile data --split-par hg38 --make-bed --out data_split

# Or specify boundaries manually
plink2 --bfile data --split-par 2781479 155701383 --make-bed --out data_split
```

**支持的参考基因组版本代码**

| 版本 | PAR1 终点 | PAR2 起点 |
|-------|----------|------------|
| b36 / hg18 | 2,709,521 | 154,584,237 |
| b37 / hg19 | 2,699,520 | 154,931,044 |
| b38 / hg38 | 2,781,479 | 155,701,383 |
| chm13 | 2,394,410 | 153,925,835 |

**相关命令**

| 命令 | 说明 |
|---------|-------------|
| `--split-par <build>` | 将 chrX 拆分为 PAR1、PAR2 和非 PAR 区 |
| `--merge-par` | 将 PAR1、PAR2 并回 chrX |
| `--merge-x` | 将 PLINK 1.x 的 `XY` 编码转换回 `X`（配合 `--sort-vars` 使用） |

参考资料 [PLINK 2.0 --split-par](https://www.cog-genomics.org/plink/2.0/data#split_par)

---

## 染色体编码 {#chromosome-encoding}

不同标准对性染色体和线粒体 DNA 使用的**染色体数字编码并不相同**。<br>
请注意区分 **GWAS 汇总统计量的编码约定**和 **PLINK 内部的染色体编号**，两者*并不完全一致*。

| 染色体或区域 | GWAS-SSF | PLINK 1.9 |
|---------------------|----------|-----------|
| X（非 PAR 区） | 23 | 23 或 X |
| Y | 24 | 24 或 Y |
| PAR（X/Y 共有区域） | 23 或 24 | 25 或 XY |
| MT | 25 | 26 或 MT |

---


### 编码说明 {#explanation}

- **GWAS-SSF（GWAS 汇总统计量格式）**
  - `chromosome` 字段必须是**整数**。
  - 采用固定的编号规则。
    - X = 23
    - Y = 24
    - MT = 25
  - GWAS-SSF **没有单独的 XY/PAR 染色体代码**。
  - 导出汇总统计量时应始终采用上述数字编码。

- **PLINK 1.9**
  - 同时支持**字符串标签**（`X`、`Y`、`XY`、`MT`）和**数字编码**。
  - 数字编码取决于常染色体的种类数（`n`）。
    - 对人类而言，`n = 22`。
    - 因此，各染色体的编码如下。
      - X = 22 + 1 = 23
      - Y = 22 + 2 = 24
      - XY (PAR) = 22 + 3 = 25
      - MT = 22 + 4 = 26
  - `XY` 表示**假常染色体区（PAR）**，PLINK 按类似常染色体的方式处理这些区域。

⚠️ PLINK 与 GWAS-SSF 对 **MT 使用不同的数字编码**，因此**切勿直接照搬** PLINK 文件中的染色体编号到 GWAS 汇总统计量中。

---

### 推荐做法 {#recommended-practice}

- 在 **PLINK 命令**中，优先使用**字符串形式的染色体名称**（`X`、`Y`、`XY`、`MT`），以便理解和移植。
- 在 **GWAS 汇总统计量**中，统一转换为 **GWAS-SSF 数字编码**。
- 将 chrX 拆分为 PAR 和非 PAR 区时，需明确处理 **XY/PAR 变异**。

---

### PLINK 示例 {#plink-example}

```bash
plink --bfile data --chr 1-22,X,Y,XY,MT --make-bed --out data_selected
```

这条命令选出以下染色体或区域。

- 常染色体（1–22）
- chrX 非 PAR 区（`X`）
- chrY（`Y`）
- 假常染色体区（`XY`）
- 线粒体 DNA（`MT`）

---



## 用 X 染色体近交系数核查性别 {#check-sex-by-x-chromosome-inbreeding-coefficients}

通常利用 **X 染色体杂合度**推断性别。

---


### plink --check-sex {#plink-check-sex}

plink --bfile data --check-sex

- 计算 **X 染色体近交系数（F）**

典型情况如下。

- 遗传学上的男性（XY）样本，F 接近 1（X 染色体相应区域为半合子，几乎不出现杂合）。
- 遗传学上的女性（XX）样本，F 接近 0（正常的二倍体杂合度）。


真实数据中，并不严格满足“男性 = 1，女性 = 0”。

- 通常按阈值划分。例如，在许多配置中 PLINK 默认使用约 0.8 和 0.2 的阈值，具体默认值可能因 PLINK 版本和选项而异。
- 基因分型错误、检出率过低、非整倍体（XXY、XO）、性染色体嵌合、群体结构或 X 染色体杂合度异常均可能使 F 值偏移。

---

### plink --impute-sex {#plink-impute-sex}

在 PLINK 1.9 中，应按正确的参考基因组版本分离 PAR，选用经过连锁不平衡（LD）剪枝的适当 X 染色体非 PAR 标记。先查看性别核查结果以及不一致的记录。复核后，若要将推断的编码保存到一组新文件中，请运行以下命令。

```bash
plink --bfile data --check-sex --out review
# After review
plink --bfile data --impute-sex --make-bed --out data_inferred
```

保留原始元数据，并检查新 `.fam` 文件中无法明确判定的记录。

---

## GWAS 中的剂量尺度转换 {#dosage-rescaling-for-gwas}

---


### 核心问题 {#core-question}

chrX 的等位基因剂量应采用 **0–1** 还是 **0–2** 的尺度？

**答案**　PLINK 存储基因型时使用 **0–2 编码**，男性单倍体区域也采用这个尺度。

---

### PLINK 编码规则 {#plink-encoding-rules}

`.bed` 和 `.pgen` 文件对**单倍体基因型采用 0/2 编码**。

| 样本 | 实际倍性 | 存储值 |
|------|-------------|---------------|
| 女性（XX） | 二倍体 | 0、1、2 |
| 男性（X） | 单倍体 | 0 或 2 |

!!! quote
    https://groups.google.com/g/plink2-users/c/hPCgYtpCy0M/m/xwZifVK5AQAJ?pli=1




# 参考资料 {#reference}

- **GWAS-SSF (GWAS Summary Statistics Format)**: [https://github.com/EBISPOT/gwas-summary-statistics-standard](https://github.com/EBISPOT/gwas-summary-statistics-standard)
- **PLINK 1.9 --check-sex**: [https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex](https://www.cog-genomics.org/plink/1.9/basic_stats#check_sex)
- **PLINK 2.0 --check-sex**: [https://www.cog-genomics.org/plink/2.0/basic_stats#check_sex](https://www.cog-genomics.org/plink/2.0/basic_stats#check_sex)
- **UCSC chrX**: [https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrX](https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrX)
- **UCSC chrY**: [https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrY](https://genome.ucsc.edu/cgi-bin/hgTracks?db=hg38&position=chrY)
- **Ensembl 人类 chrX** [https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=X](https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=X)
- **Ensembl 人类 chrY** [https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=Y](https://www.ensembl.org/Homo_sapiens/Location/Chromosome?r=Y)

## 更正记录 {#correction}

- **2026-12-21 · A61** 补充复查步骤和 PLINK 1.9 中明确输出结果的操作。
- **2026-12-21 · A62** 按组装版本修正图中 Y 染色体 PAR 条带和连接线的坐标。
- **2026-12-21 · R03** 将选取的染色体子集写入一组独立的二进制文件。
- **2026-12-21** 将本章加入站点，核查 PAR 示意图。
- **2026-12-21** 分开排版 PAR 与非 PAR 区的介绍和列表。
- **2026-12-21** 从目录中移除说明文字，同时保留原有链接。
