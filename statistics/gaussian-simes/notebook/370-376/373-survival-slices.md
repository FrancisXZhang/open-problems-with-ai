# 373　条件概率接近零时，在更早的排名找回余量

2026-12-13。局部证明草稿，待独立复核。沿用 [370](370-continuous-prefix.md)、[371](371-poisson-survival.md)。本篇证明对每个 $i$，有
$$
 \boxed{\qquad P_i+D_i\ge c\,T^{-5} C_i .\qquad} \tag{1}
$$
$c>0$ 只需依赖固定参数。$C_i=p_2-a_{i2}(t_2)\in[0,1]$。当给定 $Z_i=x_2$ 后第 2 档的未停止概率仍有正下界，单看最后一步即可。其余情况必须利用此前的积分。这里使用的一直是 370 原来的 $M_s$。

## 1　一个排名上的变化

简记 $p(x)=p_{ik}(x),\ a(t)=a_{ik}(t)$。若在 $t_k\le t\le t_{k-1}$ 上有 $p(z(t))\ge d>0$，则
$$
 -a'(t)\ge\frac{c_1 d}{T}\big(p_k-a(t)\big). \tag{2}
$$
事实上取 $x=z(t),\ y=z(t+1)$。由正态风险率上界 $2\phi(z)/G(z)\le z+1/z$，有 $(y-x)/x\ge c_2/T$。$p$ 为正且对数凹，
$$
 p(y)\le p(x)\exp\left(-\frac{y-x}{x}\log\frac{p(0)}{p(x)}\right)
 \le p(x)\exp\left(-\frac{c_2}{T}(p(0)-p(x))\right).
$$
因 $p(0)\ge p_k$，371 第 3 节的积分给出
$$
 -a'(t)=p(x)-a(t)\ge e^{-1}(p(x)-p(y))
 \ge (c_3 d/T)(p_k-p(x)).
$$
将 $p(x)=a(t)-a'(t)$ 代入移项即得 (2)。由 371 式 (3) 和 $z'(t)\le1/z(t)$，本段中 $p(z(t))$ 与 $p(x_k)$ 的差至多 $O_b(T^{-1/2})$，因为 $t_{k-1}-t_k\le\log2$。故若 $p_{i2}(x_2)$ 有固定正下界，对 $k=2$ 在长度 $\log2$ 上积分，得 $D_i\ge c C_i/T$。

以下还会用到，对固定 $0<d_1<d_2<p_*$，若
$$
 d_1\le p_{ik}(x_k)\le d_2 ,
$$
则本段给 $D_i$ 的贡献至少为 $c_{d_1,d_2}(t_{k-1}-t_k)/T$。这是因为整段有 $p_k-a(t)\ge p_*-d_2$。

## 2　初始条件与大排名

若 370 式 (5) 左侧条件成立，直接有 (1)。否则，在给定 $Z_i=x_J$ 时，$K$ 的概率至少为正常数 $p_0$。为查证这一点，只看 $(Y,Z_i)$ 的联合边际，可另写 $Z_i=bX_i+\sigma N$，其中 $N$ 与 $(Y,X_i)$ 独立。给定 $Z_i=x_J$，$X_i$ 分布为 $N(bx_J,\sigma^2)$。给定 $X_i$ 后 $Z_i$ 不再影响 $Y$。因为 $K$ 的截面概率随 $|X_i|$ 不增，可用区间 $[bx_J-2\sigma,bx_J-\sigma]$，取
$$
 p_0=(1-p_1)\{\Phi(-1)-\Phi(-2)\}>0,
$$
此处 $p_1$ 为 370 式 (5) 中的常数。增设一个初始位置 $J+1$，令 $t_{J+1}=t_J,\ x_{J+1}=x_J$，$p_{i,J+1}(x)=\Pr(K\mid Z_i=x)$。

固定 $0<d<\min(p_0,p_*/4)$，令 $n=\lceil T^4\rceil<J$。我们证明以下传递式。只要
$$
 n\le k<j\le J+1,\qquad t_k-t_j\le 2/T,\qquad p_{ij}(x_j)\ge d ,
$$
就有
$$
 p_{ik}(x_k)\ge d/2 .\tag{3}
$$
对所有 $n\le l\le J$，到达时刻 $\Gamma_{l-1}$ 同时在 $[(1-1/T)l,(1+1/T)l]$ 内的概率为 $1-o(1)$。确实，对 $\pm\theta$ 且 $0<\theta\le1/2$，单个单位指数变量中心化后的对数矩母函数至多 $2\theta^2$。取 $\theta=1/(8T)$，用 $l/T-1\ge l/(2T)$，两尾合计至多 $2\exp(-l/(32T^2))$，对 $l\ge n$ 求和即可。

