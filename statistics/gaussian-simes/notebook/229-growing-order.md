# 229　等权时按平均相关平方选择展开阶数

2026-12-13。解析草稿，未独立复核。此处回到原来的等权问题。设 $A=\log(1/\alpha),\ t=\alpha/m,\ L=\log(1/t),\ r_{ij}=|\rho_{ij}|$，取
$$
 \mu=\max_{i\ne j}r_{ij},\qquad
 \eta=m^{-2}\sum_{i\ne j}r_{ij}^2,\qquad \beta=\mu L.
$$
若仅一项，则定义 $\mu=\eta=0$。设 $F=P(\exists j:p_{(j)}\le jt)$，其中 $p_i=2\Phi(-|Z_i|)$ 且 $Z$ 为任意联合中心高斯向量，边际方差均为 1。下文拟证，存在绝对常数 $c,\alpha_0>0$，对任意有限 $m$，
$$
 0<\alpha\le\alpha_0,\quad
 \beta\le\frac{A^2}{1000(A+\log L)}
 \quad\Longrightarrow\quad F\le\alpha-c\alpha^2 L\eta . \tag{1}
$$
相关符号及全矩阵秩任意。举例说，给定任意固定 $\gamma>0$，当 $m\le\alpha^{-\gamma}$ 时，$\mu\le1/[2000(1+\gamma)]$ 在充分小水平下即足够。这里允许 $\gamma>1$，代价是要限制最大相关，与 [228](228-four-fifths.md) 的适用范围不同。

## 1　容斥、独立消去与成对主项

沿用 [225](225-triangle-cost.md) 的 $A_S,B_T,P_{ij}$，每项权重取 $1/m$，其中 $A_S$ 固定使用全局步长 $t$。有
$$
 A_{[m]}=\sum_{\varnothing\ne T\subseteq[m]}B_T,\qquad
 \sum_{|T|\le2}\mathbb E B_T=\alpha-D,\qquad D=\sum_{i<j}P_{ij}.
$$
当 $\eta=0$ 时是独立等号。以下假设 $\eta>0$。对 $r=r_{ij}\le1/1000$，有 $P_{ij}\ge c t^2 L r^2$，于是 $D\ge c'\alpha^2 L\eta$。为核对 $L$ 因子，取 $b=z_{2t}$，$z_v=G^{-1}(v)$，$G=2\bar\Phi$。在 225 第 1 节的导数积分取 $\ell\in[3/4,1]$，$z_{2\ell t}\le x\le z_{\ell t}$，有 $b\asymp\sqrt L,\ b\le x\le2b$，区间长至少 $c/b$。因 $r(b^2+x^2)<bx$，
$$
 \phi((b-rx)/\sqrt{1-r^2})\ge\phi(b)e^{brx/2}.
$$
用 $\phi(b)\ge bt$ 和 $e^{y/2}(1-e^{-2y})\ge c y$ 对 $y=brx$，积分得所需界。

令 $|T|=k$。$B_T$ 的支撑要求所有 $p_i\le kt$，并有 $|B_T|\le2^k$。当 $k\ge2$，它在该 p 值立方体上对 Lebesgue 测度的积分为零。这由支撑限制和独立时 $\mathbb E A_S=|S|t$ 得到。特别地，每一个固定正负号分支都能从相对密度中减去一个常数。

## 2　含角点消去的局部密度估计

令 $k\mu\le1/10$，$R_T=I+E$ 为 $T$ 的相关子阵，$C_b=I+bE,\ 0\le b\le1$。这里 $b$ 是插值参数。记 $\omega^2=\|E\|_F^2,\ M_T=\sum_{i<j\in T}r_{ij}$。下列常数 $C$ 均为绝对常数，可逐行增大。对 $t\le v\le\alpha$ 有
$$
 P(p_i\le v,\ i\in T)\le C^k v^k e^{2L M_T}. \tag{2}
$$
当 $k\ge2$ 时另有
$$
 |\mathbb E B_T|\le C^k(kt)^k L(1+\beta)\omega^2 e^{2L M_T}. \tag{3}
