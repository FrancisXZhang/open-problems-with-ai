# 270　弱相关时保留每个权重的有限阶系数

2026-12-13。证明草稿，待独立复核。接 [268](268-light-mass.md) 和 [269](269-window-integral.md)。本篇用 [35 第 4 节](../001-050/35-weighted-weak.md) 的链求导消除极不等重时的损失。与第 35 篇不同之处在于只固定展开阶数，整阵规模可随水平增长。

## 1　两项的余量

沿用 268 的 $w_i,p_i,B_T,L,\epsilon$，令 $t_i=\alpha w_i$，$a=G^{-1}(\alpha)$。记
$$
 P_{ij}=-\mathbb E B_{\{i,j\}},\quad
 D_2=\sum_{i<j}P_{ij},\quad T_2=\sum_{i<j}w_iw_j\rho_{ij}^2 .
$$
对充分小的 $\alpha$ 和 $|\rho_{ij}|\le\delta$（$\delta>0$ 可依赖 $L$）有
$$
 P_{ij}\ge c_L a^2 t_i t_j\rho_{ij}^2 . \tag{1}
$$
给出常数适用范围的核对。取 $t=t_i\ge s=t_j$，$T=t+s$，$z_u=G^{-1}(u)$，$b_0=z_T$，$r=|\rho_{ij}|$，$\sigma^2=1-r^2$，$H(x)=\Pr(|N(rx,\sigma^2)|\ge b_0)$。由两项的成功概率分解，
$$
 P_{ij}=\sum_{v\in\{t,s\}} v\int_0^1[H(z_{\ell v})-H(z_{\ell T})]\,d\ell .
$$
这里两项同重时也各算一次。确实，两项拒绝概率包括矩形 $p_i,p_j\le T$，以及 $p_i\le t,\ p_j>T$ 和 $p_j\le s,\ p_i>T$。上述公式来自分别对一个均匀边际积分。

$H$ 不减，取 $v=s,\ 3/4\le\ell\le1$。由 $s\ge\alpha^{1+L}$，两分位数都在 $[b_0,C_L a]$ 中，$C_L=2\sqrt{1+L}$ 最终足够。由风险率上界及 $T/s\ge2$，分位数之差至少为 $c_L/a$。当 $\delta\le1/(2+2C_L)$ 时，区间内 $r(b_0^2+x^2)\le b_0x$，因此
$$
 H'(x)=\frac r\sigma\phi((b_0-rx)/\sigma)
 (1-e^{-2b_0rx/\sigma^2})
 \ge c r\phi(b_0)b_0rx .
$$
这用 $\phi((b_0-rx)/\sigma)\ge\phi(b_0)e^{b_0rx/2}$ 和 $e^{y/2}(1-e^{-2y})\ge c y$。再用 $2\phi(b_0)\ge b_0 T$ 及 $x,b_0\ge a$ 即得 (1)。

## 2　高阶系数的带符号积分

固定 $3\le k<K$ 和 $|T|=k$。在前文的相关上界下，必要时再把 $\delta$ 减小到 $K\delta\le\epsilon/8$。证明
$$
 |\mathbb E B_T|\le C_K
 \left(\sum_{\{i,j\}\subseteq T}\rho_{ij}^2\right)
 \prod_{i\in T}t_i^{1-\epsilon}. \tag{2}
$$
先说明一个分布函数估计。用 $C_R(v)$ 表示这 $k$ 个 p 值同时满足 $p_i\le v_i$ 的概率。设 $D_i=v_i\partial_{v_i}$，$0<v_i\le\alpha$。对 $|\nu|\le k$ 有
$$
 \left|D^\nu\left(C_R(v)-\prod_i v_i\right)\right|
 \le C_K\left(\sum_{\{i,j\}\subseteq T}\rho_{ij}^2\right)\prod_i v_i^{1-\epsilon}. \tag{3}
