# 121　把大谱偏差集中到迹可控的公共高斯部分

2026-12-13。证明草稿。目标是补上 [120](120-real-mixture.md) 中 $\tau_1=0$ 的情形。固定 $0<\ell<1<L<\infty$，$\ell I\preceq R\preceq L I$。写
$$
\mu=m^{-1}\sum_{i<j}R_{ij}^2,\quad
a=1-\ell/2,\quad S=\frac{R-(1-a)I}{a},\quad
Z=\sqrt a\,X+\sqrt{1-a}\,N
$$
如 [119](119-conditional-spectrum.md)，其中 $X\sim N(0,S)$。下文 $C,c$ 可依赖 $\ell,L$ 及预先固定的小于 1 的参数。用 $\|M\|_F^2=\sum_{ij}|M_{ij}|^2$。

## 1　分解结论

存在半正定分解 $S=\Sigma+V$，写 $v_i=V_{ii},\ d_i=\Sigma_{ii}=1-v_i$，满足
$$
\begin{gathered}
d_i\ge c>0,\qquad
\operatorname{tr} V\le C m\mu,\qquad
\|V\|_{\rm op}\le C,\\
P=\operatorname{diag}(d_i^{-1/2})\Sigma\operatorname{diag}(d_i^{-1/2}),
\qquad \|P\|_{\rm op}\le 2,\quad \sum_{i\ne j}P_{ij}^2\le C m\mu .
\tag{1}
\end{gathered}
$$
也就是说，可写
$$
X_i=Y_i+\sqrt{d_i}\,T_i,\qquad
Y\sim N(0,V),\qquad T\sim N(0,P),\qquad Y\perp T.
$$
只要求公共部分的方差总和小，不要求各行的方差都很小。

**证明。** 令 $s_0>0$ 不超过 $1/8$ 且 $S\succeq2s_0 I$。$S$ 的特征值上界为固定常数。把 $S$ 超过 $5/4$ 的特征值全部降至 $5/4$，得 $S_0$。有
$$
\operatorname{tr}(S-S_0)\le C\|S-I\|_F^2=C' m\mu,\qquad
\|S_0-I\|_F^2\le C m\mu.
$$
将 $S_0=s_0 I+B$。$B$ 是正定的，设它为一组向量 $u_i$ 的 Gram 阵。令 $W=B/(1-s_0)$，对角不超过 1，谱有固定正下界。因为 $\|W-I\|_F^2\le C m\mu$ 且 $\operatorname{tr}(I-W)\le C m\mu$，逐个特征值用 $-\log x\le1-x+C(x-1)^2$ 得
$$
-\log\det W\le C m\mu .\tag{2}
$$

开始时保留全部 $u_i$。若某个未选行在投影到已选向量张成空间的正交补后满足
$s_0+\|\Pi^\perp u_i\|^2<3/4$，则选入它并继续。每一个选入行在 $W$ 的 Gram 正交化中贡献的平方长度至多 $(3/4-s_0)/(1-s_0)\le3/4$。将余下行按任意顺序接在最后，其贡献各至多 1。因行列式为这些平方长度的积，由 (2) 最多选 $C m\mu$ 行。

在结束时令 $\Sigma=s_0 I+\operatorname{Gram}(\Pi^\perp u_i)$。被选行成为独立、方差 $s_0$ 的坐标，其他行方差至少 $3/4$。投影去掉的 Gram 阵秩至多为选入行数，算子范数至多 $5/4$，故 $V=S-\Sigma\ge0$ 且迹满足 (1)。未选行的标准化协方差算子范数至多 $(5/4)/(3/4)<2$。最后 $\|V\|_F^2\le\|V\|_{\rm op}\operatorname{tr}V$，故 $\|\Sigma-I\|_F^2\le C m\mu$，除以各标准差后给出 (1)。

## 2　平移后的单变量 Hermite 函数

固定 $a<q<b<1$。在给定 $Y$ 后，令 $x$ 是单个标准正态变量，$\|\cdot\|_2$ 只对 $x$ 取范数。定义
$$
D_i=\sum_{j\ge1} b^{2j}\sum_{p=0}^2
\left\|\frac{d^p}{dx^p}
 [h_{2j}(Y_i+\sqrt{d_i}\,x)-h_{2j}(x)]\right\|_2^2,
\qquad \overline D=m^{-1}\sum_i D_i .
$$
存在固定 $\epsilon>0$ 使
$$
\|D_i\|_{L^{1+\epsilon}(Y)}\le C v_i,\qquad
\|\overline D\|_{1+\epsilon}\le C\mu .\tag{3}
$$

