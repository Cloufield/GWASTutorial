# SAIGE：用鞍点近似准确计算 P 值 {#saige-saddlepoint-approximation-for-accurate-p-values}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../35_saddlepoint_approximation/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---


**本页目录**

[TOC]

---


## 简介 {#introduction}

SAIGE（Scalable and Accurate Implementation of Generalized mixed model）是为大型数据集及生物样本库的全基因组关联研究（GWAS）开发的 R 包。它主要解决两个难题。

1. **病例对照失衡**。当病例与对照的比例严重失衡时（如 1:10 或更悬殊），标准逻辑回归可能给出有偏的 P 值。
2. **样本亲缘关系**。利用广义线性混合模型（GLMM）考虑遗传亲缘关系和群体结构。

SAIGE 采用**鞍点近似（saddlepoint approximation，SPA）**准确计算二分类性状的 P 值，特别适用于常规渐近方法失效的情况，如罕见变异和病例对照比例失衡。

!!! quote "SAIGE 概述"
    SAIGE 是使用 Rcpp 开发的 R 包，面向大型数据集及生物样本库的全基因组关联检验，能在大规模遗传关联研究中高效控制病例对照失衡和样本亲缘关系的影响。

    参考资料：[SAIGE 文档](https://saigegit.github.io/SAIGE-doc/)

---


## 病例对照失衡 {#case-control-imbalance}

---


### 问题所在 {#the-problem}

在病例对照 GWAS 中，标准逻辑回归假设检验统计量渐近服从正态分布。在以下情形中，这一近似可能不可靠。

1. **病例对照比例失衡**。病例远少于对照，如 1:10、1:100 或更极端。
2. **罕见变异**。次要等位基因频率很低（MAF < 0.01），尤其在人数较少的组中。
3. **样本量小**。失衡使有效样本量过小。

!!! warning "病例对照失衡的后果"
    当病例对照比例严重失衡时，标准逻辑回归可能出现以下问题。

    - **检验统计量膨胀**。P 值偏小，检验偏宽松。
    - **效应估计有偏**。最大似然估计可能有偏或趋于无穷。
    - **第一类错误膨胀**。假阳性率高于预期。
    - **校准不佳**。零假设下 P 值不服从预期的均匀分布。

!!! example "病例对照失衡示例"
    假设一项研究满足以下条件。

    - 1,000 个病例与 10,000 个对照（比例 1:10）
    - 检验 MAF = 0.001 的罕见变异

    在这种情况下

    - 病例中次要等位基因的期望数约为 2（1,000 × 0.001 × 2）。
    - 对照中次要等位基因的期望数约为 20（10,000 × 0.001 × 2）。
    - 病例组携带者太少，标准逻辑回归可能拟合失败，或给出不可靠的 P 值。

---


### 常规方法为何失效 {#why-standard-methods-fail}

标准逻辑回归用**得分检验**（score test）或 **Wald 检验**，二者均依赖渐近理论。

$$Z = \frac{\hat{\beta}}{SE(\hat{\beta})} \sim N(0, 1)$$

满足以下条件时，近似效果良好。

- 样本量大
- 病例对照比例均衡（接近 1:1）
- 变异频率不太低

否则正态近似可能不准确，常见问题包括

- **数据稀疏**。人数较少的一组携带者很少。
- **边界效应**。估计值靠近参数空间边界。
- **非正态分布**。检验统计量的分布偏离正态。

!!! info "数学直觉"
    对于独立观测，使用含截距的满秩协变量矩阵 $X$ 拟合逻辑回归零模型。令 $W=\mathrm{diag}(\hat\mu_i(1-\hat\mu_i))$，在该加权尺度上对剂量 $G$ 做残差化处理。

    $$\tilde G=G-X(X^\top W X)^{-1}X^\top W G,\qquad
    S=\frac{\tilde G^\top(y-\hat\mu)}{\sqrt{\tilde G^\top W\tilde G}}.$$

    在零模型的最大似然估计处，$X^\top(y-\hat\mu)=0$，因此直接使用原始剂量也能得到相同的分子。但方差仍需考虑协变量估计的影响。残差方差为零时跳过该变异。数据稀疏或失衡会影响正态尾部概率的准确性。

---


## 鞍点近似（SPA） {#saddlepoint-approximation-spa}

---


### 概述 {#overview}

**鞍点近似（SPA）**通过对矩生成函数（MGF）做反演来近似随机变量的分布。在以下正态近似较差的情况下，SPA 仍可给出较准确的尾部概率。

- 样本量小
- 数据稀疏
- 分布偏斜或厚尾

SAIGE 用 SPA 准确计算逻辑回归得分检验的 P 值，尤其适用于罕见变异和病例对照比例失衡的情况。

!!! info "SPA 的主要优势"
    与正态近似（相对误差 $O(n^{-1/2})$）相比，SPA 可达到**二阶精度**（相对误差 $O(n^{-1})$），尤其适合以下情况。

    - 罕见变异（MAF < 0.01）
    - 病例对照比例失衡
    - 有效样本量小

---


### 数学基础 {#mathematical-foundation}

鞍点近似的计算方法如下。

1. **矩生成函数（MGF）**。随机变量 $X$ 的矩生成函数如下。

    $$M_X(t) = E[e^{tX}]$$

2. **累积量生成函数（CGF）**。取 MGF 的自然对数。

    $$K_X(t) = \log M_X(t)$$

3. **鞍点方程**。求解下式得到鞍点 $\hat{t}$。

    $$K'_X(\hat{t}) = x$$

    其中 $K'_X(t)$ 为 CGF 的一阶导数。

4. **鞍点近似**。概率密度函数（PDF）近似为

    $$f_X(x) \approx \frac{1}{\sqrt{2\pi K''_X(\hat{t})}} \exp\{K_X(\hat{t}) - \hat{t}x\}$$

    其中 $K''_X(\hat{t})$ 是 CGF 在鞍点处的二阶导数。

5. **尾部概率**。累积分布函数（CDF）可用下式近似。

    $$P(X \leq x) \approx \Phi(w) + \phi(w)\left(\frac{1}{w} - \frac{1}{v}\right)$$

    其中

    - $w = \text{sign}(\hat{t})\sqrt{2[\hat{t}x - K_X(\hat{t})]}$
    - $v = \hat{t}\sqrt{K''_X(\hat{t})}$
    - $\Phi$ 和 $\phi$ 分别为标准正态分布的 CDF 和 PDF。

!!! note "“鞍点”一名从何而来？"
    将 CGF 扩展到复数域时，满足 $K'_X(\hat{t}) = x$ 的点 $\hat{t}$ 对应复平面上的一个鞍点。在此处近似尾部概率效果最佳，因而得名。

---


### 在 GWAS 中的应用 {#application-to-gwas}

SAIGE 拟合逻辑混合零模型，通常通过估计方差比来调整亲缘关系对得分方差的影响。上文独立观测的公式用于说明协变量调整。使用 SPA 时，要采用相应调整后的得分和方差尺度。

关键步骤如下。

1. **计算 CGF**。求得分统计量 $S$ 在零假设下的累积量生成函数。
2. **寻找鞍点**。对实际观测到的检验统计量求解鞍点方程。
3. **计算 P 值**。用鞍点近似计算尾部概率。

---


### 处理亲缘关系 {#handling-relatedness}

SAIGE 通过 GLMM 中的随机效应 $u_i$ 考虑遗传亲缘关系。

$$Var(\mathbf{u}) = \sigma_g^2 \mathbf{K}$$

其中 $\mathbf{K}$ 是 $N \times N$ 的遗传关系矩阵（GRM），可采用以下形式。

- **完整 GRM**。由所有变异计算，样本量大时占用大量内存。
- **稀疏 GRM**。用剪枝后的变异子集计算，可节省内存。

!!! info "SAIGE 中的稀疏 GRM"
    SAIGE 可按以下步骤使用稀疏 GRM。

    1. 对变异做连锁不平衡（LD）剪枝（如 $r^2 < 0.1$）。
    2. 用剪枝后保留的变异计算 GRM。
    3. 将较小的元素置零（稀疏化）。

    这样可在准确处理亲缘关系的同时减少内存占用。

---



### 输出结果解读 {#output-interpretation}

SAIGE 第 2 步的输出通常包含以下字段。

- **CHR**：染色体
- **POS**：基因组位置
- **SNPID**：变异 ID
- **Allele1**：参考等位基因
- **Allele2**：替代等位基因
- **AF_Allele2**：Allele2 的频率
- **N**：样本量
- **BETA**：效应量估计值（二分类性状为对数比值比）
- **SE**：标准误
- **Tstat**：检验统计量
- **p.value**：用 SPA 计算的 P 值
- **p.value.NA**：用正态近似计算的 P 值（供比较）
- **Is.converge**：SPA 计算是否收敛

!!! tip "如何解读 SAIGE 输出"
    - 比较 `p.value`（SPA）和 `p.value.NA`（正态近似）来观察 SPA 的影响。
    - 检查 `Is.converge`，确认 SPA 计算已收敛。
    - 对罕见变异，`p.value`（SPA）通常比 `p.value.NA` 更准确。

---


## 参考文献 {#references}

---


### SAIGE 方法论文 {#saige-method-papers}

- **SAIGE （主要方法）**: Zhou W, Nielsen JB, Fritsche LG, Dey R, Gabrielsen ME, Wolford BN, LeFaive J, VandeHaar P, Gagliano SA, Gifford A, Bastarache LA, Wei WQ, Denny JC, Lin M, Hveem K, Kang HM, Abecasis GR, Willer CJ, Lee S. Efficiently controlling for case-control imbalance and sample relatedness in large-scale genetic association studies. *Nature Genetics*. 2018 Sep;50(9):1335-1341. doi: [10.1038/s41588-018-0184-y](https://doi.org/10.1038/s41588-018-0184-y). PMID: 30104761.

- **SAIGE-GENE （集合检验）**: Zhou W*, Zhao Z*, Nielsen JB, Fritsche LG, LeFaive J, Gagliano Taliun SA, Bi W, Gabrielsen ME, Daly MJ, Neale BM, Hveem K, Abecasis GR, Willer CJ, Lee S. Scalable generalized linear mixed model for region-based association tests in large biobanks and cohorts. *Nature Genetics*. 2020 Jun;52(6):634-639. doi: [10.1038/s41588-020-0621-6](https://doi.org/10.1038/s41588-020-0621-6). PMID: 32424355.

- **SAIGE-GENE+ （增强的集合检验）**: Wei Zhou*, Wenjian Bi*, Zhangchen Zhao*, Kushal K. Dey, Karthik A. Jagadeesh, Konrad J. Karczewski, Mark J. Daly, Benjamin M. Neale, Seunggeun Lee. Set-based rare variant association tests for biobank scale sequencing data sets. *medRxiv* 2021.07.12.21260400. doi: [10.1101/2021.07.12.21260400](https://doi.org/10.1101/2021.07.12.21260400).

---


### 鞍点近似 {#saddlepoint-approximation}

- **经典文献**: Daniels HE. Saddlepoint approximations in statistics. *The Annals of Mathematical Statistics*. 1954;25(4):631-650.

- **得分检验应用**: Dey R, Lee S. A note on the use of saddlepoint approximation for testing in generalized linear mixed models. *Biometrika*. 2019;106(4):987-992. doi: [10.1093/biomet/asz040](https://doi.org/10.1093/biomet/asz040).

- **鞍点近似在遗传学中的应用**: Dey R, Schmidt EM, Abecasis GR, Lee S. A fast and accurate algorithm to test for binary phenotypes and its application to PheWAS. *The American Journal of Human Genetics*. 2017;101(1):37-49. doi: [10.1016/j.ajhg.2017.05.014](https://doi.org/10.1016/j.ajhg.2017.05.014).

---


### 病例对照失衡与罕见变异 {#case-control-imbalance-and-rare-variants}

- **Firth 校正**: Firth D. Bias reduction of maximum likelihood estimates. *Biometrika*. 1993;80(1):27-38. doi: [10.1093/biomet/80.1.27](https://doi.org/10.1093/biomet/80.1.27).

- **罕见变异检验**: Lee S, Abecasis GR, Boehnke M, Lin X. Rare-variant association analysis: study designs and statistical tests. *The American Journal of Human Genetics*. 2014;95(1):5-23. doi: [10.1016/j.ajhg.2014.06.009](https://doi.org/10.1016/j.ajhg.2014.06.009).

---


### 软件及文档 {#software-and-documentation}

- **SAIGE 文档** [https://saigegit.github.io/SAIGE-doc/](https://saigegit.github.io/SAIGE-doc/)
- **SAIGE GitHub**: [https://github.com/weizhouUMICH/SAIGE](https://github.com/weizhouUMICH/SAIGE)
- **联系方式** saige.genetics@gmail.com

## 更正 {#correction}

- **2026-12-21 · A31** 从基因型得分中投影去除已拟合的协变量。
- **2026-12-21** 调整间距以正确显示 Markdown 列表。
