# 90　任意项数的显式全水平谱条件

2026-12-13。证明草稿。小水平部分采用逐集合容斥，保留每个集合与指定坐标之间的相关平方和。其余水平使用 [86](86-truncated-regression.md)、[87](87-regression-simes.md)。不依赖 36 至 38 或 71 至 74 中的渐近门槛。

**命题。** 对每个有限 $m\ge2$，$R$ 为相关矩阵，若
$$
\boxed{\quad\|R-I\|_{\mathrm{op}}\le\frac1{4\log(512m)},\quad} \tag{1}
$$
则对所有 $0<\alpha<1$，等权双侧高斯 Simes 拒绝概率 $F\le\alpha$。若 $R\ne I$ 则严格。不限制相关符号或每行非零相关个数。对数为自然对数，左侧为所有特征值与 1 的最大绝对差。此条件要求正定。对经过合并后恰好等权的复制模型也适用。尚未经独立审查，未断言首创。

## 1　单独的小水平结论

写 $t=\alpha/m,\ G(b)=2\bar\Phi(b),\ g(b)=2\phi(b),\ z_v=G^{-1}(v),\ b=z_t$。取
$$
\|R-I\|_{\rm op}\le\epsilon\le1/8,\qquad
\ell=1-\epsilon,\quad h=1+\epsilon,\quad
d=1-1/h,\quad \gamma=\epsilon^2/(1-\epsilon^2),\quad
\eta=\alpha\,t^{-(3d+2\gamma)} .
$$
我们证明
$$
\eta\le1/400\quad\Longrightarrow\quad
\boxed{\alpha-F\ge \tfrac15 b^2 t^{2+2\gamma}\sum_{i<j}R_{ij}^2.} \tag{2}
$$
这里 $b\ge3$，因为 $t\le\alpha/2\le1/800$ 且 $G(3)\ge3g(3)/10>1/800$。

## 2　只在指定集合上使用条件分布

固定 $i$，$X_i=Z_i^2/2$。将第 $i$ 项 p 值强制为零，其他项只保留 $T\subseteq[m]\setminus\{i\}$，所有质量仍为 $t$。令 $Q_T$ 是最大成功质量，$Q_\varnothing=t$。记 $C_q(x)=\min(1,G(\sqrt{2x})/q)$，定义
$$
f_T(x)=C_t(x)-C_{Q_T}(x),\qquad
J_T(x)=\sum_{V\subseteq T}(-1)^{|T|-|V|} f_V(x).
$$
它们还依赖 $T$ 内的观测。$J_\varnothing=0$，对所有 $T$ 的 $J_T$ 求和得到完整系统的 $f$。若 $k=|T|\ge1$，$u=(k+1)t$，则
$$
|J_T(x)|\le 2^{k-1} C_t(x)
\mathbf 1_{\{x\ge z_u^2/2\}}\prod_{j\in T}\mathbf1_{\{|Z_j|\ge z_u\}} . \tag{3}
$$
因为 $0\le f_V\le C_t$，正负号各有 $2^{k-1}$ 个。若 $p_j>u$ 则 $j$ 在任何子模型都不可能入选，含与不含它的两项抵消。若 $x$ 低于下界则所有 $C_{Q_V}=C_t=1$。

用 $D_i=t-EH_i$ 表示 [87](87-regression-simes.md) 的单项余量。由 [88 第 2 节](88-three-squares.md) 分部积分的同一推导，对任意有限项数均有
$$
\frac{D_i}{t}
=\sum_{T\ne\varnothing}\int_0^\infty
\left.\partial_v E[J_T(x)\mid X_i=v]\right|_{v=x}\,dx. \tag{4}
$$
这里只在求导时把 $x$ 固定。下端点附近每个函数恒为零，远端由 $C_t$ 指数衰减和高斯平移导数可积性保证。

## 3　单个伙伴的严格主项

取 $T=\{j\}$，$r=R_{ij},\ A=z_{2t}^2/2,\ B=b^2/2$。这时 $J_T=(C_t-C_{2t})\mathbf1_{\{Z_j^2/2\ge A\}}$。由 86 式 (4) 在一个变量的特例，条件尾概率对 $v$ 的导数是 $r^2 f_v(A)$，$f_v$ 为三个独立方差 $1-r^2$ 的正态变量平方和的一半的密度，均值依次为 $r\sqrt{2v},0,0$。也可直接由非中心 Gamma 混合求导。其 Poisson 混合中零次项给
$$
f_x(A)\ge (1-r^2)^{-3/2} z_{2t}g(z_{2t})\exp[-r^2(x+A)/(1-r^2)].
$$
只保留 $x\ge B$，此时 $C_t-C_{2t}=G(\sqrt{2x})/(2t)$。写 $y=\log(t/G(\sqrt{2x}))$，则 $b^2/(1+b^2)\le dx/dy\le1$，由 Mills 界得到。故 $x+A\le2B+y\le2\log(1/t)+y$。又 $z_{2t} g(z_{2t})\ge2t z_{2t}^2$，$z_{2t}^2\ge b^2-2\log2$。积分得 (4) 中该单项至少
$$
r^2 (b^2-2\log2)\frac{b^2}{1+b^2}\frac{t^{1+2\gamma}}{1+\gamma}
\ \ge\ 0.7\, r^2 b^2 t^{1+2\gamma}, \tag{5}
$$
末步用 $b\ge3,\gamma\le1/63$。

