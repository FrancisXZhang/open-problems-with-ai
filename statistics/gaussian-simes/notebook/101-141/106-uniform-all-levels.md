# 106　一个与项数和水平同时无关的谱半径

2026-12-13。**证明草稿，未独立审查，未确认文献首创性。** 使用 [103](103-symmetric-hermite.md)、[104](104-ballot-projection.md)、[105](105-independent-pair.md)。其中 103 用到 [91 第 2 节](../051-100/91-count-explicit.md) 的高斯乘积不等式，105 用到 [79 第 1 节](../051-100/79-boundary-shares.md) 的边界公式。不依赖其他渐近结论或区间脚本。下面的常数尚未数值化。后续 [113](113-short-projection.md) 用泊松计数和局部二阶矩重证 104 的投影界。[107 第 1 节](107-spectrum-audit.md) 给出 105 中二元公式的另一种证明。

## 1　结论

设 $R$ 为任意 $m$ 维相关阵，$Z\sim N(0,R)$，$p_i=2\Phi(-|Z_i|)$，令
$$
F_R(\alpha)=P(\exists j:p_{(j)}\le j\alpha/m),\quad
\delta=1-\alpha,\qquad S_2=\sum_{i<j} R_{ij}^2.
$$
存在绝对常数 $\epsilon_0>0,c>0$，对所有 $m\ge2$、所有 $0<\alpha<1$ 同时成立
$$
\boxed{\quad
\|R-I\|_{\rm op}\le\epsilon_0
\quad\Longrightarrow\quad
\alpha-F_R(\alpha)\ \ge\
c\,\frac{S_2}{m}\,\delta\,
\frac{\alpha^2}{1+m\delta^2}.\quad}\tag{1}
$$
此处为等权检验。$\epsilon_0$ 与 $m,\alpha$ 无关。允许稠密相关，任意正负号，但要所有特征值同时接近 1，未覆盖一般奇异阵。取 $\epsilon_0<1$，则 $R$ 正定。只要有非零相关就严格，完全独立时等号由 104 的圆周比例给出。$m=1$ 也为等号。与 [90](../051-100/90-explicit-all-levels.md)、[92](../051-100/92-uniform-spectrum.md) 的显式条件相比，不能用其中的数值直接代替这里的存在常数。

## 2　保留全部二元分布的贡献

记 $A$ 为接受事件，$P_I(A)=\delta$。独立时以下计算中的 $U_i$ 是独立均匀 p 值。记 $\epsilon=\|R-I\|_{\rm op}\in(0,1/10]$。由 103 的 (3) 将支撑恰好等于二的所有次数作为整体保留，
$$
\begin{aligned}
\alpha-F_R
&=\sum_{i<j}(\alpha-F_{R_{ij}})+\mathcal E,\\
\mathcal E
&=\sum_{\boldsymbol k:\,k\ge3} E_R P_{\boldsymbol k}\ E_I[\mathbf1_A P_{\boldsymbol k}].
\end{aligned}\tag{2}
$$
$F_{R_{ij}}$ 表示只留这一对相关、仍检验全部 $m$ 项的概率。取
$$
\Lambda=\frac{\alpha^2\delta}{1+m\delta^2}.
$$
我们分别验证统一的下界和上界
$$
\alpha-F_\rho\ge c_1 \rho^2 \Lambda/m,\qquad
|E_I[\mathbf1_A P_{\boldsymbol k}]|\le C_1^d\Lambda\quad(k\ge3).\tag{3}
$$

## 3　水平不低于一半

$m\ge16$ 时，$s=\min(m,\delta^{-2})$，$\delta s/m$ 与 $\Lambda$ 之比在 $[1,8]$ 内。故 105 式 (1) 和 104 式 (1) 正是所需的界。

$3\le m<16$ 时，$\Lambda\ge\delta/20$。104 第 2、3 节对 $u=v=1$ 仍适用，直接得 (5) 的 $C^d\delta$ 界。也可令所有点在全圆平移，接受时 $U_i>1/30$，由 104 的单变量界，至多 $N_{\boldsymbol k}\le 15^{15}$ 个乘积，直接得此界。二元下界只取 105 中 $l=2$，概率 $\delta(1-2t)^{m-3}\ge c\delta$，$t=\alpha/m$。此时 $u=t,w=2t\le2/3$。105 第 4 节只须用 $z\ge0.4$ 代替 $z\ge1/2$，仍有 $G(6z)/G(z)\le e^{-35(0.4)^2/2}<1/8$。故下界至少 $c\rho^2\delta$。

