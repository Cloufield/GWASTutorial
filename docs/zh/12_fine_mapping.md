---
module_id: 12_fine_mapping
type: hands_on
title: 精细定位基础
prerequisites: [06_Association_tests]
produces: [sig_locus_mt.raw, sig_locus_mt.ld, susie_pip.tsv]
primary_script: calculate_ldr.sh
tools: [python3, plink, R, susieR]
concepts:
  - fine-mapping
  - posterior inclusion probability
  - credible set
  - SuSiE
---

# 精细定位 {#fine-mapping}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../12_fine_mapping/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 简介 {#introduction}

在疾病的全基因组关联研究（GWAS）中，若一个位点（或基因组区域）与疾病显著关联，精细定位（fine-mapping）的目标就是找出该位点中导致疾病的一个或多个因果变异。

发现显著的 GWAS 关联信号后，精细定位可以缩小范围，找出哪些具体变异可能具有因果作用，区分那些仅因与真正的因果变异存在连锁不平衡（LD）而显示关联的变异。

!!! info "什么是精细定位？"
    精细定位是一种统计方法，用于从与性状显著关联的基因组区域中找出最可能具有因果作用的变异，帮助区分以下两类变异。

    - **因果变异**：直接影响性状的变异。
    - **标签变异**：仅因与因果变异存在 LD 而呈现关联的变异。

使用个体水平数据进行精细定位时，通常拟合以下多元线性回归模型。

$$y = Xb + e$$

其中，

- $y$ 是表型向量。
- $X$ 是基因型矩阵。
- $b = (b_1, …, b_J)^T$ 是变异的遗传效应向量。
- $e$ 是误差项。

贝叶斯精细定位旨在估计**后验纳入概率（posterior inclusion probability，PIP）**，用以衡量支持变异 $j$ 效应非零（即具有因果作用）的证据。

!!! info "后验纳入概率（PIP）"
    PIP 表示给定观测数据时某变异为因果变异的概率。对所有将变异 $j$ 纳为因果变异的模型的**后验概率**求和即可得到 PIP。

    $$ PIP_j := Pr(b_j \neq 0 | X, y) $$

    - PIP 的范围为 0 到 1。
    - PIP 越高，支持该变异具有因果作用的证据越强。
    - PIP > 0.5 的变异通常被视为较有希望的候选因果变异。

!!! info "贝叶斯方法与后验概率"
    贝叶斯精细定位使用贝叶斯定理计算每个模型（因果变异组合）的后验概率。

    $$ Pr(M_m | O) = \frac{Pr(O | M_m) Pr(M_m)}{\sum_{i=1}^n Pr(O | M_i) Pr(M_i)} $$

    其中，

    - $O$ 为观测数据（基因型和表型）。
    - $M$ 为模型（精细定位中的因果变异组合）。
    - $Pr(M_m | O)$ 为模型 $m$ 的**后验概率**，即给定数据时模型 $m$ 成立的概率。
    - $Pr(O | M_m)$ 为**似然**，即模型 $m$ 成立时观测到该数据的概率。
    - $Pr(M_m)$ 为模型 $m$ 的**先验分布**，即模型 $m$ 成立的先验概率。
    - $\sum_{i=1}^n Pr(O | M_i) Pr(M_i)$ 为**证据**，即观测到该数据的概率，也就是 $Pr(O)$。

!!! info "可信集"
    **可信集**（credible set）是以 $\alpha$ 的概率包含所有因果变异的最小变异集合。

    假设每个位点只有一个因果变异，可信集的计算步骤如下。

    1. 按后验概率从高到低排列变异。
    2. 将概率依次相加，直到累积和 $\geq \alpha$。

    精细定位通常报告 **95% 可信集**（$\alpha = 0.95$），即真正的因果变异有 95% 的概率包含在集合中。

    !!! tip "解读可信集"
        - 可信集越小，精细定位的分辨率越高。
        - 存在多个因果变异时，SuSiE 等方法可识别多个可信集。

!!! note "常用精细定位工具"

    **假设位点内只有一个因果变异的方法**

    - **ABF**（Approximate Bayes Factor，近似贝叶斯因子）是一种针对单个因果变异的快速精细定位方法。

    **允许位点内存在多个因果变异的方法**

    - **SuSiE / SuSiE-RSS**：单效应之和模型，可使用个体水平数据或汇总统计量。
    - **CAVIAR、CAVIARBF、eCAVIAR**：贝叶斯精细定位方法。
    - **FINEMAP**：使用汇总统计量的贝叶斯精细定位方法。

    **假设少数较大因果效应与众多微小效应并存的方法**

    - **SuSiE-inf**：针对混合效应的 SuSiE 扩展。
    - **FINEMAP-inf**：针对混合效应的 FINEMAP 扩展。

    **跨祖源精细定位方法**

    - **SUSIEX**：SuSiE 在跨祖源分析中的扩展。
    - **MESuSiE**（Multi-ancestry SuSiE）：使用多个祖源的 GWAS 汇总统计量，同时对共享和祖源特异的因果信号建模，可处理不同祖源的多种 LD 模式，通过变分推断支持大规模计算。
    - **MultiSuSiE**：将 SuSiE 扩展到多个祖源，允许不同群体的因果效应量不同。在大型多祖源数据集中，该方法以较低的计算成本提高了统计功效和分辨率。

    更多信息见[这里](https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/)。

