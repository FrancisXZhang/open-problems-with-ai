# 47　把必须共同越线的概率与可抵扣的重叠部分比较

2026-12-13。为 [45](45-separated.md) 证明 (3)、(7)。取 $n$ 维标准高斯 $Y$，用单位向量表示 $Z_i=u_i^\top Y$，允许有线性关系。$n$ 固定，$r_{ij}=|u_i^\top u_j|\le1-\kappa$。沿用 45 的 $B,H,K,\lambda_i$ 及可略误差 $\mathcal E$。

## 1　只靠 $B$ 成功且没有单项成功

若 $R_B$ 成立且 $B$ 中没有单项成功，取一个按包含关系极小的成功集合 $S\subseteq B$，$|S|\ge2$。记 $i=\min S,j=\max S,q=t(S)$，因此 $t_i\le q\le n t_i$，$z_q^2=b_i^2+O(1)$。因 $S\setminus\{j\}$ 不成功，存在 $l\in S\setminus\{j\}$ 满足 $q-t_j<p_l\le q$。给定这样的 $p_l$ 和符号，$Z_l^2=b_i^2+O(1)$，因为 $q-t_j\ge t_i$。其余正交残差为标准高斯。

若所有 $k\in S$ 的绝对值至少 $z_q$ 迫使 $\|Y\|^2\ge M K^2+o(K^2)$，则 $S$ 属于上述情形的概率至多
$$
\exp\left[-\tfrac12(b_j^2+M K^2-b_i^2)+o(K^2)\right].
\tag{1}
$$
理由是 $p_l$ 的带长度为 $t_j$，且正交残差的平方范数至少为 $M K^2-b_i^2+o(K^2)$。固定维度卡方尾界只损失多项式因子。以下只对 $M\ge\lambda_i^2$ 使用。

**分位数比例不同。** 若 $\lambda_j>\lambda_i$，由 $i,j$ 的带符号和可取 $M=2\lambda_i^2/(1+r)$，$r=\lim r_{ij}$。若 $r=0$，(1) 的指数对应 $\lambda_j^2+\lambda_i^2>1$。若 $r>0$，则为强对，且
$$
\lambda_j^2+f(r)\lambda_i^2
>\lambda_j^2+\frac{(\lambda_i-r\lambda_j)_+^2}{1-r^2}\ge1 .
$$
严格性用 $\lambda_j>\lambda_i$ 且 $0<r<1$。这两种情形均可略。

**分位数比例相同。** 设 $\lambda_i=\lambda_j=x>1/\sqrt2$。$S$ 全部成员有相同的 $x$。对任意一对 $k,l$，若相关极限绝对值 $r>0$，则为强对，故 $2x^2/(1+r)\ge1$。若 $r=0$ 也有此界。设 $r_*$ 为集合内最大绝对相关的极限，仍有 $2x^2/(1+r_*)\ge1$。

若至少三项，取三项的带符号和给出
$$
M=\frac{3x^2}{1+2r_*}>\frac{2x^2}{1+r_*}\ge1,
$$
因为 $r_*<1$。所以该情形可略。这个三项范数界还说明，任意三项具有同一 $x$ 时，它们三个单项事件的交概率可略。若恰两项，$2x^2/(1+r_*)>1$ 时仍可略。等于 1 时 $i\in N_j$，且没有单项成功迫使两项处于 $G_{ij}$ 对应的矩形内。对所有可能的 $S,l$ 用有限并集界，对确定的二项集合只计一次矩形，即得 45 式 (3)。

## 2　同一比例的二元重叠有固定比例的剩余

对 $i\in N_j$，有 $b_i/b_j\to1$，$r=r_{ij}$ 有严格介于 0 和 1 的极限。证明存在常数 $c>0$ 使
$$
G_{ij}\le (1-c) J_{ij}. \tag{2}
$$
由并集分解，$J_{ij}-G_{ij}$ 就是二元亏量。记 $T=t_i+t_j$，$a=z_T$，$\sigma=\sqrt{1-r^2}$，
$$
h(x)=P(|r x+\sigma W|\ge a),\qquad W\sim N(0,1).
$$
根据 35 第 2 节的二元公式，只取第 $j$ 项即得
$$
J_{ij}-G_{ij}\ge t_j\int_0^1[h(z_{u t_j})-h(z_{uT})]du .
$$
在 $a\le x\le z_{t_j/2}$，$x/b_j\to1$ 一致成立，$a-rx\ge c' b_j$。由正态尾界和导数公式
$$
h(x)\le 2\bar\Phi((a-rx)/\sigma),\quad
h'(x)=r\phi((a-rx)/\sigma)(1-e^{-2arx/\sigma^2})/\sigma
$$
可知 $(\log h)'(x)\ge c'' b_j$。对 $1/2\le u\le1$，因 $T/t_j\ge2$，$z_{u t_j}-z_{uT}\ge c'''/b_j$，将正态风险率上界积分即可。因此被积量至少为 $c_2 h(b_j)$。

