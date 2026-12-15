# 713　有限最小元的权重矩阵与方向间隔

2026-12-15。条件定理，解析证明草稿待独立复核。以下只对 [712](712-finite-minimum.md) 的修正问题。把 $Q$ 视为 $c,a_1,\ldots,a_n$ 的函数，方向固定。记 $a_0=c,\ H=\sum_{i=0}^n a_i$，$J_i=J(u_i)$。此处 $n$ 可以随 $\epsilon$ 变化。

## 1　全体已有权重都能双向变动

在每一个这样的最小元处，有
$$
 \boxed{\qquad
 Q_c=0,\quad Q_{a_i}=-J_i\ (i>0),\quad
 \nabla^2 Q\succeq2\epsilon\,\operatorname{diag}(0,1,\ldots,1).
 \qquad} \tag{1}
$$
第一式由 $c$ 是内点，第二式由 [650](../650-652/650-one-point-increment.md)。[615 式 (2)](../615-629/615-critical-density.md) 和 [616 式 (1)](../615-629/616-critical-test.md) 将 $Q$ 写成下述开单纯形上的积分，令 $v_0=1-\sum_{i>0}v_i$，
$$
 Q=\int W(v)\,dv,\qquad
 W(v)=
 \frac{\Pr\{\text{按质量 }v_1,\ldots,v_n\text{ 全表接受}\}}{(2\pi)^{n/2}}
 \frac{\prod_{i>0}a_i}{\prod_{i\ge0}v_i^{3/2}}
 \exp\left(\frac{H^2}2-\sum_{i\ge0}\frac{a_i^2}{2v_i}\right).
$$
积分中的概率只依赖 $v$ 及方向，在点的正参数邻域内每个固定阶导数都有可积支配，因每个 $v_i$ 在零端有负指数。任意有限 $n$ 这样处理即可。对同一组方向沿任意实向量取正负微小增量，两个 $F_\epsilon$ 的和减两倍原值非负。奖励中 $\epsilon\sum a_i^2$ 给出 (1) 的下界，其余部分为凸函数，二阶对称差非负。这也处理了恰有 $a_i=\epsilon$ 的情况，那里奖励可能没有普通二阶导数。这里不对全新的方向取负增量。

记 $\mathbb E_*$ 为密度 $W/Q$ 下的平均，$U_i=a_i/v_i$，$\iota_i=\mathbf1_{\{i>0\}}$，$b_i=Q_{a_i}/Q$，$a_0$ 的导数指 $c$ 导数。对密度求导得到有限矩条件
$$
 \begin{aligned}
 \mathbb E_* U_i &= H+\iota_i/a_i-b_i,\\
 \frac{\nabla^2 Q}{Q}
 &=bb^\top+\mathbf1\mathbf1^\top
  -\operatorname{diag}\left(\frac{\iota_i}{a_i^2}+\mathbb E_*\frac1{v_i}\right)
  +\operatorname{Cov}_*(U).
 \end{aligned} \tag{2}
$$
特别是 $\mathbb E_*[1/v_0]=H/c$。由 [622 式 (5)](../615-629/622-critical-minimum.md) 有 $Q>0$。此处的倾斜分布已计入接受概率，直接在无此因子的单纯形分布上计算会改变等式。

## 2　两条直线的二阶式

取 $i,j>0$ 不同，沿 $a_i$ 增、$a_j$ 减的方向。以 $p,q,F$ 和 $I$ 表示 [690](../690-698/690-spherical-transfer.md) 的有序端点、区间指示量和区间积分。由 (1) 和 [665 第 2 节](../653-670/665-signed-directions.md) 的对称差公式，有
$$
 2\mathbb E\mathcal A_\nu(F,F)
 = Q_{a_i a_i}+Q_{a_j a_j}-2Q_{a_i a_j}\ge4\epsilon. \tag{3}
$$
具体可在两条直线上分别给 $f$ 赋值 $A/a_i,-A/a_j$，其余为零。二次型与整体符号无关。用 [665](../653-670/665-signed-directions.md) 这里只取展开恒等式，所需的相关下界由 [712 第 1 节](712-finite-minimum.md) 对各个正质量方向提供。也可用 [659 式 (1)](../653-670/659-joint-variation.md) 的系数比较普通 Taylor 多项式。

因此 [690 式 (2)](../690-698/690-spherical-transfer.md) 左边还可加 $4\epsilon$。该篇第 2、3 节的积分比较均可保留这项，得到
$$
 I(u_i,u_j)+4\epsilon
 \le C_0\mathbb E\left[
  p^{-1-\eta} e^{-B^2/16}
  \mathbf1_{\{q-p\ge\delta p/(1+B)^2\}}\right]. \tag{4}
$$
这里 $B=\sup_t A\nu([0,t])/\sqrt t$。为核对系数，按 [667 式 (1)](../653-670/667-square-difference.md)，局部项减平方差项等于 (3) 的左边。而在 [690 第 3 节](../690-698/690-spherical-transfer.md) 中窄区间的局部项扣除平方差项至多为该部分 $I$ 的负值，把宽区间的 $I$ 也移到右边并放大常数即可。

常数 $C_0,\eta,\delta>0$ 对这些最小元一致。原因是 [684](../676-689/684-cancel-first-moment.md) 的核估计只使用紧正参数和固定幂次，[685 第 2 节](../676-689/685-uniform-origin.md) 的一致幂次和 [690](../690-698/690-spherical-transfer.md) 的矩界只再用共同相关下界。第 1 节的局部化在这里可以省去。每个已有原子处所需的定性可积性也可直接用 $B\ge a_i/\sqrt{P_{u_i}}$，这一步的常数无需一致。

## 3　不随方向数变化的间隔估计

设 $\sigma=\sqrt{1-\langle u_i,u_j\rangle^2}$，可改号后将两个投影写成 $X,Z=\sqrt{1-\sigma^2}X+\sigma W_1$，其中 $X,W_1$ 独立标准正态。取
$$
 L=1+\log(1/\epsilon).
$$
在 $B+|X|+|W_1|>K\sqrt L$ 上，(4) 右边的贡献至多 $C_1e^{-c_1 K^2 L}$。对 $B$ 大的部分提出一半指数；另一半与 $p^{-1-\eta}$ 的乘积有一致有界的 $1+\eta$ 次矩，见 [655 第 1 节](../653-670/655-gaussian-boundary.md) 及 [685 式 (1)](../676-689/685-uniform-origin.md)，指数常数减半只需放大乘法常数。对其余两部分用正态尾界及 Hölder 不等式。固定 $K$ 足够大，该项小于 $2\epsilon$。故必有一份未超界样本满足 (4) 的区间条件。于是
$$
 c_2/L\le\log(q/p)
 \le(1+|X|+|Z|)|X-Z|\le C_2\sigma L
$$
由 [678](../676-689/678-narrow-levels.md) 的正态尾对数导数界。得到
$$
 \boxed{\qquad \sigma\ge c_3/(1+\log(1/\epsilon))^2 .\qquad} \tag{5}
$$
因此在固定修正量下，所有不同方向对的绝对相关都与 1 隔开。估计 (5) 不排除当修正量趋零时方向聚集，也不保证 Gram 矩阵正定。
