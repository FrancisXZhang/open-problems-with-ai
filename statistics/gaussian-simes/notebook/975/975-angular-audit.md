# 975　Direct angular check for six tests / 六项检验的直接角度积分

2026-12-15 · Computer-assisted proof draft awaiting independent review / 计算机辅助证明草稿，待独立复核

[Code / 程序](../checks/audit_polar_pair.py) · [Output / 记录](../results/polar-pair-checks.txt) · [General result for triples / 三元组的分组结果](../968-974/973-large-triples.md)

At level 5%, consider two independent singular triples of the form below. Fix $u=1/2$ in the first and allow $0\le u\le1/20$ in the second. Direct angular integration gives a rejection probability below 0.0495 throughout. It uses the joint distribution of the sorted p-value bins. The result applies to this six-test family only.

## 1　模型和结论

令 $X,Y$ 相互独立，各为标准正态。写
$$
      v=\sqrt{1-u^2},\qquad
      Z(u)=(-uX+vY,\,-uX-vY,\,X).
$$
三条相关为 $-h,-u,-u$，其中 $h=1-2u^2$。取**独立**的两组，第一组为 $Z(1/2)$，第二组为 $Z(u)$，后者 $0\le u\le1/20$。于是第一组三条相关均为 $-1/2$，第二组最大相关绝对值 $h$ 遍历 $[0.995,1]$，包括恰有两个 p 值完全相同的端点。

取 $p_i=2\Phi(-|Z_i|)$，六项等权，$\alpha=1/20$。本篇直接核验
$$
   F(u)=\Pr\left(\exists\,1\le k\le6:\ p_{(k)}\le k/120\right)
                          <0.0495 .
$$
在 $u=1/20$ 还得到 $0.04615<F(1/20)<0.04768$。这里没有使用 [973](../968-974/973-large-triples.md) 的份额分解。该篇的 $0.995$ 上界只覆盖这条参数曲线的一端，恰好等于 1 的另一端可另用合并规则。这里的直接核验包括两端之间的整段。

## 2　一组的精确概率表示

对每组使用极坐标，令 $(X,Y)=R(\cos\theta,\sin\theta)$。由标准二维正态密度，半径和角度独立，$W=\exp(-R^2/2)$ 在 $[0,1]$ 上均匀。由于整体反号不改变任何双侧 p 值，角度可取在 $[0,\pi]$ 上均匀。

固定 $\theta$，将下列三个数降序排成 $c_1,c_2,c_3$，
$$
   |-u\cos\theta+v\sin\theta|,\quad
   |-u\cos\theta-v\sin\theta|,\quad |\cos\theta|.
$$
组内第 $i$ 小的 p 值为 $\operatorname{erfc}(R c_i/\sqrt2)$。定义 $B_i(0)=0,\ B_i(7)=1$，并对 $j=1,\ldots,6$ 置
$$
      B_i(j)=\exp\left(-\frac{[\operatorname{erfc}^{-1}(j/120)]^2}{c_i^2}\right).
$$
在 $c_i=0$ 时定义此式为 0。组内第 $i$ 小的 p 值不超过 $j/120$ 等价于 $W\le B_i(j)$，仅可相差零概率边界。

把首次达到的门槛编号记作 $l_i$，未达到任何门槛记为 7。三个编号弱递增，共 $\binom93=84$ 种状态。给定角度，状态 $l$ 的概率就是
$$
        \left[\min_i B_i(l_i)-\max_i B_i(l_i-1)\right]_+ . \tag{1}
$$
因为同组的三项共用一个 $W$。将 (1) 对角度平均得到组内状态分布。

## 3　两组相乘与区间包围

两组状态独立。将两个三元状态合并排序为 $q_1\le\cdots\le q_6$，拒绝等价于存在 $k$ 使 $q_k\le k$。按此条件将两组概率的乘积相加。程序还按补事件再算一次，补事件要求每个 $k$ 的编号不大于 $k$ 的成员数都小于 $k$。将两种概率包围取交。

[程序](../checks/audit_polar_pair.py)使用 128 位 Arb 实球运算。把 $u$ 的范围分为十个闭区间 $[j/200,(j+1)/200]$，$j=0,\ldots,9$。角度分别在 $[0,\pi]$ 上等分为 4096 和 4861 段。对每个小段使用包含整段的实球计算三角函数和排序。排序只用最大、最小运算，不假设一段内次序不变。计算 $B_i$ 时利用其对非负 $c_i$ 递增，单独计算绝对值区间两端，避免在包含零的区间上除法。

每小段的概率包围乘 $1/n$ 相加，其中 $n$ 为等分数。程序检查每组 84 种状态的概率和包围 1，检查两个角度分割的结果相交，并在每份分割中分别验证上界。同一个参数区间内，包围对每个 $u$ 成立，并未对 $u$ 平均。

[记录](../results/polar-pair-checks.txt)包含两套结果。此例只检验一个固定水平和指定的两组三元组，不能推广到任意两个奇异组。