最后 $J_{ij}\le C t_j h(b_j)$。证明时在同向象限取二维正态密度，其负对数在点 $(b_i,b_j)$ 的两项偏导分别为 $(b_i-r b_j)/\sigma^2,(b_j-r b_i)/\sigma^2$，均至少为 $c_3 b_j$。用凸性在该角点作切平面，积分得到同向尾概率至多为 $C\phi(b_j)\phi((b_i-rb_j)/\sigma)/b_j^2$。反向象限的密度逐点不更大。另一方面 $t_j\ge c_4\phi(b_j)/b_j$，$h(b_j)\ge\bar\Phi((b_i-rb_j)/\sigma)\ge c_5\phi((b_i-rb_j)/\sigma)/b_j$。合起即得 (2)。

## 3　重叠没有被弱对系统预先用掉

固定 $j\in B$。对在 $L_j$ 或 $Q_j$ 中计入的每个 $i$，证明
$$
P(I_i I_j R_{W_j})=o(J_{ij}). \tag{3}
$$
这些对有 $\lambda_i<1$。确实若 $\lambda_i<\lambda_j$ 则显然，若 $i\in N_j$，则 $\lambda_i^2=(1+\lim r_{ij})/2<1$。并且 $i\notin W_j$。

将 $u_i$ 变号使其与 $u_j$ 内积为 $r=r_{ij}$。同向象限 $Z_j\ge b_j,Z_i\ge b_i$ 的最小范数点为
$$
y_0=A u_i+D u_j,\qquad
A=\frac{(b_i-r b_j)_+}{1-r^2},\qquad D=b_j-r A.
$$
直接解等式可知 $0\le A\le b_i$，$0\le D\le b_j$。反向象限的所需最小范数平方为 $b_j^2+(b_i+r b_j)^2/(1-r^2)$，比 $K_{ij}^2$ 至少多 $c b_i^2$，因为 $r b_j/b_i$ 有正下界。为避免 $b_j/b_i$ 无界时丢失因子，直接条件于 $Z_j\ge b_j$。反向尾概率至多 $\bar\Phi((b_i+r b_j)/\sqrt{1-r^2})$，同向尾概率至少 $\bar\Phi((b_i-r b_j)/\sqrt{1-r^2})$，二者比值趋零。反向象限可忽略。

条件在同向象限，$\|Y-y_0\|$ 被 $\chi_n$ 随机支配。事实上对 $y_0$ 作极坐标，沿每条可行射线 $y_0+s\theta$，可行半径为从零起始的区间，且 $y_0^\top\theta\ge0$，否则与最小性矛盾。沿该方向的密度是 $\chi_n$ 密度乘非增权重 $e^{-s y_0^\top\theta}$ 和截断指示，再归一化。由反向单调函数协方差非正即得支配，最后对方向积分。两个负号的象限中心取 $-y_0$。

对 $w\in W_j$ 有 $r_{wj}D=o(b_w)$。另有
$$
r_{wi} A\le(1-c_w)b_w \tag{4}
$$
其中 $c_w>0$。若 $i\in H$，两个原项是弱对，甚至有 $r_{wi}b_i=o(b_w)$。若 $i\in B$，$w$ 早于 $i$。若为弱对仍一样。若为强对，则由 $K_{wi}\ge K$，
$$
b_w\ge r_{wi}b_i+\sqrt{1-r_{wi}^2}\sqrt{K^2-b_i^2}.
$$
由于 $\lambda_i<1$ 且 $r_{wi}\le1-\kappa$，最后一项至少为 $c K$，给出 (4)。故 $|u_w^\top y_0|\le (1-c_w/2)b_w$。在同向象限的条件分布中，$P(p_w\le n t_w)$ 趋零，因为 $z_{n t_w}/b_w\to1$ 且偏离 $y_0$ 的距离有上述一致尾界。

若 $R_{W_j}$ 成立，某成功集内最大质量项 $w$ 必满足 $p_w\le n t_w$。用有限并集界得 (3)。

## 4　扣除弱对重叠后的联合下界

令 $D= P(I_j(R_H\cup U_{<j}))-P(I_j R_{W_j})$。因为 $R_{W_j}\subseteq R_H$，这是非负概率。由 (3)，$D\ge(1-o(1))L_j$，取达到最大值的 $i$ 即可。另一方面，使用 $N_j$ 中各 $I_i I_j$ 的并，扣掉与 $R_{W_j}$ 的重叠和两两相交，有
$$
D\ge(1-o(1))Q_j .
$$
这里 $Q_j$ 非零时至少为 $e^{-K^2/2-o(K^2)}$，而两个不同 $i\in N_j$ 与 $j$ 的三项交集由第 1 节可略。若 $Q_j=0$ 则无需扣除任何项。

取上述两个下界的凸组合，给第一个系数 $c/4$，第二个 $1-c/4$，其中 $0<c<1$ 是 (2) 的统一常数，有限个有关对取最小值，无此类对时任取。由 (2)，
$$
D-\sum_{i\in N_j}G_{ij}\ge c'(L_j+Q_j)
$$
对充分靠后的序列成立。即为 45 式 (7)，完成该证明草稿。
