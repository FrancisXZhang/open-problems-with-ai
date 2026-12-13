# 347　把截掉的排名逐对加回

2026-12-13。局部解析草稿，待独立复核。下面先证明单对下界，然后完成 [345](345-large-ranks.md)、[346](346-four-labels.md) 的拼接。后两篇的假设只在第 3 节使用。

## 1　单对的实际增量

固定 $0<a<1$，设 $0<\alpha\le a,\ t=\alpha/m,\ L=\log(1/t)$。沿用 [341](341-support-variation.md) 的接受指示 $f,f_J$，写 $D_{ij}=D_{\{i,j\}}$，$r_{ij}=|\rho_{ij}|$ 对 $i\ne j$，对角按零计。存在 $\gamma_a>0$，对充分大的 $m$ 和任一 $r_{ij}\le1/100$ 有
$$
 D_{ij}(f)\ge\gamma_a t^2 L r_{ij}^2 .\tag{1}
$$
这里 $D_{ij}(f)$ 等于只保留这一对相关时的接受概率减去 $1-\alpha$。给出一个直接估计，省去在 $Lr_{ij}$ 较大时对这一对做泰勒近似的误差。

用 [105 第 2 节](../101-141/105-independent-pair.md) 的 $U,W$，即把一个或两个预留位置设为必过线、其余 $m-2$ 项独立均匀时的最大成功质量，未使用的预留位置设为永不过线。$t\le U<W\le\alpha$。记 $G=2\bar\Phi,\ z_u=G^{-1}(u),\ r=r_{ij},\ \sigma=\sqrt{1-r^2}$ 及
$$
 H_w(x)=\Pr(|rx+\sigma N|\ge z_w),\qquad N\sim N(0,1).
$$
由 [107 式 (1)](../101-141/107-spectrum-audit.md) 将第一项 p 值在 $[0,U]$ 和 $[0,W]$ 上分别均匀积分，
$$
 D_{ij}(f)=2t\,\mathbb E\int_0^1
 \big[H_W(z_{\ell U})-H_W(z_{\ell W})\big]\,d\ell .
$$
所有被积差非负，因为对 $x\ge0$，
$$
 H'_w(x)=\frac r\sigma\phi((z_w-rx)/\sigma)
 \left(1-\exp(-2 z_w r x/\sigma^2)\right)\ge0 .
$$

只取 $U=t,W=2t$，其概率为 $(1-\alpha)(1-2t)^{m-3}$，对 $0<\alpha\le a$ 有正常数下界，见 105 式 (2)。再取 $3/4\le\ell\le1$，令 $b=z_{2t}$。在 $z_{2\ell t}\le x\le z_{\ell t}$ 上，对充分大的 $L$ 有 $\sqrt L\le b\le x\le2\sqrt L$，由 Mills 界即可。区间长度至少 $(\log 2)/(3\sqrt L)$，因为 $-(\log G)'(x)\le x+1/x\le3\sqrt L$。由 $r(b^2+x^2)\le bx$，
$$
 \log\frac{\phi((b-rx)/\sigma)}{\phi(b)}
 =\frac{2brx-r^2(b^2+x^2)}{2(1-r^2)}\ge brx/2 .
$$
利用 $\phi(b)\ge bt$ 和 $e^{y/2}(1-e^{-2y})\ge y/4$ 对 $y\ge0$ 成立（在 $[0,1]$ 用凹性估计第二因子，在 $[1,\infty)$ 用 $e^{y/2}\ge y/2$），得 $H'_{2t}(x)\ge r^2 L^{3/2}t/4$。对 $x$ 和 $\ell$ 积分即得 (1)。

## 2　仅含一对时的截断误差

当 $r=r_{ij}\le1/100,\ X=Lr$ 时，
$$
 |D_{ij}(f-f_J)|\le C_a e^{-c_a J}t^2 X^2 e^{4X} .\tag{2}
$$
若 $X=0$，左侧为零。否则对 [341 第 2 节](341-support-variation.md) 取 $k=2,\ C_0=1$，复半径 $R_*=\max(1,1/(16X))$。尽管这里 $X$ 可随 $m$ 增长，仍有 $R_*r\le1/16$ 且 $R_* X\le X+1/16$。因此第 3 节不取差的密度界和第 4 节直接对 $l>J$ 的积分仍适用。原点消去两阶，带来 $R_*^{-2}\le(16X)^2$。这就证明 (2)，全程不需要该篇的梯度界。

## 3　很小的平均平方

现在设 $m^{-10}\le\alpha\le a,\ X_{ij}=Lr_{ij},\ v=m^{-2}\sum X_{ij}^2,\ Q(u)=m^{-2}\sum e^{u X_{ij}}$。按 345 选定 $A,B$，假设 $e^{-10L}\le v\le L^{-24},\ Q(B)\le2$。则
$$
 \boxed{\quad \alpha-F_R(\alpha)=\sum_{i<j}D_{ij}(f)
                 +o(\alpha^2 v/L).\quad} \tag{3}
$$
取 345 的 $P=\log(L/v),\ J=\lceil C_JP\rceil$，并增大 $C_J$ 至 $e^{-c_a J}\le e^{-3P}$。345 式 (3) 既适用于实际系统又适用于独立系统（沿用原始上界）。因此用 346 式 (1) 后只需把 $\sum D_{ij}(f_J)$ 换成 $\sum D_{ij}(f)$。直接把独立系统的尾概率乘 $\binom m2$ 可能过大。

由 (2) 和 345 式 (2)，
$$
 \sum_{i<j}|D_{ij}(f-f_J)|
 \le C_a\alpha^2 e^{-3P}(v^{1-1/32}+v^6)=o(\alpha^2 v/L).
$$
确实，在 $X\le\log(1/v)/(32A)$ 时用 $e^{4X}\le v^{-1/32}$ 并保留 $X^2$，其余位置用 $X^2e^{4X}\le C e^{A X}$。这证明 (3)。由 (1) 和 $S_2=\sum_{i<j}r_{ij}^2=m^2v/(2L^2)$，对充分大 $m$ 得
$$
 \alpha-F_R(\alpha)\ge(\gamma_a/2)t^2 L S_2 . \tag{4}
$$
(3) 中保留的是单对的全部贡献。在 $Lr_{ij}$ 较大时，不能凭 (3) 用单对的二次项代替它。
