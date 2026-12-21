# 偏倚 {#bias}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../22_bias/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


偏倚（bias）指估计量的期望值相对真实参数的**系统性（非随机）偏离**。

设统计量 $T$ 用于估计参数 $\theta$，则有

$$
\text{bias}(T, \theta) = E(T) - \theta
$$

其中，

- $T$ 是用于估计 $\theta$ 的统计量。
- $E(T)$ 是 $T$ 的期望值。

**本页目录**

[TOC]

---

## 偏倚的概念分类 {#conceptual-classification-of-bias}

在遗传流行病学和 GWAS 中，偏倚大致可分为以下几类。

1. **混杂**
2. **测量偏倚或信息偏倚**
3. **选择偏倚**
4. **分析引入的偏倚**（建模和统计筛选）

---

## 1. 混杂 {#1-confounding}

当暴露和结局存在**共同原因**，从而产生非因果关联时，就出现了混杂（confounding）。

---


### GWAS 中常见的混杂因素 {#common-confounders-in-gwas}

- **群体结构**：亚群间等位基因频率存在系统性差异，可能导致虚假的基因型与表型关联。

- **隐匿亲缘关系**可使残差相关，导致常规标准误失效。若回归系数也出现偏倚，则还需有其他机制，例如与基因型相关的共同环境引起混杂。

- **选型交配**：基于表型（或教育程度、社会经济地位等相关性状）的非随机交配，可能使基因型与家庭共同环境相关。这会形成**家庭层面的代际混杂**，使基因型与表型关联产生偏倚、高估遗传力并扭曲遗传相关。

<img width="700" alt="混杂示意图" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/2e60f785-7486-420a-a52a-ab6929ca19c7">

---

## 2. 测量偏倚或信息偏倚 {#2-measurement-information-bias}

测量偏倚（信息偏倚）源于**暴露、结局或协变量的测量误差**。

---


### GWAS 中的例子 {#examples-in-gwas}

- **表型误分类**（如使用 ICD 编码或自报性状时）
- 基因分型或基因型填充中的**批次效应**
- 荟萃分析中队列间的差异性测量误差

---

## 3. 选择偏倚 {#3-selection-bias}

当研究纳入取决于与暴露、结局或二者的成因有关的因素，导致分析样本**不能代表**目标人群时，就会出现选择偏倚（selection bias）。

---


### 3.1 碰撞偏倚 {#31-collider-bias}

当暴露和结局都影响**同一个变量**，且分析以该变量为条件（例如校正它或将其作为筛选标准）时，就可能出现碰撞偏倚（collider bias）。

换句话说，**以碰撞变量为条件可能在暴露和结局之间引入虚假关联**。

<img width="700" alt="碰撞偏倚示意图" src="https://github.com/Cloufield/GWASTutorial/assets/40289485/c763e7d1-de0f-4f3e-a56d-acd5eb12c019">

---


### 3.2 参与偏倚（入组偏倚） {#32-participation-ascertainment-bias}

参与偏倚（入组偏倚）是**选择偏倚**的一种。此时是否入组取决于与结局具有遗传相关的性状。

在生物银行规模的 GWAS 中，这可能产生以下影响。

- 扭曲 SNP 与性状之间的关联
- 使遗传力估计产生偏倚
- 影响后续分析，如 PRS 和孟德尔随机化

---

## 4. 分析引入的偏倚 {#4-analysis-induced-bias}

这类偏倚发生在**收集数据之后**，源于建模假设或统计程序。

---


### 4.1 模型误设偏倚 {#41-model-misspecification-bias}

假定的统计模型与真实数据生成过程不符时，就会产生模型误设偏倚。

GWAS 中的例子包括以下几类。

- 忽略非加性遗传效应（显性、上位性）
- 对二分类性状使用线性模型且未做适当校正
- 混合模型中的方差假设不正确

---


### 4.2 赢家诅咒 {#42-winners-curse}

赢家诅咒指通过显著性阈值的变异的**效应大小估计值系统性偏高**。

在 GWAS 中，这一现象的原因如下。

- 只有观测效应较大的变异才入选。
- 效应量以极端抽样波动为条件。

---

## 参考文献 {#references}

- Holmberg, M. J., & Andersen, L. W. (2022). *Collider bias*. JAMA, 327(13), 1282–1283.
- Schoeler, T., Speed, D., Porcu, E., Pirastu, N., Pingault, J. B., & Kutalik, Z. (2023). *Participation bias in the UK Biobank distorts genetic associations and downstream analyses*. Nature Human Behaviour, 7(7), 1216–1227.
- Griffith, G. J., Morris, T. T., Tudball, M. J., Herbert, A., Mancano, G., Pike, L., et al. (2020). *Collider bias undermines our understanding of COVID-19 disease risk and severity*. Nature Communications, 11(1), 5749.

## 更正记录 {#correction}

- **2026-12-21 · A49** 区分残差依赖与混杂。
- **2026-12-21** 调整空行以正确渲染 Markdown 列表。
