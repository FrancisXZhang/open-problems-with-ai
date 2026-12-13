# 288　用互相弱相关的下标截断

2026-12-13。解析证明草稿。要在 [287](../283-287/287-row-only.md) 中容许每行的强相关邻居数趋于无穷，不能再假设某个固定大小的成功集一定很少见。例如同一个投影复制很多份时，整组可以一起成功。这里让截断阶数也随维数增长。最后的命题见 [291](291-growing-degree.md)。

## 1　两档相关门槛

用 $m$ 表示原下标数，中间系统允许使用 $n\le m$ 个位置。用自然对数。以下四篇共用
$$
\begin{gathered}
 A=\log(1/\alpha),\quad T=\log(m/\alpha),\quad t_0=e^{-T},\quad
 \beta=10^{-5},\quad D=e^{\beta A},\quad \log T\le10^{-7}A,\\
 K=\lceil40T/A\rceil,\qquad J=D^3,\qquad h=t_0D^6,\qquad
 d_0=10^{-6}(A/T)^2,\qquad d=10^{-3}A/T .
\end{gathered}
$$
$Z_i$ 是联合中心高斯变量，方差为 1。记 $G(x)=2\bar\Phi(x),\ z_v=G^{-1}(v),\ a=z_\alpha,\ p_i=G(|Z_i|)$。按 $r_{ij}=|\rho_{ij}|$ 将边分为弱边 $r_{ij}<d_0$、中间边 $d_0\le r_{ij}<d$ 和强边 $r_{ij}\ge d$。弱集要求每对下标间都是弱边。除非特别说明，假设
$$
 \sum_i t_i=\alpha,\quad t_0D^{-3}\le t_i\le t_0 D^3,\qquad
 \#\{j\ne i:r_{ij}\ge d_0\}\le4D^2 . \tag{1}
$$
令 $t=\max_i t_i$。非空集 $S$ 成功指每项均满足 $p_i\le t(S)=\sum_{j\in S}t_j$。用 $I_C$ 表示 $C$ 含有成功集的指示，$I=I_{[n]}$。最大成功集是全部成功集的并，无则取空集，记其大小为 $N_*$。

所有比较均对充分大的 $A$ 一致成立。以下常数均为绝对常数。因为 $K\le41T/A$，对任意固定 $C$，最终有
$$
 C T^{80}\le D,\quad (CK)^{10}\le D,\quad
 20KD^2\le J,\qquad D^{10K}\le e^{0.0041 T}.
$$
分部积分给出 $x\le 2\phi(x)/G(x)\le x+1/x$。因此对 $e^{-T}D^{-3}\le v\le e^{-A/2}$，
$$
 \log(1/v)-\log T\le z_v^2/2\le\log(1/v).
$$
尤其
$$
 (z_h-T^{-1/2})^2/2\ge T-7\beta A=:B .
$$
这些比较保留 $\log T$ 的代价。此处不要求 $\log T=o(A)$。

## 2　两个大集合事件

记 $N_K(v)$ 为 $p_i\le v$ 的弱 $K$ 元集数，$N(v)$ 为达到该门槛的下标数。对任意至多四次的坐标单项式 $P$，允许常数 1，有
$$
 \mathbb E|P|\left(\mathbf1_{\{N_*\ge J\}}+
 \mathbf1_{\{N(Kt)\ge J\}}+N_K(Kt)
 +\mathbf1_{\{N_*\ge K,\ \text{最大成功集为弱集}\}}\right)
 \le e^{-30T}. \tag{2}
$$

**概率。** 在固定弱 $K$ 元集上给投影任选正负号，和的方差至多 $K(1+Kd_0)$。全体达到 $v$ 时，某个符号分支的和至少为 $K z_v$。用正态尾界和 Hölder 不等式，给 $|P|$ 留出 $A/(10T)$ 的指数。它的 $10T/A$ 范数至多 $CT^2$，因为标准正态的 $p$ 范数至多 $C\sqrt p$，此式可由密度积分或偶数矩得到。对 $K\le l\le 2\max(m,K)$，取 $v=lt$，有 $e^{-T}D^{-3}\le v\le e^{-A/2}$，以及
$$
 \frac{\mathbb E|P|N_K(lt)}{l^K}
 \le CT^2(2Tmt)^K (lt)^{-K\theta},\qquad
 \theta=1-\frac{1-A/(10T)}{1+Kd_0}\le0.101 A/T .
$$
因 $mt\le\alpha D^3$ 和 $\log(1/(lt))\le T+3\beta A$，右边至多 $e^{-0.88KA}$。

**计数。** 若 $N(v)\ge J$，依次挑选 $K$ 个不同下标，每次排除前面选过的下标及非弱邻居，每步至少还有 $N(v)/2$ 种选择。因此 $N_K(v)\ge (N(v)/(2K))^K$。在 $N_*\ge J$ 事件上取最小的二进制上端 $l=2^j\ge N_*$，则 $N(lt)\ge N_*>l/2$。若最大成功集为弱集且 $N_*\ge K$，同样选 $l$，此时直接有 $N_K(lt)\ge\binom{N_*}K\ge (N_*/K)^K$。对至多 $CT$ 档求和，再用 $l=K$ 处理另外两项。总上界至多 $CT(4K)^K e^{-0.88KA}\le e^{-30T}$，增大绝对常数即可。

## 3　只在弱集上做高阶容斥

令
$$
 B_V=\sum_{C\subseteq V}(-1)^{|V|-|C|} I_C,\quad
 W=\sum_{3\le |V|<K,\ V\text{ 弱}} B_V,\qquad
 V_0=\sum_{i<j:\ r_{ij}<d} t_i t_j r_{ij}^2 .
