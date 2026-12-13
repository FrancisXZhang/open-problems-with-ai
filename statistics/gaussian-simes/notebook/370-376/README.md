# 370–376 · A correlation bound independent of dimension / 与维数无关的相关上限

[Result / 主结论](375-fixed-radius.md) · [Singular case / 奇异情形](376-spectral-remainder.md) · [Checks / 复算](../../REPRODUCE.md)

**Partial draft awaiting independent review / 局部证明草稿，待独立复核**

Fix $0<\xi<1$ and $0<\alpha_*<1$. For $Z\sim N_m(0,R)$ let $p_i=2\bar\Phi(|Z_i|)$, where $\bar\Phi$ is the standard Gaussian upper tail. [Note 375](375-fixed-radius.md) derives the following implication with one $\eta>0$ for every finite $m\ge2$ and every $0<\alpha\le\alpha_*$.\
先选定独立噪声的方差下界 $\xi$ 和显著性水平的上限 $\alpha_*$。草稿给出一个只依赖这两个参数的正数 $\eta$。检验数增加时，同一个相关上限仍然适用。

$$
 R\succeq \xi I,\qquad \max_{i\ne j}|R_{ij}|\le\eta
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)\le\alpha .
$$

For example, choosing $\alpha_*=0.05$ covers 1% and 5% with the same assumptions. The proof gives no numerical value of $\eta$. It may shrink as $\alpha_*$ approaches one. [Note 376](376-spectral-remainder.md) gives a different sufficient condition allowing singular matrices.\
例如固定 $\alpha_*=0.05$，相同条件同时覆盖 1% 与 5%。$\eta$ 尚未数值化，可能极小，并可能随 $\alpha_*$ 趋近 1 而缩小。第 376 篇另给容许奇异矩阵的充分条件。

| Notes / 笔记 | Argument / 推导 |
| --- | --- |
| [370](370-continuous-prefix.md) → [371](371-poisson-survival.md) | Join a continuous comparison to Poisson counts / 将连续比较接到泊松计数 |
| [372](372-first-bin.md) → [373](373-survival-slices.md) | Bound the gain from the first interval / 估计首个区间带来的余量 |
| [374](374-poisson-bound.md) → [375](375-fixed-radius.md) | Combine the ranges of levels and dimensions / 合并不同水平和维数的估计 |
| [376](376-spectral-remainder.md) | Allow a singular covariance and construct examples / 放宽到部分奇异矩阵并构造例子 |

The checks cover discrete and algebraic steps. The general conjecture remains open in this project.\
复算覆盖部分离散和代数步骤。本项目尚未解决一般猜想。
