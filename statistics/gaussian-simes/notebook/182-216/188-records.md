# 188　按首次超过给定高度的档位分配，用相邻记录控制减少量

2026-12-13。证明草稿，未独立复核。这是一般秩、任意正权重的概率上界方法。所得上界允许正误差。定量结果见 [189](189-log-scales.md)。本篇只用一维条件积分和确定性不等式。

## 1　软门槛和记号

设 $Z_j=\langle u_j,Y\rangle$，$Y$ 是有限维标准高斯，$u_j$ 是单位向量，正权重 $w_j$ 合计 1。记
$$
G(x)=2\bar\Phi(x),\quad T(x)=-\log G(x),\quad
z(t)=T^{-1}(t),\quad R=T',\quad x,t\ge0.
$$
由 $R(x)=\phi(x)/\bar\Phi(x)>x$，$R'(x)=R(x)(R(x)-x)>0$，故 $T$ 凸。每项 $T(|Z_i|)$ 都服从均值 1 的指数分布。

写 $B=1/\alpha$，取 $0<\delta,\epsilon<1$。令
$$
f_t(y)=\exp\left(-\frac{R(z(t))}{\delta}(z(t)-y)_+\right),\qquad
S_t=e^t\sum_j w_j f_t(|Z_j|).
$$
取任意有限个不同档位 $0\le t_1<\cdots<t_n\le L$。原检验可取所有非空子集质量 $q$ 对应的 $t=\log(B/q)$，可再补任意多档。若某个子集成功，便有一个档的 $S_t\ge B$。这里没有作离散近似。

对每个 $h\in I=[(1-\epsilon)B,B]$ 依次查找第一个满足 $S_t\ge h$ 的档位 $t(h)$，没有则记为空。在这个档位给 $i$ 的分数为 $e^{t(h)} f_{t(h)}(|Z_i|)$，空时为零，不包括权重。对 $h$ 作均匀平均，得 $J_i$。记 $F$ 为原拒绝概率，当档位覆盖所有可能成功时有
$$
(1-\epsilon/2)B F\ \le\ \sum_i w_i E J_i . \tag{1}
$$
因为拒绝时每个高度都能找到档位，分数的加权和至少为 $h$。若只覆盖某一类成功，左边改为该类成功的概率即可。

## 2　某一项的期望是沿不同斜线的记录增量

固定 $i$，分别给各个方向调号，再用第 $i$ 项的符号调整整个样本，得到
$$
x=|Z_i|,\qquad |Z_j|=|r_j x+V_j|,\quad r_j=|\langle u_i,u_j\rangle| .
$$
残差向量 $V$ 独立于 $x$，$V_i=0$，每个 $V_j$ 的方差为 $1-r_j^2$。记 $S_t(x)$ 为固定残差后代入这组绝对值得到的分数。定义
$$
D=\epsilon B,\qquad
P_k(x)=\min\{D,(S_{t_k}(x)-(1-\epsilon)B)_+\}.
$$
选中第 $k$ 档的高度长度为
$$
A_k(x)=\big[P_k(x)-\max_{\ell<k}P_\ell(x)\big]_+
$$
（空集最大值按零）。对每个 $k$ 在 $x$ 的积分里换元 $d=T(x)-t_k$。因为 $T$ 凸，
$$
e^{t_k-T(x)} f_{t_k}(x)\le
b_\delta(d):=\exp(-d-(-d)_+/\delta),\qquad
\int_{\mathbb R} b_\delta(d)\,dd=\frac1{1-\delta}.
$$
于是
$$
E[J_i\mid V]\le\int_{\mathbb R} b_\delta(d)
\frac1D\sum_{k:\ t_k+d\ge0}A_k(x_k)\,dd,\qquad x_k=z(t_k+d). \tag{2}
$$
这里 $x_k$ 随 $k$ 增大。若只想在某个残差事件上计算左侧，可直接给两边乘它的指示。

## 3　只经过新增量为正的档

