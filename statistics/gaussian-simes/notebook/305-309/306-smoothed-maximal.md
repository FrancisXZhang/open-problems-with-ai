# 306　高斯条件过线比例的极大不等式

2026-12-13。解析证明草稿，接 [305](305-tangent.md)。凸集比较沿用 [04 第 5 节](../001-050/04-critical.md) 的思路。相关的积分过线计数见 [Zijian Wei 的预印本，第 2 节](https://arxiv.org/pdf/2611.40273#page=3)。本篇给出条件正态尾概率的比较，需要剩余方差的下界。

## 1　凸集上的停止比较

设 $Y$ 是任意有限维标准正态，$V_1,\ldots,V_N$ 是其非负偶凸函数，均值 1。假设对任意中心对称凸集 $K$，
$$
 \mathbb E[\mathbf1_K(Y)V_{j+1}(Y)]\le
 \mathbb E[\mathbf1_K(Y)V_j(Y)] . \tag{1}
$$
给定正门槛 $a_j$，令 $\tau$ 为首次出现 $V_j(Y)\ge a_j$ 的下标，没有则取无穷。于是
$$
 \sum_{j=1}^N a_j\Pr(\tau=j)\le 1 .\tag{2}
$$
确实，当前还未过线的集合是前面各个严格下水平集的交，仍为中心对称凸集。在这个集合上从 $V_j$ 换成 $V_{j+1}$，期望不增。其余位置保留首次越线的值。最后未越线的部分也非负，得到 (2)。

用到的切片事实如下。若 $X$ 是 $Y$ 的单位投影，$\Pr(Y\in K\mid X=x)$ 可取偶且在 $x\ge0$ 不增的版本。沿正交补积分，中心对称性给偶性，凸集指示与正交补高斯密度的乘积对数凹，由 Prékopa 边际定理给出对数凹性。正交补零维时直接用区间。给 $Y$ 添加独立标准正态，改用柱集 $K\times\mathbb R$，结论相同。

## 2　条件过线比例

采用 305 的 $a,h_0,b,\sigma,\epsilon$ 和任意 $h\ge h_0$。给定 $v_i\in\mathbb R^d,\ \|v_i\|\le b$ 以及 $w_i>0,\sum_i w_i=1$，定义
$$
 B_s(Y)=\frac{\sum_i w_i\Pr_N\big\{|\langle v_i,Y\rangle+
 \sqrt{1-\|v_i\|^2}\,N|\ge s\big\}}{G(s)},\qquad
 e_s=\epsilon f_s/2>0 ,
$$
其中 $N$ 是另取的标准正态，$f_s=G(s/\sigma)/G(s)$。只对单项取条件概率。若实际残差彼此相关，其联合分布无需在此处指定。

给定任意有限递增网格 $s_1,\ldots,s_N\in[a,\infty)$，将
$$
 E=\{\exists j:\ B_{s_j}\ge h-e_{s_j}\},\qquad
 E_U=\{\exists j:\ s_j\le U,\ B_{s_j}\ge h-e_{s_j}\}.
$$
则对每个 $U\ge a$，
$$
 \boxed{\quad h\Pr(E)+e_U\Pr(E_U)\le1.\quad}\tag{3}
$$

证明时取独立于 $Y$ 的标准正态 $N'$，令
$$
 X_i=\langle v_i,Y\rangle/b+\sqrt{1-\|v_i\|^2/b^2}\,N',\qquad
 V_s(Y)=\sum_i w_i\mathbb E[U_s(X_i)\mid Y].
$$
$X_i$ 各自是扩大空间内的单位高斯投影。$V_s$ 非负，关于 $Y$ 偶且凸，均值 1。对每个凸集 $K$ 如上，先给定 $X_i$，用切片事实及 305 式 (6)，再求和即得 (1)。又
$$
 B_s(Y)=\sum_i w_i\mathbb E[F_s(X_i)\mid Y],
$$
因为 $bX_i+\sigma E'$ 在给定 $Y$ 时有需要的均值和方差，这里 $E'$ 为再取的独立标准正态。由 305 式 (7)，$B_s\ge h-e_s$ 蕴含 $V_s\ge h+e_s$。于是用 (2) 及 $e_s$ 递减，首次 $V$ 过线额外给出 $e_U$ 乘在 $U$ 前已越线的概率，得到 (3)。此处不需要 $B_s$ 和 $V_s$ 在同一时刻首次过线。

取加密的有限网格覆盖可数稠密集。$B_s$ 连续，故对 $\{\exists s\ge a:B_s\ge h\}$，每一有限见证都可改为附近网格点满足 $B_s>h-e_s$。对早期见证先取 $U+\varepsilon'$ 再令 $\varepsilon'\downarrow0$。从而
$$
 h\Pr\{\exists s\ge a:B_s\ge h\}
 +e_U\Pr\{\exists s\in[a,U]:B_s\ge h\}\le 1.
$$
该事件若有正概率，就存在有限 $U$ 使第二项为正。因此过线概率严格小于 $1/h$。网格版 (3) 还为将条件均值替换成实际过线人数留出空间。

## 3　另一个用途，少量无结构指标

对任意一批单位高斯投影 $Z_i$、权重 $w_i>0$，记这批总权重为 $\zeta$。对 $l>0$ 有
$$
 \Pr\left\{\exists s\ge0:\sum_i w_i\mathbf1_{\{|Z_i|\ge s\}}\ge l G(s)\right\}
 \le e\,\zeta/l . \tag{4}
$$
这是本篇使用的粗界，和 [12](../001-050/12-ramps.md) 所述的 $e$ 倍界一致。为方便核查给出加权推导。$\zeta=0$ 或 $l\le e\zeta$ 时显然。否则过线需要 $T(s)=-\log G(s)>1$。$T$ 非负、递增且凸，$T(|Z_i|)$ 服从均值为 1 的指数分布。对 $r\ge0$，令
$$
 V_r=\zeta^{-1}\sum_i w_i e^r(T(|Z_i|)-r)_+.
$$
它非负偶凸且均值 1。对单个指数变量 $z$，倾斜密度 $e^r(z-r)_+ e^{-z}$ 是固定的密度 $u e^{-u}\mathbf1_{\{u\ge0\}}$ 右移 $r$，故由切片事实得到 (1)。过线时 $r=T(s)-1$ 使 $V_r\ge l/(e\zeta)$。用 (2) 和连续性，先在稠密网格取稍小的门槛再取极限，得到 (4)。若一批为空则其过线事件为空。