$$
$V_0$ **包括中间边**。若 $B_V\ne0$，每个 $i\in V$ 必须在某个子系统中改变拒绝结果。否则按有无 $i$ 配对相消。故 $V$ 在最大成功集内，且每个成员均满足 $p_i\le |V|t$。由第 2 节的计数，
$$
 |W|\le (4J)^K+(8K)^K N_K(Kt).\tag{3}
$$
确实令 $n_0=N(Kt)$，则绝对和至多 $\sum_{3\le k<K}2^k\binom{n_0}k\le(4\max(1,n_0))^K$。当 $n_0\ge J$ 使用弱元组的下界。

另有带符号估计
$$
 \mathbb E\sum_{i<j:\ r_{ij}<d} B_{\{i,j\}}\le-c T V_0,\qquad
 |\mathbb EW|=o(T V_0). \tag{4}
$$
**二项。** 对质量 $t_i,t_j$，令 $u=t_i+t_j,\ b=z_u,\ r=r_{ij},\ \sigma=\sqrt{1-r^2}$，$H(x)=\Pr(|N(rx,\sigma^2)|\ge b)$。按 [270 第 1 节](../268-276/270-weak-coefficients.md)，
$$
 -\mathbb E B_{\{i,j\}}=\sum_{v\in\{t_i,t_j\}}v\int_0^1[H(z_{\ell v})-H(z_{\ell u})]\,d\ell
$$
同重也算两次。$H$ 不减。取较小的 $v$ 及 $3/4\le\ell\le1$，两分位数都在 $[\sqrt{T},2\sqrt T]$，间距至少 $c/\sqrt T$，因为风险率至多 $3\sqrt T$ 且 $u/v\ge2$。对其间的 $x$，由 $r\le 10^{-3}$ 得 $r(b^2+x^2)\le bx$，故
$$
 H'(x)=\frac{r}{\sigma}\phi((b-rx)/\sigma)(1-e^{-2brx/\sigma^2})
 \ge c r^2 bx \phi(b)\ge c r^2 T^{3/2}u .
$$
第一步用 $\phi((b-rx)/\sigma)\ge\phi(b)e^{brx/2}$。积分即得第一式。

**高阶。** 对弱集 $3\le |V|=k<K$，相关子阵 $I_k+E$ 满足 $\|E\|\le Kd_0$。在 $Q=I_k+sE,\ 0\le s\le1$ 上，p 值联合密度是
$$
 (\det Q)^{-1/2}\exp\big[x^\top(I_k-Q^{-1})x/2\big],
 \qquad x_i=\pm z_{p_i}
$$
对所有符号的平均。零点一阶导数平均后消失，因为 $E$ 的对角为零。用 $\|Q^{-1}\|\le2,\ \|I_k-Q^{-1}\|\le2Kd_0$，关于 $s$ 的二阶导数绝对值至多
$$
 C^k\|E\|_F^2(k+\|x\|^2)^2 e^{Kd_0\|x\|^2}
 \le C^k T^2\|E\|_F^2\prod_{i\in V}p_i^{-\epsilon},
 \qquad \epsilon=10^{-3}A/T .
$$
第一式可直接用 [271 第 3 节](../268-276/271-weak-expansion.md) 的密度求导公式和 $(\det Q)^{-1/2}\le2^k$。第二式用 $x_i^2\le2\log(1/p_i)$，$Kd_0\le41\cdot10^{-6}A/T$，多项式乘 $\exp(-10^{-4}A\|x\|^2/T)$ 至多 $CT^2$。

独立时 $\mathbb E I_C=t(C)$，由把单项强制成功后的份额公式可见，见 270 第 2 节。因此独立时 $\mathbb E B_V=0$。在支撑盒 $(0,Kt]^k$ 内用密度的二阶余项和 $|B_V|\le 2^k$，
$$
 |\mathbb E B_V|\le (CK)^k T^2
 \Big(\sum_{\{i,j\}\subseteq V}r_{ij}^2\Big)t^{k(1-\epsilon)} .
$$
逐边求和，除固定边外至多有 $m^{k-2}$ 种选择，$t^2\le D^{12}t_it_j$。相对 $V_0$ 的上界为
$$
 (CK)^k T^2 D^{12}(\alpha D^3)^{k-2}
      \exp\big(\epsilon k(T+3\beta A)\big)
 \le e^{-0.9(k-2)A}.
$$
对 $k\ge3$ 求几何级数得第二式。$V_0=0$ 时各期望恰好为零。只在弱集上求逆。

## 4　全图为弱集时

此时
$$
 F=\mathbb E I\le\alpha-c T V_0 .\tag{5}
$$
确实 $R_*=I-\sum_{|V|<K}B_V$ 在 $N_*<K$ 时为零。其余样本上 $|R_*|\le1+m^2+ m+|W|$，用 (2)、(3) 得 $\mathbb E|P R_*|\le e^{-26T}$。

若 $\mu=\max_{i\ne j}r_{ij}\ge e^{-2T}$，则 $V_0\ge e^{-7T}$，故可用 (4)。若 $0<\mu<e^{-2T}$，按 271 第 3 节从独立阵到原阵作直线插值。由于 $m\mu\le e^{-T}$，全程严格正定，密度二阶导数等于密度乘次数至多四、系数绝对值之和至多 $C m^6\mu^2$ 的多项式。独立点的期望及一阶导数均为零，分别由独立等号和各坐标的偶性得到。故 $|\mathbb E R_*|\le C m^6\mu^2 e^{-26T}=o(V_0)$，这里 $V_0\ge e^{-2T}D^{-6}\mu^2$。$\mu=0$ 或 $n=1$ 直接用独立等号。
