
# 罕见变异关联检验 {#rare-variant-association-tests}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../34_rare_variant/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 简介 {#introduction}

传统全基因组关联研究（GWAS）主要关注常见变异（通常指次要等位基因频率 MAF > 0.05）。罕见变异（MAF < 0.01 或 0.005）也可能影响疾病风险，尤其是复杂性状。单变异关联检验发现罕见变异关联的功效有限，原因如下。

- **等位基因频率低**，样本中携带者少。
- **效应量小**，单个罕见变异的效应可能较弱。
- **多重检验负担重**，检验大量罕见变异需要严格的显著性阈值。

罕见变异关联检验汇总同一基因或基因组区域内多个变异的信息，以应对上述难题。这些方法大致分为以下几类。

- **负担检验**（burden test）将变异合并为遗传评分，假定各变异的效应方向一致。
- **自适应负担检验**根据数据自适应确定权重，突出重要变异。
- **方差组分检验**检验遗传效应的方差，允许保护性变异和风险变异共存。
- **综合检验（omnibus test）**结合负担检验和方差组分检验，力求最大化功效。

!!! info "何时使用罕见变异关联检验？"
    罕见变异检验尤其适合以下场景。

    - **基因水平分析**。检验基因或基因组区域与性状是否关联。
    - **基于功能注释的分析**。检验特定功能类别的变异，如功能缺失或错义变异。
    - **通路分析**。检验生物通路中的基因集合。
    - **全外显子组或全基因组测序研究**。此类研究可获得大量罕见变异。

!!! note "常用罕见变异分析工具"

    - **SKAT/SKAT-O**：序列核关联检验（R 包）
    - **REGENIE**：支持负担检验、SKAT 和 ACAT
    - **MAGMA**：使用 GWAS 汇总统计量进行基因水平分析
    - **ACAT/ACAT-O**：聚合柯西关联检验

---


## 负担检验 {#burden-test}

负担检验将多个罕见变异合并为单一遗传评分，通常计算每个人携带的罕见等位基因数。基本假设是区域内所有变异效应方向一致，要么都增加风险，要么都起保护作用。

!!! info "基本负担检验模型"
    对于含 $k$ 个罕见变异的区域，个体 $i$ 的负担评分如下。

    $$B_i = \sum_{j=1}^{k} w_j G_{ij}$$

    其中

    - $G_{ij}$ 是个体 $i$ 在变异 $j$ 处的基因型（0、1 或 2）。
    - $w_j$ 是变异 $j$ 的权重，通常根据 MAF 或功能注释确定。

    以负担评分为自变量、表型为因变量进行回归，检验关联。

    $$y_i = \alpha + \beta B_i + \epsilon_i$$

    其中 $\beta$ 表示负担评分对表型的效应。

!!! example "常用的负担评分计算方法"

    - **简单计数**。对全部变异设 $w_j = 1$，即统计罕见等位基因数。
    - **基于 MAF 的权重** $w_j=1/\sqrt{p_j(1-p_j)}$ 在哈迪–温伯格平衡（HWE）下与基因型标准差成反比，相差一个常数因子。
    - **功能权重**。赋予功能缺失或错义变异更高权重。

!!! warning "负担检验的局限"

    - **方向假设**。假定所有变异的效应方向一致。
    - **功效损失**。保护性变异和风险变异并存时，其效应可能相互抵消。
    - **变异选择**。需要审慎选择纳入的变异，例如根据 MAF 阈值和功能注释筛选。

!!! quote "负担检验参考文献"

    - Morgenthaler, S., & Thilly, W. G. (2007). A strategy to discover genes that carry rare but relevant variants in disease association studies. *American journal of human genetics*, 80(4), 703-714.
    - Li, B., & Leal, S. M. (2008). Methods for detecting associations with rare variants for common diseases: application to analysis of sequence data. *The American Journal of Human Genetics*, 83(3), 311-321.

---


## SKAT 和 SKAT-O {#skat-and-skat-o}

序列核关联检验（Sequence Kernel Association Test，SKAT）是一种方差组分检验，检验遗传效应的方差而非均值。与负担检验相比，SKAT 允许同一区域中同时存在保护性和风险变异，因此在效应方向未知时更灵活。

---


### SKAT（序列核关联检验） {#skat-sequence-kernel-association-test}

SKAT 将遗传效应建模为随机效应，检验其方差是否大于零。

