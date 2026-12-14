# 398　用较晚门槛上的一部分概率质量控制较早的截面

2026-12-14。局部解析证明草稿，待独立复核。接 [394](../390-397/394-uniform-ratio.md) 和 [395](../390-397/395-strict-ratio.md)。本篇的截面估计对任意相关阵成立。后面应用于 Simes 拒绝概率时仍有额外假设。

## 1　一个可选择的权重向量

用标准高斯 $Y$ 和单位向量 $a_i$ 表示 $Z_i=\langle a_i,Y\rangle$。记 $G(x)=2\bar\Phi(x)$，$z(t)=G^{-1}(e^{-t})$，$w_i=1/m$。取 $s\to\infty$ 和固定 $K\ge1$。对每个 $i$ 选取仅依赖 $Z_i$ 的非负函数 $f_i(Z_i)$，满足
$$
 \mathbb E f_i(Z_i)\le1,\qquad f_i(Z_i)=0\quad (|Z_i|<z(s)).
$$
再选可依赖全部变量的 $0\le d_i(Y)\le f_i(Z_i)$，要求
$$
 \sum_i w_i d_i(Y)\le K\quad\text{几乎处处},\qquad
 \lambda_i=w_i\mathbb E d_i,\qquad \beta=\sum_i\lambda_i .\tag{1}
$$
称 $\lambda$ 为在 $(s,K)$ 下可保留的权重。它是确定性向量，$0\le\lambda_i\le w_i$。以下所有概率都在原高斯分布下计算。原 Simes 检验始终使用全部 $m$ 项、原权重和原门槛。

例如 $H_s=\sum_i w_i e^s\mathbf1_{\{|Z_i|\ge z(s)\}}$，可取 $f_i=e^s\mathbf1_{\{|Z_i|\ge z(s)\}}$ 及 $d_i=f_i\min(1,K/H_s)$，约定分母为零时乘数取 1。此时 $\beta=\mathbb E\min(H_s,K)$。还可以只看一批检验，批外取零。第 [402](402-shift-overlap.md) 篇用另一种密度。

## 2　截面结论

固定 $0<\theta<1,\ p_0>0$。给定中心对称开凸集 $D$，$\Pr(D)\ge p_0$。令 $X_i=b Z_i+\sqrt{1-b^2}N_i$，$0\le b\le1$，$N_i$ 为独立于 $Y$ 的标准高斯。则对任意固定 $\varepsilon>0$，存在仅依赖 $\theta,p_0,K,\varepsilon$ 的 $\eta>0$，当 $s$ 充分大时
$$
 \boxed{\qquad
 \sum_{i:\Pr(D\mid X_i=x)<\eta}\lambda_i<\varepsilon
 \qquad (|x|\le z(\theta s)).
 \qquad}\tag{2}
$$
采用高斯投影的逐点条件分布。此处没有假定 $\frac1{m^2}\sum_{i,j} e^{c s|R_{ij}|}$ 有界。

## 3　一个反向的高斯积分界

设 $P_c g(y)=\mathbb E g(cy+\sqrt{1-c^2}Y')$，$Y'$ 为独立副本。对固定 $0<c<1$，置 $p=1-c$。若 $0\le U\le K$，则
$$
 \mathbb E[U P_c\mathbf1_D]\ge
 (\mathbb E U^p)^{1/p}\Pr(D)^{1/p}
 \ge K^{(p-1)/p}(\mathbb E U)^{1/p}\Pr(D)^{1/p} .\tag{3}
$$
为完整起见，复述 [193 第 2 节](../182-216/193-variable-noise.md) 的高斯卷积证明。对光滑有界、导数有界且有正下界的 $f,g$，写 $H_r$ 为加上协方差 $rI$ 的高斯卷积。对 $0<t<1$，设 $u=(H_{1-t}f^p)^{1/p}$，$v=(H_{1-t}g^p)^{1/p}$。令 $(B_t,C_t)$ 为协方差分别为 $tI$、互协方差 $ctI$ 的中心联合高斯。则
$$
 \frac d{dt}\mathbb E[u(t,B_t)v(t,C_t)]
 =\frac c2\mathbb E\left[uv\,\|\nabla\log u+\nabla\log v\|^2\right]\ge0 .
$$
确实卷积方程给 $\partial_tu+\Delta u/2=(1-p)\|\nabla u\|^2/(2u)$，$v$ 同理，联合高斯密度的导数另给 $c\langle\nabla u,\nabla v\rangle$。比较两端即可得第一步。一般有界非负函数可先按 $P_b$ 平滑并加正数，再让 $b\uparrow1$ 及所加正数趋零。平滑在高斯 $L^1$ 中收敛，可用有界连续函数逼近和收缩性验证，幂函数在有界区间上一致连续。第二步用 $U^p\ge K^{p-1} U$。

## 4　证明 (2)

选 $\theta<\theta'<1$ 和 $\sqrt{\theta'}<c<1$。写 $p_i(y)=\Pr(D\mid Z_i=y)$，由 [306 第 1 节](../305-309/306-smoothed-maximal.md) 为偶函数且在正半轴不增。令 $I=\{i:p_i(z(\theta's))<2\eta\}$，取 $U=\sum_{i\in I}w_i d_i$。显然 $\mathbb E U=\sum_{i\in I}\lambda_i$。

给定 $Z_i=y$ 时，$cY+\sqrt{1-c^2}Y'$ 在 $a_i$ 上的投影分布为 $cy+\sqrt{1-c^2}N$，正交补仍是独立标准高斯。因此当 $i\in I,\ |y|\ge z(s)$ 时
$$
 \mathbb E[P_c\mathbf1_D(Y)\mid Z_i=y]\le
 2\eta+\Pr\{\sqrt{1-c^2}|N|\ge c z(s)-z(\theta's)\}
 =2\eta+o(1).
$$
最后用正态尾界给出的 $z(s)/\sqrt{2s}\to1$，误差一致。由于 $d_i\le f_i$，而 $f_i$ 只看单项，得到
$$
 \mathbb E[U P_c\mathbf1_D]\le\sum_{i\in I}w_i\mathbb E[f_i(Z_i)P_c\mathbf1_D]\le2\eta+o(1).
$$
若 $\sum_{i\in I}\lambda_i\ge\varepsilon$，则 (3) 给出固定正下界。先取足够小的 $\eta$ 再取足够大的 $s$ 即矛盾。

最后给定 $X_i=x$ 时，$Z_i$ 服从 $bx+\sqrt{1-b^2}N$，正交补仍独立。对 $|x|\le z(\theta s)$，落入 $[-z(\theta's),z(\theta's)]$ 的概率一致至少为 $1/2$，因为两正门槛之差趋于无穷。故对 $i\notin I$，$\Pr(D\mid X_i=x)\ge\eta$，证毕。
