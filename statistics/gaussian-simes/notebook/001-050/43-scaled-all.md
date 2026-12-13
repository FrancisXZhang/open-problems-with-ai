# 43　分位数比值受控时，弱相关比较扩展到所有水平

2026-12-13。证明草稿。只固定代表数 $n$。重点在总水平趋近 1 时保留 $1-\alpha$，也处理任意小质量导致分位数无界的情况。后续 [44](44-unscaled-all.md) 使用这里的定量界。需要复核。

## 1　结论与补足质量的差分

使用 [42](42-unscaled.md) 的模型与记号。设
$$
\delta=1-\alpha,\quad b_i=z_{t_i},\quad B_i=1+b_i,\quad
\epsilon=\max_{i\ne j}|\rho_{ij}|\max(B_i/B_j,B_j/B_i),\qquad
E=\sum_{i<j} t_i t_j\rho_{ij}^2\max(B_i^2,B_j^2).
$$
**命题。** 对每个固定 $n$ 存在 $c_n,e_n>0$，使得 $0<\alpha<1,\ \epsilon\le e_n$ 蕴含
$$
\alpha-F\ge c_n\delta E . \tag{1}
$$
只需考虑 $\epsilon\to0$ 的序列。若没有常数，取 $E>0,\epsilon\le1/k$ 且 $(\alpha-F)/(\delta E)<1/k$，再取子列使各个质量有极限。若 $\alpha\to0$，由 [35](35-weighted-weak.md) 得到矛盾，因为此时 $B_i/b_i$ 一致趋于 1。以下固定 $\alpha\ge\eta>0$，选取最大质量的下标 $h$，使 $t_h\ge\eta/n$。子列上的正常数可依赖 $\eta,n$。

对质量函数写
$$
\mathcal D f=\frac{f(t+\delta e_h)-f(t)}{\delta}.
$$
任一联合分布在总质量为 1 时都必拒绝。于是
$$
(\alpha-F)/\delta=\mathcal D F-1.
$$
特别地，对两个概率模型的比较只需计算 $\mathcal D$。若要比较的量是某个积分的带符号密度项且总积分为零，则其在补足点为零。此处改变的是最大的一个质量，不改变协方差矩阵，不对 $\delta$ 求导。

## 2　二元贡献的下界

令 $F^{ij}$ 为只保留 $i,j$ 间相关，其他项全部独立时的拒绝概率。设 $t_i\ge t_j$，记 $r=|\rho_{ij}|$。将二者都强制为零后，最大成功集的总质量记为 $V$。只将 $j$ 强制为零且删除 $i$，相应质量记 $U_j$。同理定义 $U_i$。由 [35 第 2 节](35-weighted-weak.md) 的分摊公式，给定其余 p 值后，二元贡献给出的亏量为
$$
\sum_{k=i,j}t_k\,[J(U_k,V)/U_k-J(V,V)/V]\ge0 ,
$$
$J(x,y)$ 为这对 p 值的联合分布函数。更确切地，$\alpha-F^{ij}$ 等于此式对其余 p 值的期望，因为独立项各自的无条件期望贡献等于自身质量。

若 $t_i$ 有正极限，要求所有其他 p 值都在 $(\alpha-t_i,\alpha]$。其概率 $t_i^{n-2}$ 有正下界。此时 $U_j=t_j,\ V=\alpha$。取 $a=z_\alpha$，有 $0<a\le z_\eta$ 且 $a\ge\delta$。设 $\sigma=\sqrt{1-r^2}$，$H(x)=P(|r x+\sigma W|\ge a)$，$W$ 为标准正态。因 $rB_j\to0$，对于 $a\le x\le z_{t_j/2}$，
$$
H'(x)=\frac r\sigma\phi((a-rx)/\sigma)[1-e^{-2arx/\sigma^2}]
\ \ge\ c\,\delta r^2 x .
$$
这里用到 $z_{t_j/2}^2\le b_j^2+2\log2$。而
$$
J(t_j,\alpha)/t_j-J(\alpha,\alpha)/\alpha
=\int_0^1 [H(z_{v t_j})-H(z_{v\alpha})]\,dv .
$$
在 $1/2\le v\le3/4$，两分位数的平方差至少 $c B_j^2$。若 $b_j$ 无界，因 $z_{v\alpha}\le z_{\eta/2}$ 即得。若有界，使用 $t_j\le\alpha/2$ 和紧性。只取这段积分及第 $j$ 项即可。

