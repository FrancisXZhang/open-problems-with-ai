# 180　平面双侧 p 值的下尾条件单调性，逐半径的角度比较

2026-12-13。候选定理，解析推导待复核。承接 [179 第 1 节](179-planar-regression.md)。结论针对条件概率的较弱版 PRDS。它提供了 Simes 的一个充分条件。一般 Simes 不等式不要求这种条件，不能从其失败推断 Simes 失败。

## 1　陈述

取独立标准正态 $X,Y$。参考项统计量为 $X$，其余为 $Z_j=c_jX+s_jY$。逐项调号使 $s_j>0$，$c_j^2+s_j^2=1$。同一直线只计一次，与参考线平行的先略去。记 $p_0=G(|X|)$，$p_j=G(|Z_j|)$，$G=2\overline\Phi$。

**在每个 $s_j\le1/2$ 时，对所有其余 p 值的递增 Borel 事件 $D$，**
$$
t\longmapsto P(D\mid p_0\le t)\quad(0<t\le1)
\quad\text{不减}
\quad\Longleftrightarrow\quad
\sum_j s_j\le1 . \tag{1}
$$
这里左边是要求对所有 $D$ 同时成立的性质。必要性见 179，它不需要单项上界。以下假设 $\sum_j s_j\le1$，证明充分性。

只需证明对每个 $a>0$ 和递增事件 $D$ 有
$$
P(D\mid X\ge a)\le P(D\mid X=a). \tag{2}
$$
这是因为整体反号不改变 p 值，左侧即 $P(D\mid p_0\le G(a))$。将左侧看成 $a$ 的函数，局部绝对连续，几乎处处导数是左侧减右侧乘以 $\phi(a)/\bar\Phi(a)$。所以左侧随 $a$ 不增。$t=1$ 取极限。若 $D$ 还涉及参考项或其复制，可在给定 $X\ge a$ 的左侧先把这些 p 值增至 $G(a)$，再应用 (2)。其余重复项代入同一变量即可。

先证相对开递增集。给定一般递增 Borel 集，用左侧分布的内正则性从中取紧子集。紧集的逐坐标向上闭包是仍在原集内的紧递增集，可用递减的一列开递增集逼近。例如放松紧集中各点的每个下界 $1/n$ 并取严格不等式的并。由概率连续性与紧逼近即得一般情形。

## 2　化成每一条圆弧的比较

对开递增 $D$，改用非负坐标 $|Z_j|$，事件成为相对开且向下封闭的集合。为得到 (2)，左边用条件于 $X\ge a$ 的样本 $(X,Y)$，右边用同一 $Y$ 和固定第一坐标 $a$。这确实给出右边的分布，因为 $Y$ 独立于 $X$。

再固定半径 $T=\sqrt{X^2+Y^2}>a$。归一化记
$$
v=a/T,\quad \beta=\arccos v,\quad b=\sin\beta,\qquad
x=\cos\theta,\quad y=\sin\theta,\quad -\beta<\theta<\beta .
$$
$\theta$ 条件均匀。写 $h_j=-c_j/s_j,\ A_j=v h_j$，所以 $|h_j|\ge\sqrt3$。除去各自常数 $s_j T$ 后，事件是某个相对开向下封闭集 $B$。对应左、右两边的条件向量分别为
$$
(|y-h_jx|)_j,\qquad (|y-A_j|)_j .
$$
对照集合为实轴上的开集 $E=\{z:(|z-A_j|)_j\in B\}$。右边对应 $y\in E$。若左边发生，则整个闭区间
$$
[L,U]=\bigcap_j [A_j-|y-h_jx|,\, A_j+|y-h_jx|] \tag{3}
$$
都在 $E$ 内。它非空，因为包含 $v y/x$。若没有其余下标则 (2) 直接成立，以下假设有。$[L,U]$ 属于 $E$ 的唯一一个连通分支 $I=(l,r)$，允许无穷端点。特别有
$$
l<L\le v y/x\le U<r . \tag{4}
$$

本文证明对每个 $I$，满足 (4) 的角长度至多为 $y\in I$ 的角长度。因 $|v y/x|<b$，无需考虑与 $(-b,b)$ 不交的分支。按可数个分支求和后，对 $T$ 积分即得 (2)。

## 3　两端都在 $[-b,b]$ 中

设 $-b\le l<r\le b$。目标长度为 $\arcsin r-\arcsin l$。记 $J=\{j:l<A_j<r\}$。

若 $J$ 非空，取其中使 $|y-h_jx|$ 最小的 $j$。令 $q=y-h_jx$。必有
$$
l<A_j+q<r. \tag{5}
$$
若 $q\ge0$，只需证上界。取达到 $U$ 的 $k$。当 $h_k\le h_j$ 时
$$
A_k+|y-h_kx|=y-h_k(x-v)\ge y-h_j(x-v)=A_j+q.
$$
若 $h_k>h_j$，由 $A_k\le U<r$ 有 $k\in J$，所以 $|y-h_kx|\ge |q|$，仍成立。$q\le0$ 对下界反射 $y,h,l,r$ 即得。

