# 492　两种保留依赖性的合并办法

2026-12-14。解析证明草稿，待独立复核。沿用 [490](490-spectral-limit.md) 和 [491](491-convex-replacement.md)。固定 $h_n\to h>1$，$\beta=\mu(\{0\})$。若 $\beta=1$，491 式 (1) 中的早期得分恒为 1，用式 (2) 取全空间可得 $\limsup F_n(1/h_n)\le1/h$。

## 1　剩下的检验使用什么水平

假设 $\beta<1$，把 $\mu$ 去掉原点后归一化为 $\nu$，令
$$
 r=\frac{h-\beta}{1-\beta}>1,\quad
 E=\left\{\sup_{t\ge0} B_\nu(t)\ge r\right\},\quad
 b_*=\beta/h .
$$
$B_\nu$ 乘 $e^{-t}$ 后为非增左连续函数，因为积分用闭门槛。因此上确界可在非负有理数上取。由 491 式 (1)，对任意小的 $\epsilon>0$ 及充分大 $n$，
$$
 F_n(1/h_n)\le \Pr(E\ \text{或}\ Y\notin D_n)+o_\epsilon(1). \tag{1}
$$
确实有限网格上的早期事件包含于 $\{\sup B_\nu\ge r-\epsilon/(1-\beta)\}$，随着 $\epsilon\downarrow0$ 后者递减到 $E$，故概率差趋于零，不要求上确界分布无原子。第 491 篇还给出
$$
 \Pr(Y\in K\cap D_n^c)\le b_*\gamma(K)+\epsilon . \tag{2}
$$

## 2　用早期检验的条件概率

若对任意中心对称开凸柱集 $D$ 有
$$
 r\,\gamma(E\cap D)\le\gamma(D),\tag{3}
$$
就可以对给定辅助数的 $D_n$ 使用 (3)。由 (1)–(2) 对全空间取界，
$$
 \limsup_n F_n(1/h_n)
 \le b_*+(1-b_*)/r=1/h .\tag{4}
$$
若在 $\gamma(D)\ge (1-b_*)/2$ 时 (3) 的右边还可减去固定的 $c>0$，则 (4) 严格。因为 $\mathbb E_{\rm aux}\gamma(D_n)\ge1-b_*-\epsilon$，有固定正概率的辅助数取值满足这个要求。此法适用于 [493](493-two-lines.md)，它不要求 $E^c$ 凸。

## 3　用早期不拒绝事件中的凸区域

假设对每个 $\delta>0$ 都有一个中心对称开凸柱集 $K$，使
$$
 \gamma(E\cap K)\le\delta,\qquad
 \gamma(K^c)\le 1/r-c+\delta ,\quad c\ge0 \text{ 固定}. \tag{5}
$$
由 (1)–(2)，先固定 $K$，令 $\epsilon\downarrow0$，再令 $\delta\downarrow0$，
$$
 \limsup_n F_n(1/h_n)
 \le \limsup_{\delta\downarrow0}
       \big[\gamma(K^c)+b_*\gamma(K)+\delta\big]
 \le 1/h-(1-b_*)c .\tag{6}
$$
此法适用于 [495](495-average-condition.md)。两种做法使用的代数恒等式相同，凸性条件加在不同的位置。

## 4　归一化后很晚才越界的概率趋零

为验证 (5)，记录一个只针对固定 $\nu$ 的事实。对 $\nu(\{0\})=0$ 和任意 $l>0$，
$$
 \Pr\{\sup_{t\ge T} B_\nu(t)\ge l\}\to0
 \qquad(T\to\infty). \tag{7}
$$
首先对任意子测度 $\lambda\le\nu$，总质量 $q$，按线性积分定义 $B_\lambda$。有 $\Pr(\sup B_\lambda\ge l)\le e q/l$。$q>0$ 时对有限时间集，从 $\lambda/q$ 独立抽取 $x_1,\ldots,x_m$，另加相互独立标准正态 $N_i$，使用
$$
 X(x_i)+\sqrt{1-\|x_i\|^2}\,N_i
$$
及权重 $q/m$。固定各 $x_i$ 后，联合分布可用有限维标准高斯表示，故由 [306 式 (4)](../305-309/306-smoothed-maximal.md) 有粗界。给定 $Y$ 后，按抽样大数定律在每个固定时间收敛到 $B_\lambda$。先对严格小于 $l$ 的门槛用粗界，再取递增的有限有理网格并让门槛升至 $l$，即得。$q=0$ 直接成立。

给定任意小的 $q>0$，可选固定有限 $d$ 和 $u>0$ 使 $\nu\{\|P_dx\|<u\}\le q$，这部分以刚才的粗界处理。对其余各项，给定 $Y_1,\ldots,Y_d$ 且长度至多 $M$ 时，条件均值绝对值至多 $M$，剩余方差至多 $1-u^2$。于是对每个整数 $j$ 满足 $z(j)>M$，这部分在 $j$ 处的得分条件期望至多
$$
 2\exp\left(j-\frac{(z(j)-M)^2}{2(1-u^2)}\right).
$$
由正态尾界 $z(j)^2/(2j)\to1$，它可求和。在 $[j,j+1]$ 上得分至多为左端的 $e$ 倍。用 Markov 不等式求和后令 $T\to\infty$，再选 $M$ 足够大、$q$ 足够小，得到 (7)。
