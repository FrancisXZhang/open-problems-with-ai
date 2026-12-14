# 471　去掉少量独立噪声时的概率比较

2026-12-14。解析证明草稿，待独立复核。证明 [466 式 (2)](466-rare-union.md)。令 $0<\eta\le1/2$，固定 $p>1$ 和 $0<d_-\le d_j\le d_+<\infty$。本篇常数可依赖这些固定参数和各段共同的门槛比上限 $A$。所有组的门槛集有限。

## 1　对协方差求导

沿用 466 的 $D_j=\exp[-(S_{j,\eta}/d_j)^p]$，$P(b)=\mathbb E\prod_jD_j(Y_j(b))$，$1/2\le b<1$，$\tau=1-b$。$Y_j(b)$ 在各自的底层空间中是标准高斯，任意不同两组的交叉协方差为 $bI$。定义
$$
 C_j(y)=\mathbb E\left[\prod_{k\ne j}D_k(Y_k(b))\ \bigg|\ Y_j(b)=y\right].
$$
则
$$
 P'(b)=\frac{1}{2b}\sum_j\mathbb E\langle \nabla D_j(Y),\nabla C_j(Y)\rangle .\tag{1}
$$
这里 $Y$ 只须具有一组的标准高斯边际。事实上，对联合高斯密度关于 $b$ 求导，得到对所有不同组的无序对、所有同名坐标各作一次混合偏导再求和。取傅里叶变换即可验证，两边都对应乘上 $-\sum_{j<k}\langle \xi_j,\xi_k\rangle$。分部积分将两个导数分别转移给两个组函数。

给定 $Y_j(b)=y$，其余组的联合分布是
$$
 Y_k=b y+B_k,\qquad B_k=\sqrt{b\tau}\,G_0+\sqrt{\tau}\,G_k\qquad(k\ne j),
$$
用 [467 第 3 节](467-residual-scores.md) 的独立噪声。确实剩余协方差在对角为 $(1-b^2)I$，非对角为 $b(1-b)I$。因此 $\nabla C_j$ 是各个其他组导数乘剩下因子的条件期望之和，再乘 $b$。无序对在按 $j$ 求和时出现两次，得 (1)。

有限系统中，各 $D_j$ 有界且 Lipschitz，因为有限个得分的导数受该得分乘有限常数控制，$s^p e^{-s^p}$ 有界。可以先用光滑卷积、分部积分再取极限，梯度在几乎处处收敛且一致有界。对 $b<1$ 底层向量的联合密度非退化，即使检验方向之间线性相关也无妨。

## 2　其余各组的条件导数

固定当前组 $j$ 和一个方向 $a_i$，记 $P_i$ 为向其正交补的投影，$y=V+x a_i$，暂取 $x>0$。外部得分只包括 $k\ne j$。令 $\eta_0=255/256,\ \gamma_0=1/16$，
$$
 L_i(V)=\mathbb E_B m_{\eta_0}(V)^{\gamma_0},
 \qquad m_{\eta_0}(V)=1+
 \left(\sum_{k\ne j} S_{k,\eta_0}(bV+B_k)^p\right)^{1/p}.
$$
则
$$
 \|\nabla C_j\|\le \tau^{-1/2},\qquad
 x\,[\partial_x C_j(V+x a_i)]_+\le C(1+\log L_i(V)).\tag{2}
$$
第一式将方向导数移到共同噪声 $G_0$ 的平移密度上，用 $0\le\prod D_k\le1$ 和柯西不等式。第二式先固定外部噪声，写
$$
 U(x)=\left(\sum_{k\ne j}
             (S_{k,\eta}(b(V+x a_i)+B_k)/d_k)^p\right)^{1/p}.
