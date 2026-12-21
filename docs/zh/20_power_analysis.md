# GWAS 的统计功效分析 {#power-analysis-for-gwas}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../20_power_analysis/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---

**本页目录**

[TOC]

## 第一类错误、第二类错误和统计功效 {#type-i-type-ii-errors-and-statistical-power}


下表展示原假设 $H_0$ 的真假与统计检验结果（是否拒绝原假设 $H_0$）之间的关系。

||H0 成立|H0 不成立|
|-|-|-|
|不拒绝|真阴性：$1 -  \alpha$ |第二类错误（假阴性）：$\beta$|
|拒绝|第一类错误（假阳性）：$\alpha$ |真阳性：$1 -  \beta$ |

$\alpha$ 为显著性水平。

根据定义，检验的统计功效（statistical power）是**正确拒绝原假设的概率**，即上表中的**真阳性**率。

$Power = Pr ( Reject\ | H_0\ is\ False) = 1 -  \beta$

!!! info "统计功效"
    <img width="800" alt="统计功效示意图" src="https://user-images.githubusercontent.com/40289485/219032691-900856fb-4f41-4892-ad31-fe61ecd37330.png">

!!! tip "影响统计功效的因素"

    - 总样本量
    - 病例与对照之比
    - 变异的效应量
    - 风险等位基因频率
    - 显著性阈值

---


## 非中心参数 {#non-centrality-parameter}

非中心参数（NCP）描述备择假设 $H_1$ 与原假设 $H_0$ 下取值的差异程度。

考虑如下简单线性回归模型。

$$y = \mu +\beta x + \epsilon$$

误差项的方差为

$$\sigma^2 = Var(y) - Var(x)\beta^2$$

通常单个 SNP 能解释的表型方差十分有限，因此可按下式近似 $\sigma^2$。

$$ \sigma^2  \thickapprox Var(y)$$

在哈迪–温伯格平衡（HWE）条件下，可得

$$Var(x) = 2f(1-f)$$

- $f$ 为该变异的等位基因频率。


因此，自由度为 1 的 $\chi^2$ 分布的非中心参数（NCP）$\lambda$ 为

$$ \lambda = ({{\beta}\over{SE_{\beta}}})^2$$

---


### 定量性状的统计功效 {#power-for-quantitative-traits}

$$ \lambda = ({{\beta}\over{SE_{\beta}}})^2 \thickapprox N \times {{Var(x)\beta^2}\over{\sigma^2}} \thickapprox N \times {{2f(1-f) \beta^2 }\over {Var(y)}}  $$

显著性阈值为 $C = CDF_{\chi^2}^{-1}(1 - \alpha,df=1)$。

- $CDF_{\chi^2}^{-1}(x)$ 是 $\chi^2$ 分布的累积分布函数的反函数。

$$ Power = Pr(X > C ) = 1 - CDF_{\chi^2}(C, ncp = \lambda,df=1) $$

其中 $X \sim \chi^2(df=1, ncp=\lambda)$ 是备择假设下的检验统计量。

- $CDF_{\chi^2}(x, ncp= \lambda)$ 为非中心参数为 $\lambda$ 的非中心 $\chi^2$ 分布的累积分布函数。

---


## 大规模病例对照全基因组关联研究的统计功效 {#power-for-large-scale-case-control-genome-wide-association-studies}

记号如下。

- $P_{case}$ 为病例组的风险等位基因频率。
- $N_{case}$ 为病例数，因此病例组的等位基因总数为 $2N_{case}$。
- $P_{control}$ 为对照组的风险等位基因频率。
- $N_{control}$ 为对照数，因此对照组的等位基因总数为 $2N_{control}$。

原假设为 $P_{case} = P_{control}$。

以下统计量使用观测到的等位基因频率进行不合并方差的大样本 Wald 近似。该方法将组内等位基因视为独立抽样，因此要求样本间无亲缘关系，且各组内近似满足 HWE。

$$z = {{P_{case} - P_{control}}\over {\sqrt{ {{P_{case}(1 - P_{case})}\over{2N_{case}}} + {{P_{control}(1 - P_{control})}\over{2N_{control}}} }}}$$

显著性阈值为 $C = \Phi^{-1}(1 - \alpha / 2 )$。

在备择假设下，用均值为 $\mu = \frac{P_{case} - P_{control}}{\sqrt{ \frac{P_{case}(1 - P_{case})}{2N_{case}} + \frac{P_{control}(1 - P_{control})}{2N_{control}} }}$、方差为 1 的正态分布近似 $Z$ 的分布。

$$ \mathrm{Power} \approx 1-\Phi(C-\mu)+\Phi(-C-\mu) $$

设计研究时，将假设的组内频率代入 $\mu$。计数稀疏、偏离 HWE 或调整协变量都可能使该近似失效。在这些情况下，应模拟拟采用的检验。

!!! example "GAS 统计功效计算器"
    GAS 统计功效计算器实现了这一方法，可以在其[网站](https://csg.sph.umich.edu/abecasis/cats/gas_power_calculator/index.html) 上方便地计算功效。

    ![GAS 统计功效计算器示例](https://user-images.githubusercontent.com/40289485/218300614-cc36e850-e5ee-4ec8-aa41-b75d5002518a.png)

---



## 参考文献 {#references}

- Skol, A. D., Scott, L. J., Abecasis, G. R., & Boehnke, M. (2006). Joint analysis is more efficient than replication-based analysis for two-stage genome-wide association studies. Nature genetics, 38(2), 209-213.
- Johnson, J. L., & Abecasis, G. R. (2017). GAS Power Calculator: web-based power calculator for genetic association studies. BioRxiv, 164343.
- Sham, P. C., & Purcell, S. M. (2014). Statistical power and significance testing in large-scale genetic studies. Nature Reviews Genetics, 15(5), 335-346.

## 更正记录 {#correction}

- **2026-12-21 · A48** 说明病例对照研究功效分析的渐近假设。