$$

记相对于独立正态密度的比值为 $f_b(y)$，$Q_b=\log f_b$。由 $C_b^{-1}\succeq I-bE$ 和特征值界，
$$
 f_b(y)\le C^k \exp\left(\tfrac12\sum_i d_i y_i^2\right),\qquad
 d_i=\sum_{j\in T,\ j\ne i}r_{ij}\le1/10 .
$$
在 $p_i\le v$ 上写 $p_i=v e^{-u_i}$，固定符号时 $|y_i|=z_{p_i}$。令 $l=\log(1/v)$，$U=\sum u_i$。有 $y_i^2\le2(l+u_i)$。在独立均匀测度限制到此立方体并归一化后，$u_i$ 独立且各为均值 1 的指数变量。因此
$$
 f_b(y)\le C^k e^{2L M_T+U/10}.
$$
积分得 (2)。

为证 (3)，取 $v=kt$，令 $y^*$ 为相同符号下每个绝对值都等于 $z_v$ 的角点。由正态风险率至少为 $z_v\ge\sqrt l$，有 $\|y-y^*\|\le U/\sqrt l$。在线段 $y^*$ 至 $y$ 上，以上密度上界仍然成立。写 $P=C_b^{-1}$，有
$$
 \partial_b Q_b=\tfrac12(-\operatorname{tr}(PE)+y^\top PEPy),\qquad
 \partial_b^2 Q_b=\tfrac12\operatorname{tr}(PEPE)-y^\top PEPEPy.
$$
对线段上的点 $z$ 写 $N=k+\|z\|^2$。因为 $\|P\|\le2$，上两项的模分别至多 $C\omega N,C\omega^2 N$，对空间变量求梯度后分别至多 $C\omega\sqrt N,C\omega^2\sqrt N$。再用 $\|\nabla Q_b\|\le2k\mu\sqrt N$ 得
$$
 \|\nabla\partial_b^2 f_b(z)\|
 \le C f_b(z)\omega^2 N^{3/2}(1+k\mu N).
$$
其中 $N\le3l(k+U)$。将 $\partial_b^2 f_b(y)$ 减去 $\partial_b^2 f_b(y^*)$，由线段积分得到上界
$$
 C^k e^{2L M_T+U/10}\omega^2 l(1+\beta)(1+k+U)^5 .
$$
乘 $|B_T|$ 在立方体积分。利用 $(1+k+U)^5\le C^k e^{U/4}$ 和 $\mathbb E e^{(1/10+1/4)U}\le C^k$，得到 (3) 右侧。被减去的常数由第 1 节消去。独立点的期望和一阶导数均为零，后者由符号对称性。对 $b$ 积分两次即得 (3)。求导可在每个固定子阵先行，因特征值一致有界且远离零。这个步骤将未消去前可能出现的 $L^2$ 减成 $L(1+\beta)$。

## 3　可变阶的平均指数因子

令 $H=\log(1/\eta)$。若 $H\le10L$，取 $K=\lceil8+2H/A\rceil$。这时 $K\le29L/A$ 且 $K\mu\le29/1000$。以下对 $k\le\min(m,K)$ 证明
$$
 \begin{aligned}
 \sum_{|T|=k} e^{2L M_T}&\le C^k\frac{m^k}{k!}e^{0.04kA},\\
 \sum_{|T|=k}\omega_T^2 e^{2L M_T}&\le C^k\frac{m^k}{k!} \eta e^{0.04kA},
 \end{aligned} \tag{4}
$$
其中 $\omega_T^2=\sum_{i\ne j\in T}r_{ij}^2$。

在 $k$ 个位置上独立均匀抽取下标，暂且允许重复，并约定同一下标相遇时边权为 0。保留互异情形后乘 $m^k/k!$ 即还原子集和，因非负可先算全部抽法。

若 $H\le A+8\log L$，则 $K\le11+16(\log L)/A$。于是 $K\beta\le0.016A$，故 $2L M_T\le kK\beta\le0.016kA$。另有 $\mathbb E\omega_T^2=k(k-1)\eta$，得 (4)。

