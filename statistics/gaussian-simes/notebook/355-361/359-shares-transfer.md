# 359　小排名的份额已经计入了多少大排名的样本

2026-12-13。解析草稿，待独立复核。使用 [356](356-smooth-event.md) 的条件，$1/a\le h\le T^{1/2000}$。本篇比较 [351](../340-354/351-capped-boundary.md) 的实际检验份额和 [357](357-terminal-gain.md) 的平滑终点。证明中不假设平滑事件与小排名独立。

## 1　两个需要的比较

写 $p_i=G(|Z_i|)$，$t=\alpha/m$。对于 $1\le K\le J=\lceil T^{1/1000}\rceil$，定义
$$
 Q_i^K=t\max\{1\le k\le K:\#\{l\ne i:p_l\le kt\}\ge k-1\},
 \qquad S_K=\sum_i t\,\frac{\mathbf1_{\{p_i\le Q_i^K\}}}{Q_i^K}.
$$
由 351 第 1 节，前 $K$ 个排名有成功时 $S_K\ge1$。写 $B(L),E,\mu$ 如 356。令
$$
 \tau=\begin{cases}
 T^{-1/100}&\mu\le T^{-1/4},\\
 1&\mu>T^{-1/4}.
 \end{cases}
$$
沿用 355 的 $X_{ij}$ 和 $A_m(D)\le2$，取 $D$ 充分大，得到
$$
 \mathbb E[\mathbf1_E S_J]\ \ge\ \alpha\,\mathbb E[\mathbf1_E B(L)]
 -C_a\alpha\left[T^{-3}+\frac{\log T}{T}\mu
                  +\frac{\alpha J^2\log T}{T}\tau\right].\tag{1}
$$
另有 $\mathbb E S_J\le\alpha+C_a T^{-99/100}$，对 $\mu\le T^{-1/4}$ 还有如下更精细的比较。取 [358](358-two-pins.md) 的 $K_a$，若 $K_a\le K_0\le J$，则
$$
 |\mathbb E S_J-\mathbb E S_{K_0}|
 \le C_a\alpha\left[T^{-3}\log T+
 \frac{\alpha(\log T)^2}{T}
 \left\{J^2T^{-1/100}
       +(1+\log K_0)K_0^{-498}/\log T\right\}\right].\tag{2}
$$
式 (2) 保留了从最小一档来的 $\log T$ 因子。第 5 节给出的加强式会将这一项中的 $\log T$ 也去掉。

## 2　沿单个投影积分

固定 $i$，给定 $Z_i=x$，令其余项取 $V_l+\rho_{il} x$，同一组高斯残差 $V$ 用于所有 $x$。因为整体变号不改变各事件及份额，计算第 $i$ 项期望时只需 $x\ge0$，按密度 $2\phi(x)$ 积分。换元 $p=G(x)$，将 $Q_i^K$ 写成 $q_K(p)$。对每个固定 $V$，第 $i$ 项去掉系数 $t$ 的积分为
$$
 I_K=\int_0^{Kt}\frac{\mathbf1_{\{p\le q_K(p)\}}}{q_K(p)}\,dp,\qquad
 0\le I_K\le1+\log K .\tag{3}
$$
最后一步在 $p\le t$ 用 $1/t$，余下用 $1/p$。先只考虑区间 $[tT^{-3},Jt]$，对应 $x\in[x_0,x_1]$，
$$
 x_0=z(L-\log J),\qquad x_1=z(L+3\log T).
$$
长度至多 $C\log T/\sqrt T$。如果区间内没有任何其他项穿过绝对门槛 $z(L-\log l)$，$1\le l\le K$，那么 $q_K$ 为常数，$|I_K-1|\le T^{-3}$。因为去掉的积分至多 $T^{-3}$，而常数分母在 $[t,Kt]$ 内。

设 $\mathcal C_{i,j,l}$ 为第 $j$ 项在此区间触及上述第 $l$ 档门槛。其在 $x_0$ 处的绝对值必与该门槛相差至多 $C r_{ij}(\log T)/\sqrt T$。条件于 $Z_i=x_0$ 的第 $j$ 项密度在该小区间内至多 $C lt\sqrt T e^{C X_{ij}}$。这是标准正态的门槛密度乘至多 $C e^{C T r_{ij}}$，由条件均值 $\rho_{ij}x_0$ 和方差 $1-\rho_{ij}^2$ 直接得到。所以
$$
 \Pr_V(\mathcal C_{i,j,l})\le
 C lt\,\frac{\log T}{T}\,X_{ij} e^{C X_{ij}} .\tag{4}
$$
求和并对 $i$ 平均，所有 $l\le J$ 的事件并集概率平均至多 $C\alpha J^2(\log T)/T$。由 (3) 和无触及情形得 $\mathbb E S_J\le\alpha+C_aT^{-99/100}$。

## 3　保留平滑事件的积分

令 $E_x$ 表示在 $(x,V+\rho_{-i,i}x)$ 处发生 $E$。由 $E^c$ 凸且中心对称，
$$
 \Pr_V(E_{x_0},\ \exists x\in[x_0,x_1]:E_x^c)
 \le C_a\,\mu\,(\log T)/T .\tag{5}
$$
具体沿 [331 第 4 节](../331-339/331-terminal-window.md) 的方法，令 $Q(y)$ 为直线截面 $\{x:E_x^c\}$ 与 $(-\infty,y]$ 相交的概率。以 $V$ 的底层标准高斯参数表示，该事件在参数和 $y$ 中构成凸集，因为是凸集的线性投影。因此 $Q$ 对数凹。由 356 的截面单调性，$Q(0)\ge\Pr(E_0^c)\ge1-\mu$，由 356 式 (5) 右侧的停止比较知 $1-\mu\ge c_a>0$。截面是区间，故左端的事件概率至多 $Q(x_1)-Q(x_0)$。对数凹性给
$$
 Q(x_1)-Q(x_0)\le (x_1-x_0)x_1^{-1}\log(1/(1-\mu))
 \le C_a\mu(\log T)/T .
$$

还需比较 $\Pr_V(E_{x_0})$ 与给定平滑末端的过线概率。取 $W_i=bZ_i+\sigma N_i$，给定 $|W_i|\ge z(L)$ 时，$|W_i|=z(L+U')$，$U'$ 为单位指数变量。给定 $W_i$，$Z_i$ 服从 $N(bW_i,\sigma^2)$。当 $U'\le\sqrt T$，有 $x_0-b|W_i|\ge c T^{1/4}$。所以 $|Z_i|>x_0$ 的条件概率超多项式小。因 $\Pr_V(E_x)$ 偶且在正半轴不减，得到
$$
 \Pr_V(E_{x_0})\ge\Pr(E\mid |W_i|\ge z(L))-O(T^{-4}).
$$
右端首项对 $i$ 取平均即 $\mathbb E[\mathbf1_E B(L)]$。

对同时满足 $E_{x_0}$、区间内从未进过 $E^c$、且没有网格触及的残差，带 $\mathbf1_E$ 的积分至少 $1-T^{-3}$。若 $\mu>T^{-1/4}$，用 (4) 的总上界和 (5) 便得 (1)。若 $\mu\le T^{-1/4}$，对 (4) 只需收费 $\mathcal C_{i,j,l}\cap E_{x_0}$。固定 $x_0$ 处的 $Z_j$ 后，其余坐标由 [358 第 1 节](358-two-pins.md) 的两项回归给出，且 $(x_0,Z_j)$ 在指定的四个矩形之一。故 (4) 可再乘 $b_{ij}$，求和用 358 式 (1) 得 (1)。

## 4　逐倍提高截断排名

令 $K_a\le K\le J$，$K'=\min(2K,J)$。比较 (3) 的 $I_{K'}$ 与 $I_K$。只有当区间内既有某个 $l\le K'$ 的门槛触及，又有某处 $q_{K'}>Kt$，才需要超过 $2T^{-3}$ 的误差。没有触及时两者都接近 1，没有更大成功排名时两者在保留的积分域上相同。

