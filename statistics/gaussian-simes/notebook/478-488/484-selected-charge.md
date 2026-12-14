# 484　把首次越界的得分分给当段检验

2026-12-14。解析证明草稿，待独立复核。使用 [483](483-first-partition.md) 选定的分段及其所有参数。令
$$
 k=(1-8\epsilon)h,\qquad l=(1-6\epsilon)h,\qquad
 l_0=(1-4\epsilon)h .
$$
各段的 $B_{I,a},C_{I,a},\Omega_a$ 如 [482](482-future-smoothing.md)。$D_0$ 是任意包含在 $\{C_{I,a}<k\}$ 中的中心对称开凸集，且与 $u$ 无关。

## 1　可忽略的部分

对本段网格的每个 $t$，令 $\rho=a^{-1+d/2}$，
$$
 L_i(t,Y)=\sum_{j\in F:r_{ij}>\rho}Q_j(t,Y),\qquad
 J'(t,Y)=\{i\in J:L_i(t,Y)\le\epsilon/3\}.
$$
在 $\mathcal M\le P$ 上，对 $t-M\ge a/2$ 用 [481 式 (1)](481-opposite-maps.md) 取 $N=10$。若 $i$ 未被该式的指示计入，则第 483 篇的截尾给出 $L_i(t,Y)\le\epsilon/10+e^M a^{-d/16}\le\epsilon/3$。故同一截尾对外层求和给出
$$
 S_{J\setminus J'(t,Y)}(t)\le \epsilon/10+e^M a^{-10}
 \le\epsilon/3 .\tag{1}
$$
各段至多 $a^2$ 个网格点。把 (1) 的失败事件和 $\Omega_a^c$ 在全部段上取并，概率至多 $C\sum_a a^{-5}=o(1)$，因分点间距至少 1。

令 $\mathcal G$ 为上述好事件与第 483 篇的好事件（包括 $\mathcal M\le P$、已到期项得分小、首次越界时中间一批得分小）的交。未越界时最后一个条件自动满足。则
$$
 \Pr(\mathcal G^c)=O(\epsilon^2)+o(1).
$$
此事件允许依赖公共高度 $u$，不作为以后任何凸集的一部分。

## 2　一次分配

当 $Y\in D_0$ 且 $\Omega_a$ 成立时，482 式 (2) 给出
$$
 S_F(t,Y)\le C_{F,a}(Y)+15\eta h
 \le k+15\eta h,\qquad l_0-S_F(t,Y)\ge\epsilon h .\tag{2}
$$
因为 $C_{F,a}\le C_{I,a}<k$。当 $\mathcal G$ 成立且 $\tau=t$ 在本段时，由第 483 篇及 (1)，
$$
 \sum_{i\in J'(t,Y)}Q_i(t,Y)
 \ge (1-2\epsilon)h-\epsilon-S_F(t,Y)
 \ge l_0-S_F(t,Y) .\tag{3}
$$
这里只对有贡献的那一次越界使用 (3)。于是可以把其指示函数以 $Q_i/(l_0-S_F)$ 分给 $i\in J'$，总和至少为 1。

## 3　移动后分母的方向

把第 $i$ 项的投影翻正，写 $Y_x=V+x a_i$，$x=|Z_i|$。若 $i\in J'(t,Y_x)$ 且 $|x-r|\le C L/\sqrt a$，则对 $r_{ij}\le\rho$，
$$
 |\log(Q_j(t,Y_x)/Q_j(t,Y_r))|
 \le R(z(t))\rho |x-r|/\eta
 \le C_\eta a^{-d/4} .
$$
这里 $L=a^{1-3d/4}$，故 $L\rho=a^{-d/4}$。其余 $j\in F$ 在原位置的得分至多为 $\epsilon/3$。因此在 $Y_r\in D_0\cap\Omega_a$ 时，
$$
 S_F(t,Y_x)
 \le\epsilon/3+\exp(C_\eta a^{-d/4})(C_{F,a}(Y_r)+15\eta h)
 \le C_{R_0,a}(Y_r)+\epsilon h .
$$
这就得到所需比较
$$
 \boxed{\quad l_0-S_F(t,Y_x)\ge l-C_{R_0,a}(Y_r)\ge 2\epsilon h .\quad} \tag{4}
$$
在原位置只用尚早集合 $F$，移到新位置后分母容许用**全部**以后各段的 $R_0$。因此无需假设在新位置仍然选中同一批检验。
