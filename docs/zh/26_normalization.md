# 表型标准化 {#phenotype-normalization}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../26_normalization/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


表型标准化（phenotype normalization）是 GWAS 的关键预处理步骤，有助于保证统计推断有效、数值稳定和队列间结果可比。

**本页目录**

[TOC]

---

## 原始测量值 {#raw-measures}

**定义**

直接在原始测量尺度上分析表型。

$$
Y_i = \text{observed phenotype for individual } i
$$

**适用情形**

- 二分类性状（病例与对照）
- 近似服从正态分布的定量性状

**优点**

- 保留原有生物学单位和可解释性

**缺点**

- 对偏态和离群值敏感

---

## 残差（校正协变量和用药影响） {#residual-covariate-and-medication-adjusted}

**定义**

用回归模型校正协变量和用药对表型的影响。

$$Y_i = \alpha + \mathbf{C}_i^\top \gamma + \mathbf{M}_i^\top \delta + \varepsilon_i$$

$$
Y_i^{\text{resid}} = \hat{\varepsilon}_i
$$

其中，  

- $\mathbf{C}_i$ 包括年龄、性别、主成分、批次和研究中心。  
- $\mathbf{M}_i$ 包括用药指示变量、剂量或药物类别。  

**用药校正策略**

- 以用药指示变量为协变量（最常用）
- 以剂量或药物类别为协变量
- 若用药改变了性状测量值，应根据测量过程说明校正依据。以治疗情况为条件或排除接受治疗者均可能引入选择偏倚。

残差化可去除模型解释的变异。在线性模型中，要与联合校正等价，需要在同一批样本上对结局和基因型都投影去除同一组协变量的影响，并使用适当的残差自由度。仅校正表型可能改变估计值和统计功效。

---

## Z 分数 {#z-score}

**定义**

将表型标准化至均值为 0、方差为 1。

$$
Z_i = \frac{Y_i - \mu_Y}{\sigma_Y}
\quad \text{or} \quad
Z_i = \frac{Y_i^{\text{resid}} - \mu_{\text{resid}}}{\sigma_{\text{resid}}}
$$

**优点**

- 不同队列的效应量具有可比性
- 回归表现稳定

**缺点**

- 无法矫正偏态
- 对离群值敏感

---

## 基于秩的逆正态变换（INT） {#rank-based-inverse-normal-transformation-int}

**定义**

基于秩的逆正态变换（rank-based inverse normal transformation）将秩映射为正态分布分位数。并列值用平均秩，并记录计算分位点位置所用的约定。

$$
Y_i^{\text{INT}} = \Phi^{-1}\left( \frac{r_i - c}{n + 1 - 2c} \right)
$$

其中，  

- $r_i$ 为个体 $i$ 的秩。  
- $c = 3/8$ 为常用的 Blom 变换所用常数，Rankit 变换也常使用 $c = 0.5$。

该变换减弱极端值的影响，但会改变尺度。并列值仍然存在。变换后的边际分布近似正态，并不能保证条件误差服从正态分布、方差相等或检验校准良好。

---

## 选择分析流程 {#choosing-a-workflow}

二分类性状使用二分类结局模型。定量性状应比较在原始尺度上校正协变量的模型与使用明确指定变换的模型。变换残差可能重新引入与协变量的关联，因此在最终模型中应纳入协变量，评估校准度、统计功效及对不同用药处理方式的稳健性。

---


## 参考文献 {#references}

- Beasley, T. M., Erickson, S., & Allison, D. B. (2009). Rank-based inverse normal transformations are increasingly used, but are they merited? *Behavior Genetics*, 39(5), 580-595. https://doi.org/10.1007/s10519-009-9281-0 https://pubmed.ncbi.nlm.nih.gov/19526352/

## 更正记录 {#correction}

- **2026-12-21 · A25** 说明残差化和秩正态化的适用假设。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
