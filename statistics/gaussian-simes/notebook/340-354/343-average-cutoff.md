# 343　用平均联合概率确定排名数和展开阶数

2026-12-13。解析草稿，待独立复核。沿用 [341](341-support-variation.md) 的 $L,t,b,f,f_J$ 和 [342](342-random-pairing.md) 的 $Q,v$。本篇同时假定 $m^{-10}\le\alpha\le a<1$，$e^{-10L}\le v\le1$。更小的 $v$ 或 $\alpha$ 在下一篇处理。

## 1　截断参数

取固定 $\eta>0$ 满足 $a e^{3\eta}<1,\ e^{2\eta}<2$。设
$$
 P=\log(L/v),\quad H=\lceil C_H P\rceil,\quad
 J=\lceil C_J P\rceil,\quad K=\lceil C_K P\rceil .
$$
$P\ge\log L$，且 $P\le11L$。可依次增大三个只依赖 $a$ 的常数，使
$$
 (ae^{3\eta})^{H-2}\le e^{-5P},\quad
 (1-H/J)^{-1}\le e^\eta,\quad
 e^{-cJ}\le e^{-3P},\quad
 8 e^{1+\eta} J/K\le 1/2,\quad 2^{-K}\le e^{-5P}.
$$
这里 $c$ 是 341 第 4 节的排名衰减常数，只由 $a$ 决定。取 $C_0=12(C_K+1)$，则 $K\le C_0 L$，又因为 $L\le11\log m$，充分大时 $K<m$。

在
$$
 b\le1/(32C_0),\qquad Q(6K)\le e^{2\eta}
 \tag{1}
$$
下，本篇证明
$$
 \alpha-F_R=\sum_{2\le|I|\le K}D_I(f_J)+O_a(\alpha^2 L e^{-5P}).
 \tag{2}
$$
$F_R$ 为完整拒绝概率。由 $v=Le^{-P}$，误差为 $o(\alpha^2 v/L)$。

## 2　较晚的排名

取 $y=J e^{j\eta}\le m$，$j$ 为非负整数。若 $[y,y e^\eta]$ 内有成功排名，则在 $p=\min(\alpha,ty e^\eta)$ 以下至少有 $y$ 个 p 值。记这个计数为 $N$。成功时 $\binom NH\ge(y-H)^H/H!$。由 342 式 (2)，
$$
 \mathbb E\binom NH\le(m p e^\eta)^H/H! .
$$
因此每段概率至多 $(\alpha e^{3\eta})^H$。一共 $O_a(L)$ 段，得 $\Pr(f\ne f_J)=O_a(\alpha^2 L e^{-5P})$。同样的证明适用于独立系统。

## 3　较早排名的展开误差

令 $p=Jt$，$v_0=pe^\eta$。这时 342 式 (2) 只给出各阶的平均上界。下文逐步说明它如何替代 [138 式 (1)](../101-141/138-low-rank-cutoff.md) 的每个子集上界。

把超过 $p$ 的值合并成同一个符号 $\perp$。作有限差分展开
$$
 f_J(x)=\sum_{S\subseteq[m]}g_S(x_S),\qquad
 g_S(x_S)=\sum_{U\subseteq S}(-1)^{|S|-|U|}f_J(x_U,\perp_{[m]\setminus U}).
$$
则 $|g_S|\le2^{|S|}\prod_{i\in S}\mathbf1_{\{x_i\le p\}}$。令 $N$ 为 $p$ 以下含端点的个数。删除所有 $|S|>K$ 项时，在 $N\le K$ 上无误差，在 $N>K$ 上实际函数和截断和之差至多 $2\cdot3^K\binom NK$，因为 $\binom Nj\le\binom NK\binom Kj$ 对 $j\le K$ 成立。故期望的损失至多 $2(3 e m v_0/K)^K$。

所有 $|S|\le K$ 项在 $\sum_{|I|\le K}D_I$ 中的积分已完整计入，因为只有 $I\subseteq S$ 才非零。对 $j=|S|>K,\ I\subseteq S,\ |I|\le K$，展开每项中测度的差，
$$
 |D_I(g_S)|\le 2^j\sum_{A\subseteq I}
 p^{j-|A|}\Pr(p_i\le p,\ i\in A) .
$$
固定 $j,|I|,|A|$，对均匀嵌套的 $S,I,A$ 取平均。$A$ 均匀遍历相应大小的全部子集。对 $1\le|A|\le K$，其联合概率的平均至多
$$
 \frac{m^{|A|}}{m(m-1)\cdots(m-|A|+1)}v_0^{|A|}
 \le 2v_0^{|A|} .
$$
这里 $K^2/m\to0$，空集的概率是 1。故对所有 $j>K$ 的总损失至多
$$
 2\sum_{j>K}\binom mj6^j v_0^j
 \le 2\sum_{j>K}(6 e m v_0/j)^j ,
$$
其中 $\sum_{I\subseteq S} 2^{|I|}=3^j$。两处误差都是 $O_a(\alpha^2 e^{-5P})$，因为 $8 e m v_0/K\le\alpha/2$。这个比较没有用到任何超过 $K$ 项的联合密度。

最后 $D_\emptyset(f_J)$ 是独立期望，按第 2 节把其替换成 $1-\alpha$，完整独立等式也可由 [340 第 1 节](340-flat-density.md) 得到。单点项为零，结合原系统的晚排名误差即得 (2)。
