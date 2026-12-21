---
module_id: 43_nonlinear_gwas
type: concept
title: GWAS 中的非线性模型
prerequisites: [06_Association_tests, 33_linear_mixed_model]
concepts:
  - nonlinear genetic effects
  - set-based association test
  - kernel association test
  - genetic interaction
  - gene-environment interaction
  - variance component
---

# GWAS 中的非线性模型 {#nonlinear-models-in-gwas}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../43_nonlinear_gwas/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


非线性遗传效应包括**基因与基因交互作用（GxG）**和**基因与环境交互作用（GxE）**。将两者结合的 GxGxE 研究基因间的交互作用本身是否随环境变化。本页先用 GxG 说明统计上的难点，再介绍以变异集合为单位的替代方案。

---

**本页目录**

[TOC]

---

沿用[线性混合模型（LMM）](33_linear_mixed_model.md) 框架，单个受检变异 $j$ 的模型如下。

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_j\beta_j + u + \boldsymbol{\epsilon},
$$

其中 $y$ 为表型向量，$C$ 包含测得的协变量，$g_j$ 是变异 $j$ 的剂量向量，$u$ 描述背景亲缘关系，$\epsilon$ 为残差噪声。

## 上位性 {#epistasis}

在 GWAS 统计模型中，**上位性**（epistasis）指两个变异的联合效应不能完全用各自效应之和描述。对于两个剂量向量 $g_i$ 和 $g_j$，成对交互作用模型如下。

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_i\beta_i + \mathbf{g}_j\beta_j + (\mathbf{g}_i \odot \mathbf{g}_j)\beta_{ij} + \boldsymbol{\epsilon}.
$$

$\beta_{ij}$ 衡量调整协变量后在所选表型尺度上的交互作用。不熟悉这一表达式时，可参阅 [LMM 一节](33_linear_mixed_model.md)。

### 更一般的模型 {#beyond-one-pair}

更灵活的模型还可包含高阶项和非线性项，例如

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_i\beta_i + \mathbf{g}_j\beta_j + \sum_{a=1}^{P}\sum_{b=1}^{P}\theta_{ab}\left(\mathbf{g}_i^{\circ a} \odot \mathbf{g}_j^{\circ b}\right) + \boldsymbol{\epsilon}.
$$

对于确定的基因型 $g\in\{0,1,2\}$，恒等式 $g^3=3g^2-2g$ 表明更高次幂是冗余的。每个位点至多使用两个独立对比（如加性剂量和杂合指示变量），纳入其主效应，并在检验交互作用前检查设计矩阵的秩。连续剂量的共线性与不确定性需另行评估。

### 全基因组交互作用扫描为何困难 {#why-a-genome-wide-interaction-scan-is-difficult}

假设基因型矩阵 $G$ 包含在 $n$ 个个体中测得的 $M$ 个变异。检验所有变异对需要构造交互作用设计矩阵 $Z_{\mathrm{GxG}}$，每一列对应一个乘积 $g_i g_j$（$i<j$）。

$$
\mathbf{y} = \mathbf{C}\boldsymbol{\alpha} + \mathbf{G}\boldsymbol{\beta} + \mathbf{Z}_{\mathrm{GxG}}\boldsymbol{\gamma} + \boldsymbol{\epsilon},
\qquad
Z_{\mathrm{GxG}} \in \mathbb{R}^{n \times \binom{M}{2}}.
$$

