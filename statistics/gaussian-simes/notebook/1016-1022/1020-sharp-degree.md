# 1020　相关图最大度有界时每个固定水平的最佳渐近余量

2026-12-15。解析证明草稿，待独立复核。加强 [1001](../996-1003/1001-bounded-degree.md) 与 [1002](../996-1003/1002-weighted-degree.md) 的定量结论。一般双侧高斯 Simes 猜想仍未解决。

## 1　命题

固定整数 $d\ge1$ 和实数 $M\ge1$。$Z$ 为任意有限维、边际标准正态的联合高斯向量，半正定相关矩阵 $R$ 可奇异，允许任意符号。每行至多 $d$ 个非零的非对角元。令
$$
 \begin{aligned}
 &p_i=2\Phi(-|Z_i|),\quad h_i>0,\quad \sum_i h_i=\alpha,\quad
 t=\min h_i,\quad \max h_i\le Mt,\quad a=\Phi^{-1}(1-t/2),\\
 &F=\Pr\big\{\exists A\ne\varnothing:\ \max_{i\in A}p_i\le\sum_{i\in A}h_i\big\},\qquad
 V_h=\sum_{i<j}h_i h_j\rho_{ij}^2\sqrt{1-\rho_{ij}^2}.
 \end{aligned}
$$
等权取 $t=\alpha/m$，此时 $F$ 即双侧高斯 Simes 拒绝概率。

对任意 $0<b<1$ 和 $\varepsilon>0$，存在 $\tau(d,M,b,\varepsilon)>0$，使
$$
       \boxed{\qquad
       0<\alpha\le b,\quad t\le\tau\quad\Longrightarrow\quad
       \alpha-F\ge\big(\kappa_{d,M}(\alpha)-\varepsilon\big)a^2 V_h .
       \qquad} \tag{1}
$$
$\kappa_{d,M}$ 由 [1018 式 (3)](1018-degree-coefficient.md) 给出，$\kappa_{d,M}(\alpha)>4\log2/(1-\alpha)$。对每个固定 $\alpha\in(0,1)$，
$$
          \boxed{\quad
          \lim_{m\to\infty}\inf_{R,h:\,V_h>0}
                       \frac{\alpha-F}{a^2 V_h}=\kappa_{d,M}(\alpha).
          \quad} \tag{2}
$$
下确界取满足本节全部度数和质量限制的 $m$ 维系统。因 $t\le\alpha/m$，(1) 已给出 (2) 的下界。$\tau$ 没有数值化。取 $0<\varepsilon<4\log2$，在 (1) 的范围内，等号 $F=\alpha$ 当且仅当所有相关均在 $\{-1,0,1\}$。这时合并完全相同的双侧 p 值，独立代表给出等号。

## 2　哪些系统可能靠近下界

若 (1) 不成立，取 $t\to0$ 的违反序列，必有 $V_h>0$。可假设 $\alpha\to\lambda\in[0,b]$。沿 [999](../996-1003/999-graph-partition.md) 和 [1002](../996-1003/1002-weighted-degree.md) 的子列划分甲、乙两类单元。下文 $n\to\infty$ 为子列编号，$s=d+1$。记
$$
  N=\#\{\text{甲类单元}\},\quad U=\sum_{B\text{ 乙类}}\Delta_B,\quad
  W=\sum_{\{B,C\}\text{ 乙类边}}i_B i_C r_{BC}^2 ,
$$
其中 $i_B=h(B)/t$，$r_{BC}$ 为代表间相关绝对值。由 [1001 式 (3)](../996-1003/1001-bounded-degree.md) 的加权形式，存在常数 $c_*>0$，有
$$
         \alpha-F\ge \tfrac14 c_n tN+c_* tU
                            +(2-o(1))t^2a^2 W,\qquad ta^2\le c_n/n . \tag{3}
$$
另一方面 $V_h\le M^2 t^2 m d/2=O(t)$，$\kappa_{d,M}$ 在 $[0,b]$ 上有界，违反 (1) 意味着 $\alpha-F\le C t a^2$。所以
$$
                      tN\le C t a^2/c_n=O(1/n).
$$
这正是 [1019 式 (1)](1019-exterior-coupling.md) 的条件。

## 3　哪些边必须精确比较

若两个乙类单元之间所有跨单元相关都非零，称其为完整边。每个乙类单元内部任意两方向的缩放夹角至多 $d/n$，故充分靠后内部构成团。完整边的两端合起来仍为团，标签总数至多 $d+1$。将 $W$ 分成完整边的 $W_1$ 和其余边的 $W_0$。

若某一跨单元相关为零，按无向夹角的三角不等式，有 $r_{BC}\le(\Delta_B+\Delta_C)/a$。因单元图度数有界，$r^2\le r$，得 $W_0\le C U/a$。于是 [1001 式 (4)](../996-1003/1001-bounded-degree.md) 的加权形式给出
$$
                      V_h/t^2\le C N+C U/a+ W_1 . \tag{4}
$$
完整边的两个代表可以非常弱相关，这一步没有对非零相关作统一下限假设。

## 4　完整边的系数

