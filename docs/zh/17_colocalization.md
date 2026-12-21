---
module_id: 17_colocalization
type: hands_on
title: 共定位
prerequisites: [06_Association_tests]
tools: [coloc]
concepts:
  - colocalization
  - posterior probability
  - linkage disequilibrium
---

# 共定位 {#colocalization}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../17_colocalization/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


共定位分析（colocalization analysis）旨在判断两个性状是否在某个基因组区域共享一个或多个因果变异，尤其有助于理解分子性状（如基因表达、蛋白质水平）与复杂疾病的关系。

---

**本页目录**

[TOC]

---

## 准备工作 {#preparation}

!!! note "所需数据和工具"

    - **软件 R**，安装 **`coloc`**（下文基于 SuSiE 或 COJO 的扩展还需配套软件包）。
    - **数据** —— 两份区域数据集，SNP 标识符和效应等位基因需协调一致。两个数据集的共同覆盖应足够密集，弱关联也要纳入。
    - **连锁不平衡（LD）** —— SuSiE 扩展需要 LD。基础的 `coloc.abf` 可以直接使用边际效应，无需 LD。

---

## 假设单个因果变异的共定位分析 {#coloc-assuming-a-single-causal-variant}

[`Coloc`](https://journals.plos.org/plosgenetics/article?id=10.1371/journal.pgen.1004383) 假定每个性状有 0 或 1 个因果变异，检验两者是否共享同一因果变异。

!!! note "共定位与精细定位的区别"
    精细定位在单个性状内定位信号。共定位比较不同性状间支持共享信号和不同信号的证据。单靠共享信号无法确定中介作用。

---


### 所用数据集 {#datasets-used}

* 有效应估计值时，请提供对齐的 `snp`、`beta`、`varbeta = SE^2` 和 `type`（`"cc"` 或 `"quant"`）。对于定量结局，提供 `sdY` 或估计它所需的次要等位基因频率（MAF）与样本量 N。P 值近似法需要 P、MAF、N，病例对照数据还需样本中病例比例 `s`。
* 使用 `coloc.susie` 时，按各性状的样本量和匹配的带符号 LD 分别做精细定位。比较信号前检查行名、列名、等位基因方向和 SNP 顺序。改变共享先验概率进行敏感性分析。

---


### 结果解读 {#result-interpretation}

主要计算以下五种假设的后验概率。

```
## PP.H0.abf PP.H1.abf PP.H2.abf PP.H3.abf PP.H4.abf 
##  1.73e-08  7.16e-07  2.61e-05  8.20e-05  1.00e+00 
## [1] "PP abf for shared variant: 100%"
```

- **$H_0$**：两个性状均与该区域无遗传关联
- **$H_1$**：仅性状 1 与该区域有遗传关联
- **$H_2$**：仅性状 2 与该区域有遗传关联
- **$H_3$**：两个性状均有关联，但因果变异不同
- **$H_4$**：两个性状均有关联且共享一个因果变异

`PP.H4.abf` 表示在给定模型、区域、数据和先验条件下，共享一个因果变异的后验概率。请用 `coloc::check_dataset` 检查每份输入。显示的 100% 经过四舍五入。

假定 `H4` 成立，即可构建 95% 可信集。共享因果变异并不意味着已经确定是哪个变异。

!!! example "构建 95% 可信集"
    ```R
    o <- order(my.res$results$SNP.PP.H4,decreasing=TRUE)
    cs <- cumsum(my.res$results$SNP.PP.H4[o])
    w <- which(cs > 0.95)[1]
    my.res$results[o,][1:w,]$snp
    ```

---


## 假设多个因果变异或信号的共定位分析 {#coloc-assuming-multiple-causal-variants-or-multiple-signals}

单因果变异假设不成立时，可通过以下几种方式放宽这一假设。

1. [SuSiE-Coloc 流程](https://chr1swallace.github.io/coloc/articles/a06_SuSiE.html) **允许多个因果变异**。
   该流程先对候选因果变异做精细定位，再将每个信号交给 coloc 分析。

2. 采用 [GCTA-COJO-Coloc 流程](https://www.biorxiv.org/content/10.1101/2022.08.08.503158v1.abstract) 做**条件分析**。
   该流程先分离信号，再交给 coloc 分析。

---


## 其他流程 {#other-pipelines}

还有许多策略和流程可用于共定位以及确定变异、基因和性状的优先级，例如以下两种。

* [HyPrColoc](https://www.nature.com/articles/s41467-020-20885-8)：对共定位分析的假设排序
* [OpenTargets](https://www.nature.com/articles/s41588-021-00945-5)：系统整合基因组数据以发现靶点

---

## 关键术语 {#key-terms}

共定位、COLOC、后验概率、可信集、SuSiE-Coloc、多效性、eQTL、连锁不平衡

---

## 参考文献 {#references}

- [Coloc: a package for colocalisation analyses](https://chr1swallace.github.io/coloc/articles/a01_intro.html)
- Giambartolomei, C., Vukcevic, D., Schadt, E. E., Franke, L., Hingorani, A. D., Wallace, C., & Plagnol, V. (2014). Bayesian test for colocalisation between pairs of genetic association studies using summary statistics. *PLoS genetics*, 10(5), e1004383.

## 更正记录 {#correction}

- **2026-12-21 · A22** 区分 coloc.abf 与多信号分析对 LD 的要求。