对 $M=1{,}000{,}000$ 个变异而言，仅两两乘积就约有 $5\times10^{11}$ 列，尚未考虑高阶项。计算量、多重检验负担及交互特征间的相关性使得穷举估计功效较低，参数往往也难以识别。[Hivert 等（2021）](https://doi.org/10.1016/j.ajhg.2021.02.014) 分析了 UK Biobank 中 254,679 名无亲缘关系参与者的 70 个性状，各性状的上位性方差估计均未达到统计显著性。

因此，研究者要选择合适的角度研究上位性，就像蒙眼摸象的人分别触摸大象的不同部位。

![理解上位性的互补视角：蒙眼的人触摸大象的不同部位。](../images/epistasis_concept.png)

*图：不同统计检验各自捕捉上位性信号的一部分。解读时，应牢记这一方法能回答什么问题、分辨率有多高。*



### 基于变异集合的上位性检验 {#set-based-epistasis-testing}

一种策略是在预先定义且范围有限的变异集合（如基因或基因组窗口）内检验是否存在上位性信号。[罕见变异关联检验](34_rare_variant.md) 介绍了 SKAT 使用的线性集合模型。

!!! info "SKAT 模型"
    对于含 $k$ 个变异的区域，SKAT 作如下假设。

    $$y_i = \alpha + \sum_{j=1}^{k} G_{ij} \beta_j + \epsilon_i$$

    其中 $\beta_j \sim N(0, w_j^2 \tau)$ 是以 $\tau$ 为方差尺度参数的随机效应。零假设为 $H_0: \tau = 0$（无关联）。

    SKAT 检验统计量如下。

    $$Q = (y - \hat{\mu})' K (y - \hat{\mu})$$

    其中 $K = GWG'$ 为核矩阵，$G$ 为基因型矩阵，$W = diag(w_1^2, ..., w_k^2)$ 包含变异权重。

此线性核汇总了集合内的加性效应。下列核函数将这一思路推广到不同类型的非加性效应。

#### 二次核与集合内的成对上位性 {#quadratic-kernel-pairwise-epistasis-within-a-set}

[QuadKAST](https://genome.cshlp.org/content/34/9/1294) 关注中小型变异集合内的成对交互效应（也称二次效应）。它用各变异的两两乘积构造核，代替逐对检验。

$$
\mathbf{K}_{\mathrm{quad}} = \mathbf{Z}_{\mathrm{quad}}\mathbf{Z}_{\mathrm{quad}}^{\mathsf T},
\qquad
\mathbf{Z}_{\mathrm{quad}} = \left[\mathbf{g}_a \odot \mathbf{g}_b\right]_{a \leq b,\; a,b\in S}.
$$

对角线乘积表示位点内的曲率，非对角线乘积表示成对交互作用。请检查具体实现纳入的项及主效应投影方式。集合层面的结果无法定位到特定变异对。

!!! quote "二次核参考文献"
    - Fu, B., Anand, P., Anand, A., Mefford, J., & Sankararaman, S. (2024). [A scalable adaptive quadratic kernel method for interpretable epistasis analysis in complex traits](https://doi.org/10.1101/gr.279140.124). *Genome Research*, 34(9), 1294–1303. QuadKAST.

#### 平移不变的 RKHS 核与更广泛的非线性关系 {#shift-invariant-rkhs-kernels-broader-nonlinearity}

[FastKAST](https://github.com/sriramlab/FastKAST) 采用再生核希尔伯特空间（RKHS）的平移不变核，将集合检验扩展到二次效应以外。例如，径向基函数（RBF）核按下式比较两个个体在该集合内的基因型向量 $\mathbf{z}_i$ 和 $\mathbf{z}_j$。

$$
k(\mathbf{z}_i, \mathbf{z}_j) = \exp\left(-\gamma\frac{\lVert\mathbf{z}_i - \mathbf{z}_j\rVert^2}{2}\right).
$$

这一核比二次核能描述更广泛的平滑非线性关系。FastKAST 采用随机特征近似，使此类集合检验能用于生物样本库规模的数量性状分析。

!!! quote "平移不变核参考文献"
    - Fu, B., Pazokitoroudi, A., Sudarshan, M., Liu, Z., Subramanian, L., & Sankararaman, S. (2023). [Fast kernel-based association testing of non-linear genetic effects for biobank-scale data](https://doi.org/10.1038/s41467-023-40346-2). *Nature Communications*, 14, 4936. FastKAST.

!!! warning "非线性不一定意味着上位性"
    非线性集合检验显著，表明在选定的核和调整策略下，数据偏离了拟合的加性模型。单凭此结果无法识别具体的交互 SNP 对，也不能证明生物机制。未来 GxG 子模块可明确区分成对、边际及集合层面的结论。

### 边际上位性 {#marginal-epistasis}

另一种互补视角是选定目标变异 $t$，考察整个遗传背景是否总体上修饰其效应，无需事先知道哪些其他变异与目标交互。成对边际上位性模型如下。

$$
\mathbf{y}
= \mathbf{C}\boldsymbol{\alpha} + \mathbf{g}_t\beta_t + \mathbf{G}_{-t}\boldsymbol{\beta}_{-t}
+ \left(\mathbf{g}_t \odot \mathbf{G}_{-t}\right)\boldsymbol{\gamma}_t
+ \boldsymbol{\epsilon}.
$$

其中 $\mathbf{G}_{-t}$ 包含除 $t$ 外的所有变异，$\mathbf{g}_t \odot \mathbf{G}_{-t}$ 表示将目标剂量向量与该矩阵按行相乘，$\boldsymbol{\gamma}_t$ 包含目标变异的交互效应。MAPIT 和 FAME 检验这些效应的总体方差是否非零，无需逐项估计。

!!! quote "边际上位性参考文献"
    - Crawford, L., Zeng, P., Mukherjee, S., & Zhou, X. (2017). [Detecting epistasis with the marginal epistasis test in genetic mapping studies of quantitative traits](https://doi.org/10.1371/journal.pgen.1006869). *PLOS Genetics*, 13, e1006869. MAPIT.
    - Fu, B. *et al.* (2025). [A biobank-scale test of marginal epistasis reveals genome-wide signals of polygenic interaction effects](https://doi.org/10.1038/s41588-025-02411-y). *Nature Genetics*, 57, 3175–3184. FAME.



## 模块安排与范围 {#module-map-and-scope}

| 子模块 | 主要检验单位 | 核心问题 | 状态 |
|---|---|---|---|
| GxG：基因与基因交互作用 | SNP 对、目标 SNP 或变异集合 | 遗传效应是否取决于遗传背景？ | 计划中，暂无页面或实现 |
| GxE：基因与环境交互作用 | 变异、集合及实测暴露 | 遗传效应是否随环境或暴露变化？ | 计划中，暂无页面或实现 |

计划中的 GxG 子模块可在三个互补层面进行推断。

1. **成对交互作用**检验特定乘积 $g_j g_k$，可识别变异对，但全基因组扫描有较大的多重检验和计算负担。
2. **边际上位性**检验目标变异与其余遗传背景整体是否存在交互。MAPIT 奠定了这一思路，FAME 将它推广至生物样本库规模。
3. **集合层面的非线性**检验预先定义的位点、窗口或基因是否有总体非线性贡献。计划首先介绍 FastKAST。

!!! tip "子模块应包含的内容"
    各子模块应说明分析单位、模型与零假设、协变量及加性效应的调整、基因组集合定义、多重检验范围、输出字段以及证据能支持的最强结论。统一结构便于比较 GxG 和未来的 GxE 内容，同时保留方法差异。

## 研究设计和结果解读检查 {#design-and-interpretation-checks}

- **模型匹配性状。** FastKAST 首篇论文针对数量性状，其校准或实现不一定能原样用于二分类、生存、家系或多祖源分析。
- **保留研究设计。** 采用非线性检验后，仍需考虑群体结构、亲缘关系、批次效应、表型转换和基因型质控。
- **区分发现和解释。** 核检验信号帮助优先选择后续研究的集合。成对定位、功能证据和重复验证分别回答不同问题。
- **预先界定检验族。** 按受检集合数及性状数进行校正，说明分析是探索性扫描还是针对性检验。

??? note "贡献者指南 · 添加 GxG 或 GxE 方法"
    添加 GxG 或 GxE 方法前，请逐项说明以下内容。

    1. **问题与单位**。检验的是变异对、目标变异、区域、基因、通路、暴露，还是基因型和暴露的组合？
    2. **模型**。哪些项是固定效应、随机效应及核或交互效应？注明每个新符号的维度和含义。
    3. **零假设与备择假设**。在 $H_0$ 下，哪个系数或方差组分为零？
    4. **调整**。纳入哪些协变量、加性遗传效应、亲缘关系项和局部 LD 控制项？
    5. **推断**。采用何种统计量、校准流程和多重检验范围？
    6. **输出和解释**。显著结果能识别什么，不能识别什么？
    7. **实操教程**。先明确上述内容，再加入安装、数据准备、可复现脚本和预期输出。


## 关键术语 {#key-terms}

非线性遗传效应、基于集合的关联检验、核、核矩阵、方差组分、随机特征近似、遗传交互作用、上位性、边际上位性、基因与环境交互作用（GxE）、遗传关系矩阵（GRM）、FastKAST

## 参考文献 {#references}

- Crawford, L. *et al.* [Detecting epistasis with the marginal epistasis test in genetic mapping studies of quantitative traits](https://doi.org/10.1371/journal.pgen.1006869). *PLOS Genetics* 13, e1006869 (2017). MAPIT.
- Hivert, V. *et al.* [Estimation of non-additive genetic variance in human complex traits from a large sample of unrelated individuals](https://doi.org/10.1016/j.ajhg.2021.02.014). *The American Journal of Human Genetics* 108, 786–798 (2021).
- Fu, B., Anand, P., Anand, A., Mefford, J., & Sankararaman, S. [A scalable adaptive quadratic kernel method for interpretable epistasis analysis in complex traits](https://doi.org/10.1101/gr.279140.124). *Genome Research* 34, 1294–1303 (2024). QuadKAST.
- Fu, B. *et al.* [Fast kernel-based association testing of non-linear genetic effects for biobank-scale data](https://doi.org/10.1038/s41467-023-40346-2). *Nature Communications* 14, 4936 (2023). FastKAST.
- Fu, B. *et al.* [A biobank-scale test of marginal epistasis reveals genome-wide signals of polygenic interaction effects](https://doi.org/10.1038/s41588-025-02411-y). *Nature Genetics* 57, 3175–3184 (2025). FAME.

## 更正 {#correction}

- **2026-12-21 · A33** 说明确定基因型高次幂的冗余及模型的秩。
- **2026-12-21** 将方法清单保留在可折叠的贡献者提示中，并链接仓库插图。
