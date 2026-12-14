# 426　什么时候末段余量消失

2026-12-14。解析推导，待独立复核。使用 [417](417-near-partners.md) 的条件 $M\le C$，水平在 $(0,1)$ 的固定紧区间内。记 $V,E,D$ 如 [419](419-prefix-rotation.md)，并令 $A_m=\{\sup_{0\le t\le V}H_t\ge h\}$，这里 $H$ 用同一个原高斯输入计算。

## 1　判定逼近等号

有下列等价关系，
$$
 \frac{F_R(\alpha)}{\alpha}\to1
 \quad\Longleftrightarrow\quad
 \begin{cases}
 \pi(a,A)\to0&\text{对每个 }0<a<A<\infty,\\
 \mathbb E[\mathbf1_{A_m}(H_V-h)]\to0 .
 \end{cases}\tag{1}
$$
第二项仍是前段统计量，未化为只看相关系数的简单公式。它可以取代 [424 式 (2)](424-terminal-formula.md) 中的 $\Gamma_m$，由该篇式 (3) 可见。必要性来自 424 式 (2) 和 [425](425-partner-loss.md)。

为证充分性，先固定 $K\ge1$。对 [422](422-local-ratios.md) 的未归一化批，取 $a\in(0,K)$。去掉所有在 $[a,K]$ 中有伙伴的中心，它们的期望强度贡献至多 $D_K\pi(a,K)$。对剩下的非空批，把每个比例都降到批内最小值。所得强度记作 $\Lambda'$。对任意保留中心和 $j\in B_i(K)$，$\lambda_{ij}<a$，在 $g_i^s$ 加权分布下
$$
 \mathbb E_{g_i^s}|\log q_{ij}^s|\le 2a+2\sqrt a .
$$
因为 $Y$ 的残差方差是 $1-r_{ij}^2$。入选的比例至多为 1，$1-q\le|\log q|$，故
$$
 0\le\mathbb E(\Lambda-\Lambda')
 \le D_K\pi(a,K)+D_K^2(2a+2\sqrt a).
$$
先令 $m\to\infty$，再令 $a\downarrow0$，固定 $K$ 时右端上极限即为零。

同一组源点下，将比例降低只会把生成点向右移。新的非空批归一化后全部比例等于 1。在 $\Lambda<h$ 上由 [423 第 3 节](423-ray-payment.md)，$\Lambda'\le h\Psi\le\Lambda$。在 $D\cap\{\Lambda\ge h\}$ 上，上界 $\Lambda$ 的积分为 $o_*(1)$，用 424 第 1 节的窄带估计及 425 第 3 节的一致积分估计。由此
$$
 \mathbb E[\mathbf1_D(\Lambda-h\Psi)]=o_*(1).
$$
代回 424 式 (2) 完成 (1)。此处平局和完全重合的点均可保留。

## 2　一个不依赖前段越界事件的充分条件

在第一行的近邻条件成立时，若再有 $\operatorname{Var}(H_V)\to0$，则 $F_R(\alpha)/\alpha\to1$。事实上
$$
 -o(1)\le\Gamma_m
 =(1-h)\Pr(A_m)+\mathbb E[\mathbf1_{A_m}(H_V-1)]+o(1)
 \le\sqrt{\operatorname{Var}(H_V)}+o(1).
$$
这里 $\operatorname{Var}(H_V)=m^{-2}\sum_{i,j}K_V(r_{ij})-1$，仅需二元尾概率。反过来，若比值趋于 1，则由 [395 式 (1)](../390-397/395-strict-ratio.md) 取 $n=T$，必有 $T^2m^{-2}\sum_{i,j}R_{ij}^2\to0$，因为 $f(r)\ge r$。没有据此推断方差也趋于零。

## 3　一个很长的近邻链

取素数 $p\to\infty$，$d=\lfloor p^{1/5}\rfloor$，在 $\mathbb F_p$ 上将次数小于 $d$ 的 $J=p^d$ 个多项式任意排序，给每个多项式分配单位向量
$$
 v_g(x,y)=\frac{\mathbf1_{\{g(x)=y\}}-1/p}{\sqrt{p-1}},
 \qquad x,y\in\mathbb F_p.
$$
不同向量的内积为 $(k-1)/(p-1)$，其中 $k$ 为取值相同的点数，所以绝对值至多 $d/(p-1)$。记顺序为 $v_1,\ldots,v_J$。设 $n=\lfloor\sqrt{\log J}\rfloor$，在每条相邻边 $g,g+1$ 上取 $n$ 个方向，
$$
 a_{g,j}=\frac{w_{g,j}}{\|w_{g,j}\|},\quad
 w_{g,j}=\cos(j\Delta)v_g+\sin(j\Delta)v_{g+1},
 \quad 0\le j<n,\qquad\Delta=\pi/(2n).
$$
让所有检验使用同一个标准高斯向量在这些方向上的投影。共有 $m=(J-1)n$ 项，$T/n^2\to1$，$Td/p\to0$。相关阵秩至多 $p(p-1)=m^{o(1)}$。可将三个不同常数多项式放在最前面，它们在 $j=0$ 产生三条负相关边，无法只用改符号使所有相关非负。

把 $v_g$ 暂时当作正交向量来算，所有相关系数的误差一致为 $O(d/p)=o(1/T)$，因每个方向仅含两项且归一化因子为 $1+O(d/p)$。按顺序排成一条链，相邻项的相关均为 $\cos\Delta+o(1/T)$，故所有相邻间距 $\lambda$ 一致趋于 $\pi^2/8$。因此某个固定区间有 $\pi(a,A)=1$。

对同一条边上的两项，正交模型相关是 $\cos(s\Delta)$，$s$ 为链上距离。对相邻两条边上的两项，相关是 $\cos(s_1\Delta)\cos(s_2\Delta)$，$s_1+s_2=s$，两段分别量到公共顶点。由 $1-\cos u\ge2u^2/\pi^2$ 在 $[0,\pi/2]$ 成立，两种情形都有 $\lambda\ge c s^2-o(1)$。每行中这些位置的 $e^{Tf(r)}$ 之和至多 $Cm\sum_{s\ge0}e^{-c s^2/2}=O(m)$。其余位置 $Tr=o(1)$，每行也至多 $O(m)$。故 $M$ 有界。又 $T^2m^{-2}\sum R_{ij}^2=O(T^2n/m+T^2d^2/p^2)\to0$。

这里沿相邻项可以从链头走到链尾，远处两项几乎无关，近邻集合重叠。由 417 仍有固定严格余量。这个例子说明只看缩放平方平均会漏掉什么。
