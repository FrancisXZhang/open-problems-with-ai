# 741　直接比较同一高斯样本上的两个判定

2026-12-15。解析证明草稿待独立复核。继续用 [740](740-finite-transfer.md) 的两张表、权重和加权平均距离 $b$。两张表都由同一个 $d$ 维标准高斯向量投影。$E_x,E_y$ 表示它们在同一显著性水平 $0<\alpha<1$ 的拒绝事件。本篇先控制临界成功集的门槛不超过 $1/2$ 的情形。下一篇专门处理更大的门槛。

## 1　按方向确定最早成功的位置

写 $Y=RV$，其中 $V$ 在单位球面均匀，$R\sim\chi_d$，二者独立。对固定 $V$ 和每个非空集合 $I$，置 $q=w(I)$。在表 $x$ 上拒绝的临界半径为
$$
 r_x(V)=\min_{I\ne\varnothing}\frac{z_{\alpha q}}{\min_{i\in I}|\langle x_i,V\rangle|}.
$$
分母零时取无穷。几乎处处有限，拒绝等价于 $R\ge r_x(V)$。取一个实现最小值的集合 $I=I_x(V)$，并列时用固定次序。记 $q_x=w(I)$。则有绝对常数 $C$ 使
$$
 \boxed{\quad
 \Pr(E_x\setminus E_y,\ \alpha q_x\le1/2)
 \le C d^{7/4}\sqrt{\alpha b} .\quad} \tag{1}
$$
这里不要求 $y$ 为正交组。两表对调也成立。特别地，当 $\alpha\le1/2$ 时，这控制了完整的判定差异。

## 2　给定方向后的变动量

简记 $r=r_x(V),\ q=q_x,\ z=z_{\alpha q}$，以下假设 $z\ge z_{1/2}>0$。记
$$
 s_i=\sqrt{1-\langle x_i,y_i\rangle^2},\qquad
 \epsilon=\left(\frac1q\sum_{i\in I}w_i s_i\right)^{1/2}.
$$
设 $h_d$ 是 $\chi_d$ 的密度，定义
$$
 B_d(r)=\begin{cases}
 \sqrt d,&r\le\sqrt d,\\
 r h_d(r),&r>\sqrt d .
 \end{cases}
$$
先证
$$
 \Pr(E_x\setminus E_y\mid V)
 \le C(1+r)B_d(r)\epsilon . \tag{2}
$$

事实上 $\sup_{t\ge r}t h_d(t)$ 和 $\Pr(R\ge r)$ 都至多为 $C B_d(r)$。前者的函数在 $\sqrt d$ 处达到最大值，且最大值至多 $C\sqrt d$。因为 $\log(t h_d(t))$ 在 $[\sqrt d,\sqrt d+1]$ 上二阶导数介于 $-2$ 和 $-1$ 之间，而在左端导数为零，积分 $h_d$ 在这段的下界即可。对 $r>\sqrt d$，$\log h_d$ 的导数非正且二阶导数至多 $-1$，故尾积分至多 $C h_d(r)$。

若 $\epsilon>1/2$ 或 $\sqrt2 r\epsilon>z/2$，由上述尾界直接得 (2)。若 $\epsilon=0$，所选集无需移动。其余情形从 $I$ 中删去 $s_i>\epsilon$ 的项，损失至多 $\epsilon q$。调号后每个保留方向移动的欧氏距离至多 $\sqrt2\epsilon$。在原半径处，保留项绝对投影均至少为 $z-\sqrt2 r\epsilon$。因此只要半径增至
$$
 r'=r\,\frac{z_{\alpha q(1-\epsilon)}}{z-\sqrt2 r\epsilon}
$$
新表一定拒绝。因 $g(t)/G(t)\ge t$，有
$z_{\alpha q(1-\epsilon)}-z\le-\log(1-\epsilon)/z\le2\epsilon/z$。
从而 $\log(r'/r)\le C(1+r)\epsilon$。在 $[r,r']$ 上对 $t h_d(t)$ 按 $dt/t$ 积分即得 (2)。

## 3　不随表长增长的角度积分

若 $i\in I$，则 $G(r|\langle x_i,V\rangle|)\le\alpha q$。因此
$$
 \epsilon^2\le \alpha\sum_i
 \frac{w_i s_i}{G(r|\langle x_i,V\rangle|)} .
$$
将 (2) 乘以方向条件指示再平方取期望，用 Cauchy–Schwarz 和旋转对称性。要得 (1)，只需对均匀方向第一坐标 $V_1$ 证明
$$
 \mathbb E\sup_{r\ge0}
 \frac{(1+r)^2 B_d(r)^2}{G(r|V_1|)}\le C d^{7/2}. \tag{3}
$$
双侧正态尾概率的倒数由 $1/G(t)\le C(1+t)e^{t^2/2}$ 控制，以下分别对两段处理。

当 $r\le\sqrt d$ 时，上确界的期望至多为
$$
 C d^{5/2}\mathbb E\exp(d V_1^2/2)\le C' d^3 .
$$
确实由 $Y_1=R V_1$ 和半径独立性，$\mathbb E V_1^{2j}=\mathbb E Y_1^{2j}/\mathbb E R^{2j}\le\mathbb E Y_1^{2j}/d^j$。把指数中 $d$ 换成 $d-1$，损失至多 $\exp(1/2)$，再逐项用上述界。与一维标准正态的平方指数矩比较得到 $\sqrt d$。

当 $r\ge\sqrt d$ 时，端点 $r=\sqrt d$ 可归入前一段。写 $x=r^2$，令 $q_d(x)$ 为自由度 $d$ 的卡方密度。因 $r h_d(r)=2xq_d(x)$，只需控制
$$
 \mathbb E\sup_{x\ge d}x^{7/2} q_d(x)^2\exp(x V_1^2/2) .
$$
对任意 $x\ge d$，其后长度 1 的区间内 $q_d(y)\ge c_0 q_d(x)$。这由 $q_d(y)/q_d(x)=(y/x)^{d/2-1}e^{-(y-x)/2}$ 直接得到，其余因子不减。故上确界至多为常数乘同一函数在 $[d,\infty)$ 上的积分。

最后对 $x\ge d$ 有
$$
 q_d(x)\mathbb E\exp(x V_1^2/2)\le C .
$$
$d=1$ 时为 $(2\pi x)^{-1/2}$。$d\ge2$ 时按 $R^2=Y_1^2+\sum_{j\ge2}Y_j^2$ 条件化，利用 $V_1$ 与 $R$ 独立，左边等于
$$
 \int_0^x \frac{q_{d-1}(x-u)}{\sqrt{2\pi u}}\,du .
$$
$d=2$ 时用 $\int_0^x[u(x-u)]^{-1/2}du=\pi$。$d\ge3$ 时 $q_{d-1}\le1/2$，因为它是自由度二的密度或该密度与概率分布的卷积。在 $u\le1$ 用密度界，其余用概率积分为 1 即可。

所以所需期望至多为 $C\int_0^\infty x^{7/2}q_d(x)\,dx\le C'd^{7/2}$，末步可用卡方四阶矩 $d(d+2)(d+4)(d+6)$。这证明 (3)，因而得到 (1)。整个证明不要求 $I_x(V)$ 或 $r_x(V)$ 与任一投影独立。