本教程以 **SuSiE** 为例。SuSiE 是“单效应之和”（Sum of Single Effects）模型的缩写。

---


### SuSiE 模型 {#susie-model}

SuSiE 的核心思想是把遗传效应向量分解为多个单效应之和。

$$b = \sum_{l=1}^L b_l $$

其中，

- 每个向量 $b_l = (b_{l1}, …, b_{lJ})^T$ 都是**单效应**向量，只有一个非零元素。
- $L$ 是因果变异数量的上限。
- 可用**迭代贝叶斯逐步选择法（IBSS）**拟合该模型。

!!! info "为什么称为“单效应之和”？"
    SuSiE 将遗传效应建模为多个单效应之和，每个单效应对应一个因果变异。这样 SuSiE 就可以实现以下目标。

    - 识别同一区域内的多个因果变异。
    - 考虑变异之间的 LD。
    - 给出各因果变异的 PIP 和可信集。

---


### SuSiE-RSS（汇总统计量） {#susie-rss-summary-statistics}

为使用汇总统计量进行 SuSiE 精细定位（SuSiE-RSS），研究者将 IBSS 改为以充分统计量为输入的 IBSS-ss。SuSiE-RSS 从汇总统计量（效应量、标准误和 LD 矩阵）近似推算充分统计量，无需个体水平数据即可做精细定位。

!!! quote "SuSiE 和 SuSiE-RSS 参考文献"
    SuSiE 和 SuSiE-RSS 的详细说明见以下文献。

    - **SuSiE（个体水平数据）**：Wang, G., Sarkar, A., Carbonetto, P., & Stephens, M. (2020). A simple new approach to variable selection in regression, with application to genetic fine mapping. *Journal of the Royal Statistical Society: Series B*, 82(5), 1273-1300.

    - **SuSiE-RSS（汇总统计量）**：Zou, Y., Carbonetto, P., Wang, G., & Stephens, M. (2022). Fine-mapping from summary data with the "Sum of Single Effects" model. *PLoS Genetics*, 18(7), e1010299. [链接](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1010299)

---




## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **数据** —— `12_fine_mapping` 中随附的第 06 章关联分析固定归档。先在 `01_Dataset` 中解压第 01 章的基因型 ZIP 文件。
    - **输出** —— 由脚本重新生成的 `sig_locus.tsv` 和 `sig_locus.snplist`。
    - **参考数据** —— 第 01 章的面板，其中 BIM A1 对应各 ID 中的 ALT 等位基因。
    - **软件** —— Python 3、PLINK 1.9、R 和 [susieR](https://stephenslab.github.io/susieR/)。

!!! tip "位点选择"
    通常按以下步骤操作。

    - 从 GWAS 中找出各位点最显著的变异（如满足 $p < 5 \times 10^{-8}$ 的变异）。
    - 围绕每个最显著变异划定区域（如 ±500 kb 或 ±1 Mb）。
    - 提取该区域内所有变异的汇总统计量。

## 示例脚本 {#sample-script}

准备好上述输入并安装 susieR 后，在 `12_fine_mapping` 中运行以下命令。第一条命令重建位点数据并导出基因型计数。第二条命令计算带符号的 LD 并拟合 SuSiE-RSS。

```bash
bash calculate_ldr.sh && Rscript run_susie.R
```

### 重建固定版本的示例 {#rebuild-the-frozen-example}

使用本目录归档的 `1kgeas.B1.glm.firth.gz`，独立于第 06 章的新运行结果。归档包含 1,128,732 行，其中 220,793 次检验失败。模拟因果变异 `2:55620927:G:A` 的检验失败。即便可信集很小，缺少该变异仍会限制因果解读。

`prepare_locus.py` 选取与 chr2:55,513,738 距离严格小于 500 kb 且加性检验成功的记录，将这 379 行与第 01 章解压后的 BIM 文件对齐。计数等位基因为 BIM A1（ALT）。若受检等位基因为 REF，需对 Z 和 log OR 取相反数、对 OR 取倒数，用 1 减去原等位基因频率。SE 和 P 保持不变。保留归档 `Z_STAT` 的原始报告精度。[PLINK](https://www.cog-genomics.org/plink/2.0/formats#glm_logistic) 此处报告 Wald Z，用四舍五入后的 OR 和 SE 重算可能有细微差异。不要从另一种检验的 P 值推导 Z。

## 计算 LD 矩阵 {#ld-matrix-calculation}

```bash
cd 12_fine_mapping
bash calculate_ldr.sh
```

脚本重建表格与列表，检查 BIM 顺序和等位基因，并用 PLINK 1.9 导出基因型计数。R 步骤核实每列的 ID 和等位基因，用列均值填补缺失剂量，再计算带符号的相关系数。这样所有变异对均使用相同的 504 个面板样本。逐对删除缺失值可能产生不定矩阵。单独生成的 `sig_locus_mt_r2.ld` 丢失了方向信息，仅用于可视化。

该面板与模拟研究的样本有重叠，但未复现其质控、缺失情况或协变量校正。条件允许时优先使用匹配的样本内 LD，在解读 PIP 前调查 LD 与汇总统计量的差异。
## 使用 SuSiE-R 和汇总统计量做精细定位 {#fine-mapping-with-summary-statistics-using-susie-r}

---


### 安装 {#installation}

!!! example "安装 SuSiE-R 包"
    ```r
    # Install from CRAN
    install.packages("susieR")
    
    # Or install from GitHub for latest version
    # install.packages("devtools")
    # devtools::install_github("stephenslab/susieR")
    ```

---


### 运行 SuSiE-RSS {#running-susie-rss}

```bash
Rscript run_susie.R
```

此教学示例拟合使用 `susie_rss(z = s$Z, R = R, n = median(s$N), L = 10, estimate_residual_variance = FALSE)`。在二分类性状分析中，以统一样本量 N = 495 近似 488–496 个观测值。脚本在两个端点重新拟合，报告最大的 PIP 绝对变化，检查收敛情况并写出 `susie_pip.tsv`。这种敏感性检查无法解决模型或 LD 不匹配的问题。

### 解读 SuSiE 结果 {#interpreting-susie-results}

PIP 概括了在给定拟合模型和可用变异条件下的纳入概率。可信集将一个信号的备选变异归在一起。请检查纯度与 LD，并考虑可能没有返回任何可信集。最强的标签变异未必具有因果作用。

```r
# In R from 12_fine_mapping
source("run_susie.R")
plot(s$POS, fitted_rss$pip, xlab = "Position on chromosome 2", ylab = "PIP")
```

[Notebook](../finemapping_susie.ipynb) 通过 Python 调用本地安装的 R 和 PLINK 执行相同步骤。

---

## 关键术语 {#key-terms}

精细定位、后验纳入概率、可信集、SuSiE、SuSiE-RSS、连锁不平衡矩阵

---

## 参考文献 {#references}

---


### SuSiE 方法论文 {#susie-method-papers}

- **SuSiE（个体水平数据）**： Wang, G., Sarkar, A., Carbonetto, P., & Stephens, M. (2020). A simple new approach to variable selection in regression, with application to genetic fine mapping. *Journal of the Royal Statistical Society: Series B*, 82(5), 1273-1300. https://doi.org/10.1111/rssb.12388

- **SuSiE-RSS（汇总统计量）**： Zou, Y., Carbonetto, P., Wang, G., & Stephens, M. (2022). Fine-mapping from summary data with the "Sum of Single Effects" model. *PLoS Genetics*, 18(7), e1010299. https://doi.org/10.1371/journal.pgen.1010299

---


### 精细定位综述 {#fine-mapping-reviews}

- Schaid, D. J., Chen, W., & Larson, N. B. (2018). From genome-wide associations to candidate causal variants by statistical fine-mapping. *Nature Reviews Genetics*, 19(8), 491-504. https://doi.org/10.1038/s41576-018-0016-z

---


### 软件与工具 {#software-and-tools}

- **PLINK**: Purcell, S., Neale, B., Todd-Brown, K., Thomas, L., Ferreira, M. A., Bender, D., ... & Sham, P. C. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. *The American Journal of Human Genetics*, 81(3), 559-575. https://doi.org/10.1086/519795

- **SuSiE-R 文档**：[https://stephenslab.github.io/susieR/](https://stephenslab.github.io/susieR/)

- **精细定位工具目录**：[https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/](https://cloufield.github.io/CTGCatalog/Tools_Fine_mapping_README/)

## 更正记录 {#correction}

- **2026-12-21 · A02** 将效应、优势、频率和带符号的 LD 对齐到 BIM A1。
- **2026-12-21 · A09** 统计拟合失败次数并区分归档与新分析。
- **2026-12-21 · A16** 从归档 GWAS 重建一个位点并检查标记顺序。
- **2026-12-21 · A17** 在 SuSiE-RSS 中比较样本量中位数与端点值。
- **2026-12-21 · R02, A02** 恢复可运行的示例并说明归档的 Wald 统计量。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
