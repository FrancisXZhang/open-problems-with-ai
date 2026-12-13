# 133　平均相关很小时，给定公共因子后的复多项式估计

2026-12-13。证明草稿。沿用 [131](131-projected-noise.md)、[132](132-complex-features.md) 的表示和固定参数。以下只需考虑 $\|R-I\|_{\rm op}>1/2$，所以 $\mu=m^{-1}\sum_{i<j}R_{ij}^2\ge1/(8m)$。本篇设 $m$ 充分大，$\mu$ 充分小。我们需要在可能奇异时重做 [121](121-sparse-conditioning.md)、[122](122-conditional-coefficients.md)，并保留傅里叶积分中的小量。

## 1　只对较小的主子阵作行列式估计

存在独立高斯向量 $Y,T$，使
$$
W_i=Y_i+\sqrt{d_i}T_i,\qquad
Y\sim N(0,V),\quad T\sim N(0,C),\quad C_{ii}=1 .
$$
其中 $V_{ii}=v_i=1-d_i$，并有
$$
0\le d_i\le1,\qquad \operatorname{tr}V\le C' m\mu,\qquad
\|V\|_{\rm op}\le C',\quad \|C\|_{\rm op}\le2,\quad
\sum_{i\ne j}C_{ij}^2\le C' m\mu.\tag{1}
$$
在本篇除矩阵 $C$ 外，估计里的未指定正常数以下记为 $C'$，可逐行改变。

由 131 的表示，$\|S_0-I\|_F^2\le C'(m\mu+h)\le C' m\mu$。又存在固定 $\zeta,c_1>0$，每个大小至多 $\zeta m$ 的主子阵谱下界至少 $c_1$。因为 $S\succeq (\ell/2a) Q$，而在相应位置上 $P$ 的主子阵迹不超过 $B^2\zeta$，取 $\zeta$ 足够小再按 $s_i$ 标准化即可。

将 $S_0$ 的特征值从上方截到 $5/4$ 得 $S_1$。有 $S_0\succeq S_1\succeq c_2 S_0$，$c_2>0$ 固定。且 $\operatorname{tr}(S_0-S_1)+\|S_1-I\|_F^2\le C'm\mu$。因此对每个 $|J|\le\zeta m$，
$$
-\log\det (S_1)_{JJ}\le C'm\mu,
$$
由该主子阵的谱下界及 $-\log x\le1-x+C'(1-x)^2$。这里对角线损失非负，取子集时总损失不会增大。

对 $S_1$ 的 Gram 向量逐步选行，每次选一个投影到已选向量的正交补后平方长度小于 $3/4$ 的未选行。若已选 $p\le\zeta m$ 行，则相应主子阵的行列式至多 $(3/4)^p$，故 $p\le C'm\mu$。取 $\mu$ 足够小排除达到 $\lfloor\zeta m\rfloor$ 步的可能。最终投影向量组成的 Gram 阵 $\Sigma$ 在入选行上为零，其余行的对角 $d_i\ge3/4$。令 $V=S_0-\Sigma$，移去的投影秩至多 $C'm\mu$，算子范数至多 $5/4$，故所需迹界成立。其余行作标准化，入选行另补独立标准正态作为系数为零的 $T_i$。此时 $\|C\|_{\rm op}\le(5/4)/(3/4)<2$，且 $\|\Sigma-I\|_F^2\le C'm\mu$，得 (1)。此论证不需要对整个 $S_0$ 取行列式。

## 2　条件展开的扰动大小

