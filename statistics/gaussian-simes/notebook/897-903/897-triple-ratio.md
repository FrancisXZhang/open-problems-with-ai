# 897　把等负相关三元组的条件份额化为一个尾概率比

2026-12-15。解析证明草稿，待独立复核。本篇允许任意正权重。先给出判据，[898](898-tail-derivatives.md) 至 [900](900-ratio-sign.md) 将验证它，[901](901-sharp-triples.md) 给出范围和局限。

## 1　判据

设 $(Z_1,Z_2,Z_3)$ 是中心高斯向量，方差均为 1，两两相关为 $-r$，$0<r<1/2$。记
$$
 G(x)=2\bar\Phi(x),\quad g(x)=2\phi(x),\quad z_q=G^{-1}(q),
 \qquad T(z)=\Pr(\min_i |Z_i|\ge z),\qquad z>0.
$$
如果
$$
                 (T/G^3)'(z)\ge0\qquad(z>0), \tag{1}
$$
则本组三项分别满足下述条件份额界。

固定所有组外 p 值，本组三项保持原分布。各检验质量 $t_j>0$，和为 $\alpha<1$。若非空集合内每个 p 值都不超过集合质量，称该集成功。所有成功集的并仍成功，按质量比例将 1 分给这个最大成功集中的检验。无成功集或未入选时份额为零。记第 $i$ 项的份额为 $S_i$。要证对组内每个 $i$ 都有
$$
                             \mathbb E S_i<t_i . \tag{2}
$$
这里的期望只对本组取。推导用到的联合高斯结构在第 3 节。第 2 节允许 $r=1/2$。

## 2　不等权重的精确分拆

记组外指标集为 $I_{\mathrm{out}}$，用 [818](../818-824/818-pooled-triples.md) 的组外函数
$$
 Q(s)=s+\max\{t(A): A\subseteq I_{\mathrm{out}},\
                 p_j\le s+t(A)\ (j\in A)\},\qquad t(A)=\sum_{j\in A}t_j ,
$$
允许空集。固定起点 $i$，其余两个组内指标为 $j,k$。写
$$
 B=z_{Q(t_i)},\quad y_j=z_{Q(t_i+t_j)},\quad y_k=z_{Q(t_i+t_k)},\quad
 z=z_{Q(t_i+t_j+t_k)} .
$$
同一子集在 $s$ 增大后仍可选，故 $0<z<y_j,y_k<B$。对给定的 $z$ 以及任意 $y>z$，令
$$
 \begin{aligned}
 H(x)&=\Pr(\min(|Z_j|,|Z_k|)\ge z\mid Z_i=x),\\
 K_y(x)&=H(x)+\Pr(\max(|Z_j|,|Z_k|)\ge y,\,
                        \min(|Z_j|,|Z_k|)<z\mid Z_i=x),\\
 \langle f\rangle_l&=\frac1{G(l)}\int_l^\infty g(x)f(x)\,dx .
 \end{aligned}
$$
有恒等式
$$
 1-\frac{\mathbb E S_i}{t_i}
 =\frac12\sum_{y\in(y_j,y_k)}
  \left\{\langle H\rangle_y-\langle H\rangle_z+
             \langle K_y\rangle_B-\langle K_y\rangle_y\right\}. \tag{3}
$$
求和按两项列表计，即使两门槛相等也计两次。

证明时先把 $p_i$ 强制为零，记最大成功质量为 $q$。恢复后有 $S_i/t_i=\mathbf1_{\{p_i\le q\}}/q$。确实，若 $p_i\le q$ 则原最大集仍成功，否则没有包含 $i$ 的成功集。强制时若另两项的绝对值都至少为 $z$，有 $q=G(z)$。否则若 $|Z_j|\ge y_j$ 且 $|Z_k|<z$，则 $q=G(y_j)$，交换 $j,k$ 也一样。剩下的情形 $q=G(B)$。这是因为指定入选的组内项后，连同组外项能取得的最大质量正由 $Q$ 决定。

给定 $Z_i=x$ 后另外两项可交换，故第二类中指定 $j$ 的概率为 $(K_{y_j}(x)-H(x))/2$，指定 $k$ 同理。由整体翻号对称性，对 $|Z_i|$ 积分即得
$$
 \frac{\mathbb E S_i}{t_i}
 =\langle H\rangle_z+\frac12\sum_{y\in(y_j,y_k)}
       \left(\langle K_y-H\rangle_y+1-\langle K_y\rangle_B\right).
