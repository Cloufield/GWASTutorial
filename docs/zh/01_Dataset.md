---
module_id: 01_Dataset
type: resource
title: 示例数据集
prerequisites: []
produces:
  - 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing
  - 1kgeas_binary.txt
primary_script: download_sampledata.sh
tools: [gcta, plink]
concepts:
  - 1000 Genomes Project
  - genotype simulation
---

# 示例数据集 {#sample-dataset}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../01_Dataset/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


数据来自千人基因组计划（1000 Genomes Project，1KG）第三阶段第 5 版，共 504 名东亚（EAS）个体。

- CHB：中国北京汉族
- JPT：日本东京日本人
- CHS：中国南方汉族
- CDX：中国西双版纳傣族
- KHV：越南胡志明市京族

网址 [http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/](http://ftp.1000genomes.ebi.ac.uk/vol1/ftp/release/20130502/)

参考基因组版本为 human_g1k_v37.fasta（hg19）。

---


**本页目录**

[TOC]

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **数据：1KG 东亚人群 PLINK 二进制文件**。可使用仓库自带的文件或运行 `download_sampledata.sh` 获取（见[示例脚本](#sample-script)）。
    - **软件：PLINK**（`plink`），用于数据处理和格式转换。
    - **可选软件：GCTA**（`gcta64`），用于[模拟表型](#phenotype-simulation)。

---

## 基因型数据处理 {#genotype-data-processing}

- 只保留常染色体上的变异。
- 拆分多等位变异。
- 对变异进行规范化。
- 去除重复变异。
- 仅保留单核苷酸多态性（SNP，ATCG）。
- 抽取 2% 的罕见 SNP（`plink --mac 2 --max-maf 0.01 --thin 0.02`）。
- 抽取 15% 的常见 SNP（`plink --maf 0.01 --thin 0.15`）。
- 转为 PLINK bed 格式并合并为一个文件。
- 随机引入一些缺失值。

---


## 下载 {#download}

校验值和两种模拟性状见[数据集与参考面板](datasets.md#individual-level-data)。

克隆仓库后即可找到 `1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.zip`。在仓库根目录使用 Python 3.10 或更新版本运行 `bash 01_Dataset/download_sampledata.sh --offline`。脚本根据仓库记录的 SHA-256 校验 ZIP 包，解压出三个 PLINK 文件。若已有输出与压缩包内容不符，脚本将停止。

若缺少 ZIP 包，可省略 `--offline`，让 curl 尝试从 Dropbox 下载。若无法访问或校验值不符，先移走可疑文件，再从同一版本的全新仓库副本中把原始 ZIP 包复制到 `01_Dataset/`，离线重试。预期得到如下文件。

```
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bed
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.bim
1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing.fam
```

首次做全基因组关联研究（GWAS）时，下一步是[数据质控](04_Data_QC.md#sample-script)。第 06 章使用自带的 `1kgeas_binary.txt`，可以跳过表型模拟。

---

## 表型模拟 {#phenotype-simulation}

[多基因风险评分（PRS）练习](10_PRS.md) 使用另一种模拟性状，保存在 `t2d/1kgeas_t2d.txt` 中，无需旧版 `.par` 文件。由于原始权重的再分发条件不明确，仓库未包含这些权重。若重新模拟，请使用有权使用的权重，另存为新文件。详见[第三方声明](THIRD_PARTY_NOTICES.md)。

表型由 GCTA 基于 1KG 东亚数据集模拟生成。GCTA 可以用实测基因型数据模拟 GWAS 数据。

---


### 数量性状模型 {#quantitative-trait-model}

对于数量性状，采用简单的加性遗传模型模拟表型。

$$y = Wu + \epsilon$$

其中

- $y$ 为表型向量
- $W$ 为基因型矩阵（按效应等位基因数编码为 0、1 或 2）
- $u$ 为 SNP 效应向量
- $\epsilon$ 为残差效应向量

**模拟步骤如下。**

1. **因果变异的效应**。给定一组指定为因果变异的 SNP，从标准正态分布抽取效应（$u$），即 $u \sim N(0, 1)$。

2. **残差效应**。残差效应（$\epsilon$）来自均值为 0、方差为 $\sigma^2_g(1/h^2 - 1)$ 的正态分布。

    $$\epsilon \sim N(0, \sigma^2_g(1/h^2 - 1))$$

    其中

    - $\sigma^2_g$ 是 $Wu$ 的经验方差（遗传方差）
    - $h^2$ 是用户指定的遗传力

---


### 病例对照研究模型 {#case-control-study-model}

对病例对照研究，GCTA 假设表型遵循**易感性阈值模型**（threshold-liability model）。

1. 与模拟数量性状表型相同，使用模型 $y = Wu + \epsilon$ 模拟疾病易感性。

2. 易感性超过阈值 $T$ 的个体归为病例，其余归为对照。

3. 在正态分布的上尾截取比例 $K$（患病率），由此确定阈值 $T$。

---


### 示例命令 {#example-command}

```Bash
gcta64 \
  --bfile 1KG.EAS.auto.snp.norm.nodup.split.rare002.common015.missing \
  --simu-cc 250 254  \
  --simu-causal-loci causal.snplist  \
  --simu-hsq 0.8  \
  --simu-k 0.5  \
  --seed 12345 \
  --simu-rep 1  \
  --out simulated_B1
```

解压后，在 `01_Dataset` 目录中运行 `bash simulate.sh`。新模拟采用已引入缺失基因型的面板，使用固定的 [GCTA 随机种子](https://yanglab.westlake.edu.cn/software/gcta/Simu.html)，在 `simulated_B1.txt` 中生成新示例。后续课程使用固定的 `1kgeas_binary.txt`，重新抽样不一定产生相同结果。原文件中有 250 个病例、252 个对照，另有 2 人 B1 缺失（−9）。使用模拟结果前，请将实际人数与请求的 250/254 对照。

```
$ cat causal.snplist
2:55620927:G:A 3
8:97094292:C:T 3
20:42758834:T:C 3
7:134326056:G:T 3
1:167562605:G:A 3
```

!!! warning
    本次模拟仅演示分析流程与数据格式。由于模拟条件不符合现实（效应量极大），结果本身没有实际解释意义。

    等位基因频率与效应量

    <img width="700" alt="image" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/d5133405-290c-4436-b61e-60f8a750f194">

---

## 示例脚本 {#sample-script}

从仓库根目录运行以下示例。

!!! example "准备教程基因型数据"
    ```bash
    bash 01_Dataset/download_sampledata.sh --offline
    ```

!!! example "可选步骤：用 GCTA 模拟"
    ```bash
    bash 01_Dataset/simulate.sh
    ```

其他辅助脚本有 `recode.sh`、`add_missing.sh`、`helper/merge_to_one.sh`。

---

## 关键术语 {#key-terms}

千人基因组计划（1KG）、EAS、GRCh37、常染色体 SNP、多等位变异、变异规范化、PLINK、BED/BIM/FAM、SNP、次要等位基因频率（MAF）、次要等位基因计数（MAC）、基因型缺失、GCTA、加性遗传模型、遗传力、因果变异、病例对照研究、易感性阈值模型、患病率

---


## 参考文献 {#references}
- 1000 Genomes Project Consortium. (2015). A global reference for human genetic variation. Nature, 526(7571), 68.
- Yang, J., Lee, S. H., Goddard, M. E., & Visscher, P. M. (2011). GCTA: a tool for genome-wide complex trait analysis. The American Journal of Human Genetics, 88(1), 76-82.

## 更正 {#correction}

- **2026-12-21 · A04** 改用随附的含缺失基因型的面板，模拟时固定种子并单独输出。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
- **2026-12-21** 说明校验、离线复用和恢复方法。
- **2026-12-21** 添加基因型和模拟表型清单链接。
- **2026-12-21** 区分 PRS 模拟性状及其历史模拟权重。
- **2026-12-21** 说明模拟步骤可选，统一从仓库根目录运行命令。
