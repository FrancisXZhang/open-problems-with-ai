# 407　时间一致的截断与同组二阶矩

2026-12-14。局部解析证明草稿，待独立复核。采用 [406](406-block-transition.md) 的全部条件和记号。写 $G(x)=2\bar\Phi(x)$，$z(t)=G^{-1}(e^{-t})$，$\omega=20\log T$，$V=T-\omega$。

## 1　删掉哪些组

对需截断的组取 $b_g^\pm=z(L_g\pm\omega)$，$B_g=\{|X_g|\le b_g^-\}$。未截断的组取 $B_g$ 为全空间，所有涉及 $b_g^\pm$ 的比较仅用于需截断的组。令
$$
 K=\bigcap_g\{|X_g|< b_g^+\},\qquad
 H_t=\frac{e^t}m\sum_i\mathbf1_{\{|Z_i|\ge z(t)\}},\qquad
 D_t=\frac1m\sum_i D_i(t),\quad
 D_i(t)=e^t\mathbf1_{\{|Z_i|\ge z(t)\}}\mathbf1_{B_{g(i)}} .
$$
$K$ 的交仅取需截断的组，空交为全空间。则
$$
 \boxed{\quad \Pr(K^c)\le e^{-\omega},\qquad
 \sup_{t\ge0}(H_t-D_t)\longrightarrow0\quad\text{依概率} .\quad}\tag{1}
$$
此处不能把依概率收敛改成全空间上的平均收敛。

