---
module_id: 08_LDSC
type: hands_on
title: LD 评分回归
prerequisites: [06_Association_tests]
produces: [BBJ_HDLC.sumstats.gz, BBJ_LDLC.sumstats.gz]
primary_script: 0_munge.sh
tools: [ldsc]
concepts:
  - LD score regression
  - SNP heritability
  - genetic correlation
---

# LD 评分回归 {#ld-score-regression}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../08_LDSC/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 简介 {#introduction}

LD 评分回归（LD score regression，LDSC）软件是最常用的命令行工具之一，可以利用 GWAS 汇总统计量估计检验统计量膨胀程度、遗传力、遗传相关和细胞或组织类型特异性。

---


### 连锁不平衡（LD） {#ld-linkage-disequilibrium}

连锁不平衡（linkage disequilibrium，LD）指给定群体中不同位点等位基因之间的非随机关联。（[维基百科](https://en.wikipedia.org/wiki/Linkage_disequilibrium)）

---


### LD 评分 {#ld-score}

对 SNP $j$，其 LD 评分（LD score）$l_j$ 定义为它与区域内其他 SNP 之间 $r^2$ 的总和。

$$
l_j= \Sigma_k{r^2_{j,k}}
$$

---


### LD 评分回归 {#ld-score-regression_1}

核心思想是，与因果变异存在 LD 的变异通常具有更高的检验统计量，升高幅度与它和因果变异间的相关系数平方（$r^2$）成正比。  

$$
E[\chi^2|l_j] = {{Nh^2l_j}\over{M}} + Na + 1
$$

- $N$ 为样本量。
- $M$ 为 SNP 数量。
- $h^2$ 为观测尺度上的遗传力。
- $a$ 为混杂因素的影响，包括隐匿亲缘关系和群体分层。

![LD 评分回归示例](../images/ld_score_example.jpg)

LD 评分回归的详细内容请参阅以下文献。

- Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.

---



## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **LDSC 环境** —— Python 2 的 **conda** 环境（见[安装 LDSC](#install-ldsc)）。如有需要，可参考 [Miniconda](80_miniconda.md)。
    - **LDSC 参考资源** —— [Zenodo](https://zenodo.org/records/10515792) 上的东亚人群（EAS）权重和分区评分。部分教程需通过 Google Cloud（`gsutil`）获取 **EAS 全基因组 LD 评分**。
    - **GWAS 汇总统计量** —— 日本生物银行（BBJ）HDL-C 和 LDL-C 示例（见[整理汇总统计量](#munge-sumstats)）。

---

### 安装 LDSC {#install-ldsc}

可从 GitHub 下载 LDSC（GPL-3.0 许可）。
[https://github.com/bulik/ldsc](https://github.com/bulik/ldsc)

使用 [Conda](80_miniconda.md) 配置旧版 LDSC 环境。先激活 Python 3.10+，记下其路径供教程检查输入时使用。根据克隆的 LDSC 仓库中的环境文件创建 LDSC 环境，单独使用该环境的解释器做分析。

```Bash
export PREP_PYTHON="$(command -v python3)"
mkdir -p ~/tools
cd ~/tools

# clone the ldsc github repository
git clone https://github.com/bulik/ldsc.git

# create a virtual environment for ldsc (python2)
cd ldsc
conda env create --file environment.yml
# Activate ldsc at the analysis step below.
```

---



## 数据准备 {#data-preparation}

这里采用 [Sakaue、Kanai 等人（2021）](https://pubmed.ncbi.nlm.nih.gov/34594039/) 在日本生物银行（BBJ）开展的研究。请在 GWAS Catalog 中选择原始 GRCh37 文件。迈阿密图展示两项研究的 HapMap3 子集。下文的回归示例日志来自较早版本，获取当前估计值请重新运行脚本。

![BBJ HapMap3 子集按染色体绘制的迈阿密图，上方为 HDL-C，下方为 LDL-C](../images/bbj-catalog-miami.png)

---


### 下载示例汇总统计量 {#download-sample-summary-statistics}

```Bash
# From 08_LDSC
bash download_data.sh
```

---


辅助脚本使用 Python 3.10+ 处理日本人群的 HDL-C 和 LDL-C 研究，在本章目录下写出 `GCST90018736.HDLC.tsv.gz` 和 `GCST90018741.LDLC.tsv.gz`。研究样本量、原始文件、匹配规则和缓存配置见[数据集与参考面板](datasets.md#gwas-summary-statistics)。缓存就绪后运行 `bash download_data.sh --offline`。

LDSC 输入中，`A1` 是 Catalog 的效应等位基因，`A2` 是另一等位基因，`EAF` 和 `BETA` 都对应 `A1`。映射表提供 rsID。LDSC 还需要下方单独列出的 `w_hm3.snplist` 等位基因列表。

### 下载参考文件 {#download-reference-files}

**S-LDSC** 的预计算 LD 评分资源在 Zenodo 上以 **S-LDSC reference files** 发布（[记录 10515792](https://zenodo.org/records/10515792)，DOI [10.5281/zenodo.10515792](https://doi.org/10.5281/zenodo.10515792)，Steven Gazal，CC BY 4.0）。包括标准 LD 评分、baseline 和 baseline-LD 模型、权重、千人基因组计划第 3 阶段的 PLINK 和频率文件、HapMap3 SNP 列表、示例汇总统计量及 GRCh38 相关文件包。完整文件列表（EUR 和 EAS）、`readme_baseline_versions.txt` 以及 **107 项独立** GWAS 的汇总统计量压缩包 `sumstats_indep107.tgz` 详见该记录的说明。

**本教程**使用 EAS 的 BBJ 性状。请从 Zenodo 下载并解压 EAS 文件包，另下载 `munge_sumstats.py` 所需的 HapMap3 等位基因列表（见下方说明）。单性状 `--h2` 和跨性状 `--rg` 所需的 **EAS 全基因组 LD 评分**以及 **LDSC-SEG** 的 Cahoy 评分均**不在**记录 10515792 中，仍需通过 `gsutil` 从 Broad 的**请求者付费**存储桶获取。

在仓库根目录下用 Bash 运行以下命令。这里只请求公开文件。辅助脚本在解压前检查 Zenodo 发布的 MD5 值，并核对各编号脚本所需的路径。

```bash
(
  set -e
  helper="$PWD/scripts/prepare_data.py"
  mkdir -p "$HOME/tools/ldsc/resource"
  cd "$HOME/tools/ldsc/resource"
  python3 "$helper" references
)
```

如需离线运行，请参考[公开参考文件的下载地址和校验值](datasets.md#ld-reference-panels)。将三个 EAS 压缩包和 `w_hm3.snplist.gz` 放在 `~/tools/ldsc/resource/` 中，在 Python 命令末尾加上 `--offline`。文件名如含 `?download=1` 后缀，请将其去掉。重试前请移走冲突文件。

!!! warning "需另行下载的请求者付费资源"
    常规遗传力和遗传相关分析需要 `eas_ldscores/`，细胞类型示例需要 `Cahoy_EAS_1000Gv3_ldscores/`。请使用获准使用的本地副本，或在确认计费并设置 `BILLING_PROJECT` 后，仅执行下方所需的命令。这些请求可能产生费用。

```bash
(
set -e
cd "$HOME/tools/ldsc/resource"
: "${BILLING_PROJECT:?Set an authorized billing project first}"
# EAS LD scores for standard --h2 / --rg (Google Cloud, requester-pays — not on Zenodo 10515792)
gsutil -u "$BILLING_PROJECT" cp gs://broad-alkesgroup-public-requester-pays/LDSCORE/eas_ldscores.tar.bz2 .
tar -xjf eas_ldscores.tar.bz2

# Cell-type LDSC-SEG scores (Google Cloud, requester-pays)
gsutil -u "$BILLING_PROJECT" cp gs://broad-alkesgroup-public-requester-pays/LDSCORE/LDSC_SEG_ldscores/Cahoy_EAS_1000Gv3_ldscores.tar.gz .
tar -xzf Cahoy_EAS_1000Gv3_ldscores.tar.gz
)
```

**欧洲人群（EUR）分析**可从[同一 Zenodo 记录](https://zenodo.org/records/10515792) 获取 `1000G_Phase3_ldscores.tgz`、`1000G_Phase3_weights_hm3_no_MHC.tgz`、`1000G_Phase3_plinkfiles.tgz` 及 EUR 的 baseline 和 baselineLD 文件包，替代上述 EAS 文件。

---


## 整理汇总统计量 {#munge-sumstats}

分析前需要对原始汇总统计量进行格式转换和清洗。

文件准备好后，在 `08_LDSC/` 中打开已激活 Python 3.10+ 的 shell。保留该解释器用于离线数据检查，再激活旧版 LDSC 环境。

```bash
export PREP_PYTHON="$(command -v python3)"
conda activate ldsc
export PATH="$HOME/tools/ldsc:$PATH"
bash 0_munge.sh
```

脚本重新检查缓存输入后执行与下列命令等效的操作。后续 `ldsc.py` 命令均在同一 shell 中运行。

```bash
snplist=~/tools/ldsc/resource/w_hm3.snplist
munge_sumstats.py \
    --sumstats GCST90018736.HDLC.tsv.gz \
    --merge-alleles "$snplist" \
    --a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
    --chunksize 500000 --out BBJ_HDLC
munge_sumstats.py \
    --sumstats GCST90018741.LDLC.tsv.gz \
    --merge-alleles "$snplist" \
    --a1 A1 --a2 A2 --frq EAF --signed-sumstats BETA,0 --N-col N \
    --chunksize 500000 --out BBJ_LDLC
```

整理后将得到两个清洗并转换好格式的文件。

```
BBJ_HDLC.sumstats.gz
BBJ_LDLC.sumstats.gz
```
接下来用这两个文件运行 LD 评分回归。

---


## LD 评分回归 {#ld-score-regression_2}

单性状 LD 评分回归用于估计某一性状的遗传力和混杂因素（隐匿亲缘关系与群体分层）的影响。

- 参考文献：Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.

对整理后的汇总统计量执行以下命令。

```Bash
ldsc.py \
  --h2 BBJ_HDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_HDLC

ldsc.py \
  --h2 BBJ_LDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_LDLC

```

### GWAS Catalog 结果 {#gwas-catalog-results}

采用上述日本人群研究、本地 EAS LD 评分和 PLINK-NG LDSC v0.1 得到以下估计值。过滤设置和软件版本会影响结果。

| 指标 | 参与回归的 SNP 数 | 估计值（标准误） |
| --- | ---: | ---: |
| HDL-C 的 SNP 遗传力 | 1,029,063 | 0.1707 (0.0260) |
| LDL-C 的 SNP 遗传力 | 1,029,065 | 0.0817 (0.0126) |
| HDL-C 与 LDL-C 的遗传相关 | 1,028,896 | 0.0147 (0.0905) |

### HDL-C 历史日志（2022） {#historical-hdl-c-log-2022}

以下示例介绍如何解读早期版本的输出。

```Bash
cat BBJ_HDLC.log
*********************************************************************
* LD Score Regression (LDSC)
* Version 1.0.1
* (C) 2014-2019 Brendan Bulik-Sullivan and Hilary Finucane
* Broad Institute of MIT and Harvard / MIT Department of Mathematics
* GNU General Public License v3
*********************************************************************
Call: 
./ldsc.py \
--h2 BBJ_HDLC.sumstats.gz \
--ref-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ \
--out BBJ_HDLC \
--w-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ 

Beginning analysis at Sat Dec 24 20:40:34 2022
Reading summary statistics from BBJ_HDLC.sumstats.gz ...
Read summary statistics for 1020377 SNPs.
Reading reference panel LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read reference panel LD Scores for 1208050 SNPs.
Removing partitioned LD Scores with zero variance.
Reading regression weight LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read regression weight LD Scores for 1208050 SNPs.
After merging with reference panel LD, 1012040 SNPs remain.
After merging with regression SNP LD, 1012040 SNPs remain.
Using two-step estimator with cutoff at 30.
Total Observed scale h2: 0.1583 (0.0281)
Lambda GC: 1.1523
Mean Chi^2: 1.2843
Intercept: 1.0563 (0.0114)
Ratio: 0.1981 (0.0402)
Analysis finished at Sat Dec 24 20:40:41 2022
Total time elapsed: 6.57s
```

2022 年日志给出的数值如下。

- 观测尺度上的 h2 = 0.1583
- lambda GC = 1.1523
- 截距（intercept）= 1.0563
- 比值（Ratio）= 0.1981

根据 LDSC 文档，Ratio 表示 LD 评分回归截距归因于多基因遗传力以外因素的膨胀量占平均 chi^2 总膨胀量的比例。Ratio 应接近零，但实际中 10–20% 也不少见。

$$
Ratio = {{intercept-1}\over{mean(\chi^2)-1}}
$$

---


## UKB 各性状的 h2 和截距分布 {#distribution-of-h2-and-intercept-across-traits-in-ukb}

Neale 实验室使用 LDSC，对英国生物银行（UKB）超过 4,000 项主要 GWAS 估计了 SNP 遗传力。通过以下链接查看 SNP 遗传力和截距估计值的分布，可以了解 LD 评分回归通常能得到什么样的结果。

https://nealelab.github.io/UKBB_ldsc/viz_h2.html

---



## 跨性状 LD 评分回归 {#cross-trait-ld-score-regression}

跨性状 LD 评分回归用于估计两个性状之间的遗传相关。

以对齐后的 z 分数乘积为因变量、LD 评分为自变量进行回归。下式假设不存在额外的相关混杂因素。

$$
E[z_{1j}z_{2j}] = {{\sqrt{N_1N_2}\rho_g}\over{M}}l_j + {{\rho N_s}\over{\sqrt{N_1N_2}}}
$$

- $z_ij$ 表示性状 i 对 SNP j 的 z 分数。
- $N_i$ 为性状 i 的样本量。
- $N_s$ 为两项研究共有的个体数。
- $\rho$ 为这些个体的跨性状表型相关。样本无重叠时，这部分截距贡献为零。共享的群体结构或技术伪影也可能影响拟合截距。
- $\rho_g$ 为遗传协方差。
- $l_j$ 为 LD 评分。
- $M$ 为 SNP 数量。

由此可计算遗传相关。

$$
r_g = {{\rho_g}\over{\sqrt{h_1^2h_2^2}}}
$$

- 参考文献：Bulik-Sullivan, Brendan, et al. "An atlas of genetic correlations across human diseases and traits." Nature genetics 47.11 (2015): 1236-1241.

```Bash
ldsc.py \
  --rg BBJ_HDLC.sumstats.gz,BBJ_LDLC.sumstats.gz \
  --ref-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --w-ld-chr ~/tools/ldsc/resource/eas_ldscores/ \
  --out BBJ_HDLC_LDLC

```
**跨性状历史日志（2022）。** 早期版本的估计值有所不同。当前示例见 [GWAS Catalog 结果](#gwas-catalog-results)。

```
*********************************************************************
* LD Score Regression (LDSC)
* Version 1.0.1
* (C) 2014-2019 Brendan Bulik-Sullivan and Hilary Finucane
* Broad Institute of MIT and Harvard / MIT Department of Mathematics
* GNU General Public License v3
*********************************************************************
Call: 
./ldsc.py \
--ref-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ \
--out BBJ_HDLC_LDLC \
--rg BBJ_HDLC.sumstats.gz,BBJ_LDLC.sumstats.gz \
--w-ld-chr /home/he/tools/ldsc/resource/eas_ldscores/ 

Beginning analysis at Thu Dec 29 21:02:37 2022
Reading summary statistics from BBJ_HDLC.sumstats.gz ...
Read summary statistics for 1020377 SNPs.
Reading reference panel LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read reference panel LD Scores for 1208050 SNPs.
Removing partitioned LD Scores with zero variance.
Reading regression weight LD Score from /home/he/tools/ldsc/resource/eas_ldscores/[1-22] ... (ldscore_fromlist)
Read regression weight LD Scores for 1208050 SNPs.
After merging with reference panel LD, 1012040 SNPs remain.
After merging with regression SNP LD, 1012040 SNPs remain.
Computing rg for phenotype 2/2
Reading summary statistics from BBJ_LDLC.sumstats.gz ...
Read summary statistics for 1217311 SNPs.
After merging with summary statistics, 1012040 SNPs remain.
1012040 SNPs with valid alleles.

Heritability of phenotype 1
---------------------------
Total Observed scale h2: 0.1054 (0.0383)
Lambda GC: 1.1523
Mean Chi^2: 1.2843
Intercept: 1.1234 (0.0607)
Ratio: 0.4342 (0.2134)

Heritability of phenotype 2/2
-----------------------------
Total Observed scale h2: 0.0543 (0.0211)
Lambda GC: 1.0833
Mean Chi^2: 1.1465
Intercept: 1.0583 (0.0335)
Ratio: 0.398 (0.2286)

Genetic Covariance
------------------
Total Observed scale gencov: 0.0121 (0.0106)
Mean z1*z2: -0.001
Intercept: -0.0198 (0.0121)

Genetic Correlation
-------------------
Genetic Correlation: 0.1601 (0.1821)
Z-score: 0.8794
P: 0.3792


Summary of Genetic Correlation Results
p1                    p2      rg      se       z       p  h2_obs  h2_obs_se  h2_int  h2_int_se  gcov_int  gcov_int_se
BBJ_HDLC.sumstats.gz  BBJ_LDLC.sumstats.gz  0.1601  0.1821  0.8794  0.3792  0.0543     0.0211  1.0583     0.0335   -0.0198       0.0121

Analysis finished at Thu Dec 29 21:02:47 2022
Total time elapsed: 10.39s
```

---



## 分区 LD 评分回归 {#partitioned-ld-regression}

分区 LD 评分回归用于评估各功能类别对总 SNP 遗传力的贡献。

$$
E[\chi^2] = N \sum\limits_C \tau_C l(j,C) + Na + 1
$$

- $C$ 为功能类别。
- $l(j,C)$ 为 SNP j 在类别 C 中的 LD 评分。
- $\tau_C$ 为类别 C 中每个 SNP 对遗传力的贡献。


- 参考文献：Finucane, Hilary K., et al. "Partitioning heritability by functional annotation using genome-wide association summary statistics." Nature genetics 47.11 (2015): 1228-1235.

```Bash
ldsc.py \
  --h2 BBJ_HDLC.sumstats.gz \
  --overlap-annot \
  --ref-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_baseline_v1_2_ldscores/baseline. \
  --frqfile-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_plinkfiles/1000G.EAS.QC. \
  --w-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_weights_hm3_no_MHC/weights.EAS.hm3_noMHC. \
  --out BBJ_HDLC_baseline

```

---


## 细胞类型特异性 LD 评分回归 {#celltype-specificity-ld-regression}

LDSC-SEG 将 LD 评分回归应用于特异性表达的基因。

这是分区 LD 评分回归的扩展，按组织或细胞类型特异性基因定义类别。

- 参考文献：Finucane, Hilary K., et al. "Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types." Nature genetics 50.4 (2018): 621-629.

```Bash
ldsc.py \
  --h2-cts BBJ_HDLC.sumstats.gz \
  --ref-ld-chr-cts ~/tools/ldsc/resource/Cahoy_EAS_1000Gv3_ldscores/Cahoy.EAS.ldcts \
  --ref-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_baseline_v1_2_ldscores/baseline. \
  --w-ld-chr ~/tools/ldsc/resource/1000G_Phase3_EAS_weights_hm3_no_MHC/weights.EAS.hm3_noMHC. \
  --out BBJ_HDLC_baseline_cts
```

---

## 示例脚本 {#sample-script}

在仓库根目录下先完成[安装 LDSC](#install-ldsc)，准备两个 BBJ 文件并核对各编号脚本中的参考路径。

!!! example "运行完整流程"
    ```bash
    cd 08_LDSC
    export PREP_PYTHON="$(command -v python3)"
    conda activate ldsc
    bash 0_munge.sh && bash 1_ldsc_h2.sh && bash 2_ldsc_rg.sh && \
        bash 3_ldsc_partitioned.sh && bash 4_ldsc_seg.sh
    ```

辅助脚本包括 `0_munge.sh`、`1_ldsc_h2.sh`、`2_ldsc_rg.sh`、`3_ldsc_partitioned.sh`、`4_ldsc_seg.sh` 和 `download_data.sh`。

---

## 关键术语 {#key-terms}

LD 评分回归、LDSC、SNP 遗传力、遗传相关、分区遗传力、LDSC-SEG、汇总统计量整理

---

## 参考文献 {#references}
- Gazal, S. S-LDSC reference files (1000 Genomes Phase 3 LD scores, baseline/baseline-LD models, weights, plink/frequency files, HapMap3 lists, example sumstats). Zenodo (2024). https://doi.org/10.5281/zenodo.10515792
- Bulik-Sullivan, Brendan K., et al. "LD Score regression distinguishes confounding from polygenicity in genome-wide association studies." Nature genetics 47.3 (2015): 291-295.
- Bulik-Sullivan, Brendan, et al. "An atlas of genetic correlations across human diseases and traits." Nature genetics 47.11 (2015): 1236-1241.
- Finucane, Hilary K., et al. "Partitioning heritability by functional annotation using genome-wide association summary statistics." Nature genetics 47.11 (2015): 1228-1235.
- Finucane, Hilary K., et al. "Heritability enrichment of specifically expressed genes identifies disease-relevant tissues and cell types." Nature genetics 50.4 (2018): 621-629.
- [Sakaue, Kanai et al. (2021)](https://pubmed.ncbi.nlm.nih.gov/34594039/). 日本人群 GWAS Catalog 汇总统计量的来源。
- 仅作历史示例。 Kanai, Masahiro, et al. "Genetic analysis of quantitative traits in the Japanese population links cell types to complex human diseases." Nature genetics 50.3 (2018): 390-400.

## 更正记录 {#correction}

- **2026-12-21 · A41** 定义跨性状 LD 评分回归中的样本重叠项。
- **2026-12-21 · R02** 指向现有的汇总统计量整理脚本，列出带编号的 LDSC 步骤。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
- **2026-12-21** 区分公开和收费资源，检查本地输入与文件名。
- **2026-12-21** 改用 GWAS Catalog 的日本人群研究，更新迈阿密图、共享缓存说明和效应等位基因。
- **2026-12-21** 列出两种血脂输出，区分 Catalog 估计值与 2022 年日志。
- **2026-12-21** 将共用的研究数据和参考文件下载列表移至数据集页面。
