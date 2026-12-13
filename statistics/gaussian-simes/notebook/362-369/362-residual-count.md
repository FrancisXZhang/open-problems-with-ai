# 362　固定共同因素后，只平滑残差

2026-12-13。局部证明草稿，待独立复核。目标是允许很多强相关的检验与另一批缺少强相关伙伴的检验同时出现。下文的估计不要求每行都有强相关伙伴。

## 1　分解及例外对

取 $m$ 个等权检验，$Z\sim N_m(0,R)$。设有分解
$$
 R=Q+B,\qquad Q,B\succeq0,\qquad Q_{ii}\le b^2<1,\quad
 \sigma^2=1-b^2,\qquad \sigma^{-2}=o(\log T),\qquad T=\log m .
$$
于是可以写成
$$
 Z_i=\mu_i+s_i E_i,\qquad
 \mu_i=\langle v_i,Y\rangle,\quad Q_{ij}=\langle v_i,v_j\rangle,\quad
 s_i^2=B_{ii}\ge\sigma^2,\quad S_{ij}=B_{ij}/(s_i s_j).
$$
$Y$ 为有限维标准高斯，$E\sim N(0,S)$ 与之独立。两者的维数、$R$ 的秩均不受限制。固定 $C\ge0$，令
$$
 U=T^{0.165},\qquad V=T-T^{0.30},\qquad
 \mathcal P=\{(i,j):i\ne j,\ |S_{ij}|>C/T\},\qquad
 c_{ij}=\max(|R_{ij}|,|Q_{ij}|),\quad f(r)=\frac{2r}{1+r}.
$$
本组采用的例外对条件为
$$
 \boxed{\quad m^{-2}\sum_{(i,j)\in\mathcal P}e^{V f(c_{ij})}\le T^{-6}.\quad} \tag{1}
$$
例如所有非对角标准化残差相关都不超过 $C/T$ 时，左端为零。$C=0$ 时也可以允许某些稀疏而强的残差相关。

记 $G(x)=2\bar\Phi(x),\ z(t)=G^{-1}(e^{-t})$。对 $0\le t\le V$ 定义
$$
 H(t)=\frac{e^t}m\sum_i\mathbf1_{\{|Z_i|\ge z(t)\}},\quad
 A(t)=\mathbb E[H(t)\mid Y],\quad
 H_d(t)=\frac{e^t}m\sum_i
 \Pr_N\{|\mu_i+s_i(d E_i+\sqrt{1-d^2}N)|\ge z(t)\}.
$$
每项单独积分一个独立的标准正态 $N$。$H_0=A,\ H_1=H$，三个得分的均值都为 1。

## 2　截断共同因素得分后的误差

设 $D$ 只依赖 $Y$，在 $D$ 上 $A(t)\le L$，$L\ge1$。在 (1) 下，一致有
$$
 \begin{aligned}
 \mathbb E[\mathbf1_D(H(t)-A(t))^2]
 &\le T^{o(1)}L(1+t)/T+O(T^{-5}),\\
 \mathbb E[\mathbf1_D(H(t)-H_d(t))^2]
 &\le T^{o(1)}L(1-d)^2(1+t)/T+O(T^{-5})
 \quad(1/2\le d\le1).
 \end{aligned}\tag{2}
$$
这里 $D$ 可依赖 $t$。$T^{o(1)}$ 可由固定常数乘 $\sigma^{-4}\exp(C'/\sigma^2)$ 代替，其中 $C'$ 只依赖 $C$。

**小相关对。** 固定 $Y$，写 $p_i=\Pr_N(|\mu_i+s_iN|\ge z(t))$，$J(r)$ 为两项同时过线的条件概率，两项标准残差的相关为 $r$。有 $J(0)=p_ip_j$。在 $|r|\le C/T$ 上，
$$
 |J'(r)|\le T^{o(1)}(1+t)p_i p_j,\qquad
 |J''(r)|\le T^{o(1)}(1+t)^2p_i p_j . \tag{3}
$$
具体地，分成四个象限，边界为 $x=(z(t)\pm\mu_i)/s_i$ 和 $y=(z(t)\pm\mu_j)/s_j$，相关改为 $\pm r$。由 [332 第 2 节](../331-339/332-smoothed-count.md) 的密度微分恒等式，各象限一阶导数的绝对值为边界密度，二阶导数再乘至多 $C_1(1+x^2+y^2)$。该密度至多
$$
 C_1\phi(x)\phi(y)\exp(C_2(x^2+y^2)/T),
$$
这是把二元密度除以独立密度得到的，$C_2$ 可随 $C$ 变。令 $u=(z(t)-|\mu_i|)_+/s_i\le\sqrt{2t}/\sigma$，则 $|x|\ge u$ 且 $p_i\ge\bar\Phi(u)$。对 $j'=0,2$，
$$
 (1+|x|)^{j'}\phi(x)e^{C_2x^2/T}
 \le C_3(1+u)^{j'}\phi(u)e^{C_2 u^2/T}
 \le C_4(1+u)^{j'+1}e^{2C_2/\sigma^2} p_i .
$$
第一步用 $C_2/T\le1/4$ 并对 $|x|-u\ge0$ 上的高斯衰减取上界。第二步用 Mills 界。对 $y$ 同理，故有 (3)，不需要限制共同因素实现值的大小。

给定 $Y$ 后，第一式展开所得的配对项是 $J(r)-J(0)$，第二式的配对项是
$$
 J(r)-2J(dr)+J(d^2r)
 =\int_{\log d}^0\int_{\log d}^0
 \left[(s\partial_s)^2J(s)\right]_{s=re^{u+v}}\,du\,dv .
$$
两个交叉项都是 $J(dr)$，最后一项用了两份独立的新增噪声。注意 $(s\partial_s)^2J=sJ'+s^2J''$，其中线性项必须保留，给定共同因素后的尾概率对相关系数未必是偶函数。按 $|r|\le C/T,\ t\le V$，实际得到的统一上界为
$$
 T^{o(1)}(1-d)^2\left(\frac{1+t}{T}+\frac{(1+t)^2}{T^2}\right)p_i p_j .\tag{4}
$$
因 $(1+t)/T\le2$，式 (4) 中的平方项可以并入一次项。小相关对的求和与积分用 $\mathbb E[\mathbf1_D A(t)^2]\le L\mathbb E A(t)=L$。

**大相关对及对角。** 对两式分别舍去每一对的负交叉项，留下的同时过线概率可直接去掉 $\mathbf1_D$。对应的无条件相关为 $R_{ij}$ 或 $Q_{ij}+d^2B_{ij}$，绝对值至多 $c_{ij}$。由 332 式 (3) 及 (1)，$e^{2t}$ 归一化后，例外对的总贡献为 $O((1+T)T^{-6})$。对角项单独用任一边际概率 $e^{-t}$，总贡献至多 $2e^t/m\le2e^{-T^{0.30}}$。这些上界允许重复投影及退化协方差。
