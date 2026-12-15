# 871　星形余量保留一次未用质量

2026-12-15。解析证明草稿，待独立复核。取 [866](../862-868/866-star-square-sum.md) 的星形模型，中心权重在每条非零边上不大于叶子权重。记
$$
 \delta=1-\alpha,\quad t_i=\alpha w_i,\quad
 d^2=\delta^2+\sum_i t_i^2,\quad\beta=1/16 .
$$
这里和下文平方和包括全表，含中心和无相关的独立项。若
$$
 \left(\sum_{j\ne 0}r_j^2\right)^{1/2}\le\epsilon=2^{-24}d^3 ,
$$
则
$$
 \boxed{\quad
 \alpha-F_\star\ge 2^{-14}\delta\alpha^{2+\beta}
              \sum_{j\ne0} r_j^2 w_0w_j(w_0+w_j)^\beta .
 \quad} \tag{1}
$$
若全独立直接成立。否则逐边证明。

## 1　始终可用的正部

对一条非零边，沿用 [864](../862-868/864-two-negative-parts.md) 的两个方向、$s,t,r,p=s+t,T,B=\max(p,T),H,W,U,\Delta,z,V,\tau,\mathcal P,\mathcal N$。本篇的 $\epsilon$ 改用上式，不预设 864 的小量条件。该篇第 1 节的有向恒等式仍由 [790](../788-797/790-weighted-boundary.md) 直接成立。$\tau^2\ge1-2^{-48}$。

对称核满足两个基本性质，其中 $u=\max(q,b)$。
$$
 \begin{aligned}
 |V|\le1/4&\ \Longrightarrow\
 D_\tau(q,b,V)\ge D_\tau(q,b,0)/4,\\
 D_\tau(q,b,V)<0 &\ \Longrightarrow\
 |V|>\max(\tau,u).
 \end{aligned} \tag{2}
$$
若 $u\ge\tau$，用 864 式 (2) 即得。若 $u\le\tau$，用 [788 式 (1)](../788-797/788-shifted-kernel.md)，下界比值为 $e^{-1/2}(1-V^2/\tau^2)$。

取中心到叶子方向，在 $W/4\le G(x)\le W/2$ 上，用 [865 第 1 节](../862-868/865-star-positive.md) 的 $K\ge t/(4W)$ 与零偏移核下界。于是对任意其余表事件 $E\subseteq\{|V|\le1/4,W\ge y\}$，
$$
 \mathcal P\ge sr\,\Pr(E)\,\frac14\frac{t}{32}
                     \frac{r\delta}2(y/4)^\beta
 \ge 2^{-10}st r^2\delta\,\Pr(E)y^\beta . \tag{3}
$$
这里只要求 $1-\tau^2\le2^{-32}$，不需要 $|V|\le\delta/4$。分组中不固定最小门槛。取 $y=p$，由于 $W\ge p$ 及 $\Pr(|V|>1/4)\le16\epsilon^2$，有
$$
 \mathcal P\ge2^{-11}st r^2\delta p^\beta . \tag{4}
$$

若 $\delta\ge d/2$，则 $\epsilon\le2^{-16}\delta^2$，可直接沿用 [866 第 1 节](../862-868/866-star-square-sum.md) 中已经得到的 $\mathcal N\le\mathcal P/4$。与 (4) 合用即可。本篇余下假定 $\delta<d/2$，从而
$$
 B\ge\max_i t_i\ge\sum_i t_i^2\ge 3d^2/4 . \tag{5}
$$

## 2　负部也保留 $\delta$

取 $L=d/(4096\epsilon^2)=2^{36}d^{-5}$。在两个方向上均有 $u\ge z$。由 (2)，
$$
 \mathbf1_{\{D_\tau<0\}}
 \le e^{L V^2}e^{-L/8}e^{-8u^2},
$$
因为 $\max(\tau,u)^2\ge\tau^2/2+u^2/2$。由 $1-W=\int_0^z g(v)\,dv$，有 $z\le4(1+u)(1-W)$。确实 $z\le1$ 时 $g(1)>1/4$，否则 $1-W\ge\int_0^1g>1/4$。

用 864 第 2 节的 $|D_\tau|\le16rxz$、$J\le(\Delta/W)\min(1,G(x)/U)$ 及 $1/W\le4e^{z^2}$。结合 $(1+u)e^{-u^2}\le2$，得到
$$
 K(x)(-D_\tau)_+\le 2^{10}r x\Delta(1-W)e^{LV^2} e^{-L/8}
 \begin{cases}
 e^{-x^2}&\text{中心到叶子},\\
 e^{-r^2x^2}\min(1,G(x)/t)&\text{叶子到中心}.
 \end{cases}
$$
对 $\Delta(1-W)e^{LV^2}$ 使用 [869 式 (3)](869-distinct-paths.md)，两次分别取 $a=t,s$，且 $\eta=\delta$。按 864 第 3 节对 $x$ 积分并乘回各自乘子，得
$$
 \mathcal N\le 2^{20}st r^2 H\,\delta\,d^{-2}e^{-L/8}
 \le 2^{-40}st r^2 H\,\delta B^4 . \tag{6}
$$
最后用 $e^{-L/8}\le 4!\,2^{-132}d^{20}$ 和 (5)。

## 3　另一个正部下界

取 (3) 中 $y=B$。若 $B=p$，则 $W\ge B$ 必然成立。若 $B=T>p$，任取质量为 $B$ 的外部项 $l$，其 p 值达到 $B$ 即可使 $W\ge B$，概率为 $B$。由 (5)，$16\epsilon^2\le B/2$。故总有
$$
 \mathcal P\ge 2^{-11}st r^2\delta B^{1+\beta}.
$$
当 $H\le128\log(16/B^2)\le 2^{11}/B^2$ 时，
$$
 \mathcal P\ge 2^{-22}st r^2\delta B^4 H . \tag{7}
$$

若 $H>128\log(16/B^2)$，则 $B=T>p$。删去上面的位置 $l$，其余独立表总质量至多为 $1-B$。用 865 第 1 节的同时偏移界，此次以 $B$ 代替 $\delta$，概率至少为 $B/2$。再要求 $|V_0|=|V-c_lX_l|\le1/8$，因 $64\epsilon^2\le B/4$，余下概率至少 $B/4$。如 865 第 4 节，对 $p_l$ 独立地要求
$$
 Q_{t+B}^{-l}<p_l\le Q_{p+B}^{-l}.
$$
条件概率至少 $s$。事件上 $U=Q_t^{-l}\le2t/B$，$W\ge B$，且 $p_l>B$，故
$$
 |V|\le1/8+\epsilon\sqrt{2\log(1/B)}\le1/4 ,
$$
末步由 (5)。在 $\sqrt H/4\le x\le\sqrt H/2$，有 $2t/B\le G(x)\le B/2$ 和 $rx\le1/2$。由 865 第 4 节同样的直接密度估计，$K\ge1/2$，$D_\tau(z,rx,0)\ge rx\delta B^{1+\beta}/4$。用 (2) 第一行及叶子到中心的乘子，
$$
 \mathcal P\ge tr\,\frac{Bs}{4}\frac12\frac14
       \frac{r\delta B^{1+\beta}}4\frac H{16}
 \ge 2^{-11}st r^2\delta B^{2+\beta}H.
$$
这也蕴含 (7)。所以 (6) 保证 $\mathcal N\le\mathcal P/4$。

两个参数范围均已得到 $\mathcal P-\mathcal N\ge\mathcal P/2$。代入 (4) 并按 [866](../862-868/866-star-square-sum.md) 对所有非零边相加，即得 (1)，常数略放宽。
