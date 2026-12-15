# 1092　Two groups with weak cross-correlations / 两个组之间允许弱相关

2026-12-15 · Proof draft awaiting independent review / 证明草稿待独立复核

[Setup / 设定](1088-weak-bridge.md) · [Conclusion and example / 结论与例子](1091-two-dependent.md) · [Rational checks / 有理数核验](../checks/check_weak_bridge.py) · [Log / 记录](../results/weak-bridge-checks.txt)

## Result / 结论

Consider a jointly Gaussian vector with standard normal marginals, positive weights $w_i$ summing to one, and $p_i=2\Phi(-|Z_i|)$. Split the tests into two groups. Each group has total weight $g_D\ge1/3$. All absolute correlations within a group must be at least $0.98$. Define\
设各项联合高斯，边际为标准正态。正权重 $w_i$ 合计 1，$p_i=2\Phi(-|Z_i|)$。把检验分为两个组，每组权重之和 $g_D\ge1/3$。同组各对的相关绝对值均至少为 $0.98$。定义

$$
 W=\sum_D\frac{1}{g_D}\sum_{i,j\in D}
        w_iw_j\frac{\sqrt{1-\rho_{ij}^2}}{\sqrt{1-0.98^2}} .
$$

The draft allows **every cross-group correlation to have either sign** provided its absolute value is at most $5\cdot10^{-7}W$. Under this condition, for $0<\alpha\le0.05$,\
草稿允许**跨组相关任取正负号**，要求各自的绝对值至多为 $5\cdot10^{-7}W$。在此条件下，对全部 $0<\alpha\le0.05$ 有

$$
 \Pr\{\exists\, S\ne\varnothing:\ p_i\le\alpha w(S)
                      \text{ for every }i\in S\}\le \alpha .
$$

Equality holds exactly when $W=0$. Equal weights give the ordinary two-sided Gaussian Simes inequality. There is no bound on the number of tests or the ranks of the groups. The allowed cross-correlations are very small and shrink further as the groups approach rank one. The general conjecture remains unresolved.\
等号恰在 $W=0$ 时取得。等权时即通常的双侧高斯 Simes 不等式。检验项数和组内秩没有上限。允许的跨组相关很小，两组都接近秩 1 时还会进一步缩小。一般猜想仍未解决。

## Why the distinction matters / 逐对相关与组间依赖

In the [six-test example](1091-two-dependent.md), the largest absolute cross-correlation is $10^{-8}$. A difference of two variables in each group recovers the same nonconstant Gaussian variable. The maximum canonical correlation is therefore one and the full correlation matrix is singular.\
在[六项例子](1091-two-dependent.md)中，跨组相关绝对值至多为 $10^{-8}$。两组各自取两个变量相减，就能得到同一个非退化高斯变量。两组的最大典型相关为 1，完整相关矩阵奇异。

## Proof and checks / 证明与复算

[Note 1088](1088-weak-bridge.md) relaxes the conditions for entering from the other group. This makes the maximum eligible weight monotone along one Gaussian coordinate. [Note 1089](1089-outer-measure.md) bounds the region where the other group is needed to reach a given weight. [Note 1090](1090-small-shear.md) changes a single residual coordinate to compare the two rules, and [Note 1091](1091-two-dependent.md) accounts for sets that use opposite signs within a group.\
[第 1088 篇](1088-weak-bridge.md)放宽另一组的入选条件，使最大可选权重沿一个高斯坐标单调变化。[第 1089 篇](1089-outer-measure.md)控制必须靠另一组才能达到指定权重的区域。[第 1090 篇](1090-small-shear.md)只改变一个残差坐标就能比较两条规则。[第 1091 篇](1091-two-dependent.md)再处理同一组内使用两种符号的成功集。

From statistics/gaussian-simes, use Python 3.10 or later with assertions enabled. This check uses only the standard library.\
在 statistics/gaussian-simes 目录运行，使用 Python 3.10 或以上，保持断言开启。仅用标准库。

~~~sh
python3 -B replay.py --weak-bridge
~~~

The program checks scalar inequalities and the example's parameters. It uses the alternating arctangent series in Machin's formula for $\pi$, integrated Taylor bounds for the normal tail, and the exponential series through degree 40. The first omitted term times $1/(1-x/42)$ bounds the remaining exponential series for $0\le x<42$. The mathematical reductions are not machine-verified. No claim of priority is made.\
程序核验标量不等式和例子里的参数。用 Machin 公式中的反正切交错级数夹住 $\pi$，对正态尾积分使用 Taylor 上下界，对指数函数取到 40 次。$0\le x<42$ 时，首个遗漏项乘 $1/(1-x/42)$ 控制后续指数级数。解析归约尚未形式化核验，不主张学术优先权。
