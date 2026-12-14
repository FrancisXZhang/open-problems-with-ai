# 378　控制条件过线概率在短区间内的上升

2026-12-13。局部证明草稿，待独立复核。沿用 [377](377-free-horizon.md) 的记号。这里直到 $L=t_l$，主要使用 $M_L=\mathcal A(96L)$。目标是排除大量条件概率各自在一个很短的区间中从很小直接升到接近 1 的情况。每个下标可能对应不同区间。

## 1　任意部分和的导数

取确定的下标集 $I$，$\beta=\sum_{i\in I}w_i,\ B_I(s)=\sum_{i\in I}w_i B_i(s)$。对 $U\le s\le L$，
$$
 \boxed{\quad
 \|B_I(s)\|_2+L\|\partial_s B_I(s)\|_2\le C M_L^{1/8}\beta^{3/4}.
 \quad}\tag{1}
$$
先对每个 $i,j$ 证明
$$
 \mathbb E B_i(s)B_j(s)+L^2\left|\mathbb E B_i'(s)B_j'(s)\right|
 \le C e^{24L r_{ij}}.\tag{2}
$$
若 $r=r_{ij}>1/8$，由定义直接有 $|B_i|\le e^s,\ |B_i'|\le e^s(1+2\phi(0)z'(s)/\sigma)$。由 $z'(s)\le1/z(s)$ 和 $\sigma^{-2}\le T^{59/100}\le L$，左边至多 $C(1+L^3)e^{2L}\le Ce^{3L}$。这一界同样适用于 $i=j$。

其余令 $q=b^2r\le1/8$。计算 $\mathbb E B_i(s_1)B_j(s_2)$ 时，两份额外噪声独立。取独立单位指数变量 $u,v$，记 $x=z(s_1+u),\ y=z(s_2+v)$。将二元正态密度除以独立密度，再平均独立均匀符号，即得该期望等于以下函数的期望，
$$
 D(x,y)=(1-q^2)^{-1/2}e^{-a(x^2+y^2)}\cosh(cxy),\quad
 a=\frac{q^2}{2(1-q^2)},\quad c=\frac q{1-q^2}.
$$
这里 $u,v$ 来自标准正态绝对值条件于过线后的对数尾概率增量。对两个位置各微分一次，除去公因子 $(1-q^2)^{-1/2}e^{-a(x^2+y^2)}$ 后，
$$
 D_{xy}\ \text{的剩余部分为}\quad
 (4a^2+c^2)xy\cosh(cxy)
 +\{c-2ac(x^2+y^2)\}\sinh(cxy).
$$
因 $0\le\sinh z\le z e^z$ 对 $z\ge0$ 成立，$a\le q^2,\ c\le2q$，有
$$
 |D_{xy}|\le C q^2xy\,e^{2qxy}.
$$
此处多项式因子 $(1+a(x^2+y^2))$ 由负指数吸收。乘 $z'(s_1+u)z'(s_2+v)\le1/(xy)$，由 $x^2+y^2\le4L+2u+2v$ 得
$$
 |\mathbb E B_i'(s)B_j'(s)|\le C q^2 e^{4qL},\qquad
 \mathbb E B_i(s)B_j(s)\le C e^{4qL}.
$$
允许在积分下求导，因为 $2q\le1/4$，阈值的有界邻域上，一阶及混合导数均有指数可积包络。直接从 $B_i$ 求导也有上面大相关情形的逐点界。由于 $(1+(qL)^2)e^{4qL}\le C e^{24rL}$，得到 (2)。

对 (2) 乘 $w_iw_j$ 并在 $I\times I$ 上求和，Hölder 不等式给上界 $C M_L^{1/4}(\beta^2)^{3/4}$，再开方即 (1)。符号平均保留的 $q^2$ 使该界在 $s$ 远小于 $L$ 时仍适用。

## 2　把网格分块

令
$$
 \delta=c_0\gamma^{12} M_L^{-3/2}
