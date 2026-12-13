# 370　把共同因素的停止比较接到随机排名

2026-12-13。局部证明草稿，待独立复核。本组目标是放宽 [368](../362-369/368-pair-fraction.md) 对较强相关对数量的要求。主结论见 [374](374-poisson-bound.md) 和 [375](375-fixed-radius.md)。一般猜想仍未解决。

## 1　条件及时间参数

设 $Z\sim N_m(0,R)$，$p_i=2\bar\Phi(|Z_i|)$，$F_R(\alpha)=\Pr(\exists k:p_{(k)}\le k\alpha/m)$。令
$$
 T=\log m,\quad h=1/\alpha,\quad 1<h\le m,\quad
 G(x)=2\bar\Phi(x),\quad z(t)=G^{-1}(e^{-t}),\qquad t\ge0.
$$
用 [367](../362-369/367-residual-comparison.md) 的分解
$$
 R=Q+B,\quad Q,B\succeq0,\quad Q_{ii}\le b^2<1,\quad
 c_{ij}=\max(|R_{ij}|,|Q_{ij}|),\quad f(c)=\frac{2c}{1+c}.
$$
固定 $b$ 及 $0<\gamma\le\min(1/4,(1-b^2)/(1+b^2))$，假设
$$
 W=m^{-2}\sum_{i\ne j}|B_{ij}|m^{f(c_{ij})}\le m^{-\gamma}. \tag{1}
$$
记 $v=m^{-2}\sum_{i\ne j}R_{ij}^2,\ g=\operatorname{tr}(Q^2)/m^2,\ D_R=\|R\|_{\rm op}/m$。因为 $|B_{ij}|\le1$，有
$$
 m^{-2}\operatorname{tr}(B^2)\le 1/m+W,\quad
 \left|\sqrt{v+1/m}-\sqrt g\right|\le\sqrt{1/m+W},\quad
 D_R\le\sqrt{v+1/m}.\tag{2}
$$

令 $Y$ 是标准高斯向量，$Q_{ij}=\langle v_i,v_j\rangle$，$\mu_i=\langle v_i,Y\rangle$，$s_i^2=1-Q_{ii}$。取独立于 $Y$ 的中心高斯残差，协方差为 $B$，加上 $\mu$ 即得到 $Z$。设
$$
 H(t)=\frac{e^t}{m}\sum_i\mathbf1_{\{|Z_i|\ge z(t)\}},\quad A(t)=\mathbb E[H(t)\mid Y],\quad
 J=\lfloor m^{\gamma/8}\rfloor,\quad \epsilon=m^{-\gamma/40},\quad
 t_k=\log(mh/k),\quad x_k=z(t_k),\quad 1\le k\le J.
$$
下面均取 $m$ 充分大，使 $J\ge2$。$t_k$ **随排名从大到小而增加**，$T/2\le t_k\le2T,\ \sqrt{T/2}\le x_k\le2\sqrt T$。

## 2　两组条件与同一个凸函数

选以下任一组。为便于检查，乙组的附加条件直接列在本节。

* 甲组取 $b^2=3/5,\ a=1.95,\ \kappa=1/4,\ h\ge20$。
* 乙组固定 $3/4\le b<1,\ 0<\kappa\le1/4$，置 $\delta=1-b$，
$$
 a^2=\frac8{3\delta}\log\frac8{\delta\kappa^2},\qquad h\ge\frac1{1-2\kappa}.
$$
另外要求 $h\ge2/G(a)$ 或 $D_R\le\kappa^2 G(a)^2/a^4$。

记 $\sigma^2=1-b^2,\ u_i=v_i/b$。用独立标准正态 $N'$ 写
$$
 X_i=\langle u_i,Y\rangle+\sqrt{1-\|u_i\|^2}\,N',\quad
 L(y)=\begin{cases}\Phi(y)&y\le0,\\ 1/2+\phi(0)y&y>0,\end{cases}
$$
$$
 M_s(Y)=\frac1{m G(s)}\sum_i\mathbb E\left[
 L((bX_i-s)/\sigma)+L((-bX_i-s)/\sigma)\mid Y\right].
$$
这是 [325](../325-330/325-terminal-slices.md) 的函数。只对每项的辅助噪声积分。它是非负偶凸函数，$G(s)M_s$ 随 $s$ 不增。把 $L$ 换成 $\Phi$ 得到 $A(-\log G(s))$。令 $M_k^\circ=M_{x_k}$，$A_k=A(t_k)$。对 $k\le J$，
$$
 0\le A_k\le M_k^\circ,\qquad
 \mathbb E(M_k^\circ-A_k)=O_b(m^{-\gamma}).\tag{3}
