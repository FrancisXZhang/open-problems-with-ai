# 811　按符号和分层，限制落在中心附近的概率

2026-12-15。解析证明草稿，待独立复核。沿用 [810](810-sign-exchange.md) 的变量。考虑任意满足下列条件的序列，
$$
 T^2/n\longrightarrow\infty,\qquad
 z^2\ge T^2/(32N),\qquad
 z\le x\le2Nz,\qquad 2\le N=k+1\le n .
$$
特别地 $z\to\infty$。令
$$
 y=x/z,\quad u=T/z,\quad b=x/T=y/u,\quad
 p_m=\Pr(M=m),\quad p_*=\max_m p_m .
$$
以下用 $c,C$ 表示可变化的绝对正常数，可依赖固定参数时用下标注明。

## 1　层概率和超出量

$m$ 遍历 $-N,-N+2,\ldots,N$。有 $p_m=p_{-m}$，非负层的相邻概率满足
$$
 p_{m+2}/p_m=(N-m)/(N+m+2).
$$
由 $\log(1+t)\le t$，对 $0\le m\le N/2$ 有
$$
 p_m\ge p_*\exp(-4m^2/N).
 \tag{1}
$$
事实上每个相邻比的负对数至多 $4(m+1)/N$，从最靠近零的层求和即可。首个严格正层，奇数时 $m=1$，偶数时 $m=2$，还有 $p_m\ge p_*/2$。

给定超出量向量 $D$ 和 $M=m$，由 [807 第 1 节](807-conditioned-signs.md) 的符号矩，
$$
 \begin{aligned}
 \mathbb E[B\mid D,M=m]&=mH/N,\\
 \operatorname{Var}(B\mid D,M=m)
 &=\frac{N^2-m^2}{N(N-1)}
       \left(\sum_l D_l^2-H^2/N\right)
 \le 2\sum_l D_l^2 .
 \end{aligned}
$$
这里将 $\epsilon_0$ 对应的超出量视作零。由 [805 第 3 节](805-equal-block.md) 的指数变量比较，$\mathbb E H\le N/z$ 且 $\sum_l\mathbb E D_l^2\le 2N/z^2$。所以
$$
 \mathbb E[(B-mH/N)^2\mid M=m]\le4N/z^2,\qquad
 \mathbb E[B^2\mid M=m]\le 8(N+m^2)/z^2 .\tag{2}
$$
最后一步也可用独立指数变量给 $\mathbb E H^2\le N^2/z^2$。

## 2　原分布的中心区间

若 $L\ge1$，则
$$
 \Pr(|Z|\le Lz)\le C p_*\left(L+\frac{N}{Lz^4}\right).
 \tag{3}
$$
对 $|m|\le2L$ 直接计数。其余层上，给定 $D$ 后 $Z$ 的均值为 $m(z+H/N)$，其绝对值至少为 $|m|z$。要进入该区间，必须 $|B-mH/N|\ge |m|z/2$。由 (2) 及 $\sum_{m>2L}m^{-2}\le C/L$ 得 (3)。注意
$$
 N/z^4=(N/T^2)\,u^2/z^2=o(u^2).
$$
故对任意 $L\ge\max(1,u)$ 有 $\Pr(|Z|\le Lz)\le C p_* L$，常数在充分靠后的序列上一致。

## 3　如何从区间质量推出偏移

定义概率
$$
 \nu(A)=P^{-1}\mathbb E[\mathbf1_{\{Z\in A\}} f(x-Z)] .
$$
这里 $P=\mathbb E f(x-Z)$。在原概率下 $Z$ 对称。把 $Z$ 与 $-Z$ 配对，并用 [806 式 (3)](806-smooth-signs.md)，给定 $|Z|=s$ 后两种加权的比值满足 $f(x+s)/f(x-s)\le e^{-xs/T^2}$。故
$$
 \boxed{\qquad
 \frac{\mathbb E[Z f(x-Z)]}{P}
 \ge\mathbb E_\nu\left[ |Z|\tanh\left(\frac{x|Z|}{2T^2}\right)\right].
 \qquad} \tag{4}
$$
若 $Z=0$，两侧的相应贡献均为零。下一篇分别处理 $x/T$ 有界和趋于无穷的序列。
