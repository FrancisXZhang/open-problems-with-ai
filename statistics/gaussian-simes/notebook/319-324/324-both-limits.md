# 324　组内相关与显著性水平上限同时趋近 1

2026-12-13。局部证明草稿，待独立复核。本文控制一族相关结构受限的有限高斯系统。对固定系统，结论仍在 1 以下留有一段未覆盖区间。一般猜想未解决。

## 1　主例

取 [322 第 1 节](322-near-copies.md) 的等权模型。$g$ 个方向 $u_\ell$ 是正单纯形的单位顶点，$Y\sim N_{g-1}(0,I)$，每组有 $n=m/(2g)$ 对，
$$
 Z_{\ell j,\pm}=b_g\langle u_\ell,Y\rangle\pm\sqrt{1-b_g^2}\,N_{\ell j},
$$
$N_{\ell j}$ 为独立标准正态且独立于 $Y$。固定 $s>0$ 和 $c>\frac83(1+2s)$，取
$$
 m=2(5g^3)^{132},\quad b_g=1-c\frac{\log\log g}{\log g}.
$$
则对所有充分大的整数 $g$，取双侧 p 值 $p_i=2\bar\Phi(|Z_i|)$，有
$$
 \boxed{
 \Pr\{\exists k:p_{(k)}\le k\alpha/m\}<\alpha
 \qquad\left(0<\alpha\le1-(\log g)^{-s}\right).
 }\tag{1}
$$
同组不同对相关 $b_g^2$，同一对内相关 $2b_g^2-1$，都趋近 1。不同组相关 $-b_g^2/(g-1)$。相关矩阵奇异。取 $s=1,c=9$ 是一个特例。

## 2　一般模型的显式条件

在 [321](321-dispersed.md) 的模型中，$Z_i=\langle v_i,Y\rangle+\sqrt{1-\|v_i\|^2}E_i$，残差 $E$ 与 $Y$ 独立且相关矩阵为 $S$。正权重 $w_i$ 合计 1，$W=\operatorname{diag}(w_i)$。令
$$
 D=\left\|\sum_iw_i v_iv_i^\top\right\|_{\rm op},\qquad
 L=\|W^{1/2}SW^{1/2}\|_{\rm op},\qquad
 \beta_i=\sum_{j:|\langle v_i,v_j\rangle|\ge1/2}w_j .
$$
设 $\|v_i\|\le1-\delta$，$0<\delta\le1/4$，$0<\kappa\le1/2$，$0<\alpha\le1-\kappa$。对 $0<w\le1$ 定义
$$
 a^2=\frac8{3\delta}\log\frac8{\delta\kappa^2},\quad
 x_0^2=2\log(5/w),\quad h=1/\alpha,\quad
 \nu=\alpha w/5,\quad x^2=2\log(1/\nu).
$$
取正根。注意 $x_0$ 的定义已随水平范围改变。若
$$
 x_0\ge a,\quad D+L\le\kappa^2G(a)^2/x_0^4,\quad
 L\le\nu^{132},\quad\sum_{\beta_i<w}w_i\le\nu^8 ,\tag{2}
$$
则 321 的加权拒绝概率满足
$$
 \boxed{\quad F(\alpha)\le\alpha(1-\nu^6/2)<\alpha .\quad}\tag{3}
$$

**证明。** 检查 321 的每段排名，沿用 $\Delta=e^{-3x^2}=\nu^6$，$N(q)=\sum_iw_i\mathbf1_{\{p_i\le\alpha q\}}$。有 $x^2=x_0^2+2\log h$，$hx_0^2\ge x^2$，$\kappa\ge e^{-x^2}$，最后一式由 $x\ge a$ 的公式得到。

* $q\ge hG(a)$。该段若非空，将 321 第 2 节的公比换成 $\rho=1+\kappa/2$。于是 $p=\rho/h\le1-\kappa/2$，有 $p-1-\log p\ge\kappa^2/8$。用 (2) 得
$$
 H_1\ge\frac{\kappa^2 hG(a)}{8(D+L)}\ge\frac{h x_0^4}{8G(a)}\ge10x^2 .
$$
这里 $x_0\ge a>6$ 且 $G(a)<0.4$。几何求和的分母至少 $1-e^{-\kappa/2}\ge\kappa/4$，本段概率至多 $4e^{-10x^2}/\kappa\le4e^{-9x^2}\le\alpha\Delta/8$。

