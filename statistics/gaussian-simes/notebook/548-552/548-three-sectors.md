# 548　三条直线的间隔都在 54° 至 66° 时，任意权重和全部水平

2026-12-14。解析证明草稿，数值常数附区间核验，待独立复核。本文到 [551](551-high-angles.md) 给出证明。[552](552-sign-change.md) 说明为什么接近 1 时需要另作处理。未核定新颖性。

## 1　命题

平面标准高斯向量在三条无向直线上的单位投影为 $X_i$。在模 $\pi$ 的圆上把三条线排序，包括最后一条回到第一条在内，三个相邻间隔都属于 $[54^\circ,66^\circ]$。令
$$
 G(x)=2\bar\Phi(x),\quad H(x)=1-G(x),\quad g(x)=2\phi(x),\quad z_t=G^{-1}(t).
$$
这里 $x\ge0$，$\phi,\Phi$ 为标准正态密度和分布函数。权重 $w_i>0$，$\sum_iw_i=1$，水平 $0<\alpha<1$，质量 $t_i=\alpha w_i$。记
$$
 F=\Pr\left(\exists\,\varnothing\ne D\subseteq\{1,2,3\}:
       \ G(|X_i|)\le\sum_{j\in D}t_j\quad\text{对所有 }i\in D\right).
$$
令 $a=z_\alpha,\ a_0=0.065,\ W=1-\max_i w_i$。本组草稿得到
$$
 \boxed{\quad\alpha-F\ \ge\
 \begin{cases}
  0.00095\,\alpha^2 w_1w_2w_3,&a\ge a_0,\\
  0.001\,(1-\alpha)\alpha W,&0<a\le a_0 .
 \end{cases}\quad} \tag{1}
$$
交界处两条都可用。因而 $F<\alpha$，每条直线重复任意正整数次、任意改变投影符号的原等权问题也成立。事实上成功集合中用到某条线时可加入它的全部复制项。一般的三个高斯变量未必能在平面中表示。即使在平面中，这里也限制了三个角度间隔。

[545](../545-547/545-equiangular.md) 在完全等角时给出更大的显式余量。本组所用记号和论证如下，证明不依赖早期的端点渐近结论。

## 2　按最小绝对投影分解

固定指标 $i$，用 $j,k$ 表示左右相邻的另外两项。取 $i$ 方向为角度零，另两条的方向为 $A,\pi-B$，它们之间的间隔 $C=\pi-A-B$。下文以 $s_D=\sin D,\ c_D=\cos D$ 表示三角函数。取沿 $i$ 和与它垂直的两个标准高斯坐标，把样本整体调号使后者非负。所得坐标 $x,Y$ 独立，$x$ 仍为标准正态，$Y$ 为半正态。另两个投影可写为
$$
 s_A Y+c_Ax,\qquad s_B Y-c_Bx.
$$
当 $i$ 的绝对投影最小时，上式两项都至少为 $|x|$，因为两者几乎处处严格大于 $-|x|$。等价地
$$
 Y\ge E(x)=\max\{x\cot(B/2),-x\cot(A/2)\}.
$$
若最小绝对投影至少为 $a$，三项联合达标。这一部分的概率 $C_\alpha$ 与质量分配无关。否则 $|x|<a$，任何成功集合都不能含 $i$。记
$$
 b=b_i=z_{\alpha-t_i},\qquad u=z_{t_j},\quad v=z_{t_k},\qquad u,v>b>a ,
$$
$$
 P=\frac{b-c_Ax}{s_A},\quad Q=\frac{b+c_Bx}{s_B},\quad
 U=\frac{u-c_Ax}{s_A},\quad V=\frac{v+c_Bx}{s_B}.
$$
剩下的条件为第 $j$ 项单独达标、第 $k$ 项单独达标或两项共同达标。因此
$$
 \begin{aligned}
 T(x)&=\max\{E(x),\ \min(U,V,\max(P,Q))\},\\
 I_i&=\int_{-a}^a \phi(x)G(T(x))\,dx,\qquad F=C_\alpha+\sum_i I_i,\\
 1-F&=\sum_i\int_{-a}^a \phi(x)\,[H(T(x))-H(E(x))]\,dx .
 \end{aligned} \tag{2}
$$
相异投影的绝对值并列为零概率事件。最后一式将在 [551](551-high-angles.md) 使用。

## 3　分段端点

设
$$
 \nu=\nu_i=\frac{s_B-s_A}{s_C}
   =\frac{\sin((B-A)/2)}{\cos(C/2)},\quad
 x_0=\nu b,\qquad
 d=\frac{s_Bu-s_A b}{s_C},\quad
 r_j=\ell u,\quad\ell=\frac{\sin(B/2)}{\sin(A+B/2)} .
$$
在 $x\ge x_0$ 一侧，$Q\ge P$ 且 $V>Q$。又 $\max(P,Q)>E$，这是因为 $b>|x|$。在这一侧与 $[-a,a]$ 的交集上，依次有

| 范围 | $T$ |
| --- | --- |
| $x\le d$ | $Q$ |
| $d<x<r_j$ | $U$ |
| $x>d,\ x\ge r_j$ | $E$ |

确实 $d>x_0$ 是 $Q=U$ 处。$U$ 总大于 $-x\cot(A/2)$，与 $x\cot(B/2)$ 相等处为 $r_j$。若 $d<a$ 则 $r_j>d$，因为 $d\le0$ 时显然，$0<d<a$ 时 $U(d)=Q(d)>E(d)$。另一侧由交换 $(j,A,u)$ 与 $(k,B,v)$ 并将 $x$ 取反得到。注意分段表与固定积分区间求交，允许 $x_0$ 或 $d$ 落在区间外。

后面会用到两个细节。首先，$r_j<a$ 时 $Q(r_j)>E(r_j)=U(r_j)$，所以 $d<r_j$。其次，记 $\theta_-=54^\circ,\theta_+=66^\circ,\ \epsilon=6^\circ=\pi/30$，则
$$
 |\nu|\le n=\frac{\sin\epsilon}{\cos(\theta_+/2)}<\sin(\theta_-/2)\le\ell .
$$
故 $d\le-a$ 时 $x_0<-a$，$r_j>a$，全段只有 $U$。常数比较见[核验程序](../checks/check_angle_window.py)。