!!! info "SKAT 模型"
    对于含 $k$ 个变异的区域，SKAT 作如下假设。

    $$y_i = \alpha + \sum_{j=1}^{k} G_{ij} \beta_j + \epsilon_i$$

    此处各效应 $\beta_j\sim N(0,w_j^2\tau)$ 相互独立，其方差 $w_j^2\tau$ 随变异而异。零假设为 $\tau=0$。

    SKAT 检验统计量如下。

    $$Q = (y - \hat{\mu})' K (y - \hat{\mu})$$

    其中 $K = GWG'$ 为核矩阵，$G$ 为基因型矩阵，$W = diag(w_1^2, ..., w_k^2)$ 包含变异权重。

    零假设下，$Q$ 服从卡方混合分布，可通过矩匹配近似。

!!! example "常用 SKAT 权重"

    - **Beta 权重** $w_j = Beta(MAF_j; 1, 25)$ 提高较罕见变异的权重。
    - **基于 MAF 的权重**为 $w_j = 1/\sqrt{MAF_j(1-MAF_j)}$。
    - **功能权重**提高预测有害变异的权重。

---


### SKAT-O（最优 SKAT） {#skat-o-optimal-skat}

SKAT-O 是结合负担检验和方差组分检验的最优检验。它在 0 至 1 的相关参数 $\rho$ 范围内搜索最优组合。

- $\rho = 0$ 为纯方差组分检验（SKAT）。
- $\rho = 1$ 为纯负担检验。
- $0 < \rho < 1$ 为加权组合。

!!! info "SKAT-O 检验统计量"
    SKAT-O 采用负担检验与 SKAT 统计量的线性组合。

    $$Q_\rho = (1-\rho) Q_{SKAT} + \rho Q_{Burden}$$

    在预设的 $\rho$ 网格上，SKAT-O 选取各分量检验中最小的 P 值，并对这种相关搜索进行校准。直接采用最小值会使检验过于宽松。

!!! tip "如何选择 SKAT 和 SKAT-O？"

    - **SKAT** 适用于预期保护性与风险变异共存或效应方向未知时。
    - **SKAT-O** 适用于遗传架构不确定时（建议作为默认选择）。
    - **负担检验**适用于有充分先验依据认为各变异效应方向一致时。

!!! quote "SKAT 参考文献"

    - Wu, M. C., Lee, S., Cai, T., Li, Y., Boehnke, M., & Lin, X. (2011). Rare-variant association testing for sequencing data with the sequence kernel association test. *The American Journal of Human Genetics*, 89(1), 82-93.
    - Lee, S., Emond, M. J., Bamshad, M. J., Barnes, K. C., Rieder, M. J., Nickerson, D. A., ... & Lin, X. (2012). Optimal unified approach for rare-variant association testing with application to small-sample case-control whole-exome sequencing studies. *The American Journal of Human Genetics*, 91(2), 224-237.

---


## ACAT：聚合柯西关联检验 {#acat-aggregated-cauchy-association-test}

聚合柯西关联检验（Aggregated Cauchy Association Test，ACAT）是一种快速且功效高的 P 值合并方法，无需连锁不平衡（LD）信息或相关结构，即可合并不同检验（如不同变异集合、不同注释）的 P 值。

!!! info "ACAT 检验统计量"
    对于 $k$ 个检验，设 P 值为 $p_1, p_2, ..., p_k$、权重为 $w_1, w_2, ..., w_k$，则 ACAT 检验统计量为

    $$T_{ACAT} = \sum_{i=1}^{k} w_i \tan\{(0.5 - p_i)\pi\}$$

    ACAT 的 P 值可近似为

    $$p \approx \frac{1}{2} - \frac{\arctan(T_{ACAT}/w)}{\pi}$$

    其中 $w = \sum_{i=1}^{k} w_i$ 为权重之和。

!!! info "ACAT 的主要优势"

    - **无需 LD**。只需输入 P 值和权重。
    - **计算快**。只需简单算术运算，不用矩阵求逆。
    - **稳健**。即便各检验相关，也有良好表现。
    - **灵活**。可合并不同类型检验的 P 值。

!!! example "ACAT 应用"

    - **ACAT-V** 合并基因内单变异检验的 P 值。
    - **ACAT-O** 寻找负担检验与方差组分检验的最优组合，类似 SKAT-O。
    - **ACAT-G** 合并通路内多个基因的 P 值。

