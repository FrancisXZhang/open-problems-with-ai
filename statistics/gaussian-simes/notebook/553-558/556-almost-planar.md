# 556　三项有近似线性关系时的显式余量，允许正定相关阵

2026-12-14。解析证明草稿，待独立复核。用 [555](555-three-charges.md) 的树首步余量支付矩形损失。所有有限小数均为精确有理数。区间常数见[核验程序](../checks/check_pruning_bounds.py)和[记录](../results/pruning-bounds-checks.txt)。

## 1　命题

令 $X_i=\langle u_i,Y\rangle$ 为联合标准高斯边际，$i=1,2,3$。设可分别调整方向符号，并取 $0.8\le l_i\le1$，使
$$
 \left\|\sum_i l_i u_i\right\|\le0.02 . \tag{1}
$$
这等价于调号后三项线性组合的标准差至多 $0.02$。不需要共面。令 $0.30\le w_i\le0.37$，$\sum_iw_i=1$，$t_i=\alpha w_i$。对每个 $0.9\le\alpha<1$，双侧累计权重 Simes 误报率满足
$$
 \boxed{\qquad F<\alpha-0.0029(1-\alpha).\qquad} \tag{2}
$$
例如各非对角相关均为 $-0.49994$ 时，取 $l_i=1$。三项和的方差为 $0.00036$，相关矩阵特征值为 $0.00012,1.49994,1.49994$，严格正定。允许复制每项任意多次，只要合计组重满足条件。

## 2　选择检查次序并控制矩形损失

对固定 $j$，由 (1) 与 $u_j$ 作内积，两个其余项中必有一个 $k$ 使 $\rho=|\langle u_j,u_k\rangle|\ge(0.8-0.02)/2=0.39$。余下一项为 $i$。又
$$
 0.78\le\|l_j u_j+l_k u_k\|\le1.02 .
$$
因为 $1.02^2<2(0.8)^2$，调号后的内积为负，且
$$
 \rho\le\frac{l_j^2+l_k^2-0.78^2}{2l_jl_k}
 \le 1-\frac{0.78^2}{2}<0.70 .
$$
中间的函数对两个变量均递增，求偏导时只需 $0.8^2-1+0.78^2>0$。

沿用 $a=z_\alpha,\ \beta_i=\alpha-t_i,\ b_i=z_{\beta_i},\ u_j^{\rm cut}=z_{t_j}$。设 $D=\sum l_i X_i$，用调号后的变量。在 $A_{j;k}$ 上有
$$
 |D|>0.8 z_{0.37\alpha}-z_{0.63\alpha}-z_\alpha=:m(\alpha),\qquad |X_i|<a .
$$
这里 $g=2\phi$，$m'(\alpha)\ge1/g(0)-0.8\cdot0.37/g(z_{0.333})>0$。故由 [553](553-joint-tail.md) 的单项条件尾界，
$$
 \Pr(A_{j;k})\le(1-\alpha) G(m(0.9)/0.02)<0.000136(1-\alpha). \tag{3}
$$
若 $D$ 方差为零则事件不可能。保留因子 $1-\alpha$ 使估计可一直用到端点附近。

## 3　第一步本身的余量

记 $p=1-\alpha$，$\sigma^2=1-\rho^2$，$h(x)=\Pr(|X_k|<a\mid |X_j|=x)$。该函数随 $x\ge0$ 不增，由固定方差正态中心区间概率求导得到。写 $f(v)=h(z_v)$，对区间 $I$ 用 $\overline f_I$ 表示均值。第 555 篇式 (1) 第一项满足
$$
 \begin{aligned}
 t_jD(\{j\},C_k;\alpha,\beta_k)
 &=t_j w_k\left(\overline f_{[\beta_k,\alpha]}-\overline f_{[0,\beta_k]}\right)\\
 &\ge t_jw_k\frac{t_j}{\beta_k}
       [h(b_k)-h(u_j^{\rm cut})].
 \end{aligned} \tag{4}
$$
此式左侧的 $D(\cdot)$ 表示第 553 篇的概率差。下界在 $[0,t_j]$ 用 $f(t_j)$ 作上界，在 $[t_j,\beta_k]$ 用 $f(\beta_k)$ 作上界，右段用 $f(\beta_k)$ 作下界。

令 $\lambda=\rho^2/(2\sigma^2)$。对 $x\ge0$ 有
$$
 \frac{h(x)}p=\frac1{\sigma}\int_0^a
  e^{-\lambda(x^2+y^2)}\cosh(\rho xy/\sigma^2)\frac{g(y)}p\,dy .
$$
故由 $1\le\cosh v\le e^{v^2/2}$，
$$
 \sigma^{-1}e^{-\lambda(x^2+a^2)}
 \le \frac{h(x)}p\le
 \sigma^{-1}e^{-\lambda x^2(1-a^2/\sigma^2)} .
$$
取 $A=z_{0.9}$，$B=z_{0.567}$，$U=z_{0.37}$，则 $a\le A,\ b_k\le B,\ u_j^{\rm cut}\ge U$。令 $\lambda_-,\lambda_+$ 为 $\rho=0.39,0.70$ 时的值。记
$$
 H=U^2\left(1-\frac{A^2}{1-0.70^2}\right)-A^2-B^2>0.435 .
$$
用 $\sigma^{-1}\ge1$，式 (4) 右侧除以 $p$ 至少为
$$
 0.27\cdot0.30\cdot\frac{0.30}{0.70}\,
  e^{-\lambda_+(A^2+B^2)}(1-e^{-\lambda_- H})>0.001126 .
$$
因此由 (3) 与第 555 篇式 (1)，每个 $j$ 都有 $t_j-EH_j>0.000990p$，三项合计严格超过 $0.0029p$。这就证明了 (2)。