**证明。** 第一式是并集界，用 $\sum_g e^{-L_g}=1$。记 $B_g^*=\{b_g^-<|X_g|\le b_g^+\}$。在 $K$ 上只需估计这些窄带中的组。定义
$$
 M_g=\sup_{y\ge0}\frac{\#\{i\in g:|E_i|\ge y\}}{n_g G(y)}.
$$
由 [306 式 (4)](../305-309/306-smoothed-maximal.md)，$\Pr(M_g>u)\le\min(1,e/u)$，且 $M_g$ 独立于 $X_g$。对给定 $X_g=x$，若第 $i$ 项越过 $z=z(t)$，则 $|E_i|\ge y_i=(z-a_i|x|)_+/s_i$。取全组最小的 $y_i$，该组对 $H_t$ 的贡献至多为
$$
 \beta_g M_g\max_{i\in g}\frac{G(y_i)}{G(z)}
 \le C'\beta_g M_g\,e^{x^2/2}/\sigma_g .
$$
确实分子至多为 $2\Pr(|a_i x+s_i N|\ge z)$，$N$ 为标准正态。条件正态密度除以标准正态密度至多 $s_i^{-1}e^{x^2/2}$，由配方得。

有 $\sum_g\Pr(B_g^*)\le e^\omega$。故存在 $B_g^*$ 且 $M_g>e^{2\omega}$ 的概率至多 $e^{1-\omega}$。对剩余项，将 $M_g$ 截在 $e^{2\omega}$ 处后期望至多 $C'(1+\omega)$。又
$$
 \mathbb E[\mathbf1_{B_g^*}e^{X_g^2/2}]
 =\sqrt{2/\pi}(b_g^+-b_g^-)\le C'\omega/\sqrt{L_g}.
$$
最后一步用 $z'(u)\le1/z(u)$ 及大 $u$ 时 $u\le z(u)^2\le2u$。因此截后总贡献的上界期望至多
$C'(1+\omega)^2\max_g(\sigma_g\sqrt{L_g})^{-1}=o(1)$，得到 (1)。

## 2　均值曲线

记
$$
 p_i(t)=\mathbb E D_i(t)=\Pr(B_{g(i)}\mid |Z_i|\ge z(t)),\qquad p(t)=m^{-1}\sum_i p_i(t).
$$
这里 $p_i(t)$ 表示条件概率，区别于没有自变量的检验 p 值。各 $p_i(t)$ 非增，因为给定 $|Z_i|=x$ 时，$|X_g|$ 与 $|a_i x+s_i N|$ 同分布，随 $x\ge0$ 随机增大。对 $|t-T|\le2\omega$，一致有
$$
 p_i(t)=\Phi\left(\frac{\sqrt{2L_g}-\sqrt{2q_g T}}{\sigma_g}\right)+o(1),
 \qquad \mathbb E[\mathbf1_K H_t]\le\theta+o(1).
 \tag{2}
$$
第一式在截断组换用 $b_g^+$ 时也成立，故给出第二式。使用 $|Z_i|\mid |Z_i|\ge z(t)$ 与 $z(t+U)$ 同分布，其中 $U$ 为均值 1 的指数变量。由 Mills 界，$z(r)=\sqrt{2r}+O(\log(2+r)/\sqrt r)$ 对 $r\ge1$ 成立，且 $\mathbb E(z(t+U)-z(t))\le1/z(t)$。因此把 $b_g^\pm$ 换成 $\sqrt{2L_g}$，$a_i z(t+U)$ 换成 $\sqrt{2q_g T}$，在除以 $s_i$ 后平均误差至多 $C'(1+\omega)/(\sigma_g\sqrt{L_g})$，这里用了 406 式 (4)。把分母 $s_i$ 换成 $\sigma_g$ 使分布函数改变 $O(1/T)$，用 $\sup_x|x|\phi(x)<\infty$ 即得。负侧端点的正态分布函数一致趋零。其余组用 406 式 (6)。

## 3　同组不同下标的贡献

对任意固定 $A>0$，
$$
 \sup_{0\le t\le T+A}\frac1{m^2}
 \sum_{g(i)=g(j),\,i\ne j}\mathbb E[D_i(t)D_j(t)]
 =O_A(T^{-16}).\tag{3}
$$
对未截断组，由 [332 式 (3)](../331-339/332-smoothed-count.md) 及 $f(r)=2r/(1+r)$，每组贡献不超过
$C_A\beta_g(1+T)\exp(-L_g+T f(r_g))$，其中 $r_g$ 是组内最大非对角绝对相关，单项组不用计入。若 $q_g T<L_g/4$，则 $T f(r_g)\le L_g/2+O(1)$。若 $n_g<T$，则 $1-f(r_g)\ge \sigma_g^2/4$ 对大 $T$ 成立，故指数至多 $\log T-T\sigma_g^2/4$。两者都比任何固定负幂所需的指数更小。

在需截断组给定 $X_g=x$。令 $k_i(x)=e^t\Pr(|a_ix+s_i N|\ge z(t))$。条件双项概率乘 $e^{2t}$ 至多
$$
 C_A(1+T)(1+k_i(x)k_j(x)).\tag{4}
$$
事实上用第 1 节的 $y_i,y_j$ 和 $r=|\mathbb E E_i E_j|\le C'/T$。由二维密度的协方差最大特征值为 $1+r$，积分给联合概率上界 $C'\exp(-(y_i^2+y_j^2)/(2(1+r)))$。若 $y_i^2+y_j^2>8(T+A)$，乘 $e^{2t}$ 后仍有界。否则指数可换成 $-(y_i^2+y_j^2)/2$ 并乘固定常数。用单侧概率界 $\bar\Phi(y_i)\le e^{-t} k_i(x)$ 和 Mills 界 $e^{-y_i^2/2}\le C'(1+y_i)\bar\Phi(y_i)$，即得 (4)。

在 $B_g$ 上，$k_i(x)\le C'e^{L_g-\omega}/\sigma_g$，而 $\mathbb E k_j(X_g)=1$。将 (4) 积分再乘 $\beta_g^2$，对所有组求和，得上界 $C_A(1+T)\sum_g\beta_g(\beta_g+e^{-\omega}/\sigma_g)$，由 $1/\sigma_g\le\sqrt{T}$ 和 $\min_g L_g\gg(\log T)^4$ 得出 (3)。在 $[0,V]$ 上连对角也可计入，因为对角的贡献至多 $e^V/m=T^{-20}$。
