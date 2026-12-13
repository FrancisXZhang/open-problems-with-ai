# 177　小水平下存在一组集中方向时，外围可以互相正交

2026-12-13。局部解析证明草稿，未独立核验。只用 [176](176-band.md) 的逐项比较和一维正态估计。这里不用固定维数、固定总项数、最小权重或正定性。

## 1　结论

固定 $P\ge1$，记 $K_P=10^5(P+100)$。存在只依赖 $P$ 的 $a_P$，使得当 $a=G^{-1}(\alpha)\ge a_P$ 且
$$
K_P\frac{\log a}{a^2}\le\kappa\le1/4,\qquad
\min_i|\langle u_i,u\rangle|\ge\kappa,\qquad
\beta=\sum_{j:\ s(u_j,u)\le\kappa/1000}w_j\ge a^{-P}, \tag{1}
$$
某个单位向量 $u$ 满足后两个条件时，有 $F\le\alpha$，除全部投影直线重合外严格。$s(v,u)=\sqrt{1-\langle v,u\rangle^2}$。$u$ 不必在原系统中。对每一项都将证明 176 的 $H_i\le1$。没有计算 $a_P$ 的数值。

特别地，若只有一个方向的权重至少为 $a^{-P}$，也可取它作 $u$，只要求其与所有方向的绝对相关满足上述下界。若所有权重至少为 $a^{-P}$，可以分别用每个方向作 $u$。在 (1) 中，外围方向之间允许有零相关、任意小的相关和正负号不相容的相关。

记 (1) 中 $u$ 附近的组为 $K$，并记
$$
x_0=z_{\alpha\beta/2},\qquad
0\le x_0-a\le\frac{\log(2/\beta)}a\le\kappa a/100 .
$$
最后一步及以下各式均取 $a$ 充分大，只依赖 $P$。$(x_0+1/a)^2\le (1+\kappa/8)a^2$。以下 $k_0,C$ 表示可改变的绝对正下界和有限上界常数，$b$ 为 176 的局部首次入选中位数。

## 2　接近中心的项

固定 $i$，先设 $s(u_i,u)<\kappa/4$。由弦长至多为无向距离的 $\sqrt2$ 倍，$r_j=|\langle u_i,u_j\rangle|\ge\kappa/2$ 对每个 $j$ 成立。取 $c=\kappa/2$，局部规则纳入全部方向。对 $j\in K$ 更有 $\sigma_j\le\kappa/3$。设
$$
x_1=(x_0+2\kappa)/\sqrt{1-\kappa^2/9}.
$$
在 $x=x_1$，$K$ 中每项的均值至少为 $x_0+2\kappa$，低于 $x_0$ 的概率至多 $1/36$。由期望和 Markov 不等式，以超过一半的概率至少 $\beta/2$ 质量达到 $x_0$，连同 $i$ 即成功。因此
$$
b\le x_1,\qquad b^2\le (1+\kappa/8)a^2 .
$$
最后一步用 $x_0/a\le1+\kappa/100,\ 2/a\le1/100,\ \kappa\le1/4$。

记 $S_i=\sum_j w_j\sigma_j$。若所有直线不全重合则 $S_i>0$。对每个 $j$ 有 $\lambda_j=(1-r_j)/(1+r_j)\le1-\kappa/2$，故
$$
e^{-\lambda_j b^2/2}\ge e^{-a^2/2+\kappa a^2/8}
\ge \alpha e^{\kappa a^2/8}.
$$
利用 176 式 (3)、(4) 得
$$
D\ge k_0 c^3 a^{-2}\alpha e^{\kappa a^2/8} S_i,\qquad
E C(W)\le C\alpha c^{-2}S_i .
$$
这里 $c^{-1}\le 2a^2$，而 $e^{\kappa a^2/8}\ge a^{K_P/8}$。故 $E C(W)<D$，得到 $H_i<1$。

## 3　外围项的额外份额

设 $s(u_i,u)\ge\kappa/4$。取 $c=a^{-10}$ 和 $U=a^4$。对 $j\in K$，
$$
r_j\ge\kappa/2,\qquad \sigma_j\ge\kappa/5 ,
$$
由弦长界和三角不等式得到。故 $K$ 全部属于局部规则的 $J$。其它项不需要有任何斜率下界。对 $x\ge U$，有 $x_0\le\kappa x/4$。此时每个 $j\in K$ 的 $Y_j(x)$ 低于 $x_0$ 的概率至多 $\exp(-\kappa^2 x^2/32)$。若 $X>x$，则 $K$ 中过半质量低于 $x_0$，否则加上 $i$ 足以成功。所以
$$
P(X>x)\le2 e^{-\kappa^2 x^2/32}.
$$
在 176 式 (5) 使用 $cU^2\le1$ 和 $\kappa\ge a^{-2}$，得到
$$
E C(W)\le C\alpha a^{18}
+C\kappa^{-2}e^{-\kappa^2 U^2/32}\le C'\alpha a^{18}. \tag{2}
$$
末项是 $o(\alpha)$，由 $G(a)\ge2\phi(a)/(a+1/a)$ 即得。此处避免了按最小权重截断时出现的项数依赖。

