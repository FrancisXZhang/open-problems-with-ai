# 35　固定直线数、任意复制比例，相关足够弱时的小水平比较

2026-12-13。独立证明草稿。目标是处理高维模型中少数主要直线的相关，尤其允许复制比例相差任意多个数量级。本文不需要 31 至 34 的结论。与 [01](01-dense.md) 不同，此处仅固定不同直线数。所有常数可依赖这个数。待独立复核。

## 1　陈述

固定 $n\ge2$。取 $t_i>0$，令 $\alpha=\sum_i t_i<1$，$b_i=z_{t_i}$，$a=z_\alpha$，其中 $G=2\bar\Phi$，$z=G^{-1}$。$Z$ 为中心高斯，各项方差 1，相关矩阵为 $R=(\rho_{ij})$，$p_i=G(|Z_i|)$。拒绝事件为存在非空集 $S$ 满足 $\max_{i\in S} p_i\le t(S)=\sum_{i\in S}t_i$，记概率为 $F$。

**命题。** 存在仅依赖 $n$ 的 $\varepsilon_n,\alpha_n>0$，使得只要 $\alpha\le\alpha_n$ 且
$$
\max_{b_i\le b_j,\ i\ne j}|\rho_{ij}|\, b_j/b_i\le\varepsilon_n,
\tag{1}
$$
就有
$$
\alpha-F\ \ge\ \tfrac12\sum_{i<j} P_{ij},\qquad
P_{ij}\ge c\,t_i t_j\rho_{ij}^2\max(b_i^2,b_j^2). \tag{2}
$$
这里 $c>0$ 是绝对常数，$P_{ij}$ 为只检验这两项时的亏量，即 $t_i+t_j$ 减去按原质量只用两项时的拒绝概率。等号 $F=\alpha$ 只在各项独立时发生。

证明可沿 $\alpha\to0$、(1) 左端 $\epsilon\to0$ 的任意序列进行。若没有上述常数，取两条件均上界 $1/k$ 且失败的反例即可矛盾。沿序列 $R$ 最终严格正定，以下 $O_n$ 常数及整数次幂可依赖 $n$，但不依赖任何质量比例。关键是不能把所有对数因子用 $\max b_i$ 粗略代替。

## 2　两项亏量和保留一对相关时的比较

设 $b_i\le b_j$，$r=|\rho_{ij}|$，$T=t_i+t_j$，$b=z_T$。记 $J(u,v)=P(p_i\le u,p_j\le v)$。直接分解有
$$
P_{ij}
=t_i[J(t_i,T)/t_i-J(T,T)/T]+
 t_j[J(t_j,T)/t_j-J(T,T)/T] .
$$
两个括号都非负，因为 $H(x)=P(|Z_i|\ge b\mid |Z_j|=x)$ 随 $x$ 不减，且联合分布对称。只取第二项。写 $\sigma=\sqrt{1-r^2}$，
$$
H'(x)=\frac r\sigma\phi((b-rx)/\sigma)
       [1-\exp(-2brx/\sigma^2)] .
$$
对于 $b\le x\le z_{3t_j/4}$，有 $rx=o(b)$，因 $b_i^2-b^2\le2\log2$，$z_{3t_j/4}^2-b_j^2\le2\log(4/3)$。于是
$$
\log\frac{\phi((b-rx)/\sigma)}{\phi(b)}
=\frac{2brx-r^2(b^2+x^2)}{2\sigma^2}\ge brx/2 .
$$
由 $e^{u/2}(1-e^{-2u})\ge c u$（$u\ge0$）和 $\phi(b)\ge bT/2$，得 $H'(x)\ge c t_i r^2 b_i^2 x$。第二个括号等于
$$
\int_0^1[H(z_{u t_j})-H(z_{uT})]du.
$$
在 $3/4\le u\le1$，两分位数的平方差至少为 $c\log(T/t_j)\ge c'(1+b_j^2-b_i^2)$，因为 $x\le 2\phi(x)/G(x)\le 2x$ 对 $x\ge1$ 成立，且 $T/t_j\ge2$。积分即得 (2) 第二式。

