# 363　把后续所有排名接到共同因素的同一笔积分

2026-12-13。局部证明草稿，待独立复核。采用 [362](362-residual-count.md) 的分解、条件 (1) 和记号，另取
$$
 \varepsilon=T^{-0.16},\quad 1\le h\le\exp(T^{0.055}).
$$
若 $K$ 是只涉及 $Y$ 的中心对称开凸集，记 $j(K)=\mathbb E[\mathbf1_K A(U)]$。则
$$
 \boxed{\quad h\Pr(K,\ \exists t\ge U:H(t)\ge h)
 \le j(K)+O(\varepsilon).\quad}\tag{1}
$$
此外，若在 $K$ 上对每个 $t\in[u_0,U]$ 都有 $A(t)\le(1-4\varepsilon)h$，其中 $0\le u_0\le U$，则 (1) 左侧的起点也可换成 $u_0$。这允许前段比较保留 $j(K)$ 来支付后段的概率。即使 $K$ 的概率很小，上式都不需要除以它。

## 1　固定平滑强度时的凸集

下文把 $E$ 写成另一标准高斯向量的线性像，在与 $Y$ 合并的底层标准高斯空间中作比较。对固定 $0\le d<1$，$H_d(t)$ 中各项给定底层变量后的均值为 $\nu_i=\mu_i+s_id E_i$，剩余标准差为 $\eta_i=s_i\sqrt{1-d^2}$。把两项单侧概率中的 $\Phi$ 换为
$$
 L(x)=\begin{cases}\Phi(x)&x\le0,\\ 1/2+\phi(0)x&x>0.\end{cases}
$$
即用 $L((\nu_i-z(t))/\eta_i)+L((-\nu_i-z(t))/\eta_i)$ 代替一项过线概率，按原权重及 $e^t$ 归一化得到 $M_d(t)\ge H_d(t)$。这是底层变量的非负偶凸函数。若 $\eta_i^2 t\ge T^{0.01}$ 对全部 $i$ 成立，由 [333 第 2 节](../331-339/333-window-bound.md) 的单项切线误差界及 $z(t)^2\ge t$，
$$
 \mathbb E[M_d(t)-H_d(t)]=O(e^{-T^{0.01}/3}). \tag{2}
$$
当 $\nu_i$ 方差为零，该单项误差直接为零。

固定 $d$ 时，在每个中心对称开凸集 $D$ 上，$\mathbb E[\mathbf1_D H_d(t)]$ 随 $t$ 不增。事实上给定 $\nu_i+\eta_iN=x$ 后的截面概率是 $x$ 的偶函数且在正半轴不增，见 [306 第 1 节](../305-309/306-smoothed-maximal.md)。归一化后就是对 $|x|\ge z(t)$ 的条件平均。不同项的 $\eta_i$ 可以不同。

于是，在满足 (2) 条件的至多 $O(T^2)$ 个递增网格点 $t_0,\ldots,t_n$ 上，若
$$
 D'=D\cap\bigcap_{j=0}^n\{M_d(t_j)<l\},\quad l>0,
$$
则对每个固定 $N_0>0$，
$$
 l\Pr(D\setminus D')+\mathbb E[\mathbf1_{D'} H_d(t_n)]
 \le\mathbb E[\mathbf1_D H_d(t_0)]+O(T^{-N_0}).\tag{3}
$$
这是 333 式 (3) 的有限网格证明。每次只在尚未退出的凸集上更新 $H_d$，退出时保留的值至少为 $l$ 减当点延长误差。所有误差的期望之和由 (2) 控制。这里只在同一个 $d$ 内用单调性。

## 2　近似真实计数

从 $U$ 开始按 $u\mapsto\min(2u,V)$ 分段直至 $V$。每段 $[u,v]$ 用 $\lceil(v-u)/\varepsilon\rceil$ 个等长小段，保留两端点。约定本段
$$
 d=d_u=1-T^{0.02}/u.
$$
于是 $d\ge1/2$ 且 $\eta_i^2t\ge\sigma^2 T^{0.02}\ge T^{0.01}$。段数 $O(\log T)$，每段网格点数 $O(u/\varepsilon)$。先对全部网格的并用 $d=0$ 和 (3)，初始集为全空间，门槛为 $T^{0.17}h$。令 $D_*$ 为留下的集合，则
$$
 h\Pr(D_*^c)=O(T^{-0.17}),\qquad A(t)\le T^{0.17}h\quad\text{在 }D_*\text{ 上的全部网格点}.
