# 140　水平趋于 1 时，二次系数有两个不同的尺度

2026-12-13。证明草稿。沿用 [139 第 2 节](139-weak-pair-expansion.md) 中的 $g,L,A$ 和
$$
b_m(\alpha)=2t^2 E\big[L\,g(Lt)(g(At)-g(Lt))\big],\quad
t=\alpha/m,\quad \delta=1-\alpha,\quad v_m=m\delta^2 .
$$
这是仅一对相关时接受概率在相关系数零点的二次系数。本篇前三节只分析该系数。最后一节说明何时能控制实际概率。不能把二次系数为正直接当作全局猜想的证明。

## 1　一个连续函数

写 $q_l(j)$ 为 [139 式 (4)](139-weak-pair-expansion.md) 附近定义的条件概率。对 $0<x\le1,\ 0<y\le1$，记
$$
d(x,y)=g(xy)-g(x),\quad d(0,y)=\sqrt2\log(1/y),
\qquad
D(x)=\frac1{\sqrt{2\pi}}\int_0^1
\frac{d(x,y)}{\sqrt y(1-y)^{3/2}}\,dy .
$$
有 $D(x)$ 在 $[0,1]$ 上连续、有界且有正下界。事实上由 139 的导数界，
$$
\log(1/y)/\sqrt2\le d(x,y)\le\sqrt2\log(1/y),
$$
且 $d$ 在 $[0,1]\times(0,1]$ 上连续。取 $s=\sqrt{y/(1-y)}$，并分部积分，得
$$
\int_0^1\frac{\log(1/y)}{\sqrt y(1-y)^{3/2}}\,dy
=2\int_0^\infty\log(1+s^{-2})\,ds=2\pi .
$$
所以 $D(0)=2\sqrt\pi$。

定义 $D_l(x)=\sqrt l\sum_{j=1}^{l-1} q_l(j)d(x,j/l)$。则
$$
\sup_{0\le x\le1}|D_l(x)-D(x)|\to0.
\tag{1}
$$
证明用 $y=j/l$ 和 [105 第 3 节](105-independent-pair.md) 的转换，
$$
q_l(j)=\frac l{l-1}\frac{P(\operatorname{Bin}(l,y)=j)}{l-j}.
$$
在任一固定内部子区间，Stirling 界一致给出 $\sqrt l q_l(j)=(1+o(1))/(l\sqrt{2\pi y}(1-y)^{3/2})$。全部 $j$ 上同一式去掉 $1+o(1)$ 换成固定常数即为上界。乘 $d$ 后，首端和末端在 Riemann 和中分别由 $C y^{-1/2}\log(1/y)$ 及 $C(1-y)^{-1/2}$ 控制，两者都是可积且在相应端点附近单调的函数。先截去两端，内部再用一致连续性，得到 (1)。

## 2　临界范围的极限

若 $m\to\infty,\ v_m\to v\in[0,\infty)$，则
$$
\boxed{\quad \frac{m b_m(\alpha)}{\delta}\ \longrightarrow\
\sqrt{\frac2\pi}\int_0^1
\frac{g(x)D(x)}{(1-x)^{3/2}}
 \exp\left(-\frac{v x}{2(1-x)}\right)\,dx
=:\mathcal K(v)>0 .\quad}
\tag{2}
$$
特别允许 $\delta$ 比每个固定的 $m$ 的负幂还小。

由 [105 式 (2)](105-independent-pair.md) 对二项概率换元，对于 $x_l=l/m$ 有精确式
$$
\frac{m b_m(\alpha)}{\delta}
=\frac{2}{m}\frac m{m-1}
\sum_{l=2}^m\left(1-\frac1l\right)\sqrt l\,
 P(\operatorname{Bin}(m,\alpha x_l)=l)
 \frac{g(\alpha x_l)}{1-\alpha x_l}\,D_l(\alpha x_l).
\tag{3}
$$
在 $x_l$ 位于 $(0,1)$ 的内部紧区间时，$\sqrt l$ 乘该概率等于
$$
\frac{1+o(1)}{\sqrt{2\pi(1-x_l)}}
 e^{-m\,\mathrm{KL}(x_l\Vert\alpha x_l)},
\quad
\mathrm{KL}(x\Vert q)=x\log(x/q)+(1-x)\log((1-x)/(1-q)).
$$
指数中的 $m\,\mathrm{KL}$ 与 $v x_l/(2(1-x_l))$ 之差一致趋零，由关于 $\delta$ 的 Taylor 展开。故内部极限由 (1) 给出。对 $l<m$，把指数放宽到 1 并用全范围阶乘上界，(3) 中求和项至多 $C(1+|\log x_l|)/\sqrt{1-x_l}$，因为 $\alpha\to1$，$g(w)/(1-w)$ 在 $w$ 接近 1 时有界。两端仍可以一致截去。$l=m$ 的项单计，连同 $2/(m-1)$ 因子至多 $C\alpha^m/\sqrt m$。得 (2)。

## 3　向固定水平一侧过渡

