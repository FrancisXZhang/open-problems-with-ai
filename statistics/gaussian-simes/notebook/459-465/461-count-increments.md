# 461　从相邻计数的差控制一整段的最大偏差

2026-12-14。解析证明草稿，待独立复核。沿用 [460](460-simultaneous-cutoffs.md) 的记号。这里先对确定性子集 $I$ 给出一个有限样本界，不需要预先选择截止时间。

## 1　结论

设 $a\ge1$，$0<d\le1$。存在绝对常数 $C$ 使
$$
 \boxed{\quad
 \Pr\left(\sup_{0\le t\le a}|H_I(t)-\beta_I|>4d\right)
 \le C d^{-4}\sum_{i,j\in I} w_iw_j (a r_{ij})^2 e^{3a r_{ij}} .
 \quad}\tag{1}
$$
对弱相关对，关键是把时间增量的平方提出来。对接近完全相关的项只用粗界。

## 2　双侧正态尾概率的混合导数

设 $X,Y$ 为相关系数 $0\le r\le1/2$ 的两个标准正态。令 $W_X=T(|X|)$，$W_Y=T(|Y|)$，$T(x)=-\log(2\bar\Phi(x))$。记
$$
 L_r(t,u)=e^{t+u}\Pr(W_X\ge t,W_Y\ge u),\qquad t,u\ge0 .
$$
写 $x=z(t)$，$y=z(u)$，$p=r^2/(1-r^2)$，$q=r/(1-r^2)$。将四个象限的联合密度相加，再除以两个边际密度，得到
$$
 c_r(t,u)=\frac{e^{-p(x^2+y^2)/2}\cosh(qxy)}{\sqrt{1-r^2}},
 \qquad
 L_r(t,u)=\int_0^\infty\!\!\int_0^\infty e^{-v-w}c_r(t+v,u+w)\,dv\,dw .
$$
后式使用指数边际。下面证明
$$
 |\partial_{tu}L_r(t,u)|\le C r^2 e^{(3/2)r(t+u)} .\tag{2}
$$

对 $c_r$ 先按 $x,y$ 各微分一次。除开公共因子 $e^{-p(x^2+y^2)/2}/\sqrt{1-r^2}$，结果为
$$
 (p^2+q^2)xy\cosh(qxy)+q\{1-p(x^2+y^2)\}\sinh(qxy).
$$
由于 $xz'(t)\le1,\ yz'(u)\le1$，$\sinh(v)\le v e^v$ 对 $v\ge0$ 成立，乘回 $z'(t)z'(u)$ 得
$$
 |\partial_{tu} c_r(t,u)|
 \le C r^2(1+r^2(x^2+y^2))e^{qxy}.
$$
利用 $x^2\le2t,\ y^2\le2u$ 及 $q\le4r/3$，右边至多为 $C r^2 e^{(3/2)r(t+u)}$。这里 $z$ 的两个界分别来自 $T'(x)\ge x$ 和从零积分这一不等式。因为 $3r/2\le3/4$，与两个指数密度卷积后只损失绝对常数。严格地说，可先在有限矩形上对混合差用微积分基本定理，再由上述可积界交换积分。以下仅需这个矩形积分版本的 (2)。

## 3　增量与有限网格

写 $A_i(t)=e^t\mathbf1_{\{W_i\ge t\}}$。对 $0\le u<t\le a$，$\mathbb E[A_i(t)-A_i(u)]=0$。不论相关符号如何，若 $r_{ij}\le1/2$，则
$$
 \left|\mathbb E[(A_i(t)-A_i(u))(A_j(t)-A_j(u))]\right|
 \le C (t-u)^2 r_{ij}^2 e^{3a r_{ij}},
$$
因为左侧是 $L_{r_{ij}}$ 在 $[u,t]^2$ 上的混合差的绝对值。若 $r_{ij}>1/2$，由 $\mathbb E A_i(t)^2=e^t$ 及柯西不等式，左侧至多 $4e^a\le16 r_{ij}^2 e^{3a r_{ij}}$。包括 $i=j$。

用 $N=\lceil a/d\rceil$ 个等长小段，端点 $t_k=ka/N$。令
$$
 B=\sum_{i,j\in I}w_iw_j r_{ij}^2 e^{3a r_{ij}} .
$$
每个增量 $H_I(t_k)-H_I(t_{k-1})$ 的二阶矩至多 $CB$。由 $H_I(0)=\beta_I$ 及三角不等式，
$$
 \left\|\max_k|H_I(t_k)-\beta_I|\right\|_2
 \le \sum_{k=1}^N\|H_I(t_k)-H_I(t_{k-1})\|_2
 \le C a\sqrt B/d .
$$
当网格上偏差至多 $d$ 时，段内有 $e^{-d}H_I(t_k)\le H_I(t)\le e^d H_I(t_{k-1})$。上界偏差至多 $(e^d-1)+d e^d$。若 $d\le1/2$ 则小于 $4d$。为覆盖整个 $0<d\le1$，统一改用步长上限和网格容差 $d/2$，只改变绝对常数。对网格最大值用二阶矩不等式得到 (1)。
