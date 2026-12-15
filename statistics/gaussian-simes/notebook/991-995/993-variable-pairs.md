# 993　只用外部二阶矩处理分离的方向

2026-12-15。解析证明草稿，待独立复核。沿用 [991](991-uniform-exterior.md)、[992](992-limit-shares.md)。对一个固定大小的高斯组 $B$，$t=h(B)\to0$，$a=z_t$，$q=Q_I(t)=tT$，$\mathbb E T^2\le C_0^2$。本组 $u_i\ge\eta>0$，至少两项。令 $r$ 是组内最大的相关绝对值，$\sigma=\sqrt{1-r^2}$。假设 $a\sigma\to\infty$。

## 1　固定截断下的两项下界

考虑 $T\le A$，其中 $A>1$ 固定。对一对 $i,j$ 记 $u=u_i,v=u_j$，$R=|\rho_{ij}|$。以 $t$ 为单位写
$$
       x=Q_I(tu)/t,\qquad y=Q_I(tv)/t,\qquad w=Q_I(t(u+v))/t .
$$
则 $w-x\ge v,\ w-y\ge u$，三个数均在 $[\eta,A]$。记两项余量为 $D_i+D_j$，采用 [984 式 (1)](../983-990/984-pair-constant.md)，其中 $U=tx,\ W=tw$，第二个方向用 $ty$ 替代 $U$。对任意外部，余量非负。

若 $r\to0$，对 $T\le A$ 有
$$
 \begin{aligned}
 D_i+D_j
 &\ge(1-o_A(1)) t^2a^2 R^2 w\,[u\log(w/x)+v\log(w/y)]\\
 &\ge(2-o_A(1)) t^2a^2 R^2 uv . \tag{1}
 \end{aligned}
$$
第一行重复 984 第 2 节的积分。对 $s\in[\delta,1]$ 直接用 $a(z_{stx}-z_{stw})=\log(w/x)+o_{A,\delta}(1)$，以及 $2\phi(z_{tw})=(1+o_A(1))atw$。两方向合计再让 $\delta\downarrow0$。对数有正下界，因为 $w-x,w-y\ge\eta$。第二行用 $w\log(w/x)\ge w-x$。有限外部时 $w$ 可远大于 $u+v$，本篇只保留系数 2。

若 $r$ 有正下界，对达到 $r$ 的一对同理重复 984 第 3 节。积分区间长度至少为 $c_A/a$，密度的平方指数误差为 $O_A(1)$。得到
$$
             D_i+D_j\ge c_A t\,\frac{\phi(a\sqrt{(1-r)/(1+r)})}{a\sigma} . \tag{2}
$$

## 2　以三项联合尾控制高阶差分

采用 [985 第 1 节](../983-990/985-separated-tails.md) 的差分 $L_S$。若 $|S|\ge3$，有
$$
        |L_S|\le 2^d\mathbf1_{\{p_i\le q,\ i\in S\}}.
$$
本篇有二阶矩，因而无需再按门槛跳幅分情况。

若 $r$ 有正下界，挑三个坐标并枚举符号。一个带符号的和必须至少为 $3z_q$，其方差至多为 $3(1+2r)$。令 $\beta=\min(2,3/(1+2r))$，由 [985 第 3 节](../983-990/985-separated-tails.md) 的尾比，有
$$
          \mathbb E_B |L_S|\le C_d G(\sqrt\beta\,z_q)
                 \le C_d T^2 G(\sqrt\beta\,a).
$$
对外部取期望，因 $\beta-2/(1+r)\ge c\sigma^2$，右端期望与 (2) 的比至多 $C_A a\sigma e^{-c a^2\sigma^2}=o(1)$。只需选定 $A$ 使 $\Pr(T\le A)\ge1/2$。其他外部上的二项贡献仍非负，所以
$$
                  (t-\mathbb E H_B)/(t^2a^2)\to+\infty . \tag{3}
$$

若 $r\to0$，按 [986](../983-990/986-weak-separation.md) 在独立密度处展开，常数项与一次项积分为零。对 $I+v(R_S-I)$ 的高斯密度 $f_v$，有
$$
       |\partial_v^2 f_v(x)|\le C_d r^2 e^{-3\|x\|^2/8}
                             \qquad(0\le v\le1)
$$
对充分小的 $r$ 成立。直接对逆矩阵和行列式求导，一、二阶对数导数分别为 $O_d(r)(1+\|x\|^2)$ 和 $O_d(r^2)(1+\|x\|^2)$。密度的最大协方差特征值趋于 1，吸收四次多项式后仍能保留所写指数。三个坐标各自在 $|x_i|\ge z_q$ 上积分，每个至多给 $C q^{3/4}$，对 $0<q<1$ 均成立。故
$$
            |\mathbb E L_S|\le C_d r^2\mathbb E q^{9/4}
                    \le C_d C_0^2 r^2t^2 .
$$
这个误差是 $o(r^2 t^2a^2)$。若 $r=0$，它严格为零。将 (1) 对所有对相加，用 $\Pr(T\le A)\ge1-C_0^2/A^2$。由于 $\sum_{i<j\in B}u_i u_j\rho_{ij}^2\ge\eta^2 r^2$，先取序列下极限，再令 $A\to\infty$，得
$$
            t-\mathbb E H_B\ge(2-o(1))t^2a^2
                          \sum_{i<j\in B}u_i u_j\rho_{ij}^2 . \tag{4}
$$
(3)、(4) 均只需要 $t\to0$，允许 $\alpha$ 固定。
