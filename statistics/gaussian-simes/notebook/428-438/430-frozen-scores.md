# 430　在一整段时间使用同一个凸得分

2026-12-14。解析推导，待独立复核。采用 [428](428-weight-clocks.md) 的假设及 [429](429-moving-set.md) 的记号。写
$$
 W=P^2,\qquad L=P^6,\qquad d=P^{-1},\qquad
 \mathcal M(Y)=\sup_{t\ge0}H(t).
$$
有限权重合计允许小于 1，由 [306 式 (4)](../305-309/306-smoothed-maximal.md) 有 $\Pr(\mathcal M>x)\le e/x$。

## 1　固定左端点

令 $a\ge P^8$，取 $\sigma^2=L/A(a)$，$b=\sqrt{1-\sigma^2}$。对任意部分下标 $J$ 写
$$
 B_{J,a}=P_b H_J(a)=
 \sum_{i\in J}w_i e^a\left[
 \Phi((b Z_i-z(a))/\sigma)+\Phi((-b Z_i-z(a))/\sigma)\right].
$$
将每个 $\Phi(u)$ 在 $u>0$ 改为 $1/2+\phi(0)u$ 得 $C_{J,a}$。它连续、非负、偶、凸。按 [393 式 (4)](../390-397/393-moving-noise.md) 的单项积分，
$$
 0\le C_{J,a}-B_{J,a}\le C e^{-cL}\mathcal M,\qquad
 \mathbb E(C_{J,a}-B_{J,a})\le C e^{-cL}\sum_{i\in J}w_i.\tag{1}
$$
这里 $z(a)^2\ge a,\ A(a)\le 2(1+a)$，故 $\sigma^2 z(a)^2\ge L/3$。另有 $B_{J,a}\le\mathcal M$。的确对非负非减函数 $f$，
$\sum_i w_i f(|Z_i|)\le\mathcal M\mathbb E f(|N|)$，$N$ 标准正态。这来自经验尾概率的定义。

将 $C_{J,a}$ 看成各个 $Z_i$ 的函数，有
$$
 \sum_{i\in J}|\partial_{Z_i} C_{J,a}|\le C\sqrt a\,\mathcal M,
 \qquad
 |\partial_{Z_i} C_{J,a}|\le C w_i e^a/\sigma.\tag{2}
$$
实际上每项导数绝对值至多
$w_i e^a b\,\phi((z(a)-b|Z_i|)_+/\sigma)/\sigma$。该包络随绝对值不减。把正态密度在零处封顶延长所增加的积分至多 $C e^a\bar\Phi(z(a)/b)/\sigma\le C\sqrt a$。未延长的部分用正态卷积，上界为 $2e^a b\phi(z(a))\le C\sqrt a$。若 $Z_i$ 是任意给定实数，这些逐点界仍适用，只需用它们对应的 $\mathcal M$。

## 2　宽度 $W$ 内的变化

在本节保持 $b,\sigma$ 固定。对 $a/2\le t\le a+W$，
$$
 |\partial_t P_bH_J(t)|\le C\mathcal M/\sqrt L .\tag{3}
$$
令 $z=z(t),\ R_z=R(z)$，$v_\pm=(z\pm bx)/\sigma$，$g_t(x)=e^t(\bar\Phi(v_-)+\bar\Phi(v_+))$。对 $x\ge0$ 将 $\partial_tg_t(x)$ 写成其零点值与空间导数的积分。故左端至多为
$$
 \mathcal M\left(|\partial_tg_t(0)|+\int_0^\infty G(x)|\partial_x\partial_tg_t(x)|\,dx\right).
$$
第一项为 $O(e^{-ca})$，因为 $\sigma^2\le C/P^2$。混合导数绝对值至多
$$
 \frac{e^t b}{\sigma}\sum_{\pm}\phi(v_\pm)\left|1-\frac{v_\pm}{\sigma R_z}\right|.
$$
用 $G(x)\le C\phi(x)/(1+x)$，将两侧合成实轴积分并配方。取 $X=bz+\sigma N$，则积分项至多
$$
 C R_z\,\mathbb E\frac{|1-z/R_z|+b|N|/(\sigma R_z)}{1+|X|}.
$$
这里已用 $2e^t\phi(z)=R_z$。由 $z\asymp\sqrt a$，$b\ge1/2$，$0\le1-z/R_z\le C/a$ 及
$\mathbb E[(1+|N|)/(1+|X|)]\le C/\sqrt a$（分 $|X|\ge bz/2$ 与其补集），得 (3)。

## 3　同时控制所有时间段

取左端点 $a_j=a_0+jW,\ a_0\ge P^8$，有限个连续区间。令 $R_j$ 是递减的下标集，要求
$$
 i\in R_j\ \Longrightarrow\ T_i\ge a_j+W+P .
$$
则除去概率至多 $C P^{-43}$ 的一个事件，对所有 $j$ 和 $a_j\le t\le a_j+W$ 同时有
$$
 H_{R_j}(t)\le C_{R_j,a_j}+\frac{C}{P}(1+\mathcal M).\tag{4}
$$
为免与风险率混淆，带下标的 $R_j$ 只表示集合。

证明时在 $[a_j-d,a_j+W]$ 中取步长 $d$ 的均匀偏移网格，保证每个所需时刻有距离不超过 $d$ 的左网格点。将奇、偶数段分别处理，每一类的延长区间互不相交。对每一类，取 429 的 $I(t)$ 在延长区间中为 $R_j$，空隙中提前使用下一个集合，最后取空。满足该篇的删除及截止要求。用 [392 式 (3)](../390-397/392-rotation.md) 的旋转证明，因 $(1-b^2)A(v)\le C L$，在相应网格点 $v$ 有
$$
 \log(1+U_{R_j,v})\le\log(1+P_bU_{R_j,v})+d
$$
同时成立的失败概率可取至多
$$
 C L^{10}d^{-41}(\rho^9+e^{-P/2})=O(P^{-43}).
$$
这是对失败概率之和取偏移平均，再固定一个确定偏移的结果，使用了 429 式 (2)。这里 $60+41-144=-43$。

对每个 $v$，在 $s=(v-du)_+\ge a_j/2$ 上用 (3) 和 $|s-a_j|\le W+d+du$，其余积分用 $P_b H_{R_j}(s)\le\mathcal M$。于是
$$
 P_b U_{R_j,v}\le B_{R_j,a_j}/(1-d)+C(W+1)\mathcal M/\sqrt L.
$$
结合 $H_{R_j}(t)\le e^d H_{R_j}(v)\le e^d U_{R_j,v}$ 和 $W/\sqrt L=1/P$ 即得 (4)。这一步没有要求网格点数有共同的有限上界。
