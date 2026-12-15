# 1166　对重叠和新增矩形保留相同的不拒绝比例

2026-12-15。解析证明草稿，待独立复核。沿用 [1164](1164-interior-scales.md)、[1165](1165-interior-promotion.md)。本篇完成以下结论。

> 固定有限项数。设质量与相关收敛，水平极限 $T$ 在 $(0,1)$，每对相关绝对值最终至多为某个固定 $h<1$。设正极限质量项 $P$ 的极限分布为独立，且 $|\rho_{ij}| b_j\to0$ 对每个 $i\in P$、趋零质量项 $j\in L$ 成立。则所有充分靠后的模型都有 $F\le\alpha$，有非零相关时严格。

这条结论不限制不同趋零质量之间的相对大小或相关符号。若某些外部项有相同或反号观测，可以先合并，但其余项仍须满足分离条件。

## 1　仅由 $B$ 成功且没有单项成功

记 $\delta_*=1-T>0$。对 $j\in B$，沿子列使所需比值均有极限。定义
$$
 \begin{aligned}
  N_j&=\{i\in B:i<j,\ \lambda_i=\lambda_j,\ (i,j)\text{ 强},
                                      \ K_{ij}/K\to1\},\\
  Q_j&=\sum_{i\in N_j}J_{ij},\\
  L_j&=\max\big(\{L_j^{(0)}\}\cup
          \{J_{ij}:i\in B,\ i<j,\ \lambda_i<\lambda_j,\ (i,j)\text{ 强}\}\big),\\
  \mathcal B_{ij}&=\{t_i<p_i\le t_i+t_j,\ t_j<p_j\le t_i+t_j\},
               \qquad G_{ij}=\Pr(\mathcal B_{ij}).
 \end{aligned}
$$
[47 第 1、2 节](../001-050/47-overlap.md) 只对 $B$ 作比较，故可直接用。除概率 $\mathcal E$ 外，若 $R_B$ 成立且没有 $B$ 中单项成功，必有一个 $j$ 和 $i\in N_j$ 落在矩形 $\mathcal B_{ij}$。对这些对还有
$$
                       G_{ij}\le(1-c)J_{ij}                           \tag{1}
$$
其中 $c>0$ 沿子列固定。需补充的限制是原集合 $H$ 必须没有成功。对 $\mathcal B_{ij}$，$b_i/b_j\to1$，$|Z_i|,|Z_j|\le b_j$。给定这两个坐标，$P$ 的条件均值一致趋零，协方差阵趋于单位阵。事实上，二元相关阵的逆有界，且对 $l\in P$，$b_i r_{li}, b_j r_{lj}\to0$。故条件下 $P$ 单独不拒绝的概率一致为 $\delta_*+o(1)$，由有限维收敛、连续边际和独立表等号得到。因此
$$
 \Pr(R_B\cap R_H^c,\ \text{没有 }B\text{ 中单项成功})
            \le (\delta_*+o(1))\sum_{j\in B}\sum_{i\in N_j}G_{ij}
                      +\mathcal E .                                  \tag{2}
$$

## 2　先前的弱对可能已经用去一部分重叠

对计入 $L_j$ 或 $Q_j$ 的每个 $i$，将证
$$
          \Pr(I_i\cap I_j\cap R_{W_j}^c)
                         =(\delta_*+o(1))J_{ij}.                     \tag{3}
$$
这里不能把 $R_{W_j}$ 的条件概率当成趋零，因为 $P\subseteq W_j$。此外 $b_j/b_i$ 可以无界，不能直接用 $r_{li} b_j=o(1)$。

在固定维标准高斯空间中写 $Z_l=u_l^\top Y$，取 $i,j$ 的符号使内积 $r=r_{ij}\ge0$。按 47 第 3 节，在 $I_i\cap I_j$ 内，反向象限的相对概率为 $o(1)$。这是因为 $(i,j)$ 强且 $b_i\to\infty$，比较 $\bar\Phi((b_i+r b_j)/\sqrt{1-r^2})$ 与 $\bar\Phi((b_i-r b_j)/\sqrt{1-r^2})$ 即得。正象限的最小范数点为
$$
           y_0=A u_i+D_0u_j,\qquad
           A=\frac{(b_i-r b_j)_+}{1-r^2}\le b_i,\qquad
                          0\le D_0=b_j-rA\le b_j .
$$
在此象限条件下 $\|Y-y_0\|$ 被固定维标准高斯的范数随机支配，因以 $y_0$ 为原点的各可行射线上，半径密度相对于中心半径密度乘上一个递减权重和上截断。负象限取相反的点。