$$
事实上由 [333 第 2 节](../331-339/333-window-bound.md)，单项误差至多 $C_b x_k^{-3}\exp(-\sigma^2 x_k^2/(2b^2))$。$x_k^2\ge 2(1-\gamma/8)T-O(\log T)$，而 $\sigma^2/b^2\ge2\gamma$，故有 (3)。后续对小排名也使用这个 $M_s$，以便在 $x_J$ 处比较同一函数。

## 3　截至 $x_J$ 的积分

取 $h'=(1-4\epsilon)h$，甲组 $e_s=0.02s^{-3}e^{-s^2/3}$，乙组 $e_s=0.04(\sigma s)^{-3}e^{-\sigma^2s^2/(2b^2)}$。令
$$
 K=\{Y:M_s(Y)< h'-e_s\ \text{对每个 }s\in[a,x_J]\}.
$$
这是中心对称开凸集。按 [364 第 2、4 节](../362-369/364-factor-gain.md) 和 [368 第 3 节](../362-369/368-pair-fraction.md)，有非负数 $P_i$，满足
$$
 h\Pr(K^c)+\mathbb E[\mathbf1_K A_J]
 \le1-\frac1m\sum_iP_i+O_{b,\gamma,\kappa}(\epsilon).\tag{4}
$$
具体地 $P_i$ 是 364 的 $J_i^*$，终点为 $S_*=x_J$。甲组 $h'\ge19.9$，乙组 $h'\ge1/(1-\kappa)$ 且 $\|Q\|_{\rm op}/m\le D_R$，所以该篇起点条件满足。$n_{x_J}=o(\epsilon)$，从 $h'$ 改为 $h$ 的损失为 $O(\epsilon)$。还将用到两个下界。

第一，364 式 (4) 给出
$$
 \Pr(K^c\mid X_i=bx_J-\sigma)>p_1
 \quad\Longrightarrow\quad P_i\ge c_{b,\kappa}/T,
 \qquad p_1=\begin{cases}0.80&\text{甲组},\\1-\kappa/4&\text{乙组}.\end{cases}\tag{5}
$$
第二，若 $g>0$ 且 $x_J^2\ge128(a^2+\log(128h/(\kappa g)))/g$，由 364 第 3 节，
$$
 m^{-1}\sum_iP_i\ge c_{b,\kappa}\,g/(1+\log(h/g)). \tag{6}
$$

另设
$$
 K_0=\{Y:M_s(Y)<(1-\kappa/2)h\ \text{对每个 }s\in[a,x_1]\}.
$$
由 $e_a<0.01\kappa h$ 和 $\epsilon\to0$，有 $K_0\subset K$。在甲组，[315 式 (2)](../313-318/315-shift-transfer.md) 给出 $\Pr(K_0^c)\le1.014/((1-\kappa/2)h)$。乙组按 [319 第 1、2 节](../319-324/319-thin-noise.md) 及 [323 第 2、4 节](../319-324/323-convex-mixing.md) 的未修正比较，分子改成 $1+0.004\kappa$。两组均有
$$
 \Pr(K_0)\ge\kappa,\qquad \Pr(K_0\mid Z_i=0)\ge\Pr(K_0) .\tag{7}
$$
后式用给定 $Z_i$ 时的高斯截面概率在零点最大。

## 4　仍待估计的部分

令 $u_0=-\log G(a)$。在 $K$ 上 $A(t)\le h'$ 对 $u_0\le t\le t_J$ 成立。由 367 第 4 节，
$$
 h\Pr(K,\exists t\in[u_0,t_J]:H(t)\ge h)=o(\epsilon).
$$
令 $F_J^{\rm ind}$ 为只把残差 $B$ 换成独立、保留每项方差和共同因素后，前 $J$ 名有成功的事件。由 367 第 2、3 节，限制在 $K$ 内的小排名事件换成 $F_J^{\rm ind}$ 后，概率乘 $h$ 的误差至多 $C_b(1+T)J^4W=o(\epsilon)$。于是
$$
 hF_R(\alpha)\le h\Pr(K^c)+h\Pr(K,F_J^{\rm ind})
 +E_{\rm start}+O(\epsilon),\qquad
 E_{\rm start}=h\Pr(\exists\,0\le t<u_0:H(t)\ge h).\tag{8}
$$
当 $hG(a)\ge1$ 时，$E_{\rm start}=0$。乙组其他情况的早期项将在 374 中处理。
