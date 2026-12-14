# 480　尚早项的矩阵范数

2026-12-14。解析证明草稿，待独立复核。沿用 [478](478-late-crossings.md) 和 [479](479-convex-deadline.md)。固定 $B,\delta$ 和 $0<d\le1/8$，令 $a$ 充分大。以下的 $C$ 可依赖这些固定参数及指定的幂次，不依赖权重、维数、方向或项数。

## 1　结论

取一段 $[a,b]$，其中 $0<b-a\le C_d a^{1-d}$。取任意确定性下标集 $F$，满足
$$
 s_i\ge a+a^{1-d/16}\qquad(i\in F).
$$
对任一固定 $a/3\le t\le b$，写
$$
 A_F(t)=\sum_{i\in F}q_i(t)a_i a_i^\top,\quad
 E=\|A_F(t)\|_{\rm F},\qquad m=H_F(t).
$$
对任意固定 $N\ge1$，有
$$
 \boxed{\quad
 E\le C_N a^{-1+d/8}\log a\,(1+m)
 \quad}\tag{1}
$$
例外概率至多 $C_N a^{-N}$。时间是确定的，故对任意多项式大小的确定网格可提高 $N$ 后取并集。没有在全部下标上取概率并集。

## 2　保留大部分计数

令 $L=10(N+10)$，选 $D_L$ 足够大，使 479 式 (5) 的距离尾界在 $D_L\sqrt{\log a}$ 处至多 $a^{-L}$。对所有下标，称 $i$ 合格，如果
$$
 t\le W_i\le t+L\log a,\qquad
 \mathcal M(V_i)\le a^L,\qquad
 \operatorname{dist}(V_i,K_i^\pm)\le D_L\sqrt{\log a} .
$$
由指数边际、479 式 (5) 和按 $w_i$ 求和，
$$
 \mathbb E\sum_{i\ \text{不合格}}q_i(t)\le C_L a^{-L}.
$$
去掉概率至多 $C_L a^{-L/2}$ 的事件，使不合格项总得分不超过 $a^{-L/2}$。以下都在剩余事件上讨论。

记 $c_{ij}=\langle b_i,b_j\rangle$，其中 $b_i$ 已按实际投影翻正。若 $i$ 合格且 $c_{ij}<0$，则
$$
 |\langle a_j,V_i\rangle|\ge |Z_j|+|Z_i|r_{ij}.
$$
因 $z(t)\ge c\sqrt a$ 和 $T'(x)\ge x$，对任意固定 $D_1>0$ 有
$$
 \sum_{j:c_{ij}<0,\ ar_{ij}>C_{D_1,L}\log a}q_j(t)
 \le a^{-D_1} .\tag{2}
$$
事实上每个计入项在残差样本上的 $W_j$ 至少为 $t+(L+D_1)\log a$，用 $\mathcal M(V_i)\le a^L$ 即可。此式对 $i$ 没有截止时间要求。

## 3　向截面移动

现在取合格的 $i\in F$。有
$$
 \Delta_i=z(s_i)-|Z_i|\ge c a^{1/2-d/16}.
$$
这是因为 $b+L\log a\le a+\tfrac12 a^{1-d/16}$，在 $[a,2a]$ 上 $z'(u)\ge c/\sqrt a$。存在 $v_i\perp a_i$，$\|v_i\|\le 2D_L\sqrt{\log a}$，使
$$
 Y_i'=Y+\Delta_i b_i+v_i\in K .
$$
这是合格条件和 479 式 (3) 的用途。若 $q_j(t)>0$ 且 $c_{ij}\ge0$，则
$$
 \langle b_j,Y_i'\rangle\ge z(t)+\Delta_i r_{ij}-|\langle v_i,a_j\rangle| .
$$
右侧超过 $z(t)+C_L(\log a)/\sqrt a$ 的项，其原始 $q_j(t)$ 总和至多 $a^{-L}$。因为这些项在 $Y_i'$ 上的时间至少为 $t+(L+1)\log a$，而 $\mathcal M(Y_i')\le eB$。再用 (2) 取 $D_1=L$，得到对该 $i$，除去总得分至多 $2a^{-L}$ 的 $j$，
$$
 a r_{ij}\le C_L a^{d/16}
     \big(\log a+\sqrt a\,|\langle v_i,a_j\rangle|\big)
 \quad(q_j(t)>0). \tag{3}
$$
$v_i$ 只用于逐点估计，无需随机选取可测版本。

## 4　解出范数

恒等式 $E^2=\sum_{i,j\in F}q_i(t)q_j(t)r_{ij}^2$ 包括对角。对每个合格的 $i\in F$，
$$
 \sum_{j\in F}q_j(t)|\langle v_i,a_j\rangle|^2
 = v_i^\top A_F(t)v_i\le 4D_L^2 E\log a .
$$
把 (3) 平方后求和，对例外用 $r_{ij}\le1$，得
$$
 a^2 E^2\le C_L a^{d/8}(m^2\log^2 a+a E m\log a)
                 +3 a^{2-L/2}m .
$$
将 $X=a E/(1+m)$ 代入，得 $X^2\le C_L a^{d/8}(\log^2 a+X\log a)$。分 $X\le\log a$ 和 $X>\log a$ 解出 (1)。
