# 1119　靠近若干相互独立的方向时，水平可趋近于 1

2026-12-15。解析证明草稿，待独立复核。沿用 [1117](1117-upper-comparison.md) 和 [1118](1118-upper-errors.md)。组数 $k\ge2$ 固定，组权重均至少为 $m_0>0$。同组距离和跨组相关绝对值都一致趋于零，$\alpha\to1$。不限制各组的秩和项数。

## 1　结论与核心子集

沿任何上述序列，最终 $\Pr(A)\ge\delta=1-\alpha$，等号恰在组内 p 值相同且代表独立时取得。

先限定每组都有一个直径至多 $\epsilon a$、占本组至少 $3/4$ 权重的子集 $C_i$。下文选取充分小的固定 $\epsilon>0$，只依赖 $m_0,k$。以这些子集定义 1117 的 $X_i$。记
$$
 b=m_0/8,\qquad
     s_j^2=1-\operatorname{Corr}(Z_j,X_i)^2\quad (j\in C_i),
       \qquad L_i=\sum_{j\in C_i}w_j s_j .
$$
由 1108 第 1 节，$s_j\le2\epsilon a$。第 5 节将去掉核心子集存在的假设。

## 2　当一个代表偏小时，低门槛成功需要什么

固定 $i$，以 $X_i$ 的符号翻转整个向量，写 $x=|X_i|$。全部变量均可分为 $x$ 的线性函数与独立残差。对 $j\in C_i$，写 $Z_j=r_j x+V_j$，其中 $0<r_j\le1$，$\operatorname{sd}(V_j)=s_j$，且 $\sum_{j\in C_i}w_j V_j=0$。置
$$
      T_i=\sum_{j\in C_i}w_j|V_j|\mathbf1_{\{|V_j|\ge a\}},
          \quad \mathbb ET_i\le e^{-1/(8\epsilon^2)} L_i .         \tag{1}
$$
最后一步由 $\mathbb E[|V_j|\mathbf1_{\{|V_j|\ge a\}}]=s_j g(a/s_j)$ 对 $s_j>0$ 成立得到。

若存在门槛 $z<b$ 的成功集 $S$，设舍掉的权重为 $m=1-w(S)$。由 $G(z)\ge1-g(0)z$，$m=1-G(z)/\alpha\le g(0)z<b$。所以 $p=w(S\cap C_i)\ge3m_0/4-b>m_0/2$。又 $\alpha\ge g(0)$ 对充分靠后的模型成立，故 $z\ge a+m$。和 [1109 第 1 节](../1108-1115/1109-upper-core.md) 一样，正向入选成员有 $V_j\ge z-x$，反向入选时可减去 $2|V_j|\mathbf1_{\{|V_j|\ge a\}}$，未入选时可用 $-a-|V_j|\mathbf1_{\{|V_j|\ge a\}}$。组内核心残差加权和为零给出
$$
       p(z-x)\le am+3T_i,\qquad
       x\ge a+\tfrac12 m-C T_i,\quad C=6/m_0 ,                     \tag{2}
$$
最后一步取 $a\le m_0/4$。

在 $x<a$ 上这种成功所占的长度至多为 $C T_i$。由于 $g(x)\le1$，结合 1118 式 (1)，从 1117 的基准事件 $B$ 中扣除可能拒绝的部分后，有
$$
       \Pr(A\cap B)\ge \Pr(B)-C\sum_i\mathbb E T_i-o(\delta D_*).
                                                                       \tag{3}
$$

## 3　基准事件以外的额外区间

仍以第 $i$ 组为参考。对每个 $l\ne i$，把 $X_l,M_l$ 对 $X_i$ 的回归残差记为 $U_l,W_l$，并按同一符号翻转。令 $\mathcal C_i$ 为所有这些 $l$ 都满足
$$
             b/16\le |U_l|\le b/8,\qquad |W_l-U_l|\le b/16 .
$$
再要求 $M_i$ 对 $X_i$ 的残差绝对值至多为 $b/8$。这些要求只涉及残差，且同时翻转残差符号不改变事件。由 1117 式 (1) 和 $R\to I$，$\Pr(\mathcal C_i)$ 有统一正下界 $p_0$，只依赖 $k,m_0$。确实 $(U_l)_{l\ne i}$ 趋于独立标准正态，所有差值残差及 $M_i$ 的残差均在均方下趋零。

