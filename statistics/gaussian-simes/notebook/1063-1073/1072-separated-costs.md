# 1072　小相关接近零时分开比较两侧尾部

2026-12-15。计算机辅助证明草稿，待独立复核。完成 [1071](1071-separated-rows.md)。以下仍固定 $i$，令 $O_i$ 非空，采用该行的 $(d,\epsilon)$，并记
$$
    T=6.70,\quad z_0=2.242,\quad l=4.8,\quad
    T_s=T+l(s-1),\qquad z_s=z_0+a_0(s-1).
$$
先将 [1063](1063-first-level.md) 的实际提前入选积分 $C$ 截断到 $x\le T_s$。在截断部分，每道门槛只取首次出现的位置，使用 [1070 第 1 节](1070-exception-costs.md) 的论证。这里用于抬高全部保留成员的速度是 $c$。反向保留项的费用已在上篇计入。

## 1　截断部分的额外标签

对 $j\in O_i$，若有 $x$ 满足 $a\le x\le T_s$ 且 $|r_{ij}x+V_j|\ge y$，则 $V_j\ge y-dT_s$ 或 $-V_j\ge y$。因此可把 1070 式 (1) 中的 $D_j'$ 取为
$$
        \min(T_s,\max(V_j+dT_s,-V_j)).
$$
对 $a\le y\le T_s$ 有 $y>dT_s$，且 $\operatorname{Var}V_j\le1$。分别估计两侧，得到
$$
 \frac{\Pr(D_j'\ge y)}{G(y)}
    \le\frac{\bar\Phi(y-dT_s)+\bar\Phi(y)}{G(y)}
    \le\frac{1+\exp(d(T_s^2+1))}{2}.
$$
最后一步用 $\lambda(T_s)\le T_s+1/T_s$。将此比值对 [1063 第 2 节](1063-first-level.md) 中的分层公式积分，连同原子，所需扣除至多为
$$
    \frac{\epsilon\,G(a)}{2c}
       \left(1+\log\frac{G(a)}{G(T_s)}\right)
       \left(1+e^{d(T_s^2+1)}\right). \tag{1}
$$

令 $p_*=a_0^2/2-\kappa$。由 [1066 第 1 节](1066-entry-range.md) 的条件均值表示，$x(\lambda(x)-x)$ 递增，在 $a_0$ 处大于 $0.74$。故
$$
   G(a)\le G(a_0)s^{-0.74} e^{-a_0^2 t/2}.
$$
又 $T_s^2\le T^2+Tl\,t$，因为差为 $l(T-l)(s-1)^2$。$T_s/a\le T/a_0$，对 $\lambda(x)\le x+1/x$ 积分得
$$
  1+\log(G(a)/G(T_s))\le V+Yt,\qquad
 V=1+(T^2-a_0^2)/2+\log(T/a_0),\quad Y=(Tl-a_0^2)/2.
$$
用 $s^{2-0.74}=(1+t)^{0.63}\le1+0.63t$。于是定义
$$
  M(d)=\frac{G(a_0)}{c}e^{d(T^2+1)}
     \max_{t\ge0}(V+Yt)(1+0.63t)\exp(-(p_*-dTl)t) .
$$
式 (1) 的上界可写为
$$
        \frac{\epsilon}{2}\left(M(0)+M(d)\right)s^{-2}e^{-\kappa t}. \tag{2}
$$
这里对指数为零的一侧用 $M(0)$。所有参数下 $p_*-dTl>0$。最大值可直接求出。对乘积取对数导数，其值严格递减到负数，故若起点处非正就取起点，否则取导数为零的唯一正根。清除分母后为二次方程。

## 2　截断外的尾部

因 $G(z_0)<G(a_0)/2$ 且 $z_s-a=z_0-a_0>0$，由 $\lambda$ 递增，$G(z_s)<\alpha/2$。故按 1070 第 2 节，以 $T_s,z_s$ 代替其中的 $sT,sz_0$。记
$$
           R=(cT-z_0)/\sigma,\quad r=(cl-a_0)/\sigma,\quad
           R_s=R+r(s-1) .
$$
其中 $R>r>0$。对 $x=T_s+y,\ y\ge0$ 有 $\Pr(X>x)\le\bar\Phi(R_s+vy)/0.49$。因此截断外的总扣除至多
$$
      \frac{\phi(R_s)}{0.49 R_s^2v}\left(T_s+1/T_s+1/(R_sv)\right).
$$
因 $R_s\ge R\,s^{r/R}$（加权算术平均不小于几何平均），$R_s^2-R^2\ge r^2t$，$T\le T_s\le sT$，上式至多
$$
 \frac{\phi(R)}{0.49 R^2v}\left(T+1/T+1/(Rv)\right)
                   s^{1-2r/R}e^{-r^2t/2}
              \le 0.00143\,s^{-2}e^{-\kappa t}. \tag{3}
$$
最后一步用 $r^2>3-2r/R+2\kappa$ 和 $\log s\le t/2$。

## 3　比较与核验

由 1071 的 $W(d)$ 下界和本篇式 (2)、(3)，只需检查
$$
    (0.01935-0.000005)\,W(d)-0.00143-
                  \frac{\epsilon}{2}(M(0)+M(d))>0 .
$$
[程序](../checks/check_row_gaps.py)以 152 位二进制精度核验七组参数，均严格大于 $0.00001$。对 1071 的两个正向积分按 [1067 第 3 节](1067-first-level-table.md) 的方法估计，使用 $(800,600)$ 和 $(1121,803)$ 两组网格，第一数也是大中位数积分的段数。其他常数及 $M$ 的正根用 Arb 逐式求值。[日志](../results/row-gaps-checks.txt)末栏将上述差值的下界乘一百万向下取整，仅为归一化余量中系数的界。

于是 $O_i$ 非空的行均有 $1-H_i\ge0.00001\,s^{-2}e^{-\kappa t}$。空的行由 1071 第 2 节得 $1-H_i\ge0$，除非该行每条相关绝对值均为 1，否则严格。乘回 $\alpha w_i$ 并对各行求和，得到 1071 的结论。没有对特定的 100 维矩阵作概率模拟。