$$
这就得到 (3)。可交换性用在同一个数值门槛下，不要求两项质量相等。

## 3　一个递增函数和一个至多有一个谷底的函数

令 $d^2=1+r,\ \tau^2=(1+r)(1-2r)/r$，$\phi_s(u)=\phi(u/s)/s$。三元密度正比于 $\prod_i\phi_d(x_i)\phi_\tau(\sum_i x_i)$，见 [800](../798-804/800-negative-triangles.md)。定义
$$
 J(x,q,t)=\phi_\tau(x-q-t)+\phi_\tau(x-q+t)
          -\phi_\tau(x+q-t)-\phi_\tau(x+q+t).
$$
给定 $Z_i=x$ 后，其余两个变量的条件均值均为 $-rx$，条件协方差恒定。于是对 $x>0$，有某个共同正数 $C(x)$ 使
$$
 \begin{aligned}
 H'(x)&=C(x)\phi_d(z)\int_z^\infty \phi_d(t)J(x,z,t)\,dt,\\
 K_y'(x)&=C(x)\left\{\phi_d(z)\int_z^y \phi_d(t)J(x,z,t)\,dt
                         +\phi_d(y)\int_0^z\phi_d(t)J(x,y,t)\,dt\right\}.
 \end{aligned} \tag{4}
$$
具体地，平移求导给出每个有门槛 $q$ 的坐标在 $-q$ 的密度减去在 $q$ 的密度，再乘 $r$。合计另一个坐标的两个符号得到 $J$。两项贡献相同，公因子为密度的归一化常数乘 $2r\phi_d(x)/\phi(x)$。对 $K_y$，另一项达到 $y$ 即无门槛，落在 $[z,y)$ 时门槛为 $z$，低于 $z$ 时门槛为 $y$。在紧的平移区间上正态密度的一阶导数有可积包络，故可求导。

若 $0\le t\le x$，$J$ 是 $s=x-t$ 与 $s=x+t$ 处 $\phi_\tau(s-q)-\phi_\tau(s+q)$ 之和，因而对 $q>0,\ x>0$ 严格为正。所以 $K_y$ 在 $[y,\infty)$ 严格递增。

对 $H$，如 [799 第 3 节](../798-804/799-triangle-integral.md)，写 $A_x(s)=\phi_\tau(x-s)-\phi_\tau(x+s)$，则第一行的积分为
$$
 \int_0^\infty A_x(s)
       [\mathbf1_{\{s\ge2z\}}\phi_d(s-z)-\phi_d(s+z)]\,ds .
$$
方括号在 $2z$ 两侧先负后正。对 $x_2>x_1>0$，$A_{x_2}/A_{x_1}$ 在 $s>0$ 严格递增，因为它正比于 $\sinh(x_2s/\tau^2)/\sinh(x_1s/\tau^2)$，而 $v\coth v$ 严格递增。因此只要 $H'(x_1)\ge0$，以后就严格为正。$H(x)\to1$ 且有限点 $H(x)<1$，所以 $H$ 在 $[z,\infty)$ 递增，或先减后增。

## 4　尾部平均

三元阵正定，绝对值的不同坐标同时碰到移动边界的贡献为二阶小量，故
$$
 T'(z)=-3g(z)H(z),\qquad \langle H\rangle_z=T(z)/G(z),
 \qquad
 (T/G^3)'(z)=\frac{3g(z)}{G(z)^3}
                    \left(\langle H\rangle_z-H(z)\right). \tag{5}
$$
若 (1) 成立，$H$ 在起点不高于其尾部平均。结合第 3 节，$H-\langle H\rangle_z$ 在 $[z,\infty)$ 先非正后非负，总积分为零，积分的权为 $g$。因此删除任一初始段只会提高平均，$\langle H\rangle_y\ge\langle H\rangle_z$。又因 $\langle K_y\rangle_B>\langle K_y\rangle_y$，(3) 给出 (2)。

这里实际只需在组外数据给定的那一个 $z$ 处有 (1)。反过来，若某个 $z$ 处 (5) 严格为负，则 $\langle H\rangle_y<\langle H\rangle_z$ 对充分接近 $z$ 的 $y>z$ 成立。取两个 $y$ 相等并使 $B$ 充分接近它们，(3) 就会反向。[901](901-sharp-triples.md) 会实现这样的外部配置。