固定 $d,V$，把 (2) 中 $A_k(x_k)>0$ 的下标从小到大列作 $k_1,\ldots,k_p$。令 $x^{(s)}=x_{k_s}$，$t^{(s)}=t_{k_s}$。则
$$
\sum_k A_k(x_k)\le
D+\sum_{s=1}^{p-1}
\big[P_{k_s}(x^{(s)})-P_{k_s}(x^{(s+1)})\big]_+ . \tag{3}
$$
确实，第一项至多为 $P_{k_1}(x^{(1)})$。第 $s+1$ 个正增量至多为
$P_{k_{s+1}}(x^{(s+1)})-P_{k_s}(x^{(s+1)})$。
把每一个较早的档在两个位置的差单独留下，其余望远镜求和即得 (3)。$p=0$ 时直接成立。重要的是在右边沿 $s$ 增加时，档位和位置同时增加。若每次都去找所有较早档中分数最大的档，这个性质没有保证。

## 4　把相关绝对值在同一倍数范围内的项放在一起

只需处理 $0<r_j<1$ 的项。$r_j=0$ 不随 $x$ 改变，$r_j=1$ 没有残差且绝对值随 $x$ 增加。对一组下标 $H$ 写
$$
M_H=\sup_{y\ge0}\frac{\sum_{j\in H}w_j\mathbf1_{\{|V_j|\ge y\}}}{G(y)},\qquad
W_H=\sum_{j\in H} w_j.
$$
固定 $t$，记 $z=z(t)$，$R_z=R(z)$。只有在 $r_j x+V_j<0$ 时该项能贡献负导数。其对应的得分和满足
$$
e^t\sum_{\substack{j\in H\\r_j x+V_j<0}}w_j f_t(|r_j x+V_j|)
\ \le\ \frac{M_H}{1-\delta}\exp(-l R_z x)\qquad(r_j\ge l\ge0,\ j\in H). \tag{4}
$$
证明是用独立均值 1 的指数变量 $E$，写 $f_t(y)=P(y\ge z-\delta E/R_z)$。对这些负号项，必须有 $|V_j|\ge z+l x-\delta E/R_z$。把 $G$ 在负轴延拓为 1，则任意实数 $v$ 都有
$G(v)/G(z)\le e^{-R_z(v-z)}$。非负轴用 $T$ 的凸性，负轴用在零点的同一界。用 $M_H$ 估计质量后，积分 $e^{\delta E}$ 得 (4)。

若 $l\le r_j\le2l$ 且 $l>0$，在 $P_k(x)$ 未被截断处，这组项给出的下降速率上界为
$$
\frac{2lR_z}{\delta}\min\left\{B,\frac{M_H}{1-\delta}e^{-l R_z x}\right\}. \tag{5}
$$
因为未截断时总分至多为 $B$，单项在下降段的导数绝对值至多是得分乘 $r_j R_z/\delta$。截断处的导数几乎处处为零。所有函数在有限区间绝对连续，故可逐段积分，再对各组相加。

对 (3) 的第 $s$ 段，在 (5) 作代换 $u=l R(z(t^{(s)}))x$。由于 $R$ 和档位都递增，这些新积分区间的内部互不相交。因此同一组对全部减少量的合计贡献至多为
$$
\frac2\delta\int_0^\infty
\min\left\{B,\frac{M_H}{1-\delta}e^{-u}\right\}du . \tag{6}
$$
这一估计逐个残差成立，不要求决定哪些档位入选的事件独立。没有按所有原档位数求和。

还可允许一组满足 $0<r_j\le l_0$。在 (4) 取 $l=0$，导数因子用 $l_0 R_z/\delta$，所有原积分区间内部互不相交，故这组的贡献至多为
$$
\frac{l_0 R(z(L)) z(L+d_+)}{\delta}
\min\left\{B,\frac{M_H}{1-\delta}\right\}. \tag{7}
$$
这将使极小的相关系数只占一组。下一篇把 (6)、(7) 对残差取期望。