$$
其中 $0<c_0\le1/8$ 是稍后固定的绝对常数。由 377 式 (1)，$\delta\ge c_0 T^{-21/100}$。将 $[U,L]$ 的网格分成 $\lceil1/\delta\rceil$ 个连续块，网格小段数尽量等分，相邻块共享端点。因为 $U=o(L)$ 且网格间距至多 $\epsilon=o(\delta L)$，每块长度在 $[\delta L/4,2\delta L]$ 内。

对一块 $[s,t]=[t_j,t_k]$ 写 $p=\Pr(E_k\setminus E_j)$。有
$$
 p\le C M_L^{1/4}\gamma^{-2}\sqrt\delta .\tag{3}
$$
令 $\rho=\gamma\sqrt\delta/32$。若块内新过线，则 $C(s)\in[h_0(1-\rho),h_0)$，或 $B$ 在块内偏离 $B(s)$ 至少 $\rho h_0/2$，或某个该块网格点 $C-B\ge\rho h_0/2$。最后两项的概率合计由 (1) 与 377 式 (2) 至多为
$$
 C M_L^{1/4}\delta^2/\rho^2+2e_*/(\rho h_0).
$$
这里用 $\|\sup_{s\le v\le t}|B(v)-B(s)|\|_2\le\int_s^t\|B'(v)\|_2\,dv$。

对第一项，令 $P(u)=\Pr(C(s)<u)$。因 $C(s)$ 关于高斯向量凸，严格上图集是凸集，由 377 所引边际定理，$P$ 对数凹。记 $w=h_0(1-\gamma/4)$。由 $\mathbb E C(s)\le1+e_*$ 及 $w\ge1+\gamma/3$，有 $P(w)\ge c\gamma$。在 $w$ 和 $h_0$ 之间插值给
$$
 P(h_0)-P(h_0(1-\rho))
 \le (4\rho/\gamma)\log(1/(c\gamma))\le C\rho/\gamma^2 .
$$
事实上先比较两者的对数，概率不超过 1。代入 $\rho$ 即得 (3)，没有对各时刻的过线假定独立。

## 3　少数会跳过中间区间的下标

定义
$$
 a_{ij}(t)=\Pr(E_j\mid |X_i|\ge z(t)),\qquad d_i(j)=a_{ij}(t_j).
$$
固定 $j$ 时 $a_{ij}$ 随 $t$ 不减，见 377 第 4 节。由于 $E_j$ 递增，$d_i(j)$ 也不减。对上面的块取 $I=\{i:d_i(k)-d_i(j)>\gamma/32\}$。这是由分布确定的集合。记其权重为 $\beta$。因为 $\sum_{i\in I}w_i a_{ij}(s)=\mathbb E[\mathbf1_{E_j}B_I(s)]$，
$$
 \begin{aligned}
 (\gamma/32)\beta
 &\le\mathbb E[\mathbf1_{E_k}(B_I(t)-B_I(s))]
       +\mathbb E[\mathbf1_{E_k\setminus E_j}B_I(s)]\\
 &\le C M_L^{1/8}\beta^{3/4}(\delta+\sqrt p).
 \end{aligned}
$$
所以 $\beta\le C M_L^{1/2}\gamma^{-4}(\delta^4+p^2)$。各块中新增的事件不交，故 $\sum p^2\le\max p$。对所有块求和得到
$$
 \sum_{\rm blocks}\beta
 \le C M_L^{1/2}\gamma^{-4}(\delta^3+\max p)
 \le C M_L^{3/4}\gamma^{-6}\sqrt\delta=C\sqrt{c_0}.
$$
固定足够小的 $c_0$，使右侧小于 $1/8$。常数不依赖 $c_0$，其中对超多项式小量的吸收只改变 $T$ 的起点。于是除去总权重至多 $1/8$ 的下标，每个下标在每块上的升幅都不超过 $\gamma/32$。