沿用 [1000 第 3 节](../996-1003/1000-graph-local.md) 的 $P_{BC}=-\mathbb E\widehat L_{\{B,C\}}$，只在该对中合并代表，外部为删去闭邻域后的原数据。对全部完整边一致有
$$
              P_{BC}\ge
               \big(\kappa_{d,M}(\lambda)-o(1)\big)
                   t^2a^2 i_B i_C r_{BC}^2 . \tag{5}
$$
证明。任取边序列，固定端点标签数，取子列使 $i_B\to i,i_C\to j,r_{BC}\to r$，并令 [1019 第 4 节](1019-exterior-coupling.md) 中的外部测度收敛。若 $r>0$，由 $a\arccos r_{BC}>n$ 及 [1000 式 (4)](../996-1003/1000-graph-local.md)，$P_{BC}/(t^2a^2)\to+\infty$。

若 $r=0$，固定 $L>2Ms$。用 [993 式 (1) 第一行](../991-995/993-variable-pairs.md)，以 $(i_B+i_C)t$ 为局部总质量，相应分位数与 $a$ 的比趋于 1。把门槛和份额换回 $t$ 的单位，使用条件二项余量在其余外部非负，得
$$
 \frac{P_{BC}}{t^2a^2 r_{BC}^2}
 \ \ge\ (1-o_L(1))
   \mathbb E\left[ W_t
       \left(i_B\log\frac{W_t}{U_{1,t}}+i_C\log\frac{W_t}{U_{2,t}}\right)
            \mathbf1_{\{W_t\le L\}}\right].
$$
完整边 $r_{BC}>0$。先取子列下极限，再令 $L\to\infty$，由 [1019 式 (4)](1019-exterior-coupling.md) 和一致尾部界得下界 $ij K_\nu(i,j)$。两端至多 $d+1$ 个标签，故 [1018 式 (4)](1018-degree-coefficient.md) 给出 (5)。若一致性不成立，可以选择违反固定正误差的边序列，与刚证的下极限矛盾。

## 5　代回图展开

[1000 式 (1)、(2)、(5)](../996-1003/1000-graph-local.md) 的比较不变，三项及以上的连通差分总误差仍为 $o(1)\sum P_{BC}$ 加上 $o(tU)$。因此在 [1001 式 (2)](../996-1003/1001-bounded-degree.md) 中，完整边用 (5)，其余边保留 [1002 式 (3)](../996-1003/1002-weighted-degree.md) 的系数 $2-o(1)$。截断余项依 [1001 第 3 节](../996-1003/1001-bounded-degree.md) 由 $o(c_n tN+tU+t^2a^2(W_0+W_1))$ 控制，三项全零时余项也为零。吸收后可舍去 $W_0$ 的非负项，得到
$$
         \alpha-F\ge\tfrac14 c_n tN+c' tU+
           \big(\kappa_{d,M}(\lambda)-o(1)\big)t^2 a^2 W_1,\qquad c'>0 .
$$
与 (4) 比较，$ta^2/c_n\to0,\ ta\to0$，且 $\kappa_{d,M}(\alpha)\to\kappa_{d,M}(\lambda)$。这与违反 (1) 矛盾。

## 6　逼近下界

固定 $0<\alpha<1$，取 [1018 式 (3)](1018-degree-coefficient.md) 的一个最小点 $x$，令 $i=q,\ j=x$。按照该篇第 2 节末尾的分配，第一组 $h$ 个标签，第二组 $h$ 或 $h+1$ 个，合计 $k\le d+1$，质量倍数分别合计 $i,j$。其余 $m-k$ 个标签各一份。取
$$
            t=\frac{\alpha}{m-k+i+j},\qquad r=t^3 .
$$
前两组各自完全重复，两个代表相关为 $r$。其余坐标为相互独立且与这两个代表独立的标准正态。相关图最大度为 $k-1\le d$，且
$$
                      V_h=ij t^2 r^2\sqrt{1-r^2}>0.
$$
合并副本后只有一个相关对。按 [1007 式 (2)](../1007-1009/1007-symmetric-deletion.md) 的单对展开，其余独立坐标不参与密度比，故 $\alpha-F=r^2 C_t+E_t$，$|E_t|\le2r^4$。按 [1008 式 (2)](../1007-1009/1008-all-deletions.md) 和 [1010 式 (1)、(2)](../1010-1015/1010-deletion-limit.md)，有
$$
                C_t/(t^2a^2)\longrightarrow ij K_\alpha(i,j) .
$$
具体地，给定外部时两方向的归一化系数在门槛倍数的任何固定紧区间上一致趋于相应的 $i W\log(W/U)$ 与反向表达式。它们在全域由 $C W(1+\log W)$ 控制，因为 $U\ge1,\ tW\le b$ 且 $i,j$ 固定。由 [1016](1016-marked-exterior.md) 的二阶矩与极限公式，外部测度为 $\alpha\delta_1$ 的极限即可使用。最后 $r^2/(t^2a^2)\to0$，所以该序列的比值趋于 $\kappa_{d,M}(\alpha)$，完成 (2)。

此构造用到奇异矩阵。若只取正定矩阵，各个有限维例子都能用 $(1-\delta)R+\delta I$ 逼近，零相关位置不变。拒绝边界包含在有限多个单项 p 值等于固定门槛的事件中，概率为零，故概率连续。每个原例 $V_h>0$，取 $\delta$ 充分小使比值变化小于 $1/m$ 即可。正定限制下 (2) 的极限相同。