令 $Y_i=\sqrt{v_i}\,\xi$，$\xi$ 为独立于 $x$ 的一维标准正态。用角参数 $\theta=\arcsin\sqrt{v_i}\le(\pi/2)\sqrt{v_i}$，$x_\theta=x\cos\theta+\xi\sin\theta$，$\dot x_\theta$ 是与 $x_\theta$ 独立的标准正态。对 $n=2j$，
$$
\frac{d^p}{dx^p} h_n(x_\theta)
=(\cos\theta)^p \sqrt{(n)_p}\ h_{n-p}(x_\theta),
\qquad (n)_p=n!/(n-p)! .
$$
求角导数得到至多两项，含 $h_{n-p}$ 或 $\dot x_\theta h_{n-p-1}$，系数至多 $C(1+n)^{3/2}$。当次数为零时相应导数项取零。

这里需要 $\|h_n(x)\|_{2+2\epsilon}\le C c_\epsilon^n$，$c_\epsilon\to1$。从 $\|h_n\|_2=1$ 和 $\|h_n\|_4\le C_0^n$ 插值即可。后者由生成函数在半径 $\sqrt n$ 取系数并用 $|x|\sqrt n\le x^2/16+4n$ 得到。对角导数积分，所以单个差的 $L^{2+2\epsilon}(\xi,x)$ 范数至多 $C\sqrt{v_i}(1+n)^{3/2}c_\epsilon^n$。先对 $x$ 取平方平均用 Jensen，再对 $j$ 求和，取 $\epsilon$ 使 $b^2 c_\epsilon^4<1$ 得 (3)。没有用不同 $Y_i$ 之间的独立性。

## 3　剩余条件均值

令
$$
M_j=m^{-1/2}\sum_i E_x h_{2j}(Y_i+\sqrt{d_i}\,x),\qquad
H^2=\sum_{j\ge1} q^{2j} M_j^2 .
$$
则
$$
E M_j^2=m^{-1}\sum_{i,l} V_{il}^{2j}\le C\mu,\qquad E H^2\le C\mu.\tag{4}
$$
第一式取条件独立的两份噪声，所得标准正态的交叉协方差恰为 $V_{il}$，由 Hermite 正交可得。最后用 $|V_{il}|\le1$ 和 (1)。

实际上存在 $\epsilon'>0$ 满足
$$
\|H^2\|_{1+\epsilon'}\le C\mu.\tag{5}
$$
给出所需的多元矩界。$M_j$ 是独立正态向量的纯 $2j$ 次 Hermite 多项式，即只含总阶数为 $2j$ 的正交乘积。由生成函数对单个位置积分可见，若 $v_i>0$ 其贡献为 $v_i^j h_{2j}(Y_i/\sqrt{v_i})$，否则为零。对于任意总次数不超过 $n$ 的高斯多项式 $U$，
$$
\|U\|_4\le C^n\|U\|_2\qquad(n\ge1).\tag{6}
$$
简证如下。将独立高斯向量记为 $G$，对称张量 $f$ 的 $p$ 次 Hermite 多项式记为 $I_p(f)$，定义在 $f=u^{\otimes p}$ 时为生成函数 $e^{z u^\top G-z^2\|u\|^2/2}$ 的 $z^p$ 系数乘 $p!$，再线性延拓。这些纯幂由极化张成对称张量，映射的线性一致性由坐标展开直接见到。由生成函数乘积得 $\|I_p(f)\|_2^2=p!\|f\|^2$，以及
$$
I_p(f)I_l(g)=\sum_{h=0}^{\min(p,l)}
h!\binom p h\binom l h\,I_{p+l-2h}\big(\operatorname{Sym}(f\otimes_h g)\big).
$$
$\otimes_h$ 表示将两张量的 $h$ 个坐标相等后求和，Sym 为对称化。可先对纯幂用两个生成函数之积与合成生成函数之间的因子 $\exp(zw u^\top v)$ 比较系数。张量收缩后的二范数由 Cauchy 至多 $\|f\|\|g\|$，对称化不增范数。取 $p=l,\ f=g$，每一项的二阶范数相对于 $p!\|f\|^2$ 至多 $\binom p h\sqrt{\binom{2p-2h}{p-h}}\le\binom p h 2^{p-h}$。求和得 $3^p$。对多个次数用三角及正交即得 (6)。

由 (6) 与二阶范数插值得到 $\|M_j\|_{2+2\epsilon'}\le C_{\epsilon'}^{2j}\|M_j\|_2$，$C_{\epsilon'}\to1$。取 $q^2 C_{\epsilon'}^4<1$ 即得 (5)。因而对任意固定 $\eta_0>0$，存在 $\lambda>0$ 使
$$
P\{\overline D>\eta_0\text{ 或 }H>1\}\le C_{\eta_0}\mu^{1+\lambda}.\tag{7}
$$
这个额外幂次使舍弃异常条件事件的概率小于所需保留的 $\mu$ 的量级。
