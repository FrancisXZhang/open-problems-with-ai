# 351　给最大排名设上限，保留单对余量

2026-12-13。局部解析草稿，待独立复核。这里对 [79 第 1 节](../051-100/79-boundary-shares.md) 的边界积分设排名上限。它与 [292](../292-296/292-grid-tail.md) 的质量截断有区别，在最高一档允许总份额超过 1。这样就能直接控制前 $J$ 个排名的拒绝概率。

## 1　截断规则

取 $m^{-10}\le\alpha\le a<1,\ t=\alpha/m,\ L=\log(1/t)$，$J$ 为整数，$2\le J\le m$。写 $G=2\bar\Phi,\ z_u=G^{-1}(u)$，$p_i=G(|Z_i|)$，$Z$ 为相关阵 $R$ 的中心高斯向量。先假定 $R$ 正定。令
$$
 Q_i=t\max\{1\le k\le J:\ \#\{l\ne i:p_l\le kt\}\ge k-1\},
 \qquad H_i=t\mathbf1_{\{p_i\le Q_i\}}/Q_i .
$$
若 $p_i\le Q_i$，实际前 $J$ 名中最大的成功排名为 $Q_i/t$，因为更大的排名即使把 $i$ 设成零也不会成功。反过来，设最大成功排名为 $k$，所有不超过 $kt$ 的 p 值对应的 $Q_i$ 都等于 $kt$。因此
$$
 F_J=\Pr(\exists k\le J:p_{(k)}\le kt)\le\sum_i \mathbb E H_i .
$$
最高成功排名为 $J$ 时，过线的个数可能比 $J$ 多，这是唯一可能不等的地方。

对固定有序对 $i,j$，在余下 $m-2$ 个值中记 $N(q)=\#\{l\notin\{i,j\}:p_l\le q\}$。令
$$
 U=t\max\{1\le k\le J:N(kt)\ge k-1\},\quad
 W=t\max\{2\le k\le J:N(kt)\ge k-2\}.
$$
则 $t\le U\le W\le Jt$，且 $U<Jt$ 时 $W\ge U+t$。若 $p_j\le W$ 则 $Q_i=W$，否则 $Q_i=U$。后一句是因为在 $Q_i\le W$ 内 $j$ 无法被计入。

## 2　有向积分

记 $A_q(x)=\min(1,G(x)/q)$，对 $w=2t,\ldots,Jt$（步长 $t$）定义余下坐标的函数
$$
 B_{w,x}=\mathbf1_{\{W=w\}}\,(A_U(x)-A_w(x)).
$$
它逐坐标偶对称，依赖的门槛为 $\pm z_{\ell t}$，$1\le\ell\le J$。有 $0\le B_{w,x}\le A_t(x)$，在 $0\le x< z_{Jt}$ 时恒为零。对正定相关阵 $S$ 写
$$
 I_{ij}(S)=\sum_w\sum_{s=\pm1}s\int_0^\infty
 \int B_{w,x}(y)\frac{\phi_S(x,s z_w,y)}{\phi(x)}\,dy\,dx ,
$$
密度按 $i,j$ 和其余坐标的顺序排列。则
$$
 \alpha-F_J\ge\sum_i(t-\mathbb EH_i)
             =t\sum_{i\ne j}\rho_{ij}I_{ij}(R).\tag{1}
$$

为核对系数，令 $f_x$ 为其余 $m-1$ 项给定 $Z_i=x$ 的条件密度。由整体反号对称性，
$$
 \frac{\mathbb E H_i}t
 =-\int_0^\infty\int A'_{Q_i}(x) f_x\,dy_{-i}\,dx
 =1+\int_0^\infty\int A_{Q_i}(x)\partial_x f_x\,dy_{-i}\,dx .
$$
条件高斯仅平移均值，故 $\partial_x f_x=-\sum_{j\ne i}\rho_{ij}\partial_j f_x$。各 $j$ 的一维分部积分中，$A_{Q_i}$ 在 $(-z_W,z_W)$ 上取 $A_U$，外部取 $A_W$，得到两个门槛密度之差乘 $A_U-A_W$。这证明 (1)。固定正定阵时平移导数的绝对积分有界，且 $A_t$ 可积。

## 3　保持其余坐标的联合分布

写 $S^{ij}$ 为保留原 $i,j$ 的联合边际和其余坐标的联合边际、让两批独立的相关阵。$\rho_{ij}$ 可为任意符号，令 $r=|\rho_{ij}|\le1/100$。若 $J\to\infty,\ J=O_a(L)$，则一致有
$$
 t\rho_{ij} I_{ij}(S^{ij})\ge c_a t^2 L r^2 .\tag{2}
$$
在该阵下 $i$ 仅与 $j$ 相关，给定其余 $m-2$ 项，由 $Q_i$ 的两种可能及 [347 第 1 节](347-pair-tail.md) 的条件函数 $H_w^*(x)=\Pr(|rx+\sqrt{1-r^2}N|\ge z_w)$，
$$
 t\rho_{ij} I_{ij}(S^{ij})=t-\mathbb E_{S^{ij}}H_i
 =t\,\mathbb E\int_0^1\!\!
 \big[H_W^*(z_{\ell U})-H_W^*(z_{\ell W})\big]\,d\ell .
$$
具体地，$p_j>W$ 时，份额期望除以 $t$ 贡献 $1-\Pr(p_i\le U,p_j\le W)/U$，另一种情形贡献 $\Pr(p_i\le W,p_j\le W)/W$，相加即得上式。

被积差非负。由 Markov 不等式，$\Pr(U=Jt)\le(m-2)Jt/(J-1)\le(1+a)/2$ 对充分大 $m$ 成立。在 $U<Jt$ 上取 $3/4\le\ell\le1$。从 $z_{\ell W}$ 到 $z_{\ell U}$ 的长度至少 $(3\sqrt L)^{-1}\log(W/U)\ge t/(3W\sqrt L)$，因为所有相关分位数连同 $z_W$ 都介于 $\sqrt L$ 与 $2\sqrt L$。重复 347 的导数估计，只需将 $\phi(z_W)\ge W z_W/2$ 代入，得整个区间上 $(H_W^*)'(x)\ge r^2 L^{3/2} W/8$。乘区间长度并积分得到 (2)。外部坐标之间不要求独立。