对单个标准正态 $x$ 写 $w_i=Y_i+\sqrt{d_i}\,x$，$u_i(y)=s_i w_i+i_{\rm c}\gamma b_i$。沿用 132 的 $V(x)$ 序列，在本节为免与协方差混淆将该序列写为 $f(x)=(q^j h_{2j}(x))_{j\ge1}$。$\|\cdot\|$ 对序列取二阶范数，$E_x$ 只积单个标准正态。定义
$$
\begin{aligned}
D_i^0&=\sum_{l=0}^2 E_x\left[\|f^{(l)}(w_i)-f^{(l)}(x)\|^2
+\|\partial_x^l(f(w_i)-f(x))\|^2\right],\\
D^0&=m^{-1}\sum_i D_i^0,\quad
H_0=\left\|m^{-1/2}\sum_i E_x f(w_i)\right\|,\quad
J=m^{-1}\sum_i E_x e^{\nu w_i^2}.
\end{aligned}
$$
对某个固定 $\lambda>0$ 有
$$
\|D^0\|_{1+\lambda}+\|H_0^2\|_{1+\lambda}+\|(J-C_0)_+\|_{1+\lambda}
\le C'\mu,\qquad C_0=(1-2\nu)^{-1/2}.
\tag{2}
$$
前两式用 [121 第 2、3 节](121-sparse-conditioning.md)。其角参数证明对 $d_i=0$ 也成立，原始多项式导数与对 $x$ 求导仅相差角度的余弦因子，在角参数论证中分别保留两种形式即可。$H_0$ 的证明只用 $V$ 的迹和算子界。对最后一式，用
$$
E_x e^{\nu w_i^2}=(1-2\nu d_i)^{-1/2}
\exp\big(\nu Y_i^2/(1-2\nu d_i)\big).
$$
写 $Y_i=\sqrt{v_i}\xi$，$\xi$ 标准正态，$\nu v_i/(1-2\nu d_i)\le\nu<1/2$ 且至多 $C'v_i$。由 $e^x-1\le x e^x$ 对 $x\ge0$ 成立，取 $\lambda>0$ 足够小，单项超过 $C_0$ 的正部的 $L^{1+\lambda}$ 范数至多 $C' v_i$。由 (1) 求和得 (2)。

定义给定 $Y$ 的实际扰动
$$
D_i(y)=\sum_{l=0}^2 E_x\|\partial_x^l(f(u_i(y))-f(x))\|^2,\qquad
\bar D(y)=m^{-1}\sum_i D_i(y),\quad H(y)=\left\|m^{-1/2}\sum_i E_x f(u_i(y))\right\|.
$$
在 $\rho\le T_0\sqrt{\log m}$ 上，由 [132 式 (2)](132-complex-features.md) 的逐行估计
$$
\begin{aligned}
\bar D(y)&\le C'\big(D^0+(1+\rho^2)J/m\big),\\
H(y)&\le H_0+C'\rho\sqrt{D^0}+C'(1+\rho^2)\sqrt{J/m}.
\end{aligned}\tag{3}
$$
第二式的线性项用 $\sum_i b_i^2=\rho^2$ 和 $\|E_x f'(w_i)\|\le\sqrt{D_i^0}$，因为 $E_x f'(x)=0$。这说明为何要在 $D_i^0$ 中保留未乘 $\sqrt{d_i}$ 的导数。由 (2)、(3) 可知
$$
E_Y[\bar D(y)+H(y)^2]\le C'\mu(1+\rho^4).
\tag{4}
$$

## 3　好事件上对所有次数的条件系数界