在 $\mathcal C_i$ 上，对任意 $a<x\le 2a$，充分靠后时有
$$
     |X_l|\ge b/32\quad(l\ne i),\qquad \max_l |M_l|\le b/2 .
$$
这是由于所有回归系数绝对值至多为 1。此时不发生任一 $E_l$，因而与 $B$ 不交。这些区域对不同 $i$ 也互不相交，因为 $2a<b/32$。按 1118 式 (2) 和符号对称性，在这些区域内有门槛至少为 $b$ 的成功集的概率合计为 $o(\delta D_*)$。

取常数 $0<l_0<1<L_0$，使标准正态 $N$ 有
$$
               \Pr(|N|\notin[l_0,L_0])\le p_0/2 .
$$
对每个 $j\in C_i$，若 $s_j>0$，定义
$$
     J_j=\mathbf1_{\{-L_0s_j\le V_j\le -l_0s_j\}} .
$$
$s_j=0$ 时令 $J_j=0$。由联合符号对称性，对 $s_j>0$ 有
$$
              \mathbb E[\mathbf1_{\mathcal C_i}J_j]\ge p_0/4 .
$$
这里未假设 $V_j$ 与 $\mathcal C_i$ 互相独立。取 $2\epsilon L_0\le1/2$。则 $J_j=1$ 时，在 $x=a+t,\ 0<t\le l_0 s_j/2$ 上必有 $|Z_j|<a$。故任何成功集都必须舍掉的权重至少为
$$
            H(t)=\sum_{j\in C_i} w_j J_j
                         \mathbf1_{\{t\le l_0s_j/2\}} .
$$

## 4　比较长度

若 $H(t)>2(t+C T_i)$，则 (2) 排除了门槛小于 $b$ 的成功。令 $t_*$ 为此严格不等式在 $0<t\le a$ 上成立的初段长度。由 $H$ 不增且至多为 1，
$$
     \frac{l_0}2\sum_{j\in C_i}w_j s_j J_j=\int_0^a H(t)\,dt
           \le t_*+2a(t_*+C T_i)\le2t_*+C T_i ,
$$
其中 $a\le1/2$。乘 $\mathbf1_{\mathcal C_i}$ 取期望，再用 $g(x)\ge1/2$ 对 $a<x\le 2a$ 最终成立。把第 3 节的高门槛例外扣除并对互不相交的各区域相加，得到
$$
       \Pr(A\setminus B)\ge
            \frac{l_0 p_0}{32}\sum_i L_i-C\sum_i\mathbb ET_i
                  -o(\delta D_*) .                                  \tag{4}
$$
这里可放宽 $T_i$ 的系数为原来的 $C$。现在取 $\epsilon>0$ 使 $2\epsilon L_0\le1/2$ 且
$$
              2C e^{-1/(8\epsilon^2)}<l_0 p_0/32 .
$$
$p_0,l_0,L_0,C$ 均可先按 $m_0,k$ 固定，故无循环依赖。结合 (1)、(3)、(4) 和 1117 式 (2)，有
$$
                    \Pr(A)\ge\delta+c\delta D_*-o(\delta D_*).
$$
当 $D_*>0$ 时最终严格。$D_*=0$ 要求所有 $d_i=0$ 且 $R=I$，即各组内所有调号后的项相同，组间独立，直接取等号。

## 5　若某组没有这样的子集

反设存在一列失败的模型，包括超水平拒绝或非允许的等号。若都存在上述子集，已矛盾。否则沿子列可选一个固定组没有该子集。此时不可能有半径 $\epsilon a/2$、以本组标签为中心的闭球含有该组至少 $3/4$ 的权重。因组权重有正下界，可取子列使之趋于正向量 $b_i$。各代表趋于独立，故 [1116](1116-upper-limits.md) 的 $P_i=b_i$，由独立均匀项的份额等式可知。该篇严格性结论给出 $\liminf\Pr(A)/\delta>1$，再次矛盾。这就去掉了核心子集的要求。