!!! quote "ACAT 参考文献"
    ACAT 的突出特点是只需输入 P 值及权重，并可用柯西分布较好地近似其 P 值。具体而言，计算时既不需要某个基因组区域内的 LD 信息，也不需要集合层面检验统计量之间的相关结构。

    Liu, Y., Chen, S., Li, Z., Morrison, A. C., Boerwinkle, E., & Lin, X. (2019). ACAT: a fast and powerful p value combination method for rare-variant analysis in sequencing studies. *The American Journal of Human Genetics*, 104(3), 410-421.

---


## 实际应用中的注意事项 {#practical-considerations}

---


### 变异选择与注释 {#variant-selection-and-annotation}

进行罕见变异检验前，应明确以下事项。

**定义变异集合**。纳入哪些变异？

   - MAF 阈值（如 MAF < 0.01 或 0.005）
   - 功能注释（如功能缺失、错义、调控）
   - 质量过滤（如检出率、哈迪–温伯格平衡）

**界定区域**。使用基因边界、调控区或自定义区间。

**分配权重**。如何赋予各变异权重？

   - 按 MAF 加权（提高较罕见变异的权重）
   - 按功能加权（提高预测有害变异的权重）
   - 等权

!!! tip "常见 MAF 阈值"

    - **极罕见**：MAF < 0.0001（如仅出现一次或两次的变异）
    - **罕见**：MAF < 0.001
    - **低频**：MAF < 0.01
    - **包括低频变异**：MAF < 0.05

---


### 多重检验校正 {#multiple-testing-correction}

检验多个基因或区域时，需进行多重检验校正。

- **Bonferroni 校正**将显著性阈值除以检验次数。
- **错误发现率（FDR）**控制错误发现比例的期望值。
- **置换法**利用置换后的数据计算经验 P 值。

---


### 软件工具 {#software-tools}

!!! note "常用罕见变异分析工具"

    - **SKAT R 包**提供 `SKAT`、`SKATBinary`、`SKATBinary.SSD.All` 函数。
    - **REGENIE** 是支持负担检验、SKAT 和 ACAT 的命令行工具。
    - **MAGMA** 使用 GWAS 汇总统计量进行基因水平分析。
    - **ACAT R 包**提供 `ACAT` 函数合并 P 值。

---


## 关键术语 {#key-terms}

罕见变异、次要等位基因频率（MAF）、负担检验、SKAT、SKAT-O、方差组分检验、综合检验、核矩阵、ACAT、基因水平分析、功能注释、功能缺失变异、变异权重、多重检验校正、Bonferroni 校正、错误发现率（FDR）、全外显子组测序、全基因组测序

---


## 参考文献 {#references}

---


### 罕见变异分析概览 {#general-rare-variant-analysis}
- Lee, S., Abecasis, G. R., Boehnke, M., & Lin, X. (2014). Rare-variant association analysis: study designs and statistical tests. *The American Journal of Human Genetics*, 95(1), 5-23.
- Auer, P. L., & Lettre, G. (2015). Rare variant association studies: considerations, challenges and opportunities. *Genome medicine*, 7(1), 1-11.

---


### 负担检验 {#burden-tests}
- Morgenthaler, S., & Thilly, W. G. (2007). A strategy to discover genes that carry rare but relevant variants in disease association studies. *American journal of human genetics*, 80(4), 703-714.
- Li, B., & Leal, S. M. (2008). Methods for detecting associations with rare variants for common diseases: application to analysis of sequence data. *The American Journal of Human Genetics*, 83(3), 311-321.

---


### SKAT 和 SKAT-O {#skat-and-skat-o_1}
- Wu, M. C., Lee, S., Cai, T., Li, Y., Boehnke, M., & Lin, X. (2011). Rare-variant association testing for sequencing data with the sequence kernel association test. *The American Journal of Human Genetics*, 89(1), 82-93.
- Lee, S., Emond, M. J., Bamshad, M. J., Barnes, K. C., Rieder, M. J., Nickerson, D. A., ... & Lin, X. (2012). Optimal unified approach for rare-variant association testing with application to small-sample case-control whole-exome sequencing studies. *The American Journal of Human Genetics*, 91(2), 224-237.

---


### ACAT {#acat}
- Liu, Y., Chen, S., Li, Z., Morrison, A. C., Boerwinkle, E., & Lin, X. (2019). ACAT: a fast and powerful p value combination method for rare-variant analysis in sequencing studies. *The American Journal of Human Genetics*, 104(3), 410-421.

## 更正 {#correction}

- **2026-12-21 · A53** 说明罕见变异权重的尺度及 SKAT-O 搜索过程。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
