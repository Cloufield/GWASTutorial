
# 効果指標の基本概念 {#concepts}

<div class="translation-credit">ChatGPT による翻訳 · <a href="../55_measure_of_effect/" hreflang="en">英語の原文</a> · <a href="glossary/">英日用語集</a></div>


---

**このページの目次**

[TOC]

### リスク {#risk}

リスクとは、集団内の個人が所定の追跡期間に特定の疾患を発症したり、他の健康上のイベントを経験したりする確率です。

$$
R = {{E}\over{E + N}}
$$

- E（Event）はイベントが起きた人数です。
- N（Non-event）はイベントが起きなかった人数です。

---


### オッズ {#odds}

オッズは、新たなイベントが起きない場合に対して起きる場合がどの程度ありそうかを表します。起きる確率を起きない確率で割った値です。

$$
Odds = {E \over N }
$$

---


### ハザード {#hazard}

離散時間では条件付き区間リスクは $q_t=\Pr(t\le T<t+1\mid T\ge t)$ で、これは確率です。連続時間ではハザードは単位時間当たりの発生率です。

$$h(t)=\lim_{\Delta t\downarrow0}\frac{\Pr(t\le T<t+\Delta t\mid T\ge t)}{\Delta t}.$$

ハザードが連続な場合、単位区間のリスクは $1-\exp[-\int_t^{t+1}h(u)\,du]$ です。

---



## 相対リスク（RR）とオッズ比（OR） {#relative-risk-rr-and-odds-ratio-or}

---

### 2×2 分割表 {#22-contingency-table}

|  | 介入群 I | 対照群 C |
| --- | --- | --- |
| イベントあり E | IE | CE |
| イベントなし N | IN | CN |

---



### 相対リスク（RR） {#relative-risk-rr}
相対リスク（リスク比、RR）は通常コホート研究で使います。

$$
RR = {{R_{Intervention}}\over{R_{control}}}={{IE/(IE+IN)}\over{CE/(CE+CN)}}
$$

---


### オッズ比（OR） {#odds-ratio-or}
オッズ比（OR）は通常症例対照研究で使います。

$$
OR = {{Odds_{Intervention}}\over{Odds_{control}}}={{IE/IN}\over{CE/CN}} = {{IE * CN}\over{CE * IN}}
$$

同一期間のリスクを $p_1,p_0$ とすると $OR=RR(1-p_0)/(1-p_1)$ です。まれなアウトカムでの近似には両群でリスクが小さいことが必要です。$p_0=0.05$、$p_1=0.30$ の場合、RR は 6、OR は約 8.14 です。症例対照研究の標本抽出割合から集団のリスクを直接推定することはできません。

---


## ハザード比（HR） {#hazard-ratios-hr}
ハザード比（相対ハザード）は通常 Cox 比例ハザードモデルから推定します。

$$
h_i(t)=h_0(t)\exp(X_i\beta)
$$

切片はベースラインハザードに吸収されます。比例ハザードの仮定のもとで共変量の組み合わせを固定すると、条件付きハザード比は時間によらず一定です。累積リスクの比とは異なります。

$$
HR = {{h(t | X_i)}\over{h(t|X_j)}} = {{h_0(t) \times e^{X_i\beta }}\over{h_0(t) \times e^{X_j\beta }}} = e^{(X_i-X_j)\beta}
$$

## 訂正履歴 {#correction}

- **2026-12-21 · A35** 両群のリスクから OR と RR の変換を導きました。
- **2026-12-21 · A60** 離散的な区間リスクと連続時間のハザードを関連付けました。