若 $\alpha\to1,\ v_m\to\infty$，则
$$
\boxed{\qquad b_m(\alpha)\sim\frac{8\log(m\delta^2)}{m^2\delta}.\qquad}\tag{4}
$$
把 (3) 两边乘 $v_m/\log v_m$，右边按 $y_l=l\delta^2$ 视作步长 $\delta^2$ 的和。对 $y_l$ 位于 $(0,\infty)$ 的任意紧区间，$l\to\infty,\ x_l=y_l/v_m\to0$。有
$$
\sqrt l\,P(\operatorname{Bin}(m,\alpha x_l)=l)
=(2\pi)^{-1/2}e^{-y_l/2}+o(1),\qquad
\frac{g(\alpha x_l)}{\log v_m}\to\sqrt2,\qquad
D_l(\alpha x_l)\to2\sqrt\pi
$$
均一致。第一式用 Stirling 和
$$
\mathrm{KL}(x\Vert(1-\delta)x)=
\int_0^\delta\frac{ux}{(1-u)(1-x+ux)}\,du\ge\delta^2 x/2.
$$
该积分也给出 $m\,\mathrm{KL}=(1+o(1))y_l/2$。在 $l\le m/2$，除去步长后求和项由 $C e^{-y_l/2}(1+|\log y_l|)$ 控制。在 $m/2<l<m$，保留 $(1-x_l)^{-1/2}$ 的上界，整段至多 $C v_m e^{-v_m/4}/\log v_m$。$l=m$ 的总贡献至多 $C v_m e^{-m\delta}/(\sqrt m\log v_m)$。由此极限为
$$
2(2\pi)^{-1/2}\sqrt2\cdot2\sqrt\pi\int_0^\infty e^{-y/2}\,dy=8,
$$
即 (4)。

## 4　近似实际误报概率时的条件

第一步只比较单对。令 $r=\max_{i<j}|R_{ij}|$，若 $r\log(1/t)\to0$，则在全部水平上沿该序列
$$
D_2=\sum_{i<j}(\alpha-F_{ij})=(1+o(1))b_m(\alpha)S_2,\qquad S_2=\sum_{i<j}R_{ij}^2.
\tag{5}
$$
这里的 $F_{ij}$ 仍是单对模型。验证时固定 $t\le u=U<w=W\le\alpha$。写 $z=\Phi^{-1}(1-w/2)>0,\ G(x)=2\bar\Phi(x)$，$J(x)=\min(1,G(x)/u)-\min(1,G(x)/w)$。由 [105 式 (5)](105-independent-pair.md) 或 [107 第 1 节](107-spectrum-audit.md)，相关为 $\rho>0$ 的实际积分被积函数除以其二次项后，剩下因子
$$
T_\rho(x,z)=\sigma^{-3}\exp[-\rho^2(x^2+z^2)/(2\sigma^2)]
\frac{\sinh(\rho x z/\sigma^2)}{\rho x z/\sigma^2},\qquad
\sigma^2=1-\rho^2.
$$
取绝对相关即可。积分的相对权重为 $xJ(x)dx$，从 $x=z$ 起积分。记 $\Lambda=\log(1/t)$，则 $z^2\le2\Lambda$，在 $x\le 6\sqrt\Lambda$ 上 $T_\rho=1+o(1)$ 一致。更远的部分满足 $G(x)\le e^{-x^2/2}<u$，$J(x)=(1-u/w)G(x)/u$，且 $T_\rho\le C e^{x^2/4}$，后者用 $\rho z=o(1)$ 及 $\sinh(s)/s\le e^s$。故含或不含该因子的尾部积分均为 $o(1)(1-u/w)$，因为 $u\ge t$。同时 $\int xJ(x)dx\ge c(1-u/w)$，取 $u/4\le G(x)\le u/2$ 即可，此段的 $\int x\,dx$ 有正常数下界，因 $x\ge\Phi^{-1}(3/4)$ 且 $x/M(x)$ 有正下界。由此逐档取平均得 (5)，即使 $w$ 极接近 1 亦成立。

第二步要控制真实模型与单对之和的差。给出一组充分条件。若固定 $0<r_*<1$，沿 $m\to\infty$ 有
$$
\|R-I\|_{\rm op}\le r_*,\quad S_2>0,\quad
S_2/m\to0,\quad r\log(m/\alpha)\to0,
$$
则
$$
\alpha-F_R(\alpha)\sim b_m(\alpha) S_2.
\tag{6}
$$
对 $m\delta^2$ 有界的子列用 [109 式 (1)](109-separated-coefficients.md)，其误差是 $o(\delta S_2/m)$，单对和有同尺度正下界。对 $m\delta^2\to\infty$ 的子列用 [118 式 (2)](118-spectral-all-levels.md)，因为 $t/\delta^2\to0$。再用 (5) 即可。若相对误差不趋零，取偏离零的子列后总能再取这两类之一，排除矛盾。式 (2)、(4) 分别说明 (6) 在水平接近 1 的两个范围内的首项，保持远离 1 时用 [139 式 (4)](139-weak-pair-expansion.md)。

**范围提醒。** 例如减去同一个样本均值的例子具有零特征值，无法直接用 (6)。该例的固定 5% 首项使用的是 139 对奇异矩阵也成立的另一条证明。这里 (5) 只估计单对和，强依赖时完整误差可能与其同阶。
