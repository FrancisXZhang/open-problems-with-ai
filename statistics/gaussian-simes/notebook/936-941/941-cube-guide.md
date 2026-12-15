# 941　Three unequal correlations from −0.5 to −0.2 / 三条相关分别从 −0.5 到 −0.2

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Theorem / 命题](940-negative-cube.md) · [Interval bounds / 区间界](939-cube-checks.md) · [Script / 程序](../checks/check_negative_cube.py) · [Output / 记录](../results/negative-cube-checks.txt)

Consider independent triples of standard Gaussian variables. Within each triple, after possible sign changes, **each of the three correlations can be chosen separately in $[-0.5,-0.2]$**. Positive weights may differ arbitrarily. Independent single tests are allowed. The level can be any $0<\alpha\le0.05$.\
考虑任意有限个独立的标准高斯三元组。经坐标调号后，**每组三条相关均可在 $[-0.5,-0.2]$ 内分别选取**。允许任意正权重和独立单项。显著性水平为 $0<\alpha\le0.05$。

For $p_i=2\Phi(-|Z_i|)$ and $\sum_i w_i=1$, the draft gives\
对 $p_i=2\Phi(-|Z_i|)$ 和 $\sum_i w_i=1$，草稿给出
$$
  \Pr\left(\exists A\ne\varnothing:\ \max_{i\in A}p_i\le
                     \alpha\sum_{i\in A}w_i\right)
  \le\alpha-\frac{11\alpha^2}{11500}
                    \sum_B\sum_{\{i,j\}\subseteq B} w_i w_j .
$$
Here $B$ runs over the triples. For example, $(-0.2,-0.4,-0.5)$ was outside [933](../930-935/933-mixed-negative.md) and is now covered. [940](940-negative-cube.md) specifies which other groups may be added.\
其中 $B$ 遍历这些三元组。例如 $(-0.2,-0.4,-0.5)$ 超出了 [933](../930-935/933-mixed-negative.md) 的假设，本篇已覆盖。[940](940-negative-cube.md) 另列出可混入的其他独立组。

## Key comparison / 关键比较

[936](936-triangular-loss.md) bounds the loss using a triangular weight whose peak is the ratio of two thresholds. [937](937-regression-shift.md) and [938](938-cube-gain.md) bound the gain using the same ratio, even for very unequal weights. [939](939-cube-checks.md) compares the bounds on 219 intervals. Only the excess selected mass is then charged to the outside tests.\
[936](936-triangular-loss.md) 保留损失积分中的三角形权重，顶点由两个门槛的比值决定。[937](937-regression-shift.md) 与 [938](938-cube-gain.md) 用同一比值控制增益，允许权重悬殊。[939](939-cube-checks.md) 在 219 个区间上比较两者。最后只需对额外入选的外部质量估计期望。

The level and correlation ranges are sufficient conditions. The general two-sided Gaussian Simes conjecture remains unresolved here.\
上述水平和相关范围是充分条件。这里仍未解决一般双侧高斯 Simes 猜想。
