# 31　按未越过末门槛的权重分配接受概率

2026-12-13。研究记录。第 1 节适用于任意秩。第 2 节在秩二时给出条件积分。第 3 节说明这种积分不能简单地去掉。[32](32-high-rank-two.md) 利用积分证明一个高水平结果。

## 1　接受概率的分配

取正权重 $w_i$，总和 1。$Z_i$ 为联合中心高斯，各有方差 1，$p_i=G(|Z_i|)$，其中 $G(t)=2\bar\Phi(t)$，$g(t)=2\phi(t)$，$z_u=G^{-1}(u)$。写 $a=z_\alpha$。拒绝等价于存在非空集合 $S$ 使 $\max_{j\in S}p_j\le\alpha w(S)$，$w(S)=\sum_{j\in S}w_j$。按 p 值从小到大累计权重即得这一等价性。相同直线先合并。

令 $A$ 为不拒绝事件，称为接受。定义
$$
Q=\sum_i w_i{\bf1}_{|Z_i|<a},\qquad
B_i=E\left[\frac{{\bf1}_A}{Q}\ \middle|\ |Z_i|<a\right].
$$
分母为零时把商设为零。$A$ 要求 $Q>0$，因为全集也必须拒绝失败。故有恒等式
$$
P(A)=(1-\alpha)\sum_i w_i B_i . \tag{1}
$$
这给出一个可能更强的目标 $B_i\ge1$（逐项）。后续 [85](../051-100/85-acceptance-average.md) 已经否定一般情形的这一加强。以下只在特定范围证明它。若只有一条直线，$B_i=1$。

## 2　秩二时的条件期望

固定 $i$，令 $X=Z_i$，$V$ 为同一平面内与 $X$ 独立的标准正态。将其他坐标逐一变号可写成
$$
Z_j=(V+r_j X)/u_j,\qquad u_j=\sqrt{1+r_j^2},\quad j\ne i ,
$$
其中所有 $r_j$ 有限。假设还有至少一条其他直线。利用中心对称，只需在 $V\ge0$ 上考虑 $X=\sigma x$，其中 $0\le x\le a$，$\sigma=\pm1$。此时 $v=G(V)$ 均匀分布于 $(0,1)$。越过任一绝对值门槛 $b\ge a$ 等价于 $V\ge b u_j-\sigma r_j x$，因为 $V=0$ 时绝对值严格小于 $a$。

以下在每个符号内省略 $\sigma$。所有集合和下标都不含 $i$。除零测端点外，含 $i$ 的集合都不能成功。定义
$$
\begin{aligned}
T_j&=a u_j-\sigma r_j x,\quad C_j=G(T_j),\\
M(v)&=\sum_j w_j {\bf1}_{v\le C_j},\\
b_q&=z_{\alpha q},\qquad
y=\min_{S\ne\varnothing}\max_{j\in S}\{b_{w(S)}u_j-\sigma r_jx\},\qquad F=G(y).
\end{aligned}
$$
拒绝等价于 $v\le F$，且 $Q=1-M(v)$。令
$$
D_\sigma(x)=\int_F^1 \frac{M(v)}{1-M(v)}\,dv-F .
$$
则 $1+D_\sigma(x)$ 是此时接受份额的条件期望。于是
$$
B_i=1+\frac{1}{2(1-\alpha)}\int_0^a g(x)[D_+(x)+D_-(x)]\,dx . \tag{2}
$$

选一个达到 $y$ 的集合 $S$，写 $q=w(S)$，$b=b_q$，$\delta=b-a>0$，
$$
T=\max_{j\in S} T_j,\quad C=G(T),\qquad
\Delta=\frac{q C-F}{1-q}.
$$
任意 $j\in S$ 都有 $T_j+\delta u_j\le y$。特别是 $y>T$，$C>F$。得
$$
D_\sigma\ge\Delta+\sum_{j\in S}w_j(C_j-C)
+\sum_{j\notin S,\ j\ne i}w_j(C_j-F)_+ . \tag{3}
$$
证明是在 $[F,C]$ 用 $M\ge q$，减去常数 $q/(1-q)$ 后余量至少为 $M-q$。在 $[C,1]$ 直接用 $M/(1-M)\ge M$。积分常数项再减 $F$ 恰为 $\Delta$。

## 3　逐点配对会失败

取 $a=0.1$，$\alpha=G(a)$，$x=0.099$，
$$
(w_i,w_2,w_3)=(10^{-8},0.02,0.97999999),\qquad r_2=0.05,\quad r_3=94.64556 .
$$
此时 $1+(D_+(x)+D_-(x))/2<0.9995$。计算方法见 [区间核验程序](../checks/certify_acceptance.py) 及 [输出](../results/acceptance-checks.txt)。三个非空子集直接取最小，随后按 $C_j$ 切区间积分。所有有限输入均用有理数，正态尾与反函数用 Arb。因为严格不等式及这些表达式对 $x$ 的连续性，同样的亏损出现在具有正长度的区间上。

这里只反驳了每个 $x$ 都能直接配对的想法。不推出 $B_i<1$，更不推出 Simes 不等式失效。检验全区间要保留式 (2) 的积分。浮点探索见 [accept_fiber.py](../checks/accept_fiber.py)、[accept_probe.py](../checks/accept_probe.py) 和三维的 [charge3.py](../checks/charge3.py)，均不用于证明。
