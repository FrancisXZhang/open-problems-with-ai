# 27　利用组内余量处理任意小的组间相关，含恰好为零

2026-12-13。解析证明草稿。第 1、2 节是单独的组合界。第 3 节从 [25](25-vanishing.md) 推出足够的组内余量，第 4 节给出允许零相关的应用。尚未独立审查。

## 1　把所有检验分成组

沿用 25 的权重和双侧 p 值。分成固定 $J\ge2$ 组，每组的全局权重为 $v_j>0$，合计 1。每组内部用归一化后的权重计算自身的 Simes 值
$$
T_j=\min_{\varnothing\ne S\subseteq \text{第 }j\text{ 组}}
\frac{\max_{i\in S} p_i}{w(S)/v_j},
\qquad F_j(t)=P(T_j\le t).
$$
它在 $(0,1]$ 内。$T_j$ 没有原子，因为取值总等于某个连续边际乘有限个正常数之一，即使投影退化也一样。故 $U_j=F_j(T_j)$ 均匀分布在 $[0,1]$，不要求各 $U_j$ 独立。

若全局双侧成功集合 $S$ 中各组所占的比例为 $\lambda_j=w(S\cap\text{第 }j\text{ 组})/w(S)$，则
$$
\lambda_j>0\quad\Longrightarrow\quad
T_j\le\alpha v_j/\lambda_j. \tag{1}
$$
这是把 $S$ 中第 $j$ 组的成员单独用于该组的定义。

设各组张成空间 $E_j=\operatorname{span}\{u_i:i\in\text{第 }j\text{ 组}\}$ 满足
$$
\sup_{\substack{x\in E_i,\ y\in E_j\\\|x\|=\|y\|=1}}|x^\top y|\le r<1\qquad(i\ne j). \tag{2}
$$
这个条件是各组任意标准化线性组合的最大相关绝对值上界，通常称为最大典型相关。它比仅限制不同组中单个坐标的相关更强。正交组可取 $r=0$。

### 两个高斯事件的乘积界

若 $A,B$ 分别只依赖第 $i,j$ 组，$i\ne j$，则
$$
P(A\cap B)\le[P(A)P(B)]^{1/(1+r)} . \tag{3}
$$
这是高斯超压缩不等式的一个形式。为明确奇异情形的适用性，给出直接证明。取两个子空间标准正交基下的坐标 $X,Y$，分别是标准高斯，交叉协方差 $M$ 的算子范数至多 $r$。对光滑有界且有正下界、导数有界的函数 $f,g$，令 $p=1+r$，用 $P_t$ 表示与协方差 $tI$ 的中心正态密度卷积，设
$$
u(s,x)=(P_{1-s}f^p(x))^{1/p},\qquad
v(s,y)=(P_{1-s}g^p(y))^{1/p}.
$$
由热方程，$(\partial_s+\Delta/2)u=-(p-1)\|\nabla u\|^2/(2u)$，$v$ 同理。对 $H(s)=E[u(s,\sqrt{s} X)v(s,\sqrt{s} Y)]$ 求导，联合热方程的交叉项为 $\nabla u^\top M\nabla v$。即对 $0<s<1$，
$$
H'(s)=E\left[uv\left(\xi^\top M\eta-\tfrac r2(\|\xi\|^2+\|\eta\|^2)\right)\right]\le0,\qquad
\xi=\nabla\log u,\quad\eta=\nabla\log v .
$$
因此 $E f(X)g(Y)\le\|f\|_p\|g\|_p$。用介于 0 和 1 之间的光滑函数在各自高斯测度下按 $L^1$ 逼近指示函数，添加趋零的正常数后应用此界。由有界性，两侧均收敛，得到 (3)。

## 2　给定组内分布的组合界

假定对某个固定 $t_0>0$，所有 $0\le t\le t_0$ 均有 $F_j(t)\le t$。对 $\alpha J\le t_0$，定义
$$
\Delta_j=\inf_{\alpha v_j\le t\le J\alpha v_j}\big(t-F_j(t)\big)\ge0 .
$$
则
$$
\boxed{F\le\alpha-\sum_j\Delta_j+
C(J,t_0,r)\alpha^{2/(1+r)}\log(e/\alpha).} \tag{4}
$$
该误差不含组内检验数。

