# 944　按组抽取主子阵，控制带符号的 Hermite 系数

2026-12-15。解析证明草稿，待独立复核。本篇将 [854](../853-861/854-random-submatrix.md) 的做法用于整组支撑。同一组的不同坐标允许有奇次数，只要求每组次数之和为偶数。

## 1　平方和

沿用 [943](943-block-events.md) 中每组至多三项的分组。给定对称实矩阵 $B$，组内各块全部为零，$\|B\|_{\mathrm{op}}\le1/8$。不要求组间元素同号。写
$$
 c_d(B)=\mathbb E_{I+B} h_d(Y),\qquad
        \mathcal S(d)=\{G:\sum_{i\in G}d_i>0\}.
$$
对任意每组一个的 $p_G\in[0,1]$，有
$$
       \sum_d |c_d(B)|^2\prod_{G\in\mathcal S(d)}p_G
                    \le\exp\left(\sum_G p_G^2\right). \tag{1}
$$
各组独立地以概率 $p_G$ 抽取，令 $\xi_G$ 为指示量，$T$ 是抽中的组所含的全部坐标。左侧为所有仅支撑在 $T$ 上的系数平方和的期望。给定 $T$，该和由 Parseval 等于正态密度比的平方积分，见 [103 第 4 节](../101-141/103-symmetric-hermite.md) 及 [854 第 1 节](../853-861/854-random-submatrix.md)。对角化 $B_{TT}$ 并逐项积分，得
$$
 \det(I-B_{TT}^2)^{-1/2}\le e^{\operatorname{tr} B_{TT}^2},\qquad
 \operatorname{tr} B_{TT}^2=\sum_{G,H}b_{GH}\xi_G\xi_H,\quad
 b_{GH}=\sum_{i\in G,j\in H} B_{ij}^2.
$$
这里 $b_{GG}=0$，行和与列和均至多 $3/64<1/16$。

另将各组独立等概率分入两类 $U,V$。给定抽取结果，上面的双重和是 $4\sum_{G\in U,H\in V} b_{GH}\xi_G\xi_H$ 对分类取期望的结果。由 Jensen，只需对固定分类控制后者的指数矩。先对 $V$ 内抽取积分，再对 $U$ 内抽取积分。第一次每个指示的系数至多 $1/4$，第二次至多 $1/2$，两次均可用 $e^x-1\le2x$ 和 $1+x\le e^x$，得到上界
$$
         \exp\left(16\sum_{G\in U,H\in V} b_{GH}p_Gp_H\right)
                        \le\exp\left(\sum_G p_G^2\right)
$$
其中用了 $2p_Gp_H\le p_G^2+p_H^2$ 以及行、列和界。故 (1) 成立。

## 2　先指定一条组间边

限定 $d$ 的总次数为 $2n$，恰好 $k$ 个组的次数和为正，且所有组的次数和为偶数。设 $2\le k\le n$，$\omega=k/m$。边是属于不同组的两个坐标组成的无序对。对边 $e$，用 $\delta_e$ 表示在其两个坐标为 1、其余为 0 的多指标。固定 $e$ 后，考虑所有上述 $d$ 和第二条边 $f$，要求
$$
                       d'=d-\delta_e-\delta_f\ge0.
$$
允许 $e=f$。记 $G(e)$ 为 $e$ 所触及的两个组。则
$$
                      \mathcal S(d)=\mathcal S(d')\cup G(e).
$$
这是因为每个原来有正次数的组至少有两次，未被 $e$ 触及的组仅凭 $f$ 至多减一次。给定 $e,d'$ 后，$f$ 的选择不超过 $(3k)^2$，每个选择唯一确定 $d$。

在 (1) 中给 $G(e)$ 的两组取概率 1，其余组取 $\sqrt\omega$。由于组数至多 $m$，
$$
       \sum_{d,f}|c_{d'}(B)|^2\omega^{(k-2)/2}
                                 \le9k^2 e^{k+2}.
$$
另一方面，选定 $k$ 个组后，在至多 $3k$ 个坐标分配 $2n$ 次的方式不超过 $2^{2n+3k}$。包含 $G(e)$ 的支撑按 $\omega^{k-2}$ 加权，其总和至多 $(1+\omega)^m\le e^k$。所以
$$
                 \sum_{d,f}\omega^{k-2}\le9k^2\,2^{2n+3k} e^k.
$$
两个平方根相乘，得到
$$
      \sum_{d,f}|c_{d'}(B)|\,\omega^{3(k-2)/4}
       \le9k^2 e^{k+1}2^{n+3k/2}\le2^{9n}. \tag{2}
$$
最后可用 $9k^2\le2^{3n},\ k+1\le3n/2,\ e<3<4$。

## 3　提取两条边

归一化生成函数给出
$$
       \sum_d \frac{c_d(B)}{\sqrt{d!}}x^d
            =\exp\left(\sum_e B_e x^{\delta_e}\right).
$$
因此总次数 $2n$ 的系数是矩阵元素的 $n$ 次齐次多项式。取两次导数或指定展开中的两个有序因子，得
$$
        n(n-1)c_d(B)
       =\sum_{e,f:\,d'\ge0} B_e B_f\sqrt{d!/d'!}\ c_{d'}(B).
$$
这里阶乘按坐标相乘。因 $\sqrt{d!/d'!}\le(2n)^2$，除以 $n(n-1)$ 的系数至多为 8。用 $|B_eB_f|\le(B_e^2+B_f^2)/2$ 和对称性，再对固定 $e$ 用 (2)，得到
$$
 \boxed{\quad
 \sum_{d}|c_d(B)|\,(k/m)^{3(k-2)/4}\le
           8\sum_e B_e^2\,2^{9n}\le m\,2^{9n} .
 \quad} \tag{3}
$$
求和范围仍为第 2 节的固定 $n,k$ 及每组总次数为偶数。最后用 $\sum_e B_e^2=\operatorname{tr}(B^2)/2\le m/128$。整个比较使用的是带符号矩阵的算子范数，平方和界之前没有逐元素取绝对值。
