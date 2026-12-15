# 948　Small correlations between strongly dependent triples / 强相关三元组之间加入弱相关

2026-12-15 · Proof draft with interval bounds, awaiting independent review / 含区间核验的证明草稿，待独立复核

[Theorem / 命题](946-correlated-triples.md) · [Dense singular example / 稠密奇异例子](947-dense-singular.md) · [Checks / 核验](../checks/audit_block_spectrum.py) · [Results / 记录](../results/block-spectrum-audit.txt)

**Different triples may now be correlated.** Split $m$ centered standard Gaussian coordinates into triples. After possible sign changes, each of the three correlations within a triple lies in $[-0.5,-0.2]$. Use equal weights and any $0<\alpha\le0.05$.\
**不同三元组之间现在可以有相关。** 将 $m$ 个标准高斯坐标分成三元组。经坐标调号后，每组内三条相关分别位于 $[-0.5,-0.2]$。取等权和任意 $0<\alpha\le0.05$。

Let $R$ be the full positive semidefinite correlation matrix. Let $R_0$ retain only the diagonal blocks for the triples and put $P=R_0^{1/2}$. With $P^\dagger$ the Moore–Penrose inverse, the draft gives\
设 $R$ 为完整的半正定相关阵，$R_0$ 只保留各三元组的对角块，$P=R_0^{1/2}$，$P^\dagger$ 为其 Moore–Penrose 广义逆。草稿给出

$$
 \left\|P^\dagger(R-R_0)P^\dagger\right\|_{\rm op}\le 2^{-36}
 \quad\Longrightarrow\quad
 \Pr(\exists k:\ p_{(k)}\le k\alpha/m)<\alpha,
 \qquad p_i=2\Phi(-|Z_i|).
$$

The sufficient bound is very small, about $1.46\times10^{-11}$. It is independent of the number of triples and applies to the whole normalized matrix. [947](947-dense-singular.md) gives examples with every correlation nonzero and rank $2m/3$. [946](946-correlated-triples.md) states the conditions for unequal weights and mixtures.\
充分界很小，约为 $1.46\times10^{-11}$。它不随组数改变，约束的是整个归一化矩阵。[947](947-dense-singular.md) 给出所有相关均非零且秩为 $2m/3$ 的例子。[946](946-correlated-triples.md) 列出不等权和混合组的相应条件。

## Why the dimension matters / 项数如何进入证明

* [942](942-block-margin.md) strengthens the margin below $\alpha$ for independent triples. With equal weights it is at least $2^{-12}\alpha^{91/50}m^{-41/50}$. This uses the [interval bounds](../936-941/939-cube-checks.md) for the independent model.\
  [942](942-block-margin.md) 加强了独立参考模型中的余量。等权时余量至少为 $2^{-12}\alpha^{91/50}m^{-41/50}$，这里用到独立模型的[区间核验](../936-941/939-cube-checks.md)。
* [943](943-block-events.md) and [944](944-block-coefficients.md) expand the probability in Gaussian polynomials, tracking which groups occur. [945](945-block-comparison.md) bounds the change by $2^{57}\epsilon^2\alpha^{15/8}m^{-7/8}$ for equal weights and normalized norm $\epsilon\le2^{-29}$. The error decreases faster with $m$ than the guaranteed margin.\
  [943](943-block-events.md) 和 [944](944-block-coefficients.md) 用高斯正交多项式展开概率，记录每一项涉及的组。[945](945-block-comparison.md) 在等权和归一化范数 $\epsilon\le2^{-29}$ 下把误差控制在 $2^{57}\epsilon^2\alpha^{15/8}m^{-7/8}$ 以内。误差随 $m$ 衰减得比余量下界更快。

The general conjecture for arbitrary correlations and levels is still unresolved here.\
这里仍未解决任意相关和任意水平的一般猜想。