在全局成功时取 $\lambda_i$ 最大的组，故 $\lambda_i\ge1/J$。写 $d=1-\lambda_i$。由 (1)
$$
U_i\le F_i(\alpha v_i/\lambda_i)\le
\alpha v_i-\Delta_i+J\alpha v_i d.
$$
如果 $U_i\le\alpha v_i-\Delta_i$，对 $i$ 用并集界，合计至多 $\alpha-\sum_i\Delta_i$。以下取剩余事件，必有 $d>0$。当 $d\le\alpha$，$U_i$ 落入一个长度至多 $J\alpha^2$ 的区间，对所有 $i$ 求和至多 $J^2\alpha^2$。

对 $\alpha<d\le1$ 按 $D/2<d\le D$ 分段，其中 $D=1,1/2,1/4,\ldots$，段数至多 $1+\log_2(1/\alpha)$。$U_i$ 落入紧挨 $\alpha v_i-\Delta_i$ 右侧、长度至多 $J\alpha D$ 的区间。另有某个 $j\ne i$ 满足 $\lambda_j\ge d/(J-1)$，从而
$$
U_j\le C(J,t_0)\alpha/D .
$$
确实 $T_j\le 2(J-1)\alpha/D$，右端不超过 $t_0$ 时用 $F_j(t)\le t$，超过时用 $U_j\le1$ 即可。由 (3)，两个均匀变量同时落入上述区间的概率至多 $C(J,t_0,r)\alpha^{2/(1+r)}$。对各段、各对求和得到 (4)。无需知道 $F_i$ 的密度或局部连续模。

## 3　给出一组可用的余量条件

下面只讨论某一组，权重按本组归一化，组内水平记为 $t$，$a=z_t$。固定常数 $c_0>0$，假设组内每对绝对相关至少为 $c_0$。另外存在两个不相交的子集 $A,B$，各自组内质量至少为 $\epsilon>0$。假设
$$
|\rho_{ij}|\ge r_0>0\quad(i,j\in A),\qquad
0<\rho_*\le|\rho_{ij}|\le\rho^*<1\quad(i\in A,\ j\in B).
$$
允许 $A$ 仅有一个坐标且 $r_0=1$。定义
$$
\gamma=1+\frac{1-\rho_*}{(1+\rho_*)r_0^2}.
$$
对每个 $\gamma'>\gamma$，所有充分小的 $t$ 均有
$$
t-F_j(t)\ge t^{\gamma'}. \tag{5}
$$
组内条件、$\epsilon,\gamma'$ 固定后，水平范围不依赖检验数和秩。

证明。对 $i\in A$ 使用 25 中局部定向的 $X$、中位数 $b$、余量 $D_i$。对固定的 $c_0$，在足够大的 $a$ 下，可使用 25 的 $c=a^{-1/2}$。25 的最后结论给出 $t-F_j(t)\ge(t/2)\sum_i w_i D_i$，其中本节 $w_i$ 按本组归一化。

取 $y=(z_{t\epsilon/2}+2)/r_0$。对所有 $k\in A$，在纵坐标为 $y$ 时 $Y_k(y)$ 不到 $z_{t\epsilon/2}$ 的概率至多 $\Phi(-2)$。故有概率至少 $1-2\Phi(-2)>1/2$ 使 $A$ 中至少一半质量过线，且 $i$ 一定过线。这就使 $i$ 入选。因而
$$
a\le b\le y\le (a+2+\log(2/\epsilon)/a)/r_0 . \tag{6}
$$

对 $k\in B$，以 $r_k=|\rho_{ik}|$，$\sigma_k^2=1-r_k^2$，考察 25 第 5.1 节的带
$$
(1-r_k)b-4/b\le V_k<(1-r_k)b-3/b.
$$
这些 $\sigma_k$ 有固定的正下界，故最终全部在 25 式 (13) 的求和范围内。各带端点最终为正，用区间右端的密度下界可得每一项落在带内的概率至少为
$$
\frac{1}{\sqrt{2\pi} b}\exp\left[-\frac{1-\rho_*}{1+\rho_*}\frac{b^2}{2}\right].
$$
由 $p_*=G(b)/t\le1$，带质量截到 1 后仍至少为子集 $B$ 中所有落带成员的原权重之和。因此 25 式 (13) 给出
$$
C(e^{C/c}+b/c)D_i\ge
\frac{\epsilon}{\sqrt{2\pi} b}\exp\left[-\frac{1-\rho_*}{1+\rho_*}\frac{b^2}{2}\right].
$$
该文式 (13) 的推导只用了式 (3)、(6) 和在 $X$ 附近提升纵坐标的估计，未使用随后比较 $H$ 所需的 $D_i$ 小余量假设。结合 (6)，上式左端 $D_i$ 以外系数的对数为 $o(a^2)$。乘 $t/2$ 并考虑 $A$ 的质量至少 $\epsilon$，因 $\log t=-a^2/2+o(a^2)$，得到 (5)。

## 4　合并后的精确结论

设组数 $J$ 固定，满足 (2)。各组或有全部两两绝对相关至少为固定 $c_0>0$，或已知对所有充分小的水平有统一的 $F_j(t)\le t$（例如任意多个独立项）。由 25 存在共同 $t_0$。若至少一组全局权重有固定的正下界，且满足第 3 节的两个子集条件和
$$
1+\frac{1-\rho_*}{(1+\rho_*)r_0^2}<\frac{2}{1+r}, \tag{7}
$$
则对所有充分小的 $\alpha$，全局 $F<\alpha$。因为可取 $\gamma'$ 夹在 (7) 的两边，(5) 给该组 $\Delta_j\ge(\alpha v_j)^{\gamma'}$，足以吸收 (4) 的误差。该命题没有限制各组内部的检验数及秩。独立组允许 $r=0$。独立项组的组内等号可参见 [18 第 5 节](18-coarsening.md)。

