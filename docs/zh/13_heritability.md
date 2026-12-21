---
module_id: 13_heritability
type: concept
title: 遗传力的概念
prerequisites: []
related_modules: [08_LDSC, 14_gcta_greml]
concepts:
  - heritability
  - SNP heritability
  - liability threshold model
  - missing heritability
---

# 遗传力 {#heritability}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../13_heritability/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


遗传力（heritability）是遗传学中的一个概念，描述遗传变异能够解释多大比例的表型变异。

对于给定的群体和环境，先令 $P=G+E$。必要时显式加入基因与环境的交互作用。

$$
\mathrm{Var}(P)=\mathrm{Var}(G)+\mathrm{Var}(E)+2\mathrm{Cov}(G,E)
$$

只有当协方差为零时，才可将两个方差直接相加。

**本页目录**

[TOC]

---


## 广义遗传力 {#broad-sense-heritability}

**广义遗传力**（broad-sense heritability）$H^2_{broad-sense}$ 的数学定义如下。

$$
H^2_{broad-sense} = {Var(G)\over{Var(P)}}
$$

---



## 狭义遗传力 {#narrow-sense-heritability}

在假定的群体模型中，遗传方差可以分解为相互正交的加性、显性和交互作用分量。隐性遗传可以同时对加性方差和显性方差有贡献。

狭义遗传力（narrow-sense heritability）的定义如下。

$$
h^2_{narrow-sense} = {Var(A)\over{Var(P)}}
$$

---


## SNP 遗传力 {#snp-heritability}

**SNP 遗传力**是在给定群体中，指定标记集和模型所能解释的表型方差比例。它取决于连锁不平衡（LD）、等位基因频率和表型尺度。

估计 SNP 遗传力的常用方法包括以下两种。

- GCTA-GREML（基于基因组的限制性最大似然法）
- LDSC（基于 LD 评分回归）

---



## 遗失的遗传力 {#missing-heritability}

**遗失的遗传力**（missing heritability）指家系和双生子研究估计的遗传力（狭义遗传力 $h^2$），与 GWAS 发现的变异所解释的表型方差比例（SNP 遗传力 $h^2_{SNP}$）之间的差距。

对许多复杂性状，GWAS 发现的变异只能解释家系研究估计的总遗传力的一部分。这一差距称为“遗失的遗传力”问题。可能的原因包括以下几方面。

- **罕见变异**：常规 GWAS 芯片难以充分捕获次要等位基因频率低的变异。
- **结构变异**：SNP 无法充分标记大片段插入、缺失和其他结构变异。
- **上位性**：常规 GWAS 难以检出基因间的交互作用。
- **不完全 LD**：某些因果变异与已分型 SNP 的连锁不平衡可能较弱。
- **遗传力估计偏高**：共同环境因素可能使基于家系的估计偏高。

---


## 易感性与阈值模型 {#liability-and-threshold-model}

**易感性阈值模型**（liability threshold model）通过假定存在潜在的连续**易感性**分布，为二分类性状（如患病状态）建模。

该模型的基本设定如下。

- **易感性**是一个不可直接观测的连续变量，表示个体在遗传和环境共同作用下的患病倾向。
- 通常假设群体中易感性服从正态分布。
- **阈值**决定患病状态。易感性高于阈值者发病（病例），低于阈值者未发病（对照）。
- 阈值由人群患病率决定。

该模型可将观测到的二分类尺度（0/1）上的遗传力估计转换到更便于解读的连续易感性尺度，这对比较患病率不同的性状的遗传力很重要。

<img width="1004" alt="易感性阈值模型示意图" src="https://user-images.githubusercontent.com/40289485/211184406-be57ac1b-8074-4098-bdff-2eb55dd91b30.png">

---


## 观测尺度遗传力与易感性尺度遗传力 {#observed-scale-heritability-and-liability-scaled-heritability}

二分类性状面临以下问题。