$$
$D_*$ 是只涉及 $Y$ 的中心对称开凸集。这一步只为限制条件二阶矩。

在任一段的网格点，按 [362 式 (2)](362-residual-count.md)，
$$
 \mathbb E[\mathbf1_{D_*}(H(t)-H_{d_u}(t))^2]
 \le T^{-0.79+o(1)}h/u+O(T^{-5}). \tag{4}
$$
用 Chebyshev 及并集界，$D_*$ 内本段存在误差超过 $\varepsilon h$ 的概率乘 $h$ 后至多
$$
 O\big(T^{-0.79+o(1)}\varepsilon^{-3}
 + T^{-4}\varepsilon^{-3}\big)=T^{-0.31+o(1)}.
$$
这里网格点数中的 $u$ 正好抵消 (4) 的 $1/u$。所有段合起来仍为 $o(\varepsilon)$。任一小段内真实得分至多是左端点得分的 $e^\varepsilon$ 倍。因此除了上述例外，$H(t)\ge h$ 会在本段网格上产生 $M_{d_u}\ge(1-3\varepsilon)h$。

## 3　段与段之间的转换

从 $K\cap D_*$ 开始依次用 (3)，门槛统一取 $l=(1-3\varepsilon)h$。首项至多为 $j(K)$，因为给定 $Y$ 后 $H_{d_U}(U)$ 的期望等于 $A(U)$。令 $D_j$ 为第 $j$ 段结束时留下的集合，$D_f$ 为最后留下的集合。它们一般同时依赖 $Y,E$。在交界点 $v$，给定 $Y$ 后真实计数与平滑计数的均值相同。因 $K\cap D_*$ 只依赖 $Y$，有
$$
 \left|\mathbb E[\mathbf1_{D_j}(H(v)-H_{d_u}(v))]\right|
 =\left|\mathbb E[\mathbf1_{(K\cap D_*)\setminus D_j}(H(v)-H_{d_u}(v))]\right| .\tag{5}
$$
记 $p=\Pr((K\cap D_*)\setminus D_f)$。对 (5) 的右侧使用 Cauchy 不等式及 (4)，每段端点的**积分差**至多为
$$
 O\big(T^{-0.47}\sqrt{hp}+T^{-2}\big),
$$
因为 $u\ge U$ 且 $(0.79+0.165)/2>0.47$。同一交界点对右段也如此。故先换成真实计数再换成右段得分的总误差，连同最后在 $V$ 处换回真实计数的误差，至多为 $O(T^{-0.46}(1+\sqrt{hp}))$。把 (3) 相加，
$$
 lp+\mathbb E[\mathbf1_{D_f} H(V)]\le j(K)+O(T^{-0.46}(1+\sqrt{hp})).
$$
因 $j(K)\le1,\ l\ge h/2$，此式先给 $hp=O(1)$，再得到
$$
 hp+\mathbb E[\mathbf1_{D_f} H(V)]\le j(K)+O(\varepsilon). \tag{6}
$$
没有把只对固定平滑强度成立的比较用到不同的 $d$ 之间。

## 4　最小的 p 值及较早的区间

在 $D_f$ 中用 [331 式 (1)](../331-339/331-terminal-window.md)，起终点为 $V,T+\log h$，其中的带宽取 $T^{-0.20}$。任何更晚过线都可在 $T+\log h$ 见证，因为一项足够。区间宽度至多 $2T^{0.30}$，所以
$$
 h\Pr(D_f,\exists t\ge V:H(t)\ge h)
 \le\mathbb E[\mathbf1_{D_f} H(V)]+O(T^{-0.20}+T^{-0.30}).
$$
代回 (6)，加上第 2 节的例外，得到 (1)。

最后若有第 1 段所述的 $u_0$ 条件，在 $[u_0,U]$ 取含端点、间距至多 $\varepsilon$ 的等距网格，点数 $O(U/\varepsilon)$。单点区间只取一点。由 362 式 (2) 第一条，用 $D=K,L=h$，网格上存在 $|H-A|>\varepsilon h$ 且在 $K$ 中的概率乘 $h$ 后至多
$$
 O\big(T^{o(1)}U^2/(T\varepsilon^3)+U T^{-5}/\varepsilon^3\big)
 = T^{-0.19+o(1)}=o(\varepsilon).
$$
其余样本在 $K$ 内整段满足 $H(t)\le e^\varepsilon(1-3\varepsilon)h<h$。这证明起点可以前移。