**例子。** 设第一组由任意 $n\ge2$ 个等质量投影组成，相关矩阵的非对角元全为 $3/4$。将前 $\lfloor n/2\rfloor$ 项作为 $A$，其余作为 $B$，可取 $\epsilon=1/3$、$r_0=\rho_*=\rho^*=3/4$。则 $\gamma=1+16/63=79/63$。第二组为任意多个相互独立的标准正态，两组各占全局一半。若两组的最大典型相关至多 $1/2$，则 $2/(1+r)\ge4/3>79/63$。这里可直接采用 $\gamma'=9/7$。两组内部数量可以不同。取相同项数时即为原来的无权检验。

可取第一组的单位向量为 $u_i=(\sqrt3/2)e_0+e_i/2$，$e_0,e_1,\ldots,e_n$ 正交归一。再取垂直于它们的正交归一系 $f_1,\ldots,f_n$。取 $v=(e_1-e_2)/\sqrt2$，第二组向量为 $v/2+(\sqrt3/2)f_1,f_2,\ldots,f_n$。$v=\sqrt2(u_1-u_2)$ 在第一组张成空间中，故最大典型相关正好为 $1/2$。组间有一对正相关、一对负相关，其余全为零。第一组的前两项与第二组第一项的三个相关之积为负。整体不能同时定向，且最小绝对相关为零，不能直接引用 25 或 26。上述组合界仍然适用。

这里只是以一个内部有足够余量的组吸收不同组的相互作用。若所有组都恰好在等号附近，或组间线性组合可以高度相关，式 (4) 仍然可能不够强。对固定 5% 水平没有据此得到新的统一常数。

## 5　组数也增长时的界

本节改进第 2 节对 $J$ 的依赖，允许任意有限的 $J=J(\alpha)$。固定 $0<t_0\le1$，假设所有组在 $(0,t_0]$ 均有 $F_i(t)\le t$，且 (2) 对每两组成立。设 $2\alpha\le t_0$，定义
$$
\delta_i=\inf_{\alpha v_i\le t\le2\alpha v_i}(t-F_i(t)),\quad
\ell=\log(e/\alpha),\quad
p=1/(1+r),\quad
H(v)=\sum_i v_i\log(1/v_i).
$$
则当 $0<r<1$ 时，
$$
F\le\alpha-\sum_i\delta_i+
C(r,t_0)\ell\,\alpha^{2p}\left(\sum_i v_i^p\right)^2. \tag{8}
$$
当 $r=0$ 时，
$$
F\le\alpha-\sum_i\delta_i+C(t_0)\alpha^2(\ell+H(v))^2. \tag{9}
$$
两界只用两两组之间的控制。

