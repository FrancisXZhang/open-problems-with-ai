**English**　|　[中文](README.zh-CN.md)

# 355–361 · Correlations of order $1/\log m$

[Result](361-bounded-moment.md) · [Example](360-one-moment.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Fix any $C>0$ and $0<a<1$. Suppose $Z\sim N_m(0,R)$, $p_i=2\Phi(-|Z_i|)$ and $|\rho_{ij}|\le C/\log m$ whenever $i\ne j$. For all sufficiently large $m$ the draft gives the following bound simultaneously for $0<\alpha\le a$, with $c_{a,C}>0$.

$$
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)
 \le \alpha-c_{a,C}(\alpha/m)^2\log(m/\alpha)\sum_{i<j}\rho_{ij}^2 .
$$

[Note 361](361-bounded-moment.md) also allows a bounded exponential average over pairs, so some correlations can stay fixed. [Note 360](360-one-moment.md) gives a two-block example. The constants and the starting dimension are unknown. This leaves arbitrary finite systems and general strong dependence open here.

| Notes | Argument |
| --- | --- |
| [355](355-smoothing-moments.md) → [356](356-smooth-event.md) | Compare counts and a smooth process |
| [357](357-terminal-gain.md) | Recover a strict margin even for late crossings |
| [358](358-two-pins.md) → [359](359-shares-transfer.md) | Condition on two extreme values and account for overlap |
| [360](360-one-moment.md) → [361](361-bounded-moment.md) | Combine rank ranges and allow any fixed moment bound |

Section 6 of [Note 361](361-bounded-moment.md) also gives a bound on how many tests with arbitrary Gaussian dependence can be added. The allowance depends on $\alpha$.

The checks cover discrete and algebraic steps. The analytic estimates still require review.