记 $F^{ij}$ 为只保留 $i,j$ 相关，其余全部独立时的全模型概率。则
$$
\alpha-F^{ij}\ge (1-\alpha)^{n-2} P_{ij}. \tag{3}
$$
确实，拒绝时给最大成功集的成员分配 $t_k/t(S)$，未拒绝时全为零。将 $k$ 的 p 值强制为零后的最大成功质量记 $R_k$，则该份额为 $t_k{\bf1}_{p_k\le R_k}/R_k$，证明见 [18 第 5 节](18-coarsening.md)。独立项贡献恰为 $t_k$。固定其余 $n-2$ 项的 p 值，记 $U$ 为强制 $i$ 为零且删去 $j$ 后的最大质量，$V$ 为同时强制两者为零后的最大质量。则 $U\le V$，且 $R_i=V$ 当 $p_j\le V$，否则为 $U$。于是 $i$ 的期望份额相对 $t_i$ 的亏量为
$$
t_i[J(U,V)/U-J(V,V)/V]\ge0.
$$
交换两项同理。所有外部 p 值大于 $\alpha$ 时，两者的亏量之和就是 $P_{ij}$。得到 (3)。

## 3　消除只依赖一对的项

对 $V\subseteq[n]$，令 $c_V$ 是只保留 $V$ 主子阵、其余取独立时 p 值相对独立均匀分布的密度。令
$$
d_U=\sum_{V\subseteq U}(-1)^{|U|-|V|} c_V .
$$
则 $\sum_U d_U=c_{[n]}$，空集项为 1，单点项为零。$d_U$ 只依赖 $U$ 内变量，对其中每一项积分为零，这是相应高斯边际一致性的结果。两点项的拒绝概率积分恰为 $F^{ij}-\alpha$。下证对 $|U|\ge3$ 有
$$
\left|\int {\bf1}_{\rm reject} d_U\,dp\right|
\le o(1)\sum_{\{i,j\}\subseteq U}t_i t_j\rho_{ij}^2\max(b_i^2,b_j^2). \tag{4}
$$
这里和下文 $dp$ 表示均匀乘积测度。若右边的和为零，左边也为零。

对每个非空集 $T$，令 $A_T$ 为只用 $T$ 里的项作检验的拒绝指示，权重沿用原值。$A_\varnothing=0$，记
$$
B_T=\sum_{S\subseteq T}(-1)^{|T|-|S|} A_S.
$$
逐项相加得 $A_{[n]}=\sum_T B_T$。若 $U\not\subseteq T$，$\int B_T d_U\,dp=0$。若某个 $t_j=0$，$j\in T$，则 $B_T=0$ 几乎处处，因为零质量项不影响任何子检验结果。

利用 [30 式 (1)](30-curvature.md) 的成功集合链恒等式，也有
$$
B_T=\sum_{\varnothing\ne S_1\subsetneq\cdots\subsetneq S_k=T}
(-1)^{k-1}\prod_{r=1}^k{\bf1}_{\max_{l\in S_r}p_l\le t(S_r)} . \tag{5}
$$
理由是成功集合的并仍成功，所以所有非空成功链按是否以最大集合结束配对后只剩单项最大集合。对子检验再作容斥，只剩末项为 $T$ 的链。

## 4　每个质量求导一次时的乘积抵消

固定 $U\subseteq T$，$|U|\ge3$。在 $0<s_i\le t_i$，$i\in T$ 的参数盒子中，临时以 $s_i$ 代替 $t_i$，$d_U$ 保持不变。考察 $\Psi(s)=\int B_T(s)d_U\,dp$。对于 (5) 中任一条链，记 $C_i$ 为首次出现 $i$ 的集合，$x_i=\sum_{j\in C_i}s_j$。该链事件等价于 $p_i\le x_i$，$i\in T$。对 $p_i=x_i y_i$ 换元，链积分变成
$$
\int_{(0,1)^T}\left(\prod_{i\in T}x_i\right)d_U((x_i y_i)_{i\in U})\,dy . \tag{6}
$$

