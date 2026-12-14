# 423　成批泊松点的 Simes 界及严格余量

2026-12-14。独立的概率推导，待复核。本篇不需要高斯分布。

## 1　模型与结论

取有限个独立的齐次泊松过程，编号 $r$，在 $(0,\infty)$ 上各有有限速率 $l_r$。对每个过程固定有限列
$1=q_{r1}\ge\cdots\ge q_{rJ_r}>0$。每个源点 $x$ 生成 $x/q_{rj}$，按重数计算。记
$$
 L_r=\sum_j q_{rj},\qquad
 B_r=\sum_{j,k}\min(q_{rj},q_{rk})=\sum_j(2j-1)q_{rj},
 \qquad \Lambda=\sum_r l_r L_r,\quad B=\sum_r l_r B_r.
$$
记 $N(t)$ 为 $(0,t]$ 内的生成点数，令 $h=1/\alpha>1$，
$$
 \Psi=\Pr(\exists k\ge1:N(\alpha k)\ge k).
$$
则
$$
 h\Psi\le\Lambda .\tag{1}
$$
若所有批内比例均为 1 且 $\Lambda<h$，(1) 为等号。若 $h\in[h_-,h_+]$，$\Lambda\le h-\delta$，$B\le B_0$，固定 $\delta,\eta>0$ 和 $L_0<\infty$，则有 $c>0$ 只依赖这些固定界，使
$$
 \Lambda-h\Psi\ \ge\
 c\sum_{\{r:B_r\le L_0,\ L_r-\max_j j q_{rj}\ge\eta\}}l_r .\tag{2}
$$

## 2　很晚的越界

由泊松过程在不交区间上的独立增量，
$\mathbb E N(t)=t\Lambda,\ \operatorname{Var}N(t)=tB$。若 $\Lambda\le h-\delta$，取 $0<\gamma\le\min(1/8,\delta/(4h_+))$。在每个实数区间 $[a,(1+\gamma)a]$，若有整数 $k$ 满足 $N(\alpha k)\ge(1-\gamma)k$，则右端点的计数至少 $(1-\gamma)a$，均值至多 $(1+\gamma)(1-4\gamma)a$。用 Chebyshev 不等式并对 $a=n(1+\gamma)^j,\ j\ge0$ 求和，得
$$
 \Pr(\exists k\ge n:N(\alpha k)\ge(1-\gamma)k)
 \le C_{\delta,h_+} B/n.\tag{3}
$$
特别地 $\Lambda<h$ 时最后一次成功的排名有限，插入任意固定有限批后仍然如此，且对源位置一致。

## 3　按最后一次成功的排名分配

$\Lambda\ge h$ 时 (1) 直接成立。以下设 $\Lambda<h$。若最后一次成功的排名为 $k>0$，必有 $N(\alpha k)=k$，否则下一次也成功。给这 $k$ 个点各记 $1/k$，总和恰是事件指示。

给定原过程作背景，插入第 $r$ 种一批，位置为 $x$。记加入后的最后排名为 $K(x)$，无成功时取 0。省略该批的 $r$，定义
$$
 P_r(x)=\frac{\#\{j:x\le\alpha q_jK(x)\}}{K(x)}
$$
当 $K(x)=0$ 时取零。则 $0\le P_r(x)\le1$ 且
$$
 \Psi=\sum_r l_r\,\mathbb E\int_0^\infty P_r(x)\,dx .\tag{4}
$$
确实只对位置在 $(0,A]$ 的源点求分配总和，条件于其数量时各位置独立均匀。挑出一个点并对数量求和，泊松权重满足 $n\Pr(N_A=n)=l_r A\Pr(N_A=n-1)$，其中 $N_A$ 为该过程在 $(0,A]$ 的源点数。其余点和区间外的背景恢复原分布，最后令 $A\to\infty$ 用单调收敛。

随 $x$ 增加，$K(x)$ 不增。第 $j$ 个点有贡献的位置构成初始区间。若非空，设其上 $K(x)$ 的最小正值为 $k_j$，则长度至多 $\alpha q_j k_j$，积分贡献至多 $\alpha q_j$。故逐个背景都有
$$
 \int_0^\infty P_r(x)\,dx\le\alpha L_r .
$$
若所有 $q_j=1$，取 $x$ 充分小时的最大排名 $k_*$，它存在且至少是 $J_r$。在 $(0,\alpha k_*]$ 上所有点均在该门槛内，故排名恒为 $k_*$。此后没有插入点可贡献。于是积分恰为 $\alpha J_r$。结合 (4) 得到 (1) 及等号。

## 4　使非等比例的损失一致为正

固定满足 (2) 求和条件的一批。取 $x_0=\eta/(2h_+)$。由 $B_r\ge j^2 q_j$ 可选固定整数 $n$ 充分大，使对每个 $k>n$，
$$
 \alpha k q_{\lceil\gamma k\rceil}\le L_0/(\gamma^2 k)<x_0
$$
越过列尾的 $q$ 取零。考察背景满足
$$
 N(\alpha n)=0,\qquad N(\alpha k)<(1-\gamma)k\quad(k>n).
$$
这有一致的正概率。先要求所有源点在 $(0,\alpha n]$ 缺席，概率为 $\exp(-\alpha n\sum l_r)\ge e^{-n}$。余下独立过程的点数由原过程点数支配，故由 (3) 再加大 $n$ 后条件概率至少 $1/2$。

在该背景上，若 $x\ge x_0$，则任何 $k>n$ 都无法成功，因插入贡献少于 $\gamma k$。较早的成功都只能由插入点单独实现，必须有 $x\le\alpha\max_j j q_j$。用 $P_r\le1$，积分至多 $x_0+\alpha\max_j j q_j\le\alpha L_r-\eta/(2h_+)$。其余背景用第 3 节上界，即得 (2)。允许列的长度随系统变化，所用背景事件不依赖列长。

若某一列有两个值都至少为 $\eta$、差至少为 $\eta$，则 $L_r-\max_j j q_j\ge\eta$。对任一 $j$，较小值若落在尾部直接计入，若在前 $j$ 项内则较大值超过 $q_j$ 至少 $\eta$。