$m=2$ 时无高阶支撑，$u=\alpha/2,w=\alpha,\ z=G^{-1}(\alpha)\ge\delta$，$z\le z_{1/2}$。用 105 式 (5) 并翻号令 $\rho\ge0$。在 $w/8\le G(x)\le w/4$，$J\ge1/8$，$x$ 属于一个固定的正紧区间，所取区间长有正下界，$\phi_\sigma(z-\rho x)$ 也有正下界，而 $1-e^{-2\rho xz/\sigma^2}\ge c\rho\delta$。故下界仍为 $c\rho^2\delta$。

## 4　水平小于一半

此时 $\alpha^2/(4m)\le\Lambda\le 2\alpha^2/m$。对单对，仍只取 $W=2t,\ U=t$。当 $m\ge3$，此事件概率 $\delta(1-2t)^{m-3}\ge c$，例如用 $2t\le1/m$。$m=2$ 时概率为一。$2t\le1/2$，由 105 第 4 节得到 $c\rho^2 t^2$ 的下界。

下面直接给出一个不使用 104 圆周平移估计的高阶界。按首次越线排名 $j$ 分解拒绝事件，记各事件 $B_j$，它们属于 $\mathcal F_v$，$v=jt$，记号见 104 第 3 节。因 $E_I P_{\boldsymbol k}=0$，
$$
|E_I[\mathbf1_A P_{\boldsymbol k}]|\le
\sum_{j=1}^m |E_I[\mathbf1_{B_j}P_v]|.
$$
独立条件期望 $P_v$ 中每个指标 $l$ 的单变量函数 $a_l$ 换成 $a_{l,v}$，在 $(v,1]$ 上取平均。由 104 式 (3) 前的单变量界以及均值为零，
$$
E|a_{l,v}(U)|\le 2\int_0^v |a_l(x)|dx\le C^l v^{19/20}.
$$
在 $B_j$ 上 $N(v)\ge j$。取 $\theta=\log 2$，对每个乘积的绝对值乘 $e^{\theta(N(v)-j)}$ 后可去掉事件限制。其 $k$ 个有指标的位置各额外付出至多 2，其余位置各贡献 $1+v$。于是
$$
|E_I[\mathbf1_{B_j}P_v]|
\le C^d\sqrt{N_{\boldsymbol k}}\, (jt)^{19k/20}e^{-(\log2-1/2)j}.
$$
因 $k!/\prod k_l!\le 2^{d-1}$（有序拆分），$\sqrt{N_{\boldsymbol k}}\le C^d(m/k)^{k/2}$。又 $\sum_{j\ge1} j^{19k/20}e^{-cj}\le C^k k^{19k/20}$，可用半个指数控制各项幂的最大值。故
$$
|E_I[\mathbf1_A P_{\boldsymbol k}]|
\le C^d\alpha^{19k/20}(k/m)^{9k/20}
\le C_1^d\alpha^2/m,\quad k\ge3.
$$
最后一步用 $k\le m$，$9k/20\ge1$，保留一个 $k/m$，将 $k$ 吸收入常数的幂。至此 (3) 对两段水平均已证明。

## 5　统一求和

由 (3)、103 式 (1) 及 $d$ 的分拆数至多 $2^{d-1}$，
$$
|\mathcal E|\le
\frac{S_2}{m}\Lambda\sum_{d\ge3} C_2^d\epsilon^{d-2}.
$$
取 $\epsilon_0\le1/10$ 足够小，使 $C_2\epsilon_0\le1/2$ 且 $2C_2^3\epsilon_0\le c_1/2$。代回 (2) 得 (1)，$c=c_1/2$。这里是先固定绝对常数再对全部 $m,\alpha$ 统一求和。没有交换随维数改变的非一致极限。

**待复核之处。** 103 里对两个不同邻居同时取二次系数、104 里首尾插值后的第四矩与各层的可积性、(6) 的差值依赖于哪个区间、105 的两个嵌套门槛事件，以及本篇按支撑归类的归一化。公式 (1) 是一般问题的一个充分条件，不能由此向任意相关阵作连续延拓。