对固定 $j\in J$，求满足 (5) 的角长度。函数 $A_j+\sin\theta-h_j\cos\theta$ 在两端取 $-b,b$，区间内至多有一个极值点，因为导数为 $\cos\theta+h_j\sin\theta$。若有下降段，它只可能在左端往下低于 $-b$，或在右端从 $b$ 以上降到 $b$。所以 (5) 只在递增段上发生。写 $\theta_j=\arctan h_j$，则 $s_j q=\sin(\theta-\theta_j)$，该段在反正弦的主支内。相应角长度至多
$$
\arcsin(s_j(r-A_j))+\arcsin(s_j(A_j-l))
\le \arcsin(s_j(r-l)).
$$
这里用了反正弦在非负轴上导数递增，且两参数和 $s_j(r-l)\le1$。由凸性及 $s_j\le1/2$，
$$
\arcsin(s_j(r-l))\le 2s_j\arcsin((r-l)/2)
\le s_j(\arcsin r-\arcsin l).
$$
末步因反正弦的导数为偶函数，随绝对值增加，固定长度的积分在区间居中时最小。对 $J$ 求和即得。

若 $J$ 为空，(4) 要求既有 $A_j\le l$，也有 $A_j\ge r$。记相应的最大左侧斜率为 $h_-$，最小右侧斜率为 $h_+$。由 $L>l$ 和 $U<r$，
$$
l+h_+(x-v)< y <r+h_-(x-v). \tag{6}
$$
确实达到 $L$ 的项有 $A_j>l$，而 $A_j-|y-h_jx|\le y-h_j(x-v)$。达到 $U$ 的项同理。若 $l\le0\le r$，直接得 $y\in I$。只需再看 $l>0$，负区间反射即可。若 $h_-\le0$ 仍直接得到 $y\in I$。否则 $z=y-h_-(x-v)\in I$，$y>0$，且
$$
\frac{dz}{d\theta}=x+h_-y
=\frac{\sqrt{1-s_-^2(z-vh_-)^2}}{s_-}\ge\sqrt{1-z^2},
\qquad s_-=(1+h_-^2)^{-1/2}.
$$
用了 $0\le v h_-\le l<z$。该变换在正半段单调，积分即得上界。

## 4　有端点在 $[-b,b]$ 以外

若 $I$ 覆盖 $(-b,b)$ 则显然。由反射只需看 $l<-b<r<b$。若 $r\le0$，由 $v y/x<r$ 得 $y<r$，已经足够。设 $0<r<b$，目标角长度为 $\beta+\arcsin r$。

只用 $U<r$，即对某个 $A_j<r$ 有
$$
|y-h_j x|<r-A_j . \tag{7}
$$
若没有正的 $h_j$ 能参与，(7) 蕴含 $y-h_j(x-v)<r$，于是 $y<r$，结论成立。否则有 $\sqrt3 v\le A_j<r<b$，故 $\beta>\pi/3$。

当 $h_j>0$ 时，在 $\theta\le0$ 的部分 $h_j x-y$ 的最小值在端点，因为它为正且二阶导数为负。两端的值 $A_j+b$ 与 $h_j$ 都大于 $r-A_j$。于是在 $\theta>0$ 的递增段上计算，(7) 的角长度至多
$$
2\arcsin(s_j(r-A_j))\le 2s_j\arcsin r .
$$

当 $h_j<0$ 时，置 $d=-h_j$，$\omega_j=\arcsin s_j\le\pi/6$，$d=\cot\omega_j$。由 (7)，$y+d(x-v)<r<b$。也就是
$$
\cos(\theta-\omega_j)<\cos(\beta-\omega_j).
$$
由于 $0<\omega_j<\beta$ 且 $\beta+\omega_j<\pi$，在本弧内只能有 $\theta<2\omega_j-\beta$。所有这些左端弧合起来长度至多 $2\arcsin s_-$，这里 $s_-$ 是负斜率项中最大的 $s_j$，没有则取 0。由凸性
$$
\arcsin s_-\le(\pi/3)s_-\le\beta s_- .
$$
故总长度不超过
$$
2(1-s_-)\arcsin r+2s_-\beta
\le\arcsin r+\beta .
$$
最后一步用 $s_-\le1/2$ 及 $\arcsin r<\beta$。完成角长度比较和 (1) 的证明。

## 5　用于 Simes

若对每一条参考线都满足 (1) 的两个数值条件，则对所有权重、所有水平有 $F\le\alpha$。证明如下。固定 $i$，暂将 $p_i$ 置零，令 $Q_i$ 为此时最大成功集合的质量。它至少为 $w_i$，不依赖 $p_i$，且其余 p 值上升时不增。恢复 $p_i$ 后，$i$ 被选中当且仅当 $p_i\le\alpha Q_i$，且若被选中则实际最大质量就为 $Q_i$。这是因为置零只可能增加成功的集合，而达到此门槛后置零时的最大集合仍然成功。

列出 $Q_i$ 的可能值 $0<q_1<\cdots<q_n$。令 $D_j=\{Q_i\le q_j\}$，$D_0=\varnothing$。每个 $D_j$ 是其余 p 值的递增事件。用 $p_i$ 均匀性和 (1)，
$$
\begin{aligned}
\frac1\alpha E\left[\frac{\mathbf1_{\{p_i\le\alpha Q_i\}}}{Q_i}\right]
&=\sum_{j=1}^n \big[P(D_j\mid p_i\le\alpha q_j)
-P(D_{j-1}\mid p_i\le\alpha q_j)\big]\\
&\le1.
\end{aligned}
$$
因为从第 2 项起，负号后的概率可在条件中换用更小的 $q_{j-1}$ 得到上界，随后相消。乘 $w_i$ 求和即得。重复方向先合并其权重。

对任一参考线的条件判据有一个简单的对称例子。取两条与之成相反方向偏角 $\gamma$ 的直线，$0<\gamma<\pi/2$。当 $\gamma\le\pi/6$ 时，参考项的下尾条件单调性成立。若 $\gamma>\pi/6$，则 $2\sin\gamma>1$，由 179 失败。这个例子只判定中间那条线的条件性质。
