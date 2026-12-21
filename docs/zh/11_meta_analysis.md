---
module_id: 11_meta_analysis
type: hands_on
title: 荟萃分析
prerequisites: [06_Association_tests]
produces: [synthetic_ivw_1.tbl]
primary_script: GlucoseExample/metal.txt
tools: [metal]
concepts:
  - meta-analysis
  - fixed effects
  - random effects
---

# 荟萃分析 {#meta-analysis}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../11_meta_analysis/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 目标 {#aims}

荟萃分析（meta-analysis）是将多项研究的证据合并为一个结果时最常用的统计方法之一。

!!! note "小规模全基因组关联研究（GWAS）可能面临的问题"
    - 标记和遗传变异的覆盖度低
    - 效应量估计准确度较低
    - 统计功效低

随着越来越多的汇总统计量公开，可以通过荟萃分析有效整合多项 GWAS 的汇总统计量来应对这些问题。样本量增加，统计功效也随之提高。

!!! note "荟萃分析能实现哪些目标？"

    - [x] 提高 GWAS 的统计功效。
    - [x] 改进效应量估计，有助于后续分析，如多基因风险评分（PRS）或孟德尔随机化（MR）。
    - [x] 为研究患病率较低或研究不足的疾病提供机会。
    - [x] 在不同研究间交叉验证发现。

---


## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **GWAS 汇总统计量** —— 逐队列协调 CHR、POS、BETA、SE、P、N、等位基因和 EAF 等信息，见[数据协调与质控](#harmonization-and-qc-for-gwa-meta-analysis)。
    - **软件 METAL** —— 用于固定效应示例（见 [METAL](#metal)）。随机效应部分使用 R 和 `metafor`。

---

## 荟萃分析的典型流程 {#a-typical-workflow-of-meta-analysis}

<img width="450" alt="荟萃分析流程图" src="https://user-images.githubusercontent.com/40289485/218293217-d6a50f73-98f7-4957-82a3-d10a85bed8dc.png">

---


## 全基因组关联荟萃分析的数据协调与质控 {#harmonization-and-qc-for-gwa-meta-analysis}

在开展任何类型的荟萃分析前，都要确保各数据集信息充分，且均已完成质量控制（QC）与协调。这一步对避免意外错误和异质性十分重要。

!!! info "选择数据集的要点"
    - [x] **最低数据要求**（CHR、POS、BETA、SE、P、N、EA、NEA、EAF 等）
    - [x] **表型定义**
    - [x] 研究设计
    - [x] **样本重叠**（使用相互独立的人群）
    - [x] 适当引用文献，以便充分了解研究设计、表型定义及质控
    - [x] 数据完整性（用 md5sum 检查）
    - [x] 祖源（使用祖源相同的人群）
    - [x] 从原始来源下载，尽量避免二手数据

!!! info "质量控制要点"
    - [x] 剔除次要等位基因频率过低的变异
    - [x] 剔除多等位变异
    - [x] 剔除重复变异
    - [x] 剔除拷贝数变异
    - [x] 对插入缺失变异进行规范化
    - [x] 统一表示方法
    - [x] 剔除效应量极端的变异
    - [x] 剔除基因型填充准确度低的变异

!!! info "数据协调要点"
    - [x] 统一基因组坐标
    - [x] 统一链方向（通常为正链）
    - [x] 谨慎处理回文 SNP

---


## 固定效应荟萃分析 {#fixed-effects-meta-analysis}

简单来说，这里的固定效应指研究间方差为零。在固定效应模型中，假设某一 SNP 在各项研究中具有相同的效应量。

!!! info "固定效应模型"
    $$ \bar{\beta_{ij}} = {{\sum_{i=1}^{k} {w_{ij} \beta_{ij}}}\over{\sum_{i=1}^{k} {w_{ij}}}} $$

    - $w_{ij} = 1 / Var(\beta_{ij})$

---


### 异质性检验 {#heterogeneity-test}

!!! info "Cochran Q 检验和 $I^2$"

    $$ Q = \sum_{i=1}^{k} {w_i (\beta_i - \bar{\beta})^2} $$

    $$ I_j^2 =  {{Q_j - df_j}\over{Q_j}}\times 100% =  {{Q - (k - 1)}\over{Q}}\times 100% $$

    当 $Q \le (k-1)$ 时，$I^2$ 通常报告为 **0%**（除抽样误差外，没有额外异质性）。

---


### METAL {#metal}

[METAL](https://github.com/statgen/METAL) 支持按样本量加权及逆方差加权。本练习合并三个测量相同标准化性状的虚构队列。教程附带全部三份输入表。[作者原始的血糖练习](https://github.com/statgen/METAL/tree/ab5d19155aa72cef5ca5d2876aea0dd6b9fcba0d/examples/GlucoseExample) 使用不同的文件和独立的控制脚本。

!!! example "使用配套 METAL 控制文件做固定效应逆方差加权（IVW）分析"

    ```bash
    cd 11_meta_analysis/GlucoseExample

    metal metal.txt
    ```

    在 `synthetic_ivw_1.tbl` 中检查 `toy1`。队列 B 报告 G 的效应为 −0.20。按每个 A 等位基因表示时，三个效应依次为 0.10、0.20 和 0.30。权重分别为 400、400 和 100，合并效应为 0.1667（SE 0.0333）。

<span id="the-bundled-control-file-selects-scheme-stderr-before-processing-any-study-check-allele-alignment-comparable-trait-transformations-and-units-independent-samples-and-positive-standard-errors-before-combining-effects-with-weights-1se2-investigate-heterogeneity-separately"></span>
配套控制文件在处理任何研究之前就指定 `SCHEME STDERR`。按 $1/SE^2$ 加权合并效应之前，请核实等位基因对齐、性状变换与单位可比、样本相互独立且标准误为正。另行调查异质性。

---


## 随机效应荟萃分析 {#random-effects-meta-analysis}

随机效应模型允许某一 SNP 的真实效应量因研究而异，此时需要对非零的研究间方差建模。

若研究间存在效应异质性，就需要对研究间方差建模，以纠正固定效应估计中方差偏低的问题。  

---


### GWAMA {#gwama}

!!! quote "随机效应模型"
    随机效应的方差分量可按下式估计。

    $$ r_j^2 = max\left(0, {{Q_j - (N_j -1)}\over{\sum_iw_{ij} - ({{\sum_iw_{ij}^2} \over {\sum_iw_{ij}}})}}\right)$$

    然后按下式得到 SNP j 的效应量。

    $$ \bar{\beta_j}^* = {{\sum_{i=1}^{k} {w_{ij}^* \beta_i}}\over{\sum_{i=1}^{k} {w_{ij}^*}}} $$

    权重的估计方式如下。

    $$w_{ij}^* = {{1}\over{r_j^2 + Var(\beta_{ij})}} $$

另一款常用的全基因组关联荟萃分析工具 GWAMA 实现了随机效应模型。官方文档见[这里](https://genomics.ut.ee/en/tools)。

!!! example "使用 GWAMA 做随机效应荟萃分析的最简示例"

    GWAMA 输入文件包含每份汇总统计量的路径。列名需标准化。

    ```txt title="GWAMA_script.in"
    Pop1.txt
    Pop2.txt
    Pop3.txt
    ```

    ```bash
    GWAMA \
        -i GWAMA_script.in \
        --random \
        -o myresults
    ```

---


### 用 Python 逐步计算（IVW 固定效应和 DL 随机效应） {#manual-calculation-in-python-ivw-fixed-and-dl-random-effects}

脚本 [`manual_meta_ivw.py`](https://github.com/cloufield/GWASTutorial/blob/main/11_meta_analysis/manual_meta_ivw.py) 逐步演示**逆方差加权固定效应**（与[固定效应荟萃分析](#fixed-effects-meta-analysis) 和 METAL 的 IVW 原理相同）、**Cochran Q 和 I²**，以及 **DerSimonian–Laird 随机效应**。其研究间方差结构与上文 GWAMA 中的 $r_j^2$ 和 $w_{ij}^*$ 相同。脚本仅依赖 **numpy** 和 **scipy**。

脚本输出一个**三项研究的简例**（异质性低，$\tau^2=0$）和**第二个示例**。后者研究间差异更大，因此 $\tau^2>0$，随机效应的标准误大于固定效应的标准误。

!!! example "运行教学脚本"

    ```bash
    cd 11_meta_analysis
    pip install numpy scipy   # if needed
    python3 manual_meta_ivw.py
    ```

    修改 `main()` 函数中的 `beta` 和 `se` 数组，即可用自己协调好的单个变异的汇总统计量试算。

!!! note "扩展到全基因组"

    GWAS 荟萃分析在协调数据后，**逐个 SNP** 重复上述计算。涉及数百万变异的循环应交给编译型工具（METAL、GWAMA 等）。此 Python 文件用于**理解统计原理**，不适合实际的大规模 GWAS。

---

## 跨祖源荟萃分析 {#cross-ancestry-meta-analysis}

---


### MANTRA {#mantra}

MANTRA（Meta-ANalysis of Transethnic Association studies）是较早尝试处理跨祖源荟萃分析中异质性的方法之一。

MANTRA 采用贝叶斯划分模型，根据研究间相似性的先验模型，将各项 GWAS 按祖源聚类。随后用马尔可夫链蒙特卡洛（MCMC）算法近似参数的后验分布，可能需要较大的计算量。研究表明，在多种异质性模型下，MANTRA 的统计功效和定位分辨率均高于随机效应荟萃分析。

---


### MR-MEGA {#mr-mega}

MR-MEGA 通过荟萃回归对祖源间的效应量异质性建模。官方文档见[这里](https://genomics.ut.ee/en/tools)（第一作者与 GWAMA 相同）。


!!! quote "MR-MEGA 中的荟萃回归"
    首先根据常染色体变异构建各项 GWAS 两两之间的欧氏距离矩阵 $D$。对每个变异 $j$，$p_{kj}$ 表示研究 k 中变异 j 的等位基因频率，则 D 中对应一对研究的元素 $d_{k'k}$ 可表示为

    $$d_{k'k} = {{\sum_jI_j(p_{kj}-p_{k'j})^2}\over{\sum_jI_j}}$$

    - $I$ 是表示是否纳入第 $j$ 个变异的指示变量。

    随后进行多维尺度分析（MDS），得到 T 个遗传变异轴（对研究 k 记为 $x_k$）。

    对每个变异 j，用如下线性回归模型描述参考等位基因的效应量。

    $$E[\beta_{kj}] = \beta_j + \sum_{t=1}^T\beta_{tj}x_{kj}$$

    - $\beta_j$ 为截距。
    - $\beta_{tj}$ 为第 $j$ 个变异在第 $t$ 个遗传变异轴上的效应量。

!!! example "用 MR-MEGA 做荟萃分析的最简示例"

    MR-MEGA 的输入文件包含每份汇总统计量的路径。和 GWAMA 一样，列名需标准化。

    ```txt title="MRMEGA_script.in"
    Pop1.txt.gz
    Pop2.txt.gz
    Pop3.txt.gz
    Pop4.txt.gz
    Pop5.txt.gz
    Pop6.txt.gz
    Pop7.txt.gz
    Pop8.txt.gz
    ```

    ```bash
    MR-MEGA \
        -i MRMEGA_script.in \
        --pc 4 \
        -o myresults
    ```

---


## 罕见变异荟萃分析 {#rare-variant-meta-analysis}

罕见变异关联分析通常在**变异集、区域或基因层面**开展（负荷检验、SKAT、SKAT-O、ACAT 等），并非只逐个检验独立 SNP。**跨队列荟萃分析**要与这种结构匹配，使用适合原检验的统计量，在各研究间合并**相同的聚合单元**，即相同的基因或区域、变异筛选规则（mask）和权重，以及兼容的等位基因编码。关于*单项研究内的罕见变异检验*，见[罕见变异关联检验](34_rare_variant.md)。

!!! info "关键公式：跨队列合并得分统计量"

    对固定筛选规则下的变异 $j$，设队列 $k$ 提供**零模型得分** $S_{jk}$ 及其**方差** $V_{jk}$（二分类性状常先经过 SPA 或其他校准）。在队列独立的条件下，**荟萃分析合并后**的得分和方差通常按下式构建。

    $$ S_j^* = \sum_{k=1}^{K} S_{jk}, \qquad V_j^* = \sum_{k=1}^{K} V_{jk}. $$

    对含 $m$ 个变异的**集合**，记 $S^* = (S_1^*,\ldots,S_m^*)^\top$ 和 $V^* = \mathrm{diag}(V_1^*,\ldots,V_m^*)$。常见的**三明治型**协方差结合集合内基因型的相关矩阵 $\mathrm{Cor}(G)$（根据 LD 或交叉乘积得到）与合并方差计算。

    $$ \mathrm{Cov}(S^*) \approx V^{*1/2}\, \mathrm{Cor}(G)\, V^{*1/2}. $$

    软件在求和以及构建 $\mathrm{Cov}(S^*)$ 之前调整 $V_{jk}$（例如 SPA、Meta-SAIGE 中基于基因型计数的 SPA），具体过程取决于软件实现。

---


### 与常见变异 SNP 荟萃分析的区别 {#how-it-differs-from-common-variant-snp-meta-analysis}

| 比较维度 | 常见变异 GWAS 荟萃分析（如 METAL） | 罕见变异荟萃分析 |
|--------|----------------------------------------|-------------------|
| 分析单元 | 通常逐个 SNP 分析 | 常为**基因、区域或变异集**（负荷检验或 SKAT 窗口） |
| 各研究的输出 | 协调后每个 SNP 的 $\beta$、SE（或 $Z$、$N$） | 集合层面的**得分统计量**，SKAT 类检验还需**得分协方差**，有时提供协调后的负荷效应 $\beta$ 和 SE |
| 变异对齐 | 协调 EA/NEA、链方向和位置 | **聚合单元**相同，包括相同的变异筛选规则和功能过滤条件（如 LoF）、兼容的等位基因编码，通常还需可比的频率阈值和加权规则 |
| 异质性 | Cochran $Q$、随机效应 | 仍需考虑，且对**筛选规则差异**、祖源特异的等位基因频率差异及各研究可用变异的差异尤其敏感 |

!!! note "为什么简单的 SNP 荟萃分析工具不够用？"

    标准的**逐变异**逆方差加权荟萃分析假定每个变异在各项研究中的检验方式相同。**SKAT** 和 **SKAT-O** 还依赖变异层面的得分信息及集合内的得分协方差。仅用 Fisher 法合并各队列最终的基因或变异集 *p* 值，一般**不等同于**规范的基于得分的罕见变异荟萃分析，且往往功效更低。

---


### 基于得分的荟萃分析（RAREMETAL） {#score-based-meta-analysis-raremetal}

**RAREMETAL** 通过合并各研究的**得分统计量**进行罕见变异荟萃分析。方差分量检验还会合并**变异间的得分协方差**，不只依赖集合层面的最终 *p* 值。各研究应使用兼容的流程，导出荟萃分析软件需要的统计量。在无法合并个体基因型数据时，这是常用的做法。

!!! info "关键公式：对合并得分进行负荷检验和 SKAT 类检验"

    设 $S^* = (S_1^*,\ldots,S_m^*)^\top$ 为受检集合中 $m$ 个变异经**荟萃合并**的得分，$\Sigma^* = \mathrm{Cov}(S^*)$，$w = (w_1,\ldots,w_m)^\top$ 为**权重向量**（通常基于 MAF，如 Beta 权重）。定义 $W = \mathrm{diag}(w_1^2,\ldots,w_m^2)$。

    **负荷（方向性）检验统计量**为以下二次型，在标准近似下自由度为 1。

    $$ Q_{\mathrm{burden}} = \frac{\bigl(w^\top S^*\bigr)^2}{w^\top \Sigma^* w}. $$

    **SKAT（方差分量）统计量如下。**

    $$ Q_{\mathrm{SKAT}} = S^{*\top} W\, S^*. $$

    在 $H_0$ 下，$Q_{\mathrm{SKAT}}$ 通常用**多个 $\chi^2_1$ 变量的混合分布**近似，其分布由 $W^{1/2} \Sigma^* W^{1/2}$ 的特征值决定（软件中使用 Davies 类算法计算 *p* 值）。

    **SKAT-O** 通过搜索混合参数 $\rho \in [0,1]$ 将负荷和 SKAT 分量合为一个综合检验（Lee 等人的最优统一方法）。

!!! info "统计框架参考资料"

    核心思想是各队列贡献的**零模型得分统计量**可以跨研究相加，相应的方差和协方差决定负荷检验和 SKAT 类荟萃分析的结果。见 Feng 等（Bioinformatics 2014）和 Liu 等（Nature Genetics 2014）。

其他软件和流程（如 R 的 **seqMeta**）也采用类似的**得分荟萃分析**原理开展负荷检验和 SKAT 类检验。请核实各工具的输入格式，以及各队列分析中对**有亲缘关系的样本**、**变异相关性**和**集合定义**的处理是否一致。

---


### 其他基于得分的罕见变异荟萃分析工具（Meta-SAIGE、MetaSKAT、MetaSTAAR） {#other-rare-variant-score-meta-tools-meta-saige-metaskat-metastaar}

[**Meta-SAIGE**](https://www.nature.com/articles/s41588-025-02403-y) 将 **SAIGE-GENE+** 扩展到合并的**汇总统计量**。各队列提供逐变异的**得分**、方差和**稀疏 LD**，供基因或变异集的**负荷检验**、**SKAT** 和 **SKAT-O** 使用。该方法支持合并超罕见变异、跨筛选规则做**柯西**组合、对不平衡二分类性状做 **SPA**，还可在多个表型间复用各队列的 LD。

[**MetaSKAT**](https://doi.org/10.1016/j.ajhg.2013.05.010) 通过 **R** 包 **MetaSKAT** 实现，是较早用于**测序**研究中罕见变异**基因或变异集**荟萃分析的**通用框架**。各队列导出变异层面的**得分统计量**和**受检集合内的得分协方差**，无需个体基因型即可合并开展**负荷检验**、**SKAT** 和 **SKAT-O**。

[**MetaSTAAR**](https://www.nature.com/articles/s41588-022-01225-6) 面向**生物银行规模的全基因组或全外显子组测序（WGS/WES）**荟萃分析。它以**稀疏**形式保存研究汇总结果，支持大规模跨队列合并，并借助**多种功能注释**给**编码区**和**非编码区**筛选集内的变异加权。它能处理**亲缘关系**、**群体结构**以及**定量**或**二分类**性状。

---


### 协调负荷汇总结果后的逆方差加权荟萃分析 {#inverse-variance-meta-of-harmonized-burden-summaries}

若各项研究对**同一个预先定义的负荷**（变异、权重、负荷及效应等位基因编码均相同）分别报告**单一效应**与**标准误**，即可对该标量应用常规逆方差加权固定效应或随机效应公式。当所有队列依照同一份**分析方案**构建负荷时，这种做法最有依据。

!!! info "关键公式：协调单一负荷（标量）的逆方差加权荟萃分析"

    对 $K$ 项研究，设协调后的负荷估计值和标准误为 $\beta_k$、$\mathrm{SE}_k$，令 $w_k = 1 / \mathrm{SE}_k^2$。**固定效应**合并估计与[固定效应荟萃分析](#fixed-effects-meta-analysis) 一致。

    $$ \bar{\beta} = \frac{\sum_{k=1}^{K} w_k\, \beta_k}{\sum_{k=1}^{K} w_k}, \qquad \mathrm{SE}(\bar{\beta}) = \frac{1}{\sqrt{\sum_{k=1}^{K} w_k}}. $$

    **随机效应**荟萃分析（例如用权重 $w_k$ 对 $\beta_k$ 估计 DerSimonian–Laird $\tau^2$，再用修正权重 $w_k^* = 1/(\tau^2 + \mathrm{SE}_k^2)$）沿用 [GWAMA](#gwama) 和 [Python 逐步计算](#manual-calculation-in-python-ivw-fixed-and-dl-random-effects) 中的表达式。

!!! warning "有效性取决于协调是否充分"

    仅在研究间**负荷构建方式**一致时才适合对负荷 $\beta$ 和 SE 做 IVW 荟萃分析。未经重新处理，不可混合不同的变异筛选规则、MAF 阈值、功能注释或加权方案。

---

## 全球生物银行荟萃分析倡议（GBMI） {#global-biobank-meta-analysis-initiative-gbmi}

GBMI 是近年来荟萃分析的成功案例，展示了如何通过大规模荟萃分析加深对疾病的理解。

更多信息见[这里](https://www.globalbiobankmeta.org/)。

---


## 示例脚本 {#sample-script}

!!! example "流程概览"
    ```bash
    cd 11_meta_analysis/GlucoseExample
    metal metal.txt
    ```

协调数据、使用 METAL 及运行随机效应荟萃分析的命令见 README 相应章节。

---

## 关键术语 {#key-terms}

荟萃分析、固定效应、随机效应、异质性、METAL、全基因组关联研究

---

## 参考文献 {#references}

- **综述** : Zeggini, E., & Ioannidis, J. P. (2009). Meta-analysis in genome-wide association studies.
- **综述** : Evangelou, E., & Ioannidis, J. P. (2013). Meta-analysis methods for genome-wide association studies and beyond. Nature Reviews Genetics, 14(6), 379-389.
- **metal** : Willer, C. J., Li, Y., & Abecasis, G. R. (2010). METAL: fast and efficient meta-analysis of genomewide association scans. Bioinformatics, 26(17), 2190-2191.
- **gwama** : Mägi, R., & Morris, A. P. (2010). GWAMA: software for genome-wide association meta-analysis. BMC bioinformatics, 11, 1-6.
- **mantra**: Morris, A. P. (2011). Transethnic meta‐analysis of genomewide association studies. Genetic epidemiology, 35(8), 809-822.
- **mr-mega** :Mägi, R., Horikoshi, M., Sofer, T., Mahajan, A., Kitajima, H., Franceschini, N., ... & Morris, A. P. (2017). Trans-ethnic meta-regression of genome-wide association studies accounting for ancestry increases power for discovery and improves fine-mapping resolution. Human molecular genetics, 26(18), 3639-3650.
- **GBMI** : Zhou, W., Kanai, M., Wu, K. H. H., Rasheed, H., Tsuo, K., Hirbo, J. B., ... & Study, C. O. H. (2022). Global Biobank Meta-analysis Initiative: Powering genetic discovery across human disease. Cell Genomics, 2(10), 100192.
- **rare-variant meta (framework)** : Liu, D. J., Peloso, G. M., Zhan, X., Holmen, O. L., Zawistowski, M., ... & Abecasis, G. R. (2014). Meta-analysis of gene-level tests for rare variant association. *Nature Genetics*, 46(2), 155–165.
- **raremetal** : Feng, S., Liu, D., Zhan, X., Wing, M. K., & Abecasis, G. R. (2014). RAREMETAL: fast and powerful meta-analysis of rare variants. *Bioinformatics*, 30(19), 2828–2829.
- **meta-saige** : Park, E., Nam, K., Jeong, S., ... Zhou, W., & Lee, S. (2025). Scalable and accurate rare variant meta-analysis with Meta-SAIGE. *Nature Genetics*, 57, 3185–3192. [https://doi.org/10.1038/s41588-025-02403-y](https://www.nature.com/articles/s41588-025-02403-y)
- **metaskat** : Lee, S., Teslovich, T. M., Boehnke, M., & Lin, X. (2013). General framework for meta-analysis of rare variants in sequencing association studies. *American Journal of Human Genetics*, 93(1), 42–53. [https://doi.org/10.1016/j.ajhg.2013.05.010](https://doi.org/10.1016/j.ajhg.2013.05.010)
- **metastaar** : Li, X., Quick, C., Zhou, H., Gaynor, S., Liu, Y., Chen, H., ... & Lin, X. (2022). Powerful, scalable and resource-efficient meta-analysis of rare variant associations in large whole genome sequencing studies. *Nature Genetics*, 55(1), 154–164. [https://doi.org/10.1038/s41588-022-01225-6](https://www.nature.com/articles/s41588-022-01225-6)
- **cauchy-combination** : Liu, Y., & Xie, J. (2020). Cauchy combination test: a powerful test with analytic p-value calculation under arbitrary dependency structures. *Journal of the American Statistical Association*, 115(529), 393–402.
- **skat-o** : Lee, S., Wu, M. C., & Lin, X. (2012). Optimal unified approach for rare-variant association testing with application to small-sample case-control whole-exome sequencing studies. *American Journal of Human Genetics*, 91(2), 224–237.

## 更正记录 {#correction}

- **2026-12-21 · A15** 在随附 METAL 文件中启用逆方差加权。
- **2026-12-21 · B02** 修复源文件和网站的跨章链接。
- **2026-12-21 · B02** 仓库中链接到章节目录，站点导出时替换为页面链接。
- **2026-12-21** 站点导出时将辅助脚本链接到仓库中的对应文件。
- **2026-12-21** 避免说明文字出现在目录中并保留原始链接。
- **2026-12-21** 以三个合成队列和等位基因对齐演算示例替换血糖研究文件。
