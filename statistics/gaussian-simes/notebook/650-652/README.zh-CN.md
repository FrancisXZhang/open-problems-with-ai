[English](README.md)　|　**中文**

# 增加一个检验

**草稿，待独立复核。** 目标仍是一般双侧高斯 Simes 不等式。这里研究假定的最小模型在一个检验的参数改变时如何变化。

[650](650-one-point-increment.md) 给出在一个已观测 p 值上增加参数的精确公式。在整个非负半轴上最小化 $b(A)+\kappa A$ 后，支撑方向的共同分数必须恰为 $\kappa$。

[651](651-mass-boundary.md) 找到一个不能忽略的正项。对每个固定的 $s>0$，$\exp(-h^2/(2s))$ 在 $h=0$ 的导数为零，但积分中任意小的随机质量 $s$ 仍会影响二阶计算。

[652](652-atom-curvature.md) 对已有原子用两种方法算出了这一项。只有一个重合组时，它恰好抵消另一项负贡献，与归一化接受概率恒定相符。对不带原子的试探项，这里尚未得到一般的二阶系数。

[有理数与整数核验](../checks/audit_atom_increment.py) · [记录](../results/atom-increment-audit.txt) · [复算](../../REPRODUCE.zh-CN.md)
