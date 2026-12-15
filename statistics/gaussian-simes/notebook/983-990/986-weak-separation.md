# 986　相关趋零时保留完整的二次系数

2026-12-15。解析证明草稿，待独立复核。续 [985](985-separated-tails.md)。现在 $r=\max_{i\ne j\in B}|\rho_{ij}|\to0$。若 $r=0$，独立给出 $\mathbb E H_B=t$。以下设 $r>0$。对 $|S|\ge3$ 要估计 $\mathbb E L_S$，这次在取绝对值前扣除独立情形的一阶展开。

## 1　从一个边际出发对密度求导

将 $S$ 的协方差写成 $I+vA$，$0\le v\le1$，其中 $A=R_S-I$，故 $\|A\|_{\rm op}\le d r$。记联合密度为 $f_v$。任选一个坐标记为 $X$，其余向量记为 $Y$。写 $b=A_{Y,X}$，则
$$
 f_v(x,y)=\phi(x)f_{Y\mid x,v}(y),\quad
 \mu_v=v b x,\qquad C_v=I+vA_{Y,Y}-v^2bb^\top
$$
分别给出条件均值、协方差。对充分小的 $r$，$C_v=I+O_d(r)$ 且逆有界。令 $w=y-\mu_v$。对数密度的一阶导数绝对值至多 $C r(1+|x|\|w\|+\|w\|^2)$，二阶导数绝对值至多 $C r^2(1+x^2+\|w\|^2)$。这是因为 $\mu'_v=bx$，$\mu''_v=0$，$C_v$ 和其逆的一、二阶导数分别为 $O_d(r)$ 和 $O_d(r^2)$。故
$$
 |\partial_v^2 f_v(x,y)|
 \le C r^2(1+x^2)\phi(x)(1+\|w\|^4)f_{Y\mid x,v}(y)
 \le C r^2(1+x^2)e^{Cr^2x^2}\phi(x)e^{-3\|y\|^2/8}. \tag{1}
$$
末步先将多项式吸收到衰减中，使剩下的指数至多 $-7\|w\|^2/16$ 加常数，再用 $\|w\|^2\ge(6/7)\|y\|^2-6\|\mu_v\|^2$。这里让 $x$ 保持标准正态的边际，保留的是 $1+x^2$ 而非四次幂。

取 $q=Q(t)$，$D=q-Q(0)$。在 $Y$ 的任意两个指定坐标都满足 $|Y_j|\ge z_q$ 的区域上，(1) 的最后一因子对 $y$ 的积分为 $O(q^{3/2})$，由两次一维尾界直接得到。对 $X$ 的部分，若 $\eta t\le s\le q$，
$$
 \int_{|x|\ge z_s}(1+x^2)e^{Cr^2x^2}\phi(x)\,dx
       \le C s(1+a^2)e^{C' r^2a^2}. \tag{2}
$$
因为 $1-2Cr^2\ge1/2$，用变方差正态的尾部二阶矩积分，再用 $z_s\le z_{\eta t}=a+O_\eta(1/a)$。对 $q-D<p_X\le q$ 且 $D<q/2$ 的窗口，(2) 右端的 $s$ 可换成 $D$，此时直接用 $z_{q-D}\le z_{t/2}$ 及窗口概率 $D$。

## 2　差分在零处的抵消

给定外部，$\int L_S f_0=0$ 见 [985 第 1 节](985-separated-tails.md)。并且
$$
            \partial_v f_v|_{v=0}=\sum_{i<j}A_{ij}x_i x_j f_0
$$
与 $L_S$ 的积分也为零，因为 $L_S$ 对每个坐标都是偶函数。由带积分余项的 Taylor 公式，只需对 $|L_S|$ 积分 (1)。可在固定 $r$ 充分小时用高斯衰减统一控制求导和积分。

* 若 $D<q/2$，用 [985 式 (1)](985-separated-tails.md)。全体过线的部分，任选 $X$ 用 (2) 取 $s=q$，再乘 $D/q$。窗口部分按落入窗口的坐标选 $X$，用 (2) 的窗口版本。两部分均保留另外两项的 $q^{3/2}$。
* 若 $D\ge q/2$，用 [985 式 (2)](985-separated-tails.md)。取 $X$ 为 $i(J)$，在 (2) 用 $s=x_J$，与份额中的分母正好抵消。可再乘 $2D/q\ge1$。

合并得到
$$
 |\mathbb E_B L_S|
    \le C r^2 (1+a^2)e^{C' r^2a^2}\,t D q^{1/2}.
$$
由 $q\le\alpha$ 及 [983 式 (2)](983-exterior-window.md)，
$$
 |\mathbb E L_S|\le C r^2 a^2 t^2 \sqrt\alpha\,e^{C' r^2a^2}. \tag{3}
$$

## 3　与两项余量比较

设 $P$ 是所有二项差分期望的相反数之和。由 [984 式 (4)](984-pair-constant.md) 和 $\Pr(\mathcal E)\to1$，
$$
       P\ge (4\log2-o(1))t^2a^2\sum_{i<j\in B}u_i u_j\rho_{ij}^2 .
$$
为吸收 (3) 的指数，在达到 $r$ 的一对还可用
$$
            P\ge c\,t^2a^2 r^2 e^{c r a^2}. \tag{4}
$$
在 [984 式 (3)](984-pair-constant.md) 的等式取积分参数 $s\in[1/2,1]$。其中 $y=r z_W x/\sigma^2\ge r a^2/2$，$\sinh(y)\ge c y e^{y/2}$，负指数的绝对值至多 $C r^2 a^2$。因 $r\to0$，最终可保留正指数 $r a^2/8$。再用长度下界 $z_{sU}-z_{sW}\ge c_\eta/a$ 即得 (4)。

因此 (3) 为 $o(P)$，无论 $t/\alpha$ 多小或 $r$ 趋零多快。组大小有界，差分相加得
$$
 \boxed{\quad
 t-\mathbb E H_B\ge (4\log 2-o(1))t^2a^2
       \sum_{i<j\in B}u_i u_j\rho_{ij}^2 .
 \quad} \tag{5}
$$
此结论允许外部各组内相关任意。它只要求本组的 $r$ 趋零。