设 $H>A+8\log L$。在位置对之间只将边权大于 $1/(kL)$ 的对连边。若最大匹配有 $d$ 条边，它的 $2d$ 个端点覆盖所有边，因此图中至多有 $2dk$ 条边。其余小边贡献至多 $k$，故
$$
 2L M_T\le k+4dk\beta .
$$
固定 $d$ 个互不相交的位置对，连边事件独立，单条概率至多为 $k^2 L^2\eta$。枚举匹配至多 $k^{2d}$ 种。因此指数的期望至多为
$$
 e^k\sum_{d\ge0}\left(k^4 L^2\eta e^{4k\beta}\right)^d.
$$
取 $A\ge29$，则 $k\le L$。又 $K\le11H/A$，故 $4k\beta\le0.044H$，而 $6\log L<3H/4$。几何比小于 $e^{-H/5}$。这样得到第一式。

第二式先指定 $\omega_T^2$ 中的一个有序位置对。将所有触及这两个位置的边都从指数中去掉，损失倍数至多 $e^{4k\beta}\le e^{0.004kA}$。被指定的平方因子期望为 $\eta$，与余下位置独立。剩余图仍可用原来的 $1/(kL)$ 作连边界限，沿用上面的期望界。乘上至多 $k^2$ 种指定方式得第二式。

若 $H>10L$，则 $\mu\le m\sqrt\eta\le e^{-4L}$，连全阵都满足 $m\mu\le1/10$。此时取 $K=m+1$，对全部 $k\le m$ 直接用 $2L M_T\le k m\mu L\le k$ 即有 (4)。

## 4　尾部只看第 $K$ 档附近或更大的计数

由 (3)、(4) 及 $k^k/k!\le e^k$，
$$
 \sum_{3\le |T|<K}|\mathbb E B_T|
 \le L(1+\beta)\eta\sum_{k\ge3}(C\alpha^{0.96})^k
 =o(\alpha^2 L\eta),
$$
因为 $\beta\le A/1000$。若 $K>m$ 已结束。否则必有 $H\le10L$。记 $N(v)=\#\{i:p_i\le v\}$，截断余项为 $R_K=A_{[m]}-\sum_{|T|<K}B_T$。逐样本地
$$
 |R_K|\le\mathbf1_{\{\exists j\ge K:N(jt)\ge j\}}+
           (1+3^K)\binom{N(Kt)}K. \tag{5}
$$
确实，若 $N(Kt)<K$，截断部分正好是只使用 $p_i\le Kt$ 的那些坐标的完整容斥。它捕捉所有大小小于 $K$ 的成功集合。若 $N=N(Kt)\ge K$，用 $|B_T|\le 2^{|T|}$ 和 $\binom Nj\le\binom NK\binom Kj$ 对 $j<K$ 相加即可。

由 (2)、(4)，对 $K\le q\le m$，
$$
 \mathbb E\binom{N(qt)}K\le
 \frac{(Cq\alpha^{0.96})^K}{K!}.
$$
把 $[K,m]$ 按 $[2^s K,2^{s+1}K]$ 分段并在 $m$ 截断，令 $q$ 为各段的右端点。若其中某档 $j$ 成功，则 $N(qt)\ge\max(K,q/2)$。所以 $\binom{N(qt)}K\ge(q/(2K))^K$。段数至多 $C L$。用期望上界求和，并对 (5) 第二项取 $q=K$，得到
$$
 \mathbb E|R_K|\le C L(C'\alpha^{0.96})^K=o(\alpha^2 L\eta).
$$
最后一步对充分大的 $A$ 用 $C'\alpha^{0.96}\le\alpha^{0.9}$ 及 $K\ge8+2H/A$。将两段误差与成对余量比较，得 (1)。

以上没有控制 $\mu L$ 显著大于 $A^2/(A+\log L)$ 的情形。尤其没有得到任意固定弱相关上界在所有维数下的小水平猜想。最应反查的是 (3) 中按符号分支扣掉角点值，(4) 的有放回抽取与去掉两个指定位置，以及 (5) 的逐样本截断。