## 4　外围项省下的份额

若 $b\le x_0+1/a$，则沿用第 2 节的指数比较，只取 176 式 (3) 中的 $K$，得
$$
D\ge k_0 a^{-32}\beta\kappa\,\alpha e^{\kappa a^2/8}. \tag{3}
$$
由 (1)，这已经严格超过 (2)。

若 $b>x_0+1/a$，要用初次入选位置的变化。给中心 $u$ 调号，写
$$
u=r u_i+s e,\quad r\ge\kappa,\quad s\ge\kappa/4,\quad
W=y e+Z ,
$$
其中 $e$ 是单位向量，$y$ 与 $Z$ 独立标准高斯，$Z$ 在其余正交补中。限制
$$
(1-\kappa/32)a\le y\le (1-\kappa/32)a+1/a .
$$
在 $x=x_0$，中心方向的投影至少为
$$
r x_0+s y\ge a(1+\kappa/8-\kappa/32).
$$
这里用 $r+s-1=2rs/(1+r+s)\ge\min(r,s)/2$，因为 $\max(r,s)\ge1/\sqrt2$。对每个 $j\in K$，靠近 $u$ 的定向与局部规则一致，因为 $r\ge\kappa$ 且弦长不超过 $\sqrt2\kappa/1000$。给定 $y$ 后，$Y_j(x_0)$ 的均值与中心投影之差至多 $\sqrt{x_0^2+y^2}\sqrt2\kappa/1000\le\kappa a/200$，标准差至多 $\sqrt2\kappa/1000$。故均值至少为 $x_0+\kappa a/20$，过线失败概率至多 $1/16$。再由 Markov 不等式，给定这样的 $y$，以至少 $1/2$ 的概率有 $\beta/2$ 质量达到 $x_0$。于是 $X\le x_0$。

对 $y$ 积分，用正态密度在右端点的下界和 $\alpha\le2\phi(a)/a$，得
$$
P(X\le x_0)\ge k_0 \alpha\exp(\kappa a^2/64).
$$
这里展开平方时 $[(1-\kappa/32)a+1/a]^2/2\le a^2/2-\kappa a^2/64+2$。由 $b>x_0+1/a$ 和 176 式 (2)，
$$
D\ge k_0 c E|X-b|
\ge k_0 a^{-11}\alpha\exp(\kappa a^2/64).
$$
这也严格超过 (2)。故每个外围项都有 $H_i<1$。

由 176 式 (1) 及 $F=\alpha\sum_i w_i H_i$，结论成立。全重合时双侧 p 值只有一种，给出等号。

## 5　与非小水平合并

**推论。** 对每个固定 $\kappa_0>0$，存在仅依赖于它的 $\epsilon_0>0$。只要某个单位向量 $u$ 满足
$$
\min_i|\langle u_i,u\rangle|\ge\kappa_0,\qquad
w\{j:s(u_j,u)\le\epsilon_0\}\ge1-\epsilon_0 ,
\tag{4}
$$
则对全部 $0<\alpha<1$ 有 $F\le\alpha$，除全重合外严格。此处不限制秩、项数和组外的相互关系。

取 $\kappa=\min(1/4,\kappa_0)$，$P=1$。选 $a_*$ 充分大，使所有 $a\ge a_*$ 均满足第 1 节的水平和 $\kappa$ 要求。只要 $\epsilon_0\le\kappa/1000$，第 1 节适用。其余水平取 $\alpha_*=G(a_*)$ 并用 [174](174-core.md)、[175](175-exterior.md)。由 (4) 知 $B\le2\epsilon_0$，因为两个下标同在指定组内时距离至多 $2\epsilon_0$，其它对概率至多 $2\epsilon_0$。若 $B=0$ 直接有等号。否则 174 选取的 $h_0$ 的 $B$ 范围与 (4) 的组相交，故 $s(u_{h_0},u)\le3\epsilon_0$，当 $\epsilon_0$ 充分小时所有 $|\rho_{h_0 i}|\ge\kappa_0/2$。继续缩小 $\epsilon_0$ 就使 174 式 (2) 中的 $P_\perp$ 为零并满足 $B<\epsilon$。选定的常数均与实际的水平、检验数和秩无关。

这一推论把 [167](167-one-cluster.md) 第 1 节中固定秩的条件去掉。它不要求任意两个外围方向有相关下界。没有给出实际可用的 $\epsilon_0$ 数值，仍然需要与中心的绝对相关下界。不能据此宣布一般猜想已证。
