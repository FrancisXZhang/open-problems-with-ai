# 878　多条路径互不相交时的精确矩和分割尺度

2026-12-15。解析证明草稿，待独立复核。沿用 [876](876-scaled-remainder.md) 的 $t_i=\alpha w_i$、$\delta=1-\alpha$、$d^2=\delta^2+\sum_i t_i^2$、$y_i=t_i/d$ 和 $\ell=\log(e/d)$。全表指标集为 $I$，$J$ 是指定的非空支撑。随机映射将指定项以外的质量分配给各指定项，记所得质量为 $T_i$，见 [842 第 1 节](../837-846/842-weighted-pair.md)。

## 1　精确的联合矩

取 $H\subseteq J$，$r=|H|\ge1$。有
$$
 \boxed{\qquad
 \frac{\mathbb E\prod_{i\in H}T_i}{\prod_{i\in H}t_i}
 =\int_0^\infty \frac{u^{r-1}}{(r-1)!}e^{-u}
                           \prod_{j\notin J}(1+ut_j)\,du .
 \qquad} \tag{1}
$$
按 842 的路径表示展开乘积。每项选择一条通往各目标的有序路径，只用指定项以外的标号。相交的路径不可能同时发生。互不相交时，事件独立，计入每条路径的起点质量后，贡献为各终点的质量乘以所有途经外部标号的质量。把 $r$ 条路径按终点顺序拼接，一个给定的长 $l$ 外部无重复序列有 $\binom{l+r-1}{r-1}$ 种切割，空段允许。对给定的无序外部标号集，其系数为 $l!\binom{l+r-1}{r-1}$，等于右边相应积分。这是对无条件随机映射取期望。

## 2　按总次数选择尺度

给定整数 $n\ge1$，定义
$$
 g(u)=u-\sum_{i\in I}\log(1+u t_i),\qquad
 g(s)=n,\qquad x_i=\min(1,s t_i).
$$
因为 $g(0)=0$、$g'\ge\delta>0$ 且 $g$ 凸，存在唯一正根 $s$，且 $u\ge s$ 时 $g(u)\ge nu/s$。由 (1)，补入所有缺少的因子后，在 $s$ 处分开积分，可得
$$
 \frac{\mathbb E\prod_{i\in H}T_i}{\prod_{i\in H}t_i}
 \le \frac{s^r}{r!}+(s/n)^r
 \le 2 e^r(s/r)^r,\qquad 1\le r\le n. \tag{2}
$$
末步可用 $r^r/r!\le e^r$。特别是求 $r$ 次混合偏导带来的 $r^r$ 在这里被抵消。

有
$$
 s\le4n/d,\quad \sum_i x_i\le4n/d,\qquad
 \boxed{\quad \sum_i x_i^{2-\lambda}\le 4 e n
 \quad(0\le\lambda\le1/\ell).\quad} \tag{3}
$$
事实上，对 $z\ge0$，
$$
 z-\log(1+z)\ge\frac{z^2}{2(1+z)}
 \ge\frac14\min(1,z)^2.
$$
因此 $\sum x_i^2\le4n$，且
$$
 g(u)\ge\delta u+\frac{u^2\sum_i t_i^2}{2(1+ud)} .
$$
代入 $u=4n/d$，若 $\delta\ge d/2$ 则第一项至少 $2n$，否则第二项至少 $6n^2/(1+4n)\ge n$。故 $s\le4n/d$，且 $\sum x_i\le s$。在一次和二次之间用 Hölder，得到 $\sum x_i^{2-\lambda}\le4n d^{-\lambda}\le4e n$。

## 3　独立模型中的投影

对支撑为 $J$ 的全偶多指标 $\nu$，$\sum_i\nu_i=2n$，$k=|J|\le n$。用 [870 第 1 节](../869-873/870-normalized-integral.md) 的独立投影 $P_\nu$。任取 $0<\theta\le1/4$，有
$$
 \boxed{\quad
 |P_\nu|\le\delta\,2^{32n}\theta^{-n-k}
                          \prod_{i\in J}x_i^{1-\theta}.
 \quad} \tag{4}
$$
如 [876 第 1 节](876-scaled-remainder.md)，分割参数在整个质量长方体上固定。这次取 $a_i=s t_i$，只在 $a_i<1$ 的位置允许求导。仍对有序接受积分先约去末因子，使用 [870 第 2 节](../869-873/870-normalized-integral.md) 的复扰动和互不重叠的实积分域。含 $r\ge1$ 个求导位置的一项中，求导的数值常数 $2^{15r}$ 之外的代价为
$$
 r^r \left(\prod_{i\in H} a_i^{-\theta}\right)
                      \mathbb E\prod_{i\in H}T_i
 \le 2e^r\prod_{i\in H}a_i^{1-\theta}
$$
以及每次分档求和的 $1/\theta$。由 $2e^r\le16^r$，870 式 (2) 的数值常数仍足够。其余位置直接展开端点。没有求导位置时无需 (2)，也有相同估计。这样得到 (4)。

取 $\theta=1/(32\ell)$，(4) 可写成
$$
 |P_\nu|\le\delta\,2^{42n}\ell^{2n}\prod_{i\in J}x_i^{1-\theta}.
$$
这里选择 $\ell$ 的目的在于 (3) 对损失少量幂次的平方和依然线性依赖 $n$。