对预先足够小的固定 $\eta>0$，令
$$
\mathcal E=\{D^0\le\eta,\ H_0\le1,\ J\le C_0+1\}.
$$
它不依赖 $y$，由 (2) 有 $P(\mathcal E^c)\le C'_\eta\mu^{1+\lambda}$。对 $k\ge2$、总次数 $2d$ 的分拆，证明
$$
\begin{split}
\mathbf1_{\mathcal E} q^d
\left|E_T P_{\boldsymbol k}(z(y))\right|
\le C'\mathbf1_{\mathcal E}
 \exp(C'\sqrt d\log(2+d)+\rho^2/8)
 (\mu+\bar D(y)+H(y)^2).
\end{split}\tag{5}
$$
这里 $E_T$ 用 (1) 的相关高斯 $T$，而非独立地积分各处的 $x$。

详述 [122](122-conditional-coefficients.md) 需要改动的地方。用该篇第 2 节的复系数圆，乘积第 $i$ 项改成 $z_0^{\,*}+\sum_{j\ge1} z_j^{\,*} q^j h_{2j}(u_i(y))$，星号只为区别于 $z_i(y)$，这里 $|z_j^{\,*}|=\sqrt{k_j/m}$，$k_0=m-k$。偶部和奇部仍按实变量 $x$ 划分。这些复多项式的平方范数、均值和前两阶导数恰由 $D_i(y),H(y)$ 控制。122 式 (2) 不变。令 $\eta$ 小到使 $\bar D(y)$ 在 $\mathcal E$ 上小于该篇要求的固定阈值，由 (3) 对全部所取频率成立。于是有某个与 $\eta$ 无关的 $\beta>0$，全体平方范数之和至多
$$
m-2\beta k+2\sqrt k\,H(y)\le m-\beta k+C'H(y)^2.
$$
在奇部取系数时只消耗 $\beta k/2$ 的余量，偶部比较删去至多两项以及取导数系数圆只多付常数。故 122 第 3、4 节中的乘积上界统一多乘 $\exp(C'H(y)^2)$。奇偶的正交和高斯分部积分对复系数仍逐项成立。第 5 节当 $\bar D+H^2\le1/16$ 时原证明不变，较大时直接用乘积上界及 $|z_0^{\,*}|^{m-1}\sqrt k H\le C'H$，所需额外因子仍可取 $C'\exp(C'H^2)$。最后按原方法提取分拆系数即可。

这些常数只需 $\bar D$ 小于一个预先固定阈值。再把 $\eta$ 减小，用 (3) 及 $\rho\le T_0\sqrt{\log m}$，可使 $\mathcal E$ 上前述全部 $\exp(C'H^2)$ 因子合计至多 $C' e^{\rho^2/8}$。这证明 (5)。由 (4)，乘以标准高斯测度积分时，除分拆因子外只需支付 $C'\mu$，因为 $\int (1+\rho^4)e^{\rho^2/8}\Phi_h(dy)<\infty$。

## 4　补回少数次数需要的高阶矩

设 $y$ 为独立于 $W$ 的标准高斯向量。对任意固定 $p\ge2$，**没有频率截断**时有
$$
\|P_{\boldsymbol k}(z(y))\|_{L^p(W,y)}
\le C_p^d .
\tag{6}
$$
先把虚数单位替换为任意实 $v\in[-1,1]$。此时 $X+v\gamma Uy$ 的协方差算子范数有固定上界，边际方差 $1+\gamma^2(1+v^2)\|r_i\|^2$ 在 $[1,1+C'/m]$ 内，标准化后仍有固定谱上界 $D_1$。用 [125 式 (4)](125-two-small-regimes.md) 的证明。对相应边际 $G_i$，有
$$
\|h_{2j}(G_i)\|_{pD_1}\le C_p^j,\qquad
|E h_{2j}(G_i)|=\frac{\sqrt{(2j)!}}{2^j j!}|\operatorname{Var}(G_i)-1|^j\le(C'/m)^j .
$$
第一式由生成函数的圆周估计，第二式直接展开期望生成函数。于是 125 取系数所用的均值误差至多 $C'\sqrt{k/m}/m$，求积时新增因子有界，原 $C_p^d$ 结论不变。高斯乘积界施加在标准化的变量上，允许每个单变量函数不同。

最后 $P_{\boldsymbol k}(X+v\gamma Uy)$ 是关于 $v$ 的至多 $2d$ 次多项式。在 $[-1,1]$ 的 $2d+1$ 个等距点作 Lagrange 插值，评价于虚数单位。各插值系数模之和至多
$$
\sum_{j=0}^{2d}\frac{(2d)^{2d}}{j!(2d-j)!}
=\frac{(4d)^{2d}}{(2d)!}\le (2e)^{2d}.
$$
这里分子用了到每个节点的距离至多 2。三角不等式给出 (6)。本节没有在整个频率空间把 $e^{\rho^2/2}$ 当作可积上界。