对每个 $s_j$ 各求一次导数。每次选一个 $x_i$ 求导，必有 $j\in C_i$，于是 **$C_j\subseteq C_i$，$x_j\le x_i$**。把该次导数写为 $x_i^{-1}(x_i\partial_{x_i})$，后续也可对已产生的负幂求导。最终任一项都是常数乘以
$$
\frac{\prod_{j\in T}x_j}{\prod_{j\in T} x_{i(j)}}\,
\left(\prod_{l\in U}(p_l\partial_{p_l})^{k_l}\right)d_U,
\qquad \sum_l k_l\le n.
$$
其中 $i(j)$ 是第 $j$ 个质量的导数选取的下标。**左侧的比值至多 1**，即使所有质量相差很多个数量级。由此
$$
|\partial_T\Psi(s)|\le C_n
\sum_{\rm chains}\int_{(0,1)^T}
\max_{\sum k_l\le n}\left|
\prod_{l\in U}(p_l\partial_{p_l})^{k_l}d_U
\right|_{p_l=x_l y_l}\,dy . \tag{7}
$$
这里 $\partial_T=\prod_{j\in T}\partial_{s_j}$。求导与积分的交换将在下一节用同一个上界说明。

## 5　控制高斯密度，单独保留最小质量的分位数

在 $U$ 中取 $i$ 使 $b_i$ 最小，取 $m$ 使 $b_m$ 最大，并令 $B_*=\max_{l\in U\setminus\{m\}} b_l$。并列时任选不同的 $i,m$。设
$$
L_l=\log(t_l/s_l)+\log(1/y_l),\qquad L=\sum_{l\in U} L_l .
$$
由 $p_l\ge s_l y_l$ 及正态风险率下界，$Z_l^*=z_{p_l}$ 满足
$$
a\le Z_l^*\le \sqrt{b_l^2+2L_l}\le b_l+\sqrt{2L_l}.
$$
以下要证明，对于 (7) 中出现的每个导数，有
$$
\left|\prod_{l\in U}(p_l\partial_{p_l})^{k_l}d_U\right|
\le C_n (1+B_*+\sqrt L)^{K_n}\,
\exp\{C_n\epsilon(B_*^2+L)\}
\sum_{j\in U\setminus\{i\}}\rho_{ij}^2 b_j^2 . \tag{8}
$$
$K_n$ 是固定整数。特别是 $b_m$ 不会额外进入多项式或指数。允许 $b_m$ 比所有其他分位数大任意倍。

### 5.1　密度的矩阵估计

将 $d_U$ 中保留 $i$ 与去掉 $i$ 的项配对。对每个 $V\subseteq U\setminus\{i\}$，从 $c_V$ 到 $c_{V\cup\{i\}}$，把 $i$ 与 $V$ 的相关由零线性变到目标值，参数 $\lambda\in[0,1]$。密度是 $\lambda$ 的偶函数，因 $Z_i$ 可变号，故只需要界二阶导数。在 $U$ 上记这条路径的矩阵为 $A=I+E$，$P=A^{-1}$，$\dot A=e_i v^\top+v e_i^\top$，其中 $v_j=\rho_{ij}{\bf1}_{j\in V}$，$v_i=0$。有
$$
|E_{jk}|\le \epsilon\,\min(b_j/b_k,b_k/b_j)\quad(j\ne k),\qquad E_{jj}=0.
$$
这些界沿任意路径相乘时，比值因子至多为首尾的较小比值。因此 Neumann 级数给出
$$
|(P-I)_{jk}|\le C_n\epsilon\,\min(b_j/b_k,b_k/b_j).
$$
对 $m,m$ 项还可用
$$
|(P-I)_{mm}|\le C_n\epsilon^2(B_*/b_m)^2,
$$
因为长度至少为二的闭路径在离开和回到 $m$ 时各给出一个 $B_*/b_m$，一阶对角为零。

对所有符号取 $z_l=\pm Z_l^*$。p 值密度是以下似然比对 $2^{|U|}$ 个符号的平均，
$$
f(z)=(\det A)^{-1/2}\exp\big[\tfrac12 z^\top(I-P)z\big].
$$
用上面的界分开 $m,m$、恰一个 $m$ 以及其他项，即得
$$
|f|\le C_n e^{C_n\epsilon(B_*^2+L)},\qquad
\|(I-P)z\|\le C_n\epsilon(B_*+\sqrt L),\qquad
|(Pz)_l|\le C_n b_l(1+\sqrt L).
$$
例如有一个 $m$ 时，$|z_m|(b_l/b_m)\le b_l+\sqrt{2L_m}$，故不需用 $b_m$ 吸收其余项。最后一式对每个 $l$ 分别使用比值界。