设 $D_j^+$ 是 $K$ 与所有 $j\le l\le J$ 的 $\{M_l^\circ\le h(1+1/T)\}$ 的交。$j=J+1$ 时只取 $K$，同时 $M_{x_j}\le h(1+1/T)$ 仍成立。由上述到达时刻估计，$\Pr(D_j^+\mid Z_i=x_j)\ge d-o(1)$。这里和后文到达时刻独立于 $(Y,Z_i)$。

令 $\theta=1-16/(\kappa T)$。若 $y_1\in D_j^+$，$y_2\in K_0$，则 $y=\theta y_1+(1-\theta)y_2$ 属于 $K$，并对 $s=x_j$ 及所有 $s=x_l$（$j\le l\le J$）满足
$$
 M_s(y)\le h\{\theta(1+1/T)+(1-\theta)(1-\kappa/2)\}
 \le h(1-7/T).
$$
对 $k\le l<j$，由 $G(s)M_s$ 不增，
$$
 M_l^\circ(y)\le e^{t_l-t_j}M_{x_j}(y)
 \le e^{2/T}(1-7/T)h<(1-1/T)h .
$$
故这些凸组合同时属于 $D_k^-=K\cap\bigcap_{l=k}^J\{M_l^\circ<(1-1/T)h\}$。

用 $Y\mid Z_i=x$ 的表示，对 $Y_{0i}$ 的高斯测度应用对数凹性，得到
$$
 \Pr(D_k^-\mid Z_i=\theta x_j)
 \ge\Pr(D_j^+\mid Z_i=x_j)^\theta\Pr(K_0\mid Z_i=0)^{1-\theta}
 \ge(d-o(1))^\theta\kappa^{1-\theta}.
$$
这里对平移后的两集合做凸组合，平移中心分别为 $x_jv_i$ 和零。由于 $|x_k-\theta x_j|=O_{b,\kappa}(T^{-1/2})$，按 371 式 (3) 同一个平移界，改用 $x_k$ 仅损失 $o(1)$。在 $D_k^-$ 上，只要到达时刻满足前述同时界，$S_k=1$。这证明 (3)。

## 3　最后 $n$ 个排名不会一步降到零

存在只依赖固定参数的 $0<\delta_0<d/4$，使
$$
 2\le k<n,\qquad p_{i,k+1}(x_{k+1})\ge d/2
 \quad\Longrightarrow\quad p_{ik}(x_k)\ge\delta_0 .\tag{4}
$$
先用 371 式 (3) 把左侧条件位置换成 $x_k$，下界仍有 $d/3$。因为 $\lambda_k\le\lambda_{k+1}$，$S_{k+1}=1$ 而 $S_k=0$ 要求 $N(\lambda_{k+1})=k-1$。对任意泊松均值，这个概率至多 $C/\sqrt{k-1}$，在均值 $k-1$ 时最大，代入 Stirling 下界即可。取固定 $k_0$ 使 $k\ge k_0$ 时损失至多 $d/6$。

其余 $2\le k<k_0$ 取常数 $L$ 使 $\Pr(\mathrm{Pois}(L)\le k_0)<d/6$。在 $\lambda_{k+1}>L$ 处，$S_{k+1}=1$ 的条件概率至多 $d/6$。在其余位置，对每个固定 $Y$ 都有
$$
 \psi_k(Y)\ge e^{-\lambda_k}\psi_{k+1}(Y)\ge e^{-L}\psi_{k+1}(Y).
$$
确实要求 $[0,\lambda_k]$ 没有点就能满足第 $k$ 档，且在这个条件下后续各档计数只能更小，因其余增量独立。积分得 $p_{ik}(x_k)\ge e^{-L}d/6$，可以取此值为 $\delta_0$。

## 4　合并各段

若 $p_{i2}(x_2)\ge\delta_0$，第 1 节已足够。以下假设更小，且 $p_{i,J+1}(x_J)\ge p_0$。

* 若 $p_{in}(x_n)\ge d/2$，在 $[2,n]$ 中取满足 $p_{ij}(x_j)\ge d/2$ 的最小 $j$。则 $k=j-1\ge2$，由 (4) 有 $\delta_0\le p_{ik}(x_k)<d/2$。这一段长度 $\log(k/(k-1))\ge1/k\ge1/n$，故 $D_i\ge c/T^5$。
* 若 $p_{in}(x_n)<d/2$，在 $[n+1,J+1]$ 中取满足 $p_{ij}(x_j)\ge d$ 的最小 $j$。由 (3)，$t_n-t_j>2/T$。对所有 $n\le k<j$ 且 $t_k-t_j\le1/T$ 的下标，有 $d/2\le p_{ik}(x_k)<d$。这些段的并从 $t_j$ 起覆盖至少 $1/T$ 的长度。若 $j=J+1$，第一段恰从 $t_J=t_j$ 开始。故 $D_i\ge c/T^2$。

两种情况都可用 $C_i\le1$ 得到 (1)。传递式只用于控制发生概率的变化，积分下界使用各自实际的停止集合，没有将相邻集合视为同一个事件。
