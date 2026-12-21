
# Concepts

---

**On this page**

[TOC]

### Risk

Risk: the probability that a subject within a population will develop a given disease, or other health outcome, over a specified follow-up period.

$$
R = {{E}\over{E + N}}
$$

- E (Event): number of individuals with events
- N (Non-event): number of individuals without events

---


### Odds 

Odds: the likelihood of a new event occurring rather than not occurring. It is the probability that an event will occur divided by the probability that the event will not occur.

$$
Odds = {E \over N }
$$

---


### Hazard

For discrete time the conditional interval risk is $q_t=\Pr(t\le T<t+1\mid T\ge t)$. It is a probability. For continuous event time the hazard is a rate per unit time,

$$h(t)=\lim_{\Delta t\downarrow0}\frac{\Pr(t\le T<t+\Delta t\mid T\ge t)}{\Delta t}.$$

For a continuous hazard the unit-interval risk is $1-\exp[-\int_t^{t+1}h(u)\,du]$.

---



## Relative risk (RR) and Odds ratio (OR)

---

### 2×2 Contingency Table

|  | Intervention I | Control C |
| --- | --- | --- |
| Events E | IE | CE |
| Non-events N | IN | CN |

---



### Relative risk (RR)
RR: relative risk (risk ratio), usually used in cohort studies.

$$
RR = {{R_{Intervention}}\over{R_{control}}}={{IE/(IE+IN)}\over{CE/(CE+CN)}}
$$

---


### Odds ratio (OR)
OR: usually used in case control studies.

$$
OR = {{Odds_{Intervention}}\over{Odds_{control}}}={{IE/IN}\over{CE/CN}} = {{IE * CN}\over{CE * IN}}
$$

With risks $p_1,p_0$ over the same period, $OR=RR(1-p_0)/(1-p_1)$. The rare-outcome approximation requires small risks in both groups. For $p_0=0.05$ and $p_1=0.30$, RR is 6 and OR is about 8.14. Case-control sampling fractions do not estimate population risks directly.

---


## Hazard ratios (HR)
Hazard ratios (relative hazard) are usually estimated from Cox proportional hazards model:

$$
h_i(t)=h_0(t)\exp(X_i\beta)
$$

The baseline hazard absorbs the intercept. Under proportional hazards the conditional ratio is constant over time for fixed covariate profiles. It is distinct from a cumulative risk ratio.

$$
HR = {{h(t | X_i)}\over{h(t|X_j)}} = {{h_0(t) \times e^{X_i\beta }}\over{h_0(t) \times e^{X_j\beta }}} = e^{(X_i-X_j)\beta}
$$

## Correction

- **2026-12-21 · A35** Derived the OR to RR conversion from both group risks.
- **2026-12-21 · A60** Related discrete interval risks to continuous hazards.