!!! quote "二分类性状的尺度问题"

    - 定量性状的测量尺度与表示遗传力的尺度相同。
    - 疾病表型以 0–1 尺度记录病例与对照状态，但遗传力在易感性尺度上最容易解读。
    - 参考文献：Lee, S. H., Wray, N. R., Goddard, M. E., & Visscher, P. M. (2011). Estimating missing heritability for disease from genome-wide association studies. The American Journal of Human Genetics, 88(3), 294-305.

转换公式（Lee 2011 年论文的公式 23）

$$
h^2_{liability-scale} = h^2_{observed-scale} * {{K(1-K)}\over{Z^2}} *  {{K(1-K)}\over{P(1-P)}}
$$

- $K$ 为人群患病率。
- $P$ 为样本中的病例比例。
- $Z$ 为标准正态概率密度函数在阈值 T 处的值，可用 `scipy.stats.norm.pdf(T, loc=0, scale=1)` 计算。
- $T$ 为阈值，可用 `scipy.stats.norm.ppf(1 - K, loc=0, scale=1)` 或 `scipy.stats.norm.isf(K)` 计算。

---

### 可选示例：类风湿关节炎（RA） {#optional-ra-example}

在 `13_heritability/` 目录运行 `bash download.sh`，若有[共享缓存](datasets.md#gwas-summary-statistics) 可运行 `bash download.sh --offline`。脚本根据 [GCST90018690](https://www.ebi.ac.uk/gwas/studies/GCST90018690) 准备 `GCST90018690.RA.tsv.gz`。该研究纳入 5,348 名病例和 173,268 名对照（N = 178,616）。以其中的病例比例描述样本抽取情况，人群患病率采用外部估计值。

激活 LDSC 环境前，请准备 [LDSC 资源](08_LDSC.md#download-reference-files) 并设置 `export PREP_PYTHON="$(command -v python3)"`。运行 `bash 0_munge.sh && bash 1_ldsc_h2.sh`。两个脚本均先在 `~/tools/ldsc/` 中查找，再搜索 `PATH`。辅助脚本在匹配到的 HapMap3 子集中排除 6 号染色体上位置严格介于 25 和 34 Mb 之间的变异。

## 关键术语 {#key-terms}

遗传力、广义遗传力、狭义遗传力、SNP 遗传力、遗失的遗传力、易感性尺度遗传力、观测尺度遗传力

---

## 参考文献 {#references}

- （Neale 实验室博客） http://www.nealelab.is/blog/2017/9/13/heritability-101-what-is-heritability
- Manolio, T. A., Collins, F. S., Cox, N. J., Goldstein, D. B., Hindorff, L. A., Hunter, D. J., ... & Visscher, P. M. (2009). Finding the missing heritability of complex diseases. Nature, 461(7265), 747-753.
- Visscher, P. M., Hill, W. G., & Wray, N. R. (2008). Heritability in the genomics era—concepts and misconceptions. Nature reviews genetics, 9(4), 255-266.
- Yang, J., Zeng, J., Goddard, M. E., Wray, N. R., & Visscher, P. M. (2017). Concepts, estimation and interpretation of SNP-based heritability. Nature genetics, 49(9), 1304-1310.
- Witte, J. S., Visscher, P. M., & Wray, N. R. (2014). The contribution of genetic variants to disease depends on the ruler. Nature Reviews Genetics, 15(11), 765-776.

## 更正记录 {#correction}

- **2026-12-21 · A45** 恢复协方差项并定义方差分量。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
- **2026-12-21** 记录 RA 输入和 HLA 过滤方法。
- **2026-12-21** 将目录与前文分开。
- **2026-12-21** 按 Catalog 发布版本更新 RA 登录号、研究样本量和病例比例。
- **2026-12-21** 使用与第 08 章相同的 LDSC 安装位置。
- **2026-12-21** 链接本分析共用的数据参考页。