$$
事实上，令 $E=R_T-I$，$Q=I+\lambda E$，$0\le\lambda\le1$。p 值联合密度是
$$
 (\det Q)^{-1/2}\exp\big(\tfrac12 x^\top(I-Q^{-1})x\big),
 \qquad x_i=\pm G^{-1}(p_i)
$$
在全部符号下的均值。关于 $\lambda$ 的一阶导数在零点作符号平均后为零，因 $\operatorname{tr} E=0$ 且对角线为零。取二阶导数，再对 $x$ 求至多 $k$ 次偏导，得到绝对值上界
$$
 C_K \|E\|_F^2(1+\|x\|)^{C_K}
 \exp((\epsilon/8)\|x\|^2).
$$
这里用 $\|I-Q^{-1}\|\le2K\delta$，以及逆矩阵的导数每阶含对应个数的 $E$。将 $p_i=v_i y_i$，在 $0<y_i<1$ 内积分时乘 $\prod_i v_i$。对 $v_i$ 作对数求导相当于对密度作 $p_i\partial_{p_i}$ 并对体积因子求导。由 269 第 2 节的 $r(y)$ 及其导数界，这些导数只需要上述 $x$ 导数。把多项式吸收进另一个 $\exp((\epsilon/8)\|x\|^2)$，再用 $G(|x_i|)\le e^{-x_i^2/2}$，上界可取
$$
 C_K\|E\|_F^2\prod_i v_i(v_i y_i)^{-\epsilon}.
$$
这是可积上界，也允许在正 $v_i$ 的紧区间内交换积分、求导。对 $\lambda$ 的二阶 Taylor 余项积分得到 (3)。

独立时 $\mathbb E I_S=\sum_{j\in S}t_j$，因为将 $p_j$ 强制为零时得到的最大成功质量（乘以 $\alpha$）只依赖其余项，记为 $Q_j$。原规则下分给 $j$ 的份额恰为 $t_j\mathbf1_{\{p_j\le Q_j\}}/Q_j$，其期望为 $t_j$。所以独立时 $\mathbb E B_T=0$。

临时令各质量为 $0<s_i\le t_i$。用 269 的链公式，再按 $B_T$ 的定义对可用集相消，只剩以 $T$ 为末项的链。每条链的期望扣去独立值正是 (3) 左边的函数本身，取 $v_i=s(C_i)$，其中 $C_i$ 是最先包含 $i$ 的集合。对每个 $s_j$ 求一次导数，每次选择 $j\in C_{i(j)}$ 的一个门槛求导。因为链嵌套，$v_{i(j)}\ge v_j$。普通偏导 $\partial_v^n=v^{-n}\prod_{l=0}^{n-1}(v\partial_v-l)$，故每项产生的负幂都可用
$$
 \prod_j v_{i(j)}^{-1}\le\prod_j v_j^{-1}
$$
控制。由 (3)，全部混合导数绝对值至多 $C_K\|E\|_F^2\prod_j s_j^{-\epsilon}$。在任一零质量面上 $B_T=0$，因为删去零质量项不影响是否成功，且 p 值几乎处处为正。先在正下端点的盒上作积分，再由可积界及连续性令下端点趋零，得到 (2)。

## 3　对所有位置求和

由 $t_i\ge\alpha^{1+L}$ 及 $\sum_i t_i=\alpha$，
$$
 \sum_{|T|=k}|\mathbb E B_T|
 \le C_K\alpha^{\,k-k(1+L)\epsilon} T_2 .
$$
确实，先把每个 $t_i^{-\epsilon}$ 以最小质量控制，再对每条固定边的其余 $k-2$ 个位置按质量乘积求和。因 $(1+L)\epsilon=e/8\le 1/64$，对所有 $k\ge3$ 右边指数大于 $2.9$。由 (1)，
$$
 \sum_{3\le |T|<K}|\mathbb E B_T|=o(D_2).
$$
$D_2=0$ 时这里各项都为零。注意这是**期望的绝对值**。若把绝对值放进积分，链求导的抵消就不再适用。
