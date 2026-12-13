# 189　任意相关矩阵的小水平上界，项数只进入三重对数

2026-12-13。局部推导草稿，待独立复核。与 [188](188-records.md) 合读。这里改进 [15](../001-050/15-ray.md) 的小水平一阶估计。误差可能为正，不能单独用来证明精确的 Simes 猜想。

## 1　有限参数

沿用 188 的符号。令 $0<\alpha\le1/(2e)$，$B=1/\alpha$，$0<\delta,\epsilon\le1/2$，自然对数写作 $\log$。先取 $L=\log(B/\min_i w_i)$，定义
$$
N=1+\left\lceil\log_2(2(1+L))\right\rceil,\qquad
S=2+\log B+\log N .
$$
则对任意有限个联合标准正态边际，包括奇异及任意正负相关，有
$$
\boxed{\quad
\frac{F(\alpha)}{\alpha}\le
\frac1{(1-\delta)(1-\epsilon/2)}
\left(1+\frac{2e\alpha S}{\delta\epsilon(1-\delta)}\right).
\quad} \tag{1}
$$
可与 [12](../001-050/12-ramps.md) 的一般上界取小。若 $h=(4e\alpha S)^{1/3}\le1/2$，取 $\delta=\epsilon=h$，得到 $(1+h)/((1-h)(1-h/2))$，不超过 $1+7h$。等权时 $L=\log(m/\alpha)$，故对一切满足
$$
\alpha\downarrow0,\qquad \alpha\log(1+\log(1+\log m))\to0
$$
的序列，一致有 $\limsup F(\alpha)/\alpha\le1$。因为 $\log N$ 至多是绝对常数加 $\log(1+\log(1+\log m))+\log(1+\log(1+\log B))$。同一类中的独立模型给出等号。这里的一阶上界不限制秩。

## 2　固定参考项的误差

沿用 188 的任意有限档位 $0\le t_1<\cdots<t_n\le L$，即使只取一部分档也成立。对每个 $i$，把 $0<r_j=|\rho_{ij}|<1$ 的项按
$$
2^{-k-1}<r_j\le2^{-k}\qquad (k=0,\ldots,N-2)
$$
分组。其余 $0<r_j\le l_0=2^{-(N-1)}$ 另作一组，共至多 $N$ 组。以 $W_H$ 表示组 $H$ 的质量，空组不计。令
$$
S_i=\sum_H W_H(2+\log(B/W_H)).
$$
由凹性，若 $p$ 为各组总质量，则 $S_i\le p(2+\log(BN/p))\le S$，总质量为零时 $S_i=0$。对于任意只依赖参考项残差的事件 $E_i$，将证明
$$
\boxed{\quad E[\mathbf1_{E_i}J_i]
\le\frac1{1-\delta}
\left[P(E_i)+\frac{2e\alpha S_i}{\delta\epsilon(1-\delta)}\right].\quad} \tag{2}
$$
取 $E_i$ 为全空间，对所有 $i$ 加权求和，再用 188 式 (1) 就得 (1)。若所用的是全部非空子集的档位，它们不超过第一节选的 $L$。

## 3　证明

对每组用 188 定义的 $M_H$，有
$$
P(M_H\ge y)\le \min(1,eW_H/y)\qquad(y>0). \tag{3}
$$
事实上 $|V_j|$ 除以其标准差只会增加绝对值。对标准化后的残差取组内权重 $w_j/W_H$，若 $M_H\ge y$ 就在水平 $W_H/y$ 成功。有限坐标时上确界在零或某个残差的绝对值处达到。$W_H/y<1$ 时由 12 的 $e$ 倍上界即得，其他情况直接用 1。对非有理权重，可按 [185 第 1 节](185-contracted-circles.md) 的复制及取极限论证。

写 $A=eW_H/(1-\delta)\le B$，对 $u\ge0$，由 (3) 对截断变量积分，
$$
E\min(B,e^{-u}M_H/(1-\delta))
\le A e^{-u}(1+\log(B/A)+u).
$$
对 $u$ 从 0 到无穷积分得 $A(2+\log(B/A))$。所以 188 式 (6) 的期望不超过
$$
\frac{2 e W_H}{\delta(1-\delta)}(2+\log(B/W_H)). \tag{4}
$$
对最后一组，$z(t)^2\le2t$，$R(z(t))\le\sqrt{2t+2}$。前者积分 $R(x)\ge x$ 得到，后者由 $R'(x)<1$ 得 $R(x)<(x+\sqrt{x^2+4})/2\le\sqrt{x^2+2}$，其中 $1-R'(x)$ 是标准正态在右尾条件下的方差。因此
$$
l_0R(z(L))z(L+d_+)\le
\sqrt{1+d_+/(1+L)}\le1+d_+/2 .
$$
对密度 $(1-\delta)b_\delta(d)$，$d_+$ 的均值为 $1-\delta$，故这个因子的平均小于 2。于是 188 式 (7) 对残差和该密度取平均也满足 (4)，只需对截断变量取 $u=0$。

在 188 式 (3) 乘 $\mathbf1_{E_i}$，第一项对残差取期望为 $\epsilon B P(E_i)$。误差项非负，可去掉事件指示，再用 (4) 求和。除以 $\epsilon B$、用 188 式 (2) 和 $\int b_\delta=1/(1-\delta)$，即得 (2)。这里不需要残差事件与各组的 $M_H$ 独立。

## 4　另两种用法

1. 只保留 $q\ge q_0$ 的子集档位时可取 $L=\log(B/q_0)$。其余成功集合只能由 $w_j<q_0$ 的项组成。将这些项单独归一化，按 12，其拒绝概率至多 $e\alpha\sum_{w_j<q_0}w_j$。因此 (1) 右边可用较小的 $L$ 计算，再加 $e\sum_{w_j<q_0}w_j$。选择 $q_0=1/(mB)$ 时这一项最多 $e/B$，故第 1 节关于有限项数的一阶结论也适用于任意实权重，允许极小单项。
2. 若把全部 $0<r_j<1$ 用所有二倍区间分组，只有有限多组非空。可直接取这些组计算 $S_i$，完全不需要最后一组或 $L$。在 (1) 中可用 $\sum_iw_i S_i$ 代替 $S$。因此只要各行的相关系数分组质量满足 $\alpha\sum_i w_i S_i\to0$，不限制 $m$ 的增长速度，一阶结论同样成立。没有证明这条条件自动成立。
