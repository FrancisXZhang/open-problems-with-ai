# 481　用两个反向映射控制跨组贡献

2026-12-14。解析证明草稿，待独立复核。保持 [480](480-future-energy.md) 的 $a,b,d,F$，固定 $P>1$。本篇只在 $\mathcal M\le P$ 的样本上要求结论。

## 1　跨组估计

令 $\rho=a^{-1+d/2}$。对任意固定的 $a/2\le t\le b$ 和 $N\ge1$，除去概率至多 $C_{N,P}a^{-N}$ 的事件，在 $\mathcal M\le P$ 上有
$$
 \boxed{\qquad
 \sum_i q_i(t)\mathbf1\left\{\sum_{j\in F:r_{ij}>\rho}q_j(t)>a^{-d/16}\right\}
 \le a^{-N} .\qquad} \tag{1}
$$
外层和包括**全部**检验。只对 $F$ 内部使用了第 480 篇的矩阵界。直接把内部界与其余项的平凡界用柯西不等式相乘会损失一个平方根。

## 2　一个局部换元

在一维选连续可微非减函数 $\chi$，在 $(-\infty,-1]$ 上为零，在 $[0,\infty)$ 上为 1，且 $0\le\chi'\le2$。可用 $3u^2-2u^3$，$u=x+1$，连接中间一段。定义
$$
 g(Y)=\sqrt a\sum_{j\in F}w_j e^t
       \chi\big(R(z(t))(|Z_j|-z(t))\big)b_j .
$$
零投影附近系数为零，故 $g$ 连续可微。每个非零项有 $W_j\ge t-1$，因为 $T$ 凸。由导数公式及 $R(z(t))\le C\sqrt a$，
$$
 0\preceq g'(Y)\preceq C a A_F(t-1;Y),\qquad
 \|g(Y)\|^2\le C a H_F(t-1;Y)\|A_F(t-1;Y)\|_{\rm F} .\tag{2}
$$
第二式先沿任意单位方向作内积，再在 $j$ 上用带权柯西不等式。

取开集
$$
 U=\{H_F(t-1)<2P,\quad a\|A_F(t-1)\|_{\rm F}< a^{3d/16}\}.
$$
计数在闭门槛上取大值，是上半连续的。矩阵范数同理，因它的平方是非负系数的指标乘积之和。由 480 式 (1)，在 $\mathcal M\le P$ 上不属于 $U$ 的概率为 $O_{N,P}(a^{-N})$。对 $y,y'\in U$，连接它们的线段上，每个绝对投影不超过两端的较大值。因此在线段上有
$$
 A_F(t-1;\cdot)\preceq A_F(t-1;y)+A_F(t-1;y').
$$
正半定序下 Frobenius 范数单调。令 $\lambda=a^{-d/4}$。对充分大 $a$，$\lambda\|g'\|_{\rm op}\le1/2$ 在线段上成立。在 $U$ 上还有 $\lambda\|g'\|_{\rm F}\le1/2$ 和 $\lambda\|g\|\le1$。故
$$
 T_\pm(y)=y\pm\lambda g(y)
$$
分别在 $U$ 上单射，且导数可逆。单射性使用整条连接线段上的导数界，不要求 $U$ 凸。

记 $\gamma$ 为标准高斯测度，换元的密度因子为
$$
 J_\pm(y)=\exp((\|y\|^2-\|T_\pm(y)\|^2)/2)
             \det(I\pm\lambda g'(y)).
$$
矩阵 $g'$ 对称。两个因子的乘积有不依赖维数的下界，
$$
 J_+J_-=\exp(-\lambda^2\|g\|^2)
              \det(I-\lambda^2(g')^2)\ge e^{-2},\tag{3}
$$
用 $\log(1-u)\ge-2u$ 对 $0\le u\le1/4$ 求和。对任意可测集 $E\subset U$，换元和柯西不等式给出
$$
 \gamma(E)\le e\sqrt{\gamma(T_+(E))\gamma(T_-(E))}
           \le e\sqrt{\gamma(T_+(E))}.
$$
因此对 $L=4N+20$，由 [479 式 (1)](479-convex-deadline.md)，
$$
 \Pr\{Y\in U,\ \mathcal M(T_+(Y))>a^L\}
 \le e\sqrt{e/a^L} .\tag{4}
$$
这一步没有分别估计迹与高斯密度的一阶变化。

## 3　一次移动迫使大计数

以下取 $Y\in U$，$\mathcal M(Y)\le P$，$\mathcal M(T_+(Y))\le a^L$。用 480 第 2 节在时间 $t$ 的合格条件，将不合格项的得分控制为至多 $a^{-N-2}$，例外概率 $O_N(a^{-N})$。

对合格的 $i$，$g$ 中与 $b_i$ 内积为负的项，除去公因子 $\sqrt a$ 后，内积绝对值总和至多 $C_{N,P}\log a/a$。确实 $ar_{ij}\le C_N\log a$ 的项按 $eH_F(t-1)\le eP$ 直接界定。其余项在 $V_i$ 上有
$$
 |\langle a_j,V_i\rangle|\ge z(t-1)+z(t)r_{ij},
$$
故同 480 式 (2)，取 $C_N$ 足够大使其得分总和至多 $a^{-3}$。

若 $i$ 满足 (1) 指示内的条件，则 $j\in F$ 且 $W_j\ge t$ 的得分在 $g$ 中未衰减。负号项已由上段控制，即使将其误作正号后再扣两倍也有
$$
 \langle b_i,g(Y)\rangle
 \ge\sqrt a\left(\rho a^{-d/16}-C_{N,P}\log a/a\right)
 \ge\tfrac12 a^{-1/2+7d/16}.
$$
在 $T_+(Y)$ 处该投影至少为 $z(t)+\tfrac12 a^{-1/2+3d/16}$。因此所有这些 $i$ 在同一个新样本上的时间都至少为 $t+c a^{3d/16}$。由 (4) 排除的事件以外，其原始 $q_i(t)$ 总和至多 $a^L\exp(-c a^{3d/16})$。加回不合格项即得 (1)。
