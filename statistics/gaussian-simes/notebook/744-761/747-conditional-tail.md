# 747　已知强制入选集合时的高斯尾界

2026-12-15。解析证明草稿，待独立复核。沿用 [746](746-forced-membership.md)。现在 $X_j,N$ 是相互独立的标准正态，$p_j=G(|X_j|)$，$G(x)=2\bar\Phi(x)$，$g(x)=2\phi(x)$，$z_p=G^{-1}(p)$。取实系数 $\sum_j r_j^2+\tau^2\le1$。在 $A,\ S_h=S$ 条件下，写
$$
 w=h+a(S),\quad z=z_w,\qquad
 I=\sum_{j\in S}r_j X_j,\qquad O=\tau N+\sum_{j\notin S}r_j X_j.
$$
用 $\Pr_S,\mathbb E_S$ 表示此条件分布。记 $v=\sum_{j\in S}r_j^2$，$D_2=\sum_{j\ne l,\ j,l\in S}r_j^2 r_l^2$。以下 $z\ge4$。

## 1　两个基本界

对 $x\ge0$、$B\subseteq S$，有绝对常数 $C$ 使
$$
 \Pr_S(|O|\ge x)\le C G(x),\qquad
 \mathbb E_S\left|\sum_{j\in B}r_j X_j\right|^4
 \le C z^4\left(\sum_{j\in B}r_j^2\right)^2 . \tag{1}
$$
并且对 $j\in S$、$y\ge z$，
$$
 \Pr_S(|X_j|\ge y)\le G(y)/G(z). \tag{2}
$$

按 746 的分组，内部变量的基准分布是各自独立且截在 $|X_j|\ge z$ 的正态，再加一个关于绝对值向下封闭的接受条件。外部可从独立的普通正态开始，外部的全部限制也向下封闭。独立变量上两个同向单调函数的协方差非负，故加上这些条件只会降低绝对值坐标不减函数的期望。这一协方差事实可先对一个变量用独立副本的差乘积，再逐个变量条件化归纳。由此得到 (2)。

条件与符号无关。凸函数作用于一个线性组合后，对符号平均得到关于各绝对值不减的函数，因为对一个符号平均后是该坐标的偶凸函数。因此对凸函数可删去上述向下封闭条件，给出期望上界。内部用四次方，按符号展开仅剩单项四次和两项各二次。截断正态的四阶矩至多 $Cz^4$，由正态分部积分和 Mills 界
$$
 x\le g(x)/G(x)\le x+1/x\quad(x>0)
$$
即得。外部若 $x\ge2$，用凸函数 $x(|u|-x+1/x)_+$ 控制尾事件指示。去条件后外部方差至多 1，故期望至多
$$
 x\int_{x-1/x}^\infty G(t)\,dt
 \le \frac{x}{x-1/x}G(x-1/x)\le C G(x)
$$
（分别积分上述风险率下界和上界）。$x<2$ 直接放大常数即可。此处保留了正态尾的 $1/x$ 因子。

## 2　小平移，不限制最大系数

若 $|d|\le1/z$，则
$$
 \boxed{\quad\Pr_S(|d+I+O|\ge z)\le C(w+v).\quad} \tag{3}
$$
若 $v\le z^{-8}$，由 (1) 得 $\Pr_S(|I|>1/z)\le C v^2 z^8\le C v$。其余需 $|O|\ge z-2/z$，用 (1) 和风险率上界得到 $Cw$。若 $v>z^{-8}$，则必须有 $|I|\ge z/4$ 或 $|O|\ge z/2$，代价至多 $C v^2+C G(z/2)\le C v$。

## 3　与重合有固定间隔时

固定 $0<\kappa<1$。只要求内部满足 $\max_{j\in S}|r_j|\le1-\kappa$，空集自动满足。则存在仅依赖 $\kappa$ 的 $C_\kappa$，使
$$
 \boxed{\quad
 \Pr_S(|I+O|\ge z)\le C_\kappa(w+w^\eta v+D_2),
 \qquad \eta=\kappa^2/128 .
 \quad} \tag{4}
$$
若 $v\le w^{2\eta}$，重复 (3) 的第一种估计，所得 $C v^2 z^8\le C_\kappa v w^\eta$，因为 $z^8 w^\eta$ 有界。

否则取内部 $|r_j|$ 最大的 $j$，令 $I'=I-r_jX_j$，$v'=v-r_j^2$。当 $|X_j|\le (1+\kappa/4)z$ 时，$|r_j X_j|\le(1-3\kappa/4)z$。故左端至多
$$
 \frac{G((1+\kappa/4)z)}{G(z)}
 + C_\kappa(v')^2+C G(\kappa z/4).
$$
第一项至多 $\exp(-\kappa z^2/4)$，第三项至多 $C\exp(-\kappa^2 z^2/32)$。用 $G(z)\ge g(z)/(z+1/z)$，这两项均至多 $C_\kappa w^{3\eta}\le C_\kappa w^\eta v$。又
$$
 D_2=v^2-\sum_{l\in S}r_l^4\ge v(v-r_j^2)\ge(v')^2 .
$$
这就证明了 (4)。将最大系数单独取出的用意，是让剩余四阶矩只需要不同标签的联合入选概率。