$$
组权重分别乘 $1/d_k$ 不影响 467 式 (4) 的确定性推导。故
$$
 x[(e^{-U(x)^p})']_+
 \le p\eta^{-2} U(x)^p e^{-U(x)^p}
       (1+\log_+(U(0)/U(x)))
 \le C(1+\log m_{\eta_0}(V)).
$$
这里 $U(0)\le m_{\eta_0}(V)/d_-$，且 $u^p e^{-u^p}(1+\log_+(1/u))$ 有界。外部组为空时导数为零。取条件期望并用 Jensen 不等式 $\mathbb E_B\log m_{\eta_0}\le\gamma_0^{-1}\log L_i$ 即得。负 $x$ 用 $-a_i$ 作方向，投影 $P_i$ 不变。

## 3　只控制会降低乘积的方向

在 (1) 的单个期望中，记 $S=S_{j,\eta}(Y)$，$z$ 为任一达到此最大值的门槛。几乎处处可以使用该门槛的导数。写 $x_i=|\langle a_i,Y\rangle|$，$\omega_i=w_i f_{\eta,z}(x_i)$，所以 $\sum_{i\in J_j}\omega_i=S$。$\nabla D_j$ 是各个向内方向 $-\operatorname{sgn}(\langle a_i,Y\rangle)a_i$ 的非负组合，对应系数至多为
$$
 C S^{p-1}e^{-(S/d_j)^p}\omega_i R(z).
$$
因此只需要 (2) 中向外导数的正部。

若 $x_i<z/2$，则 $R(z)f_{\eta,z}(x_i)\le C$，因为 $R(z)z\ge z^2$ 且 $T(z)\le z^2/2+\log z+C$ 对 $z\ge1$ 成立。这批项的总代价由第一条导数界控制为 $C\beta_j/\sqrt\tau$。其余项 $R(z)/x_i\le4$。由 (2) 和以 $\omega_i/S$ 为权的 Jensen 不等式，
$$
 [-\langle \nabla D_j,\nabla C_j\rangle]_+
 \le \frac{C\beta_j}{\sqrt\tau}
   + C S^p e^{-(S/d_j)^p}(1+\log(W/S)),\tag{3}
$$
其中
$$
 W=\max_{v\ \text{在本组网格}}\sum_{i\in J_j}
    w_i f_{\eta_0,v}(\langle a_i,Y\rangle)L_i(P_iY)\ \ge S.
$$
因为 $\eta\le\eta_0$ 且 $L_i\ge1$，可把所有项加入正部上界后使用 $W$。在实际随机选取的 $z$ 上，$W$ 仍有 [470 式 (2)](470-log-moment.md) 的概率控制。

## 4　零噪声处的可积性

由 467 式 (1) 及 470 式 (2)，
$$
 \Pr(S>v)\le C\beta_j/v\quad(v>0),\qquad
 \Pr(W>v)\le C\beta_j(1+\log(1/\tau))/(\tau v)\quad(v\ge u_0)
$$
其中 $u_0\ge1$ 可固定。对 $a>0$ 在 $a<S\le2a$ 上，
$$
 \begin{aligned}
 \mathbb E[\mathbf1_{\{a<S\le2a\}}\log(W/S)]
 &\le \int_0^\infty \Pr(S>a,\ W>a e^y)\,dy\\
 &\le C\frac{\beta_j}{a}
       (1+\log_+(1/a)+\log(1/\tau)).
 \end{aligned}
$$
先积分到 $y=\log_+(u_0/a)$，其后取两个尾界的较小者。用 $\int_0^\infty\min(1,B e^{-y})\,dy\le1+\log_+ B$ 即得，注意 $1+\log(1+\log(1/\tau))\le1+\log(1/\tau)$。

现在取 $a=2^k$，$k$ 遍历整数，乘 $(2a)^p e^{-(a/d_+)^p}$ 求和。因 $p>1$，零点一侧与无穷远一侧均收敛。得到 (3) 右边的期望至多 $C\beta_j/\sqrt\tau$。代回 (1)，由 $2b\ge1$ 和 $\sum_j\beta_j\le1$，
$$
 P'(b)\ge -C(1-b)^{-1/2}.
$$
先积分到 $b<1$，再由连续有界函数的支配收敛令 $b\uparrow1$。从而 $P(1)\ge P(1-\tau)-2C\sqrt\tau$，证毕。
