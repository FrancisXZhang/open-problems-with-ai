# 1066　把单行估计推广到整个显著性水平区间

2026-12-15。解析证明草稿，待独立复核。使用 [1063](1063-first-level.md) 至 [1065](1065-entry-prices.md) 的设定。固定 $0<c<1$，只要求第 $i$ 行满足 $|\rho_{ij}|=r_j\ge c$。仍写
$$
 \sigma=\sqrt{1-c^2},\quad \eta=\sqrt{(1-c)/(1+c)},\quad v=c/\sigma,
 \quad W_*=\sum_jw_j\frac{\sqrt{1-r_j^2}}{\sigma}\in[0,1].
$$
取三个数 $0<a_0<U<B$ 和 $\mu>0,\ 0<L\le\lambda(a_0)$。假定
$$
  U^2(1-\eta^2)\ge a_0\lambda(a_0),\qquad
          a_0^2/\eta^2\ge\eta^2B^2+1 . \tag{1}
$$
令 $s=a/a_0\ge1$，$\kappa=\eta^2 B^2/2$。$K$ 见 [1064](1064-entry-spread.md)，$J$ 见 [1065 第 3 节](1065-entry-prices.md)。再定义
$$
 \begin{aligned}
 R(u)&=\left[\bar\Phi(\eta u)-G(u)/G(a_0)\right]_+,\\
 T_*&=\frac{K}{2\phi(0)}\int_U^B I(R(u))\,du,\qquad
 E=\frac{\phi(a_0)}{2c a_0 v}e^{-c a_0^2/(1-c)} .
 \end{aligned} \tag{2}
$$
以下证明，这一组有限参数给出
$$
    \boxed{\quad 1-H_i\ge
       (\min(J,T_*)-E)\ s^{-2}e^{-\kappa(s^2-1)}\,W_* .\quad} \tag{3}
$$
这里 $H_i$ 是 1063 的归一化实际份额。

## 1　中位数大时的下界

设 $b\ge sB$。对 $U\le u\le B$，先证明
$$
 \frac{G(su)}{G(sa_0)}\bigg/\bar\Phi(\eta su)
        \le\frac{G(u)}{G(a_0)}\bigg/\bar\Phi(\eta u) . \tag{4}
$$
为此用 $x(\lambda(x)-x)$ 在 $x>0$ 上递增。它是标准正态 $Z$ 在 $Z>x$ 条件下 $x(Z-x)$ 的均值。该变量在 $y>0$ 的密度正比于 $e^{-y-y^2/(2x^2)}$，$x$ 上升时密度比随 $y$ 递增，均值随之上升。亦可直接求导，得到 $y$ 与 $y^2$ 的协方差除以 $x^3$，符号为正。于是
$$
 u\lambda(su)-\eta u\lambda(\eta su)
       \ge s(1-\eta^2)u^2
       \ge s a_0\lambda(a_0)\ge a_0\lambda(sa_0).
$$
最后一步用 $\lambda(x)/x$ 递减。这就说明 (4) 左侧对 $s$ 的对数导数非正。

由风险率上界 $\lambda(y)\le y+1/y$，
$$
           \frac{\bar\Phi(\eta su)}{\bar\Phi(\eta u)}
           \ge s^{-1}e^{-\kappa(s^2-1)} =: d .
$$
因此 [1064 式 (4)](1064-entry-spread.md) 和 (4) 给出 $L(su)\ge d R(u)$。在 $su<b$ 时 $L(su)\le1/2$。$I$ 在 $[0,1/2]$ 上不减，且 $I(dR)\ge d I(R)$。代入 1064 式 (3) 的第二个积分，下端只取 $sU$、上端取 $sB$，得
$$
             D\ge T_* e^{-\kappa(s^2-1)} . \tag{5}
$$
端点上的原子不影响积分。若 $b\le sB$，已由 1065 式 (4) 得到 $J$ 的界。因 $W_*\le1$，两支给出统一下界 $\min(J,T_*)s^{-2}e^{-\kappa(s^2-1)}W_*$。

## 2　反向过线

由 [1063 式 (6)](1063-first-level.md)，将 $1/r_j$ 增大到 $1/c$，把 $r_j/(1-r_j)$ 降到 $c/(1-c)$，保留每项的 $\sqrt{1-r_j^2}$，得到
$$
 \mathbb E C
 \le E s^{-1}\exp\left(-\frac{a_0^2}{2\eta^2}(s^2-1)\right)W_*
 \le E s^{-2}e^{-\kappa(s^2-1)}W_*.
$$
第二步用 (1) 与 $\log s\le(s^2-1)/2$。由 1063 式 (1) 完成 (3)。

式 (3) 对每个固定行分别成立。没有使用不同的行能够同时调号为正，也没有限制其他行的相关下限。若只在部分行满足较大的相关下限，则这里只得到这些行的份额结果，不能自动对整个系统求和。

## 3　为什么两种中位数估计都要保留

式 (5) 用第一道已经积累足够正向质量的门槛控制余量。在 $b$ 不大时，积分区间可能为空。1065 的逐项估计可以补上这段。反过来，若在 1065 中将 $B$ 取得很大，正态密度的下界会变小，比较可能失效。分界 $B$ 只用于得到正的充分条件。它与实际矩阵的维度、秩、最小权重无关。