为证明，令 $A_i=\min(1,\alpha v_i/(t_0 U_i))$。由 (1) 有 $\lambda_i\le A_i$。确实若 $\alpha v_i/\lambda_i\le t_0$，则 $U_i\le\alpha v_i/\lambda_i$。否则 $\lambda_i\le\alpha v_i/t_0$。对 $0<D\le1$，均匀积分给出
$$
\|\min(D,A_i)\|_{1+r}\le
\begin{cases}
C(r,t_0)(\alpha v_i)^p D^{1-p},& r>0,\\
C(t_0)\alpha v_i\log(e/(\alpha v_i)),&r=0.
\end{cases} \tag{10}
$$
第一行把 $\int_0^1\min(D,\alpha v_i/(t_0 u))^{1+r}du$ 的上限延长至无穷，按两项相等处切开即得。第二行直接令 $D=1$ 积分。

若各 $\lambda_i\le1/2$，则 $\sum_{i\ne j}A_i A_j\ge 1-\sum_i\lambda_i^2\ge1/2$。对有序对求期望，用第 1 节 (3) 证明中的非负函数版及 (10) 的 $D=1$，得到 (8) 或 (9) 中的误差界。

若存在 $\lambda_i>1/2$，令 $d=1-\lambda_i$。与第 2 节相同，去除 $U_i\le\alpha v_i-\delta_i$ 的部分后，$U_i$ 落在该端点右侧长 $2\alpha v_i d$ 的区间。$d\le\alpha$ 部分对 $i$ 合计至多 $2\alpha^2$。仍按 $D/2<d\le D$ 分其余部分。此时 $U_i$ 位于固定长度 $2\alpha v_iD$ 的区间 $I_{i,D}$（可与 $[0,1]$ 取交），且
$$
\sum_{j\ne i}\min(D,A_j)\ge\sum_{j\ne i}\lambda_j=d>D/2 .
$$
于是该段概率至多
$$
\frac2D\sum_{i\ne j}
E\left[\mathbf1_{\{U_i\in I_{i,D}\}}\min(D,A_j)\right].
$$
在 $r>0$ 时，用第 1 节的函数乘积界及 (10)，每项连同 $2/D$ 至多为
$$
C(r,t_0)D^{-1}(\alpha v_i D)^p(\alpha v_j)^p D^{1-p}
=C(r,t_0)\alpha^{2p}v_i^p v_j^p.
$$
求和再乘段数即得 (8)。当 $r=0$，类似地每段合计至多 $C(t_0)\alpha^2(\ell+H(v))$。段数至多 $C\ell$，得到 (9)。所有应用的函数均有界，乘积界可用与指示函数相同的光滑逼近。

### 等质量组的推论

若全部组等权，并且每组均以统一的参数满足第 3 节，则 $\sum_i\delta_i\ge \alpha^{\gamma'} J^{1-\gamma'}$。设 $J\le \alpha^{-\tau}$ 对某固定 $\tau\ge0$ 成立，只要
$$
\tau<\frac{2p-\gamma}{\gamma+1-2p},\qquad \gamma<2p ,
$$
就可取充分接近 $\gamma$ 的 $\gamma'>\gamma$，使该余量压过 (8) 或 (9) 的误差。这里 $\gamma>1$，分母严格为正。因而同时允许组数与每组检验数无界，组内检验数没有增长速率限制。

例如取每组内部相关恒为 $3/4$，每组内部等权，至少两项，仍有 $\gamma=79/63$。若各组正交，$\tau$ 可以是任意小于 $47/16$ 的非负数。若各对组的最大典型相关至多 $1/2$，可以取任意 $\tau<5/58$。后者用 $2p=4/3=84/63$。组内等相关且组间正交本身有其他正依赖证明，示例旨在展示速率计算。上述不等式也适用于组内每对绝对相关至少为 $3/4$、至多为某个固定 $\rho^*<1$ 的非等相关组，各组间可以同时出现零、正、负相关。