* 凸集外。取 $U=\sqrt{49x^2+2}$，$q_0=hG(U)$，用 [323 式 (2)](323-convex-mixing.md) 的 $K=K_U$。321 第 3 节只用 $x\ge a$、$\nu=w/(5h)$、$r\le7/18$ 及存在 $\beta_i\ge w$ 的行。因此 $e_x\Pr(E_x)\ge\Delta$，$\Pr(Y\notin K)\le\alpha(1-\Delta)$。
* 凸集内且 $q\le q_0$。321 第 4 节的邻居与小排名积分不需要 $h\ge4$，仍有上界 $2e\alpha e^{-4x^2}\le\alpha\Delta/8$。
* 凸集内且 $q_0\le q\le\min(1,hG(a))$。321 第 5 节中只需修改 $q_0$ 的下界。由 $h\ge1$ 及 $x\ge6$，
$$
 q_0\ge(0.10/x)e^{-24.5x^2-1}\ge e^{-25x^2}.
$$
$\epsilon=e_U/h\ge e^{-20x^2}$ 不变，因 $h\le e^{x^2/2}/5$。所以本段概率仍至多 $4e^{-5x^2}\le\alpha\Delta/8$。

相加得到 (3)。该结论只使用 [310](../310-312/310-restricted-ranks.md) 的排名控制、[319](319-thin-noise.md) 至 321、323 的推导及其中的前置引理。

## 3　从 5% 到 99% 的同一个有限例子

取第 1 节的单纯形结构，这里改用固定参数
$$
 g=10^{180},\quad m=2(100g)^{132}=2\times10^{24024},\quad
 b=0.9,\quad w=1/g,\quad\kappa=0.01 .
$$
由 [322 第 1 节](322-near-copies.md)，$\beta_i=w$，$D=0.81/(g-1)$，$L=2/m$。直接核算得 $19<a<20$，$28<x_0<29$，
$$
 D+L<10^{-179}<10^{-174}<\kappa^2 G(a)^2/x_0^4 .
$$
对所有 $0.05\le\alpha\le0.99$，$L\le(\alpha/(5g))^{132}$，故同一个模型满足 (3)。这一例子只需要第 2 节。[常数程序](../checks/certify_close_times.py)用整数和区间算术核对参数，见[记录](../results/close-times-checks.txt)。它没有生成这么大的矩阵。

## 4　主例的证明

现在假定所有 $\beta_i\ge w$，把 (2) 中的 $L\le\nu^{132}$ 换成 $L\le(w^3/5)^{132}$。则对所有充分小的 $w$，第 2 节覆盖 $w^2\le\alpha\le1-\kappa$。剩余 $0<\alpha<w^2$ 应用 [322 第 2 节](322-near-copies.md) 的小水平估计。该段只需要 $\sigma a>4$、$a\le x_0$、$x_0^2\le2\log20+\log(1/\alpha)$ 及每行的邻居和残差约束。此处 $x_0^2=2\log(5/w)$ 满足这一上界。小水平这一步依赖 [206](../182-216/206-row-scales.md)，起点未知。

回到第 1 节，代入 $w=1/g,\ \kappa=(\log g)^{-s},\ \delta=c\log\log g/\log g$。有
$$
 a^2=\left(\frac{8(1+2s)}{3c}+o(1)\right)\log g,\qquad
 \frac{\kappa^2G(a)^2}{x_0^4}=g^{-8(1+2s)/(3c)+o(1)} .
$$
由 $8(1+2s)/(3c)<1$，$x_0^2=2\log(5g)$，$D+L=O(1/g)$，$L=(w^3/5)^{132}$，所有条件最终成立，得到 (1)。因此任取一个固定的 $0<\alpha<1$，这一族中充分大的系统都覆盖它。这里没有把“充分大”移到“所有水平”之前。

若把 $\delta$ 固定为 $0.1$，也可以取 $\kappa=g^{-1/60}$。此时 $a^2=(8/9)\log g+O(1)$，谱上界为 $g^{-8/9-1/30+o(1)}$，指数 $8/9+1/30<1$。同样的 $m=2(5g^3)^{132}$ 即可覆盖 $0<\alpha\le1-g^{-1/60}$。

[局部实代数核验](../close-times.smt2)及[记录](../results/close-times-algebra.txt)中的第 15 至 22 项核对 323、324 的代数关系。条件极大不等式、凸集比较与小水平证明仍需独立复核。
