
# 效应度量的基本概念 {#concepts}

<div class="translation-credit">本页由 ChatGPT 翻译 · <a href="../55_measure_of_effect/" hreflang="en">英文原文</a> · <a href="glossary/">术语对照表</a></div>


---

**本页目录**

[TOC]

### 风险 {#risk}

风险（risk）指人群中的个体在指定随访期内患某种疾病或发生其他健康结局的概率。

$$
R = {{E}\over{E + N}}
$$

- E（Event）：发生事件的人数
- N（Non-event）：未发生事件的人数

---


### 优势 {#odds}

优势（odds）表示新事件发生相对于不发生的可能性，等于事件发生的概率除以事件不发生的概率。

$$
Odds = {E \over N }
$$

---


### 瞬时风险率 {#hazard}

在离散时间下，条件区间风险为 $q_t=\Pr(t\le T<t+1\mid T\ge t)$，它是一个概率。在连续事件时间下，瞬时风险率（hazard）是单位时间内的发生速率，

$$h(t)=\lim_{\Delta t\downarrow0}\frac{\Pr(t\le T<t+\Delta t\mid T\ge t)}{\Delta t}.$$

对于连续的瞬时风险率，单位时间区间内的风险为 $1-\exp[-\int_t^{t+1}h(u)\,du]$。

---



## 相对风险（RR）与比值比（OR） {#relative-risk-rr-and-odds-ratio-or}

---

### 2×2 列联表 {#22-contingency-table}

|  | 干预组 I | 对照组 C |
| --- | --- | --- |
| 发生事件 E | IE | CE |
| 未发生事件 N | IN | CN |

---



### 相对风险（RR） {#relative-risk-rr}
RR 指相对风险（relative risk，又称 risk ratio），通常用于队列研究。

$$
RR = {{R_{Intervention}}\over{R_{control}}}={{IE/(IE+IN)}\over{CE/(CE+CN)}}
$$

---


### 比值比（OR） {#odds-ratio-or}
比值比（odds ratio，OR）通常用于病例对照研究。

$$
OR = {{Odds_{Intervention}}\over{Odds_{control}}}={{IE/IN}\over{CE/CN}} = {{IE * CN}\over{CE * IN}}
$$

设相同时期内的风险为 $p_1,p_0$，则 $OR=RR(1-p_0)/(1-p_1)$。罕见结局近似要求两组风险均较小。当 $p_0=0.05$ 且 $p_1=0.30$ 时，RR 为 6，OR 约为 8.14。病例对照研究的抽样比例不能直接估计人群风险。

---


## 风险比（HR） {#hazard-ratios-hr}
风险比（hazard ratio，HR，指瞬时风险率之比）通常通过 Cox 比例风险模型估计。

$$
h_i(t)=h_0(t)\exp(X_i\beta)
$$

基线风险率吸收了截距。在比例风险假设下，给定两组固定的协变量取值，条件风险比随时间保持不变。它与累积风险之比不同。

$$
HR = {{h(t | X_i)}\over{h(t|X_j)}} = {{h_0(t) \times e^{X_i\beta }}\over{h_0(t) \times e^{X_j\beta }}} = e^{(X_i-X_j)\beta}
$$

## 更正记录 {#correction}

- **2026-12-21 · A35** 由两组的风险推导 OR 与 RR 的换算关系。
- **2026-12-21 · A60** 说明离散区间风险与连续瞬时风险率的关系。