若 $t_i\to0$，则 $i,j$ 皆非 $h$。要求 $p_h>\alpha$ 且其他外部 p 值均大于 $\alpha-t_h$。概率至少为 $\delta(\eta/n)^{n-3}$，且此时 $U_i=t_i,U_j=t_j,V=t_i+t_j$。由 35 第 2 节的小水平二元界，此时的亏量至少为 $c t_i t_j r^2 B_j^2$。两种情形得到
$$
\alpha-F^{ij}\ \ge\ c\delta\, t_i t_j r^2 B_j^2. \tag{2}
$$

## 3　高阶项，先把最大的质量补足

对 $U\subseteq[n]$，以 $c_U$ 表示只保留 $U$ 内相关的 p 值密度，$c_\varnothing=1$。令
$$
d_U=\sum_{V\subseteq U}(-1)^{|U|-|V|}c_V.
$$
则 $c_{[n]}=\sum_U d_U$，单点项为零，双点项对拒绝概率的贡献是 $F^{ij}-\alpha$。$d_U$ 对其中任一坐标积分为零（$U$ 非空）。必须验证 $|U|\ge3$ 时 $f_U(t)=\int A_{[n]} d_U\,dp$ 满足
$$
|\mathcal D f_U|=o(E)
\tag{3}
$$
其中 $dp$ 是乘积均匀测度。因为 $f_U(t+\delta e_h)=0$，这正好给出所需的 $\delta$ 因子。

使用 [41 式 (4)](41-star.md) 的集合链，写 $A_{[n]}=\sum_T B_T$。这里 $B_T$ 为按子集容斥的指示量，标量 $B_i=1+b_i$ 始终使用单下标。若 $T$ 不含 $U$，积分为零。若 $T$ 不含 $h$，差分为零。对剩余 $T$，$B_T$ 在 $T$ 内任一质量为零时消失。故从 $v_h=t_h$ 积到 $t_h+\delta$，其余 $v_j$ 从零积到 $t_j$，每个质量恰好求一次导数，最后除以 $\delta$。沿用 41 第 4 节的换元 $p_j=x_j y_j$，$x_j$ 是链中首次包含 $j$ 的集合的总质量。每次求导产生的分母仍由 $x_l\ge x_j$（$v_j$ 作用于 $x_l$）抵消。所需上界为常数乘
$$
\max_{\sum k_l\le n}
\left|\prod_{l\in U}(p_l\partial_{p_l})^{k_l}d_U\right|
\quad\text{在 }p_l=x_l y_l\text{ 处}. \tag{4}
$$
记
$$
L=\sum_{l\in U}[\log^+(t_l/v_l)+\log(1/y_l)] .
$$
因 $x_l\ge v_l$，正态分位数不超过 $b_l+\sqrt{2L}$。$e^{L/2}$ 在上述盒上和所有 $y_j\in(0,1)$ 上积分，再除以 $\delta$，至多为 $C\prod_{j\in T}t_j$，因为 $t_h\ge\eta/n$。

## 4　用缩放参数同时处理无界和有界分位数

在 $U$ 内选 $i$ 使 $B_i$ 最小，记 $B_*$ 为第二大的 $B_l$，并列按重数。定义
$$
\Xi=\operatorname{diag}(B_l:l\in U),\qquad
\Theta=\Xi(R_U-I)\Xi,\qquad
K_i^2=\sum_{j\in U\setminus\{i\}}\rho_{ij}^2 B_j^2.
$$
即使将每一对非对角元分别乘任一 $[0,1]$ 系数，仍有 $|\Theta_{jl}|\le\epsilon\min(B_j^2,B_l^2)$，故 $\|\Theta\|\le C\epsilon B_*^2$，原相关矩阵始终正定且逆矩阵 $P$ 满足 $\|P\|\le2$。以下对这些参数盒作一致估计。