## 4　含至少两个伙伴的项

设 $k\ge2,\ r=R_{T,i}$ 为向量，$S=R_{T,T}-rr^\top$，$\ell I\preceq S\preceq h I$。条件于 $X_i=x$，$Z_T$ 的密度为
$$
q_x(y)=\phi_S(y)\exp(-x r^\top S^{-1}r)\cosh(\sqrt{2x}\,r^\top S^{-1}y).
$$
用 $|\tanh v|\le |v|$ 和 Cauchy–Schwarz，
$$
|\partial_x q_x(y)|\le\frac{\|r\|^2}{\ell}\left(1+\frac{\|y\|^2}{\ell}\right) q_x(y).
$$
用 $S$ 的行列式下界及 $R_{\{i\}\cup T}$ 的谱上界控制两种条件符号的密度，
$$
q_x(y)\le(h/\ell)^{k/2} e^{dx}\,\phi_{h I}(y).
$$
具体地，联合密度指数不超过 $-(2x+\|y\|^2)/(2h)$，再除以第 $i$ 坐标的标准正态密度。因 $zG(z)/g(z)$ 递增，
$$
G(z_u/\sqrt h)\le\sqrt h\, e^{dz_u^2/2}G(z_u)\le\sqrt h\,u^{1-d}.
$$
方差 $h$ 的单个中心正态条件于绝对值不小于 $z_u$ 时的二阶矩至多 $z_u^2+2h$，由正态尾一次分部积分及 Mills 界即得。最后
$$
\int_{z_u^2/2}^\infty C_t(x)e^{dx}dx
\le t^{-d}\,[\log(k+1)+h].
$$
在 $B$ 左侧用长度不超过 $\log(k+1)$，右侧用 $G(\sqrt{2x})/t\le e^{-(x-B)}$。合并 (3)，(4) 中该集合贡献的绝对值至多
$$
2^{k-1}\|r\|^2 b^2
\underbrace{\frac{b^{-2}+k(1+2h/b^2)/\ell}{\ell}}_{\le 7k/4}
(h/\sqrt\ell)^k [(k+1)t]^{k(1-d)}
t^{-d}[\log(k+1)+h]. \tag{6}
$$

## 5　对集合求和

记 $S_i^*=\sum_{j\ne i}R_{ij}^2$。$S_i^*=0$ 时该项独立，$D_i=0$。否则使用
$$
\sum_{|T|=k}\|R_{T,i}\|^2=\binom{m-2}{k-1} S_i^*
\le m^{k-1} S_i^*/(k-1)!.
$$
在 (6) 用 $h/\sqrt\ell\le5/4$ 和 $\log(k+1)+h\le9k/8$。除以 $S_i^* b^2 t^{1+2\gamma}$，由 $(k+1)d+2\gamma\le(k-1)(3d+2\gamma)$，所有 $k\ge2$ 的贡献绝对值之和不超过
$$
\sum_{k\ge2}2^{k-1}(5/4)^k\frac{(k+1)^k}{(k-1)!}\frac{7k}4\frac{9k}8\eta^{k-1}
\le \frac{222\eta}{1-23\eta}<0.6 .
$$
首项系数小于 222，相邻系数之比不超过 $2(5/4)\cdot4(3/2)^2<23$。其中 $(k+1)^k/(k-1)!$ 的相邻比是 $(k+2)(1+1/(k+1))^k/k$，对 $k=2,3,4$ 直接检查，$k\ge5$ 用 $1.4\exp(1)<4$。由 (5) 得 $D_i\ge0.1 S_i^* b^2 t^{2+2\gamma}$。求和时每对出现两次，即得 (2)。

## 6　衔接两个区间

设 $N=\log(512m)$，取 $\epsilon=1/(4N)<1/8$。当 $\alpha\le1/1024$，有 $3d+2\gamma\le3\epsilon$（化简只需 $\epsilon\le1/3$）。因为 $1-3\epsilon>0$，
$$
\eta\le (1/1024)(1024m)^{3\epsilon}
\le \exp(0.825)/1024<1/400,
$$
其中 $N\ge10\log 2$。故可用 (2)。

当 $\alpha\ge1/1024$，在 [87 式 (2)](87-regression-simes.md) 用最坏的 $p_*=1/(512m)$。令 $z=z_{p_*}>3$，则 $G(z)\le g(z)/z<e^{-z^2/2-1}$，所以 $z^2<2N-2$。由 Mills 下界，只需验证
$$
2\epsilon(\ell+z^2)\le\ell^2 .
$$
事实上左边严格小于 $2\epsilon(2N-1-\epsilon)=1-2\epsilon-2\epsilon^2<\ell^2$。故全区间成立。

**解释。** (1) 是随项数变化、与显著性水平无关的充分条件。它允许所有项两两相关，仍限制了整个矩阵的谱。若只需固定水平，可直接用 87 的条件，通常更宽。这里没有解决任意相关矩阵的问题。
