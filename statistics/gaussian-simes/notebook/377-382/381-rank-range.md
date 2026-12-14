# 381　用秩和相关系数的分布判断

2026-12-13。局部解析证明草稿，待独立复核。这里不要求最小特征值下界、最大相关趋零或逐行假设。检验数可以比秩大得多。固定水平的结论在第 1 节，覆盖一段随秩扩大的水平区间的充分条件在第 2 节。

## 1　任意检验数，固定水平区间

令 $R$ 为 $m$ 阶半正定相关矩阵，秩 $d$，$Z\sim N_m(0,R)$，$p_i=2\bar\Phi(|Z_i|)$，$r_{ij}=|R_{ij}|$。固定 $\theta>0,\ B\ge1$ 以及 $0<\alpha_-\le\alpha_+<1$。假设
$$
 \frac1{m^2}\sum_{i\ne j}\exp(\theta d r_{ij}^2)\le B .\tag{1}
$$
对充分大的 $d$，一致于 $m$ 及 $\alpha\in[\alpha_-,\alpha_+]$，草稿给出
$$
 \boxed{\quad F(\alpha)=\Pr(\exists k:p_{(k)}\le k\alpha/m)\le\alpha .\quad}\tag{2}
$$
有非零相关时严格。常数和秩的起点依赖固定参数，尚未数值化。矩阵不必有独立噪声部分。

**证明。** 用反证法取 $d\to\infty$ 的违反 (2) 或严格性的序列。因独立时精确等号，可设有非零相关。抽取子列使 $(\log m)/\sqrt d$ 有界或趋向无穷。对任意 $x\ge0$，
$$
 \frac1{m^2}\sum_{i\ne j}e^{x r_{ij}}
 \le B\exp(x^2/(4\theta d)) .\tag{3}
$$
这是 $x r\le\theta d r^2+x^2/(4\theta d)$。

* 若比值有界，取 [361 式 (1)](../355-361/361-bounded-moment.md) 的绝对常数 $D_0$，代入 $x=D_0\log m$。该篇把对角相关置零，故其指数平均至多为 (3) 右侧加 $1/m$，有固定上界。于是 361 给出严格性。这个分支依赖早期的局部草稿。
* 若比值趋向无穷，取 $n=\sqrt d,\ D=I_d/\sqrt d$。在 [380 式 (3)](380-quadratic-tail.md) 中令 $x=bn$，真实对角贡献 $e^{bn}/m\to0$ 对每个固定 $b>0$ 成立。故 380 式 (4) 适用，甚至得到相对余量的固定正下界。这个分支无需使用 361。

两种情况均矛盾。证明中 $\theta d r^2$ 也可以换为如下稍弱的假设，即对每个固定 $b>0$，非对角平均 $m^{-2}\sum_{i\ne j}\exp(b\sqrt d\, r_{ij})$ 一致有界。此时结论是针对满足这些一致界的序列。

## 2　由检验方向的分布直接控制两端

这一节允许正权重，使用 [377](377-free-horizon.md) 的记号。设 $n\to\infty$ 是一个实数尺度。存在半正定矩阵 $D$，满足
$$
 \operatorname{tr}(D^2)=1,\qquad \nu=\|D\|_{\rm op}\le C/\sqrt{\log n},
 \qquad a_i^\top D a_i\ge 1/n\quad(\text{所有 }i).
$$
固定 $C\ge1$，又假设对于 $0\le x\le n\sqrt{\log n}$，
$$
 \mathcal A(x)=\sum_{i,j}w_i w_j e^{x r_{ij}}\le C\exp(C x^2/n^2).\tag{4}
$$
这里包括对角。则存在 $q>0$ 及 $c_1>0$，只依赖 $C$，对充分大的 $n$，
$$
 \boxed{\quad n^{-q}\le\alpha\le1-n^{-q}
 \quad\Longrightarrow\quad F(\alpha)\le\alpha(1-c_1\gamma^{14}(\gamma/h)^{3P/2})<\alpha .\quad}\tag{5}
$$
其中 $h=1/\alpha,\ \gamma=\min(1,h-1)$。下述 $q$ 极小，(5) 的意义主要是极限中的一致性。

**参数与证明。** 令
$$
 c=1/(1000C),\quad P=C(96\cdot32)^2,\quad
 q=\frac{c^2}{1024(15+3P)},\qquad
 T=c n\sqrt{\log n},\quad L=32 n\sqrt{\log(4096h/\gamma)} .
$$
由 $h\le n^q,\ \gamma\ge n^{-q}$，有 $T^{4/5}\le L\le T$ 最终成立。上界用 $2\cdot32^2 q<c^2$。并且 $96T\le n\sqrt{\log n}$，故
$$
 M_T\le C n^{96^2 C c^2}\le T^{1/10},\qquad
 M_L\le C(4096h/\gamma)^P .
$$
又 $\gamma\ge4096 T^{-1/200}$ 最终成立。对 $V=L,T$，有 $V/n\le T/n\le1/\nu$。用 380 式 (2)，取 $\kappa=1/n$，得到
$$
 D_h(L)\le8h(\gamma/(4096h))^4\le\gamma/256,\qquad
 D_h(T)\le8h n^{-c^2/256}.
$$
由 [379 式 (1)](379-passage-gain.md)，负项绝对值至少为
$$
 c_2\gamma^{14}(\gamma/h)^{3P/2}\ge c_2 n^{-q(14+3P)}.
$$
因 $q(15+3P)<c^2/256$ 及 $q(14+3P)<1/200$，两个正误差均为该下界的小阶。故有 (5)。

## 3　直接从矩阵检查

在第 1 节的等权情形，若另有 $\log m\ge\sqrt{d\log d}$，则取 $n=\sqrt d,\ D=I_d/\sqrt d$。此时 $x\le n\sqrt{\log n}$ 上真实对角贡献至多为 1，故 (3) 给出 (4)，可取 $C=\max(1+B,1/(4\theta))$。于是该情形覆盖第 2 节的水平区间。对于带有更多高斯方向的模型，可以用 380 第 3 节里的投影替换单位阵。

在第 1 节的证明中，秩带来的是所有方向在某个二次型下共同的正下界。第 2 节另外需要控制这个二次型的最大特征值。这些条件都没有消除对相关系数分布的限制，不给出一般猜想的结论。
