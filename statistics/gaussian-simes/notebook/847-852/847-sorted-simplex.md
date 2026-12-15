# 847　有序积分域上的局部复扰动

2026-12-15。解析证明草稿，待独立复核。[843](../837-846/843-three-derivatives.md) 只对三个质量求导。为了按任意多个连通分量分别保留权重，这里换一种积分方法。下面所有变量均限于一个有限指标集。

## 1　接受事件

共有 $k$ 项，质量 $s_i>0$，$|s|=\sum_i s_i<1$。将双侧 p 值由小到大排序，固定一个排列，暂按排序后的次序编号。令 $x_j=\sum_{i\le j}s_i$。没有非空成功集，当且仅当
$$
 0<p_1<\cdots<p_k<1,\qquad p_j>x_j \quad(1\le j\le k)
$$
在所在排列中成立。并列与端点可在 Lebesgue 积分中忽略。事实上若某个集合成功，取其最大名次，直到该名次的整个前缀也成功。

更一般地把上界 1 换为 $b>|s|$。给定 $0<u_j<1$，逆序递推
$$
 p_{k+1}=b,\qquad p_j=(1-u_j)x_j+u_j p_{j+1}.
$$
这是单位开立方体到上述有序域的双射。Jacobian 行列式为
$$
 J(s,b;u)=\prod_{j=1}^k B_j,\qquad
 B_j=p_{j+1}-x_j,\qquad
 B_j=s_{j+1}+u_{j+1} B_{j+1}\quad (j<k),\quad B_k=b-|s|. \tag{1}
$$
对复参数使用 $B_k=b-\sum_i s_i$ 的线性延拓。原始积分始终取 $b=1$。

## 2　按实际 p 值选半径

在一个固定的实积分点，选择 $r\ge1$ 个位置 $A$。取 $\delta_i\ge0$，在 $A$ 外为零，且在 $A$ 内满足
$$
 \delta_i\le p_i/(64r).
$$
用 $\zeta_i$ 表示复扰动，$|\zeta_i|\le\delta_i$。上标星号表示同一 $u$ 下改用
$$
 s^*=s+\delta,\qquad b^*=1+2\sum_i\delta_i .
$$
则每个坐标均有
$$
 \boxed{\quad
 |p_j(s+\zeta,1;u)-p_j|\le p_j/64,\qquad
 p_j\le p_j^*\le 2p_j,\qquad
 |J(s+\zeta,1;u)|\le J(s^*,b^*;u).
 \quad} \tag{2}
$$

证明。按递推展开，
$$
 \partial_{s_i}p_j=\sum_{a=\max(i,j)}^k
                 (1-u_a)\prod_{\ell=j}^{a-1}u_\ell
 \le \prod_{\ell=j}^{\max(i,j)-1}u_\ell .
$$
若 $i>j$，右侧乘以 $p_i$ 至多为 $p_j$，因为 $p_\ell\ge u_\ell p_{\ell+1}$。若 $i\le j$，直接用 $p_i\le p_j$。由线性性得到第一个界。又 $\partial_b p_j=\prod_{\ell=j}^k u_\ell\le p_j$，因原来 $b=1$。$\sum_i\delta_i\le1/64$，故增大 $b$ 后仍有第二个界。最后，(1) 把每个 $B_j$ 写成各质量及剩余量 $b-\sum s_i$ 的非负线性组合。新剩余量为 $1-|s|+\sum_i\delta_i$，控制原剩余量受复扰动后的模，故第三个界成立。

一个重要细节是要同时增大上端点。只增大质量可能使末尾的可用区间缩小。

## 3　正态分位数在复圆盘内的界

写 $G(z)=2\bar\Phi(z)$，$g(z)=2\phi(z)$，均作整函数延拓。对 $0<p\le1$，令 $z=z_p=G^{-1}(p)\ge0$。在 $|v-p|\le p/64$ 上，存在经过 $z$ 的解析逆支，满足
$$
 |z_v-z|\le [8(1+z)]^{-1},\qquad
 |z_v|^2\le 2\log(1/p)+1 . \tag{3}
$$
令 $a=1/[8(1+z)]$。当 $|h|\le a$，有
$$
 |g(z+h)/g(z)-1|\le e^{za+a^2/2}-1<1/4.
$$
故 $G(z+h)-p$ 与 $-hg(z)$ 的差不超过 $|h|g(z)/4$。正态风险率 $g(z)/G(z)$ 不低于 $z$，由求导知不减，因而也不低于 $g(0)>1/2$，故至少为 $(1+z)/3$。于是 $a g(z)\ge p/24$。由 Rouché 定理，在 $|h|<a$ 内 $G(z+h)=v$ 有唯一解，且 $g$ 无零点，故得到所需解析逆支。最后用 $z^2\le2\log(1/p)$ 得 (3)。

对 [103](../101-141/103-symmetric-hermite.md) 的归一化 Hermite 多项式，$d\ge1$，$0<\theta\le1/4$，有
$$
 |h_d(z_v)|\le 2\cdot 2^d\theta^{-d/2}p^{-\theta}. \tag{4}
$$
对生成函数 $\exp(z_v t-t^2/2)$ 取半径 $a_0=\sqrt{d\theta}$。Cauchy 界为
$\sqrt{d!}\,a_0^{-d}\exp(|z_v|a_0+a_0^2/2)$。用 $\sqrt{d!}\le d^{d/2}$ 及 $|z_v|a_0\le\theta |z_v|^2/2+d/2$，由 $e^{5/8}<2$ 得 (4)。
