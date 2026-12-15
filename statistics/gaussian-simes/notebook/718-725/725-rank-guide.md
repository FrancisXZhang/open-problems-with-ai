# 725　逐维比较的证明路线与有限核验

2026-12-15。解析证明草稿待独立复核。一般双侧高斯 Simes 猜想尚未解决。

## What the draft establishes

Fix positive auxiliary parameters $A,c$. Write $b_r(A,c)$ for the infimum of the auxiliary acceptance ratio over distributions of unit directions in $\mathbb R^r$. The number of directions is unrestricted. The draft derives
$$
 0\le b_{r-1}(A,c)-b_r(A,c)
 \le C(1+\log r)^2 r^{-1-1/240}\qquad(r\ge2).
$$
The constant can be chosen uniformly on compact positive parameter rectangles. The estimate compares consecutive dimensions. A positive difference, however small, remains possible under this bound.

There are two intermediate results. At fixed dimension, local minimality under all bounded changes of the existing weights forces finite support. For a given finite model, the expected increase in the auxiliary ratio after orthogonal projection onto a random hyperplane and normalization has a bound depending on the minimum angle between lines. The proof removes the angle assumption when comparing the infima.

## 1　中文提要

固定方向所在的高斯维数 $r$，与限制检验次数是两件事。比如平面上的单位向量可以有任意多条不同直线。这批推导比较在 $r$ 维和 $r-1$ 维分别选取方向及其权重时，辅助接受比值最小能相差多少。

[718](718-fixed-dimension.md) 给出固定维数、固定正参数下的有限支撑定理。[719](719-rank-minima.md) 在假定存在反例时，对每个足够大的维数构造不加原子奖励的最小元，保留精确斜率条件。维数增大时可用的方向数上界仍会增长。

[720](720-radial-flux.md) 和 [721](721-projection-cancellation.md) 先去掉一个随机维度。投影使各方向缩短，接受比值的平均值会增加。随后把方向恢复到单位长度，接受比值会下降。这两项在一阶近似中抵消。要从导数过渡到完整的标准化，还要控制质量很小时的判定变化和排序交换。

[722](722-small-pivot.md) 将决定判定的前缀分成两类，控制其最后一项所占质量很小的部分。[723](723-projection-error.md) 对其余部分直接给出标准化后会拒绝的子集，得到有角度间隔时的单侧上界。[724](724-adjacent-ranks.md) 在比较最小值时先限制方向数量，做小幅修正，控制较重方向的角度间隔，再删掉总权重极小的其余项。上述相邻维数估计由此得到。它没有证明任何一步的差必须为零。

## 2　复算

[程序](../checks/audit_projection_cost.py)使用标准库和[上一份程序](../checks/audit_finite_directions.py)中的 Gauss–Legendre 节点生成函数。[输出](../results/projection-cost-audit.txt)包括下列检查。

* 用有理数核对 [723 第 4 节](723-projection-error.md) 中的七个幂次。最大的幂次为 $-1/240$，其项不带对数。
* 在四项整数格上，枚举 126,792 次阈值降低。它们是对判定机制的构造测试，其中 54,864 次新的顺序不再单调。逐次检查原表通过、指定子集拒绝，并用所有非空子集复核。无需这些整数变化恰好由高斯投影实现。
* 枚举 3,190 个五项最小余量位置，逐项检查 [722 第 3 节](722-small-pivot.md) 的三种距离情形所需的不等式。
* 对两个阈值 $p<q$，在第二个面直接积分 $q f_a(v) f_b(q-v)$，范围为 $\max(0,q-\delta)<v<p$。另一路按 [722 式 (3)](722-small-pivot.md) 的两个起点分别积分，以新增时间的平方根为变量。两路都去掉相同的因子 $k_c(1-q)$。共 16 组参数，细网格结果相差均小于 $2\times10^{-9}$。
* 单条直线完全标准化后应有 $N(1)=1$。对 $k=3,8,23,80$，固定高度 $0.99$、空余参数 $0.86$，按省去的分量绝对值 $\sin\theta$ 积分，$\theta$ 在 $[0,\pi/2]$ 的密度正比于 $\cos^{k-1}\theta$。另对单纯形质量积分。起点导数与步长 $10^{-5}$ 的中心差分相差小于 $2\times10^{-9}$。计算时允许公式中的 $t$ 稍小于零作为延拓。

后两类分别用 72、104 个节点及 72、106 个节点做两轮浮点求积。比较阈值描述计算之间的一致程度，没有给出真值的区间证书。脚本没有验证对所有维数或任意连续测度的结论。