若同时有这两件事，指定触及的下标 $j$ 与档位 $l$。在取得更大成功排名 $k>K$ 的某个 $x$ 处，除 $i,j$ 外至少有 $k-2$ 项过 $kt$。此时两个固定值仍在 358 的矩形内。确实 $x$ 在所述区间，$Z_j(x)$ 与第 $l$ 档门槛之差不超过 $C r_{ij}\log T/\sqrt T$，用 $r_{ij}\le1/100$ 和 Mills 界可取矩形常数 100。随 $x$ 变化，给定 $i,j$ 后的其余残差 **保持不动**。因为 $(x,Z_j(x))$ 的变化方向是 $R_{\{i,j\}}$ 的第一列，两项回归系数乘这一列恰为 $\rho_{li}$。该残差独立于 $Z_j(x_0)$。

故 (4) 可乘 $b_{ij}(K)$。求和并按 (3) 计入积分大小，得到
$$
 |\mathbb E S_{K'}-\mathbb E S_K|\le
 C_a\alpha\left[T^{-3}
 +\frac{\alpha\log T}{T}(1+\log K) K^2(T^{-1/100}+K^{-500})\right] .
$$
从 $K_0$ 起逐次翻倍直至 $J$，几何求和即得 (2)。

## 5　去掉小档位上多余的 $\log T$

上式中整个区间的长度为 $O(\log T/\sqrt T)$。但对于第 $K'$ 档的积分比较，左端可以改成 $z(L-\log K')$，右端可以按 p 值的大小分段。以下得到
$$
 |\mathbb E S_J-\mathbb E S_{K_0}|
 \le \frac{C_a\alpha^2}{T}
 \left[(1+\log J)^2 J^2 T^{-1/100}
       +(1+\log K_0)^2 K_0^{-498}\right]+C_a\alpha T^{-3}\log T .\tag{6}
$$
取 $K,K'$ 如上，参考点为 $x'_0=z(L-\log K')$。以上两种上限在该点的 $Q_i$ 各自固定，在 $p\in(0,K't]$ 用各自固定分母和相应指示积分，都正好等于 1。故可将实际两个被积函数的差减去这两个参考函数的差，再逐段估计。

在 $t\le p\le K't$，从参考点到 $z(L)$ 的长度至多 $C\log K'/\sqrt T$，实际与参考的差之差有非零值时，仍须同时有第 4 节的两个事件。积分代价至多 $4\log K'$。在 $t e^{-n-1}\le p\le t e^{-n}$，$n=0,1,\ldots,\lceil3\log T\rceil$，只需考虑从参考点到 $z(L+n+1)$，长度至多 $C(\log K'+n+1)/\sqrt T$，积分代价至多 $4 e^{-n}$。其余更小 p 值合计至多 $4 T^{-3}$。

各段的必要条件相同，故 (4) 中乘在 $T^{-1}$ 上的 $\log T$ 可分别换成 $\log K'$ 或 $\log K'+n+1$。密度界中的绝对常数不变，所有坐标仍在 358 的矩形内。乘相应积分代价，并用 $\sum_{n\ge0}(n+1)e^{-n}<\infty$，每对相邻上限的代价至多
$$
 C_a\alpha T^{-3}
 +\frac{C_a\alpha^2}{T}(1+\log K)^2 K^2(T^{-1/100}+K^{-500}).
$$
再按几何级数求和得 (6)。该加强避免了在 $K_0$ 不随维数增长时用固定小量去吸收 $\log T$。