令 $\Pi$ 为到 $u_i,u_j$ 张成平面的正交投影。对 $l\in P$，
$$
      |u_l^\top y_0|\le r_{li} b_i+r_{lj} b_j=o(1),\qquad
                          \|\Pi u_l\|=o(1) .
$$
所以在 $I_i\cap I_j$ 条件下，$P$ 各项在该平面内的部分同时依概率趋于零。平面外部分与条件事件独立，协方差阵趋于单位阵。故在此条件下 $P$ 的极限分布仍是独立标准正态。

对 $w\in W_j\setminus P$，47 第 3 节式 (4) 的论证给
$$
                    |u_w^\top y_0|\le(1-c_w)b_w
$$
其中 $c_w>0$。确实 $r_{wj} b_j=o(b_w)$。若 $i\in H$，则 $r_{wi} b_i=o(b_w)$。若 $i\in B$，有 $\lambda_i<1$，因为或 $\lambda_i<\lambda_j\le1$，或 $i\in N_j$ 且 $\lambda_i^2=(1+\lim r_{ij})/2<1$。$w,i$ 为弱对时仍有相同的小量估计，为强对时由 $K_{wi}\ge K$ 得
$$
         b_w\ge r_{wi}b_i+\sqrt{1-r_{wi}^2}\sqrt{K^2-b_i^2}.
$$
这给固定比例的间隙。由上述范数尾界，条件于 $I_i\cap I_j$ 后，任一仅用 $W_j\setminus P$ 的成功集出现的概率趋于零。否则其中最大质量项 $w$ 必有 $p_w\le n t_w$，$n$ 为固定总项数，而 $z_{n t_w}/b_w\to1$。至于混合集，在 $P$ 未成功时必须有某个 $P$ 成员落在某个非空正极限质量子集门槛的宽 $t(L)=o(1)$ 带内。因条件下 $P$ 有连续极限，这也仅有 $o(1)$ 的条件概率。于是 (3) 成立。

## 3　合并差额

令 $U_{<j}=\bigcup_{i\in B,\ i<j} I_i$，置
$$
          D_j=\Pr(I_j\cap(R_H\cup U_{<j}))
                                   -\Pr(I_j\cap R_{W_j}).
$$
由 $R_{W_j}\subseteq R_H$，这是一个非负的差集概率。每个用于 $L_j$ 或 $Q_j$ 的 $I_i$ 都包含在 $R_H\cup U_{<j}$ 中，故 (3) 得 $D_j\ge(\delta_*-o(1))L_j$。对所有 $i\in N_j$ 取并，由 47 第 1 节的同尺度三项联合尾估计，任意两项与 $I_j$ 的三重交都是 $\mathcal E$。故同时有 $D_j\ge(\delta_*-o(1))Q_j-\mathcal E$。对两个下界取系数 $c/4,1-c/4$ 的凸组合，使用 (1)，得到某个 $c'>0$ 使
$$
         D_j-(\delta_*+o(1))\sum_{i\in N_j}G_{ij}
                        \ge c'(L_j+Q_j)-\mathcal E .                 \tag{4}
$$
可取 $0<c<1$。两个用到 $\delta_*$ 的位置相同，且 $\delta_*$ 有固定正下界。

对 $H\cup B$ 的拒绝，先计 $R_H$，再计 1165 的 $M$，然后计 $R_H^c$ 下 $B$ 内第一个成功单项，最后用 (2)。允许在后三部分间重复计数，给出上界。连同 1165 式 (1)、1164 式 (3) 和 (4)，并加回被删去的 $O$，得到
$$
 \begin{aligned}
  F &\le F_H+\Pr(M)+\sum_{j\in B}
       [t_j-\Pr(I_j\cap(R_H\cup U_{<j}))]
           +(\delta_*+o(1))\sum_{j\in B}\sum_{i\in N_j}G_{ij}+\mathcal E\\
    &\le\alpha-\tfrac12 c_0 E_H-\tfrac12 c'\sum_{j\in B}(L_j+Q_j)
                  +\mathcal E .
 \end{aligned}
$$
达到 $K$ 的强对总有一对在 $L_j$ 或 $Q_j$ 中计入，其 $J_{ij}$ 远大于 $\mathcal E$。所以严格。若没有强对，已在 1164 第 1 节用 43 处理。若不沿子列陈述，任何违反者序列都能再取上述收敛子列，矛盾。这完成篇首结论，但并未处理不同趋零方向彼此逼近重合的情形。
