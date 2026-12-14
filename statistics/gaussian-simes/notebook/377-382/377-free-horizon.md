# 377　把计数比较的终点与检验数分开

2026-12-13。局部解析证明草稿，待独立复核。这里允许秩远小于检验数，允许任意相关符号。主结论见 [380](380-quadratic-tail.md)、[381](381-rank-range.md)，一个可以另算极限的例子见 [382](382-cube-limit.md)。一般猜想尚未解决。

## 1　设置

令 $Y$ 为有限维标准高斯，$a_i$ 为单位向量，$Z_i=\langle a_i,Y\rangle$，$r_{ij}=|\langle a_i,a_j\rangle|$，权重 $w_i>0$ 的和为 1。令
$$
 G(x)=2\bar\Phi(x),\quad z(t)=G^{-1}(e^{-t}),\quad p_i=G(|Z_i|),\quad
 H(t)=e^t\sum_i w_i\mathbf1_{\{p_i\le e^{-t}\}},\quad
 F(\alpha)=\Pr(\exists t\ge0:H(t)\ge h),\qquad h=1/\alpha>1 .
$$
等权时这恰是双侧高斯 Simes 拒绝概率。权重不等时等价于存在非空子集，其所有 p 值都不超过 $\alpha$ 乘子集总权重。定义
$$
 \mathcal A(x)=\sum_{i,j}w_iw_j e^{x r_{ij}},\qquad M_R=\mathcal A(96R)\quad(R>0).
$$
**包括对角。** 终点 $T$ 是可以另选的实数，并不规定为 $\log m$。本组先假设
$$
 M_T\le T^{1/10},\qquad
 \epsilon=T^{-1/200},\quad \gamma=\min(1,h-1)\ge4096\epsilon .\tag{1}
$$
均取 $T$ 充分大。以下 $C,c$ 在不同位置可以是不同的绝对正常数。

## 2　有限网格

置 $U=T^{3/5},\ \lambda=T^{-59/100},\ b=1-\lambda,\ \sigma^2=1-b^2$。另选 $T^{4/5}\le L\le T$。在 $[0,U],[U,L],[L,T]$ 分别取等距网格，使间距不超过 $\epsilon$，段数为区间长度除以 $\epsilon$ 后向上取整，空段略去。含各端点。将后两段网格并为 $U=t_0<\cdots<t_n=T$，其中 $t_l=L$。

令 $N_i$ 为独立标准正态，独立于 $Y$，$X_i=bZ_i+\sigma N_i$。定义
$$
 B_i(t)=e^t\Pr(|X_i|\ge z(t)\mid Y),\qquad B(t)=\sum_i w_i B_i(t).
$$
$H(t),B(t)$ 的期望均为 1。设 $P(u)$ 在 $u\le0$ 时等于 $\Phi(u)$，在正半轴等于 $1/2+\phi(0)u$。令
$$
 C(t)=e^t\sum_i w_i
 \left[P((bZ_i-z(t))/\sigma)+P((-bZ_i-z(t))/\sigma)\right]\ge B(t).
$$
$C(t)$ 是 $Y$ 的非负偶凸函数。由 [333 第 2 节](../331-339/333-window-bound.md) 的单项积分，
$$
 e_*=\sum_{j=0}^n\mathbb E[C(t_j)-B(t_j)]
 \le C(1+n)e^{-cT^{1/100}} .\tag{2}
$$
确实 $\sigma^2 z(U)^2\ge\lambda U$，单项超出的均值至多为 $\phi(0)(\sigma z)^{-3}\exp(-\sigma^2z^2/(2b^2))$。以后称 (2) 右侧为超多项式小，意为小于 $T$ 的任意固定负幂。

## 3　原始计数的近似

[332 第 2、3 节](../331-339/332-smoothed-count.md) 的核估计给
$$
 \sup_{0\le t\le U}\operatorname{Var}H(t)=O(T^{-7/10}),\qquad
 \sup_{U\le t\le T}\mathbb E|H(t)-B(t)|^2=O(T^{-27/25}).\tag{3}
$$
逐处检查与 332 的变化。每项二元核都乘 $w_iw_j$。在 $r=r_{ij}\le1/2$ 上，由该篇式 (4)，两种误差的核分别至多为
$$
 C(1+t)^2r^2e^{2tr},\qquad C\lambda^2(1+t)^2r^2e^{2tr}.
$$
第二个估计对对数乘数作两次差分。因为 $r^2 e^{2tr}\le C T^{-2}e^{96Tr}$，平均后两段分别为 $O(T^{6/5-2+1/10})$ 和 $O(T^{-118/100+1/10})$。其余有序对的总权重至多 $e^{-48T}M_T$，每个核粗略用 $4 e^{2T}$ 即可。这也涵盖对角和重复检验。

分别在两段网格上要求 $|H-1|\le h\epsilon$ 及 $|H-B|\le h\epsilon$。由 Chebyshev 及并集界，失败概率为
$$
 O\left(h^{-2}\epsilon^{-3}(U T^{-7/10}+T T^{-27/25})\right)
 =O(h^{-2}T^{-1/20}) .
$$
令 $h_0=(1-4\epsilon)h$，$E_j=\{\max_{0\le k\le j} C(t_k)\ge h_0\}$，$\mu_j=\Pr(E_j)$。若 $s$ 是 $t$ 左边最近的网格点（允许相等），则 $H(t)\le e^\epsilon H(s)$。因此在成功近似时，前段不会过线，后段过线会使 $C(s)\ge h_0$。对于每个 $0\le j\le n$，
$$
 \Pr(\exists t\in[0,t_j]:H(t)\ge h)\le \mu_j+O(h^{-2}T^{-1/20}).\tag{4}
$$

## 4　保留停止比较中的减项

$K_j=E_j^c$ 是中心对称开凸集。以下使用 [Prékopa 边际定理，Saumard 与 Wellner 综述定理 3.3](https://arxiv.org/pdf/1404.5886#page=13)。对数凹函数在部分坐标上积分后仍对数凹。给定 $X_i=x$，$Y$ 的分布是固定高斯分布平移 $bxa_i$。因此 $\Pr(K_j\mid X_i=x)$ 偶且对数凹，在 $x\ge0$ 上不增。对 $|X_i|\ge z(t)$ 取尾平均可知 $\mathbb E[\mathbf1_{K_j}B(t)]$ 随 $t$ 不增。记
$$
 g_j(t)=\mathbb E[\mathbf1_{E_j}B(t)],\qquad
 J_j=\sum_{k<j}\{g_k(t_{k+1})-g_k(t_k)\}\ge0 .
$$
每个新增事件 $E_k\setminus E_{k-1}$ 上有 $B(t_k)\ge h_0-(C(t_k)-B(t_k))$，取 $E_{-1}=\varnothing$。对已发生的事件保留得分增量，逐项相加得
$$
 1\ge g_j(t_j)\ge h_0\mu_j+J_j-e_*,
 \qquad \mu_j\le1-2\gamma/5 .\tag{5}
$$
最后一项由 $h\ge1+\gamma,\ (1+\gamma)^{-1}\le1-\gamma/2$ 和 (1) 得到。下一步是证明当 $h\mu_l$ 接近 1 时，$J_l$ 有足够大的正下界。