给定符号的 $z_l=\pm z_{p_l}$，记 $w=\Xi^{-1}z$，则 $\|w\|\le C(1+\sqrt L)$。相对独立的似然比为
$$
f=(\det R_U)^{-1/2}\exp(\tfrac12 z^\top(I-P)z),\qquad
\Xi(I-P)\Xi=\Theta-\Theta\Xi^{-1}P\Xi^{-1}\Theta.
$$
右端扣除的矩阵半正定。特别地
$$
z^\top(I-P)z\le z^\top(R_U-I)z\le C\epsilon(B_*^2+L).
$$
对最后一步，每一对中若 $B_j\le B_l$，用
$(B_j/B_l)(B_j+\sqrt{2L})(B_l+\sqrt{2L})\le(B_j+\sqrt{2L})^2$。

因此对 $\Theta$ 的非对角参数求至多三阶、对 $z$ 求至多 $n$ 阶的任意混合导数，$f$ 的导数都至多为
$$
C(1+B_*+\sqrt L)^N e^{C\epsilon(B_*^2+L)}. \tag{5}
$$
确实 $P$ 的任一固定阶参数导数均有界，因为 $R_U=I+\Xi^{-1}\Theta\Xi^{-1}$，$\|\Xi^{-1}\|\le1$。行列式因子及其导数也有界。指数写为 $w^\top(\Theta-\Theta\Xi^{-1}P\Xi^{-1}\Theta)w/2$，其导数只需 $\Theta,w$ 的多项式界。取符号平均得到密度。由 41 第 4 节的正态尾比导数界，可把 $z$ 导数换成 (4) 的对数坐标导数。$N$ 为只依赖 $n$ 的固定整数。

把所有涉及 $i$ 的相关同时乘 $\lambda\in[0,1]$。$d_U$ 在 $\lambda=0$ 为零，且因符号平均而为偶函数。沿这条线求二阶导再积分，方向的平方范数至多为 $C B_i^2 K_i^2$。故 (4) 至多为
$$
C K_i^2 (1+B_*+\sqrt L)^{N+2} e^{C\epsilon(B_*^2+L)}.
$$
若 $B_*\to\infty$，把多项式及指数吸收到 $C e^{B_*^2/8+L/2}$。按第 3 节积分后，对任意 $j\ne i$，$T\setminus\{i,j\}$ 至少含一项 $B_l\ge B_*$，故
$$
e^{B_*^2/8}\prod_{l\in T\setminus\{i,j\}}t_l\le e^{B_*^2/8}G(B_*-1)\to0.
$$
这就给出了 (3)。

若 $B_*$ 有界，需再节约一个小量。对于 $|U|\ge3$，在 $\Theta=0$，$d_U$ 的全部二阶参数偏导都为零。两次导同一条边时，系数只依赖这两个坐标，被 $U$ 中其余坐标的容斥消去。两条不同边时，有一个端点只出现一次，按该坐标变号后二阶系数取反，而密度不变。这也适用于 (4) 中的坐标导数。沿从零到当前参数的直线使用一次三阶导数界 (5)，多得因子 $\|\Theta\|\le C\epsilon B_*^2=o(1)$。所以 (4) 至多为 $o(1) K_i^2 e^{L/2}$。同样积分即得 (3)。

这些可积界也支持逐次在积分号下求导。先将其余质量的下端点取正，$h$ 的上端点可先从内部趋近，再由连续性和可积界取极限。结合 (2)、(3) 以及子集数固定，完成 (1)。

## 5　后续可复用的估计

不要求分位数比值条件，仅令 $\mu=\max|\rho_{ij}|\to0$，仍取 $t_h\ge\eta/n$。若 $h\in U$，令 $b=\max_{i\in U}b_i\to\infty$。则
$$
|\mathcal D E_R B_U|\le e^{o(b^2)}\prod_{i\in U}t_i,\qquad
|\mathcal D(E_R-E_{R'})B_U|
\le \|R_U-R'_U\| e^{o(b^2)}\prod_{i\in U}t_i . \tag{6}
$$
这里 $R'$ 的最大绝对非对角元也趋零。与 [42 式 (1)、(2)](42-unscaled.md) 相同，只需将其 $h$ 方向积分改为第 3 节的区间并除以 $\delta$。若 $h\notin U$，两种差分均为零。这里 $\mathcal D$ 只对括号内期望值作质量差分。
