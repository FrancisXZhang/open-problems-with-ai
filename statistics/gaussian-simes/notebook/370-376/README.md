**English**　|　[中文](README.zh-CN.md)

# 370–376 · A correlation bound independent of dimension

[Result](375-fixed-radius.md) · [Singular case](376-spectral-remainder.md) · [Checks](../../REPRODUCE.md)

**Partial draft awaiting independent review**

Fix $0<\xi<1$ and $0<\alpha_*<1$. For $Z\sim N_m(0,R)$ let $p_i=2\bar\Phi(|Z_i|)$, where $\bar\Phi$ is the standard Gaussian upper tail. [Note 375](375-fixed-radius.md) derives the following implication with one $\eta>0$ for every finite $m\ge2$ and every $0<\alpha\le\alpha_*$.

$$
 R\succeq \xi I,\qquad \max_{i\ne j}|R_{ij}|\le\eta
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)\le\alpha .
$$

For example, choosing $\alpha_*=0.05$ covers 1% and 5% with the same assumptions. The proof gives no numerical value of $\eta$. It may shrink as $\alpha_*$ approaches one. [Note 376](376-spectral-remainder.md) gives a different sufficient condition allowing singular matrices.

| Notes | Argument |
| --- | --- |
| [370](370-continuous-prefix.md) → [371](371-poisson-survival.md) | Join a continuous comparison to Poisson counts |
| [372](372-first-bin.md) → [373](373-survival-slices.md) | Bound the gain from the first interval |
| [374](374-poisson-bound.md) → [375](375-fixed-radius.md) | Combine the ranges of levels and dimensions |
| [376](376-spectral-remainder.md) | Allow a singular covariance and construct examples |

The checks cover discrete and algebraic steps. The general conjecture remains open in this project.