### 5.2　相关二阶导数

写 $\ell=\log f$，$M=\dot A$，则
$$
\partial_\lambda\ell=-\tfrac12\operatorname{tr}(PM)+\tfrac12 z^\top P M P z,\qquad
\partial_\lambda^2\ell=\tfrac12\operatorname{tr}(PMPM)- z^\top P M P M P z .
$$
记 $H^2=\sum_{j\ne i,\ j\in U}\rho_{ij}^2 b_j^2$。有 $\|v\|\le H$、
$|v^\top Pz|\le C_n H(1+\sqrt L)$，而 $|(Pz)_i|\le C_n B_*(1+\sqrt L)$。因而 $\partial_\lambda\ell$ 至多是 $H$ 乘以 $1+B_*+\sqrt L$ 的固定次幂与常数。二阶导数有同样的界，只需把 $H$ 换成 $H^2$，二次型可由 $C_n\|MPz\|^2$ 控制。对 $z$ 再作至多 $n$ 次偏导仍有各自的界，因为线性因子求导只换成有界系数，含 $v$ 的因子保留一个 $H$。

用 $\partial_\lambda^2 f=f[(\partial_\lambda\ell)^2+\partial_\lambda^2\ell]$，而 $f$ 的 $z$ 导数只引入 $(I-P)z$ 和 $I-P$ 的多项式，便得到 (8) 的普通坐标导数版本。由
$$
p_l\partial_{p_l}=-\frac{G(Z_l^*)}{2\phi(Z_l^*)}\partial_{Z_l^*},
\qquad \frac{G(t)}{2\phi(t)}=\int_0^\infty e^{-t u-u^2/2}\,du
$$
及该系数的各固定阶导数在 $t\ge0$ 上有界，(8) 得证。这里先对符号平均，再对 $\lambda$ 作二阶积分余项，因而消掉了一阶项。对 $s$ 的任意内点小邻域，(8) 关于 $y$ 可积，足以逐次在积分号下求导。低阶求导时 (7) 之前的乘积比值也至多为 1，因为未配对的 $x_j\le1$。

## 6　积分回去

任取足够小的固定 $\gamma>0$，例如 $1/8$。沿序列最终有
$$
C_n (1+B_*+\sqrt L)^{K_n}\exp\{C_n\epsilon(B_*^2+L)\}
\le C'_n \exp\{\gamma B_*^2+ L/2\}.
$$
注意 $e^{L/2}=\prod_{l\in U}(t_l/s_l)^{1/2}y_l^{-1/2}$，对 $s_l$ 的积分仅给出 $2t_l$。由 (7)、(8) 及 $\Psi$ 在任意 $s_l=0$ 的面上为零，得
$$
|\Psi(t)|\le C_n \left(\prod_{l\in T} t_l\right)e^{B_*^2/8}
\sum_{j\in U\setminus\{i\}}\rho_{ij}^2 b_j^2 .
$$
严格地说，先对正下端点的小盒子多次用微积分基本定理，再让下端点趋零。$\Psi$ 的连续性由门槛事件的边界零测和可积密度的支配收敛得到，上述混合偏导界在整盒上可积。

对和中的任意 $j$，$T\setminus\{i,j\}$ 必含至少一个 $b_l\ge B_*$，因为去掉的 $i$ 是最小分位数，且 $|U|\ge3$。于是
$$
e^{B_*^2/8}\prod_{l\in T\setminus\{i,j\}}t_l\le e^{B_*^2/8}G(B_*)\to0 .
$$
这就得到 (4)。总的子集数和链数都只依赖固定的 $n$。合并 (3)、(4) 与二元下界得到 (2)。

**限制。** 该证明容许质量比例任意，但对相关的要求也使用了质量比例。当 $b_j/b_i$ 极大时，只要求无尺度的 $|\rho_{ij}|$ 趋于零还不能直接套用。没有从这里得到对所有 $n$ 共用的常数。
