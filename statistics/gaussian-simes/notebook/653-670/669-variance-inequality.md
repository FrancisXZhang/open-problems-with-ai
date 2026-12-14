# 669　极小模型必须满足的加权平方差不等式

2026-12-14。条件定理，解析证明草稿待独立复核。假设有严格反例，选择 [650](../650-652/650-one-point-increment.md) 的全局斜率最小元。考虑 [665 第 2 节](665-signed-directions.md) 的实有界权重函数 $g$，满足 $\int g\,d\mu=0$。写
$$
 F(t)=\int g(x)R_x(t)\,d\mu(x),\qquad
 f(t)=F(t)/t,\quad 0<t\le1.
$$
$R_x(t)$ 是给定公共正态后该方向的双侧条件分布函数。$F(1)=0$，几乎必然在 1 无跳跃，且 $|dF|\le\|g\|_\infty\nu$。

## 1　必要条件

对所有上述 $g$ 都有
$$
 \boxed{\begin{aligned}
 &\mathbb E\int_{0<t<r<1}tr\, K^{(2)}_\nu(t,r)
             (f(t)-f(r))^2\,dt\,dr\\
 &\hspace{12mm}\le
 \mathbb E\int_0^1 t f(t)^2\,(\partial_c+1/c)K_\nu(t)\,dt .
 \end{aligned}} \tag{1}
$$
两项分别有限，两个核均由 [668 式 (1)](668-three-intervals.md) 的确定时间段定义。若 $F$ 有正概率不恒为零，则左侧严格为正，右侧也必须严格为正。对任意一对这样的权重函数，可通过全部实线性组合对 (1) 作极化，得到相应的半正定矩阵约束。

先逐样本用 [667 式 (1)](667-square-difference.md)。其增长条件几乎必然成立，见该篇第 4 节。用 [665 式 (2)](665-signed-directions.md) 和 [668](668-three-intervals.md) 后，只须证明右侧绝对可积。严格性来自 [668 第 3 节](668-three-intervals.md)。

## 2　为何可以把两项分开平均

记 $B=\sup_{0<t\le1}R(t)/\sqrt t$，$R(t)=A\nu([0,t])$。对固定数据，在 [666 式 (2)](666-uniform-calibration.md) 的 $S$ 表达中，将权重 $k_c(y-s)(H+1/c-c/(y-s))$ 放大至绝对值上界 $C_{A,c}$，由 [654 第 1 节](654-conditional-boundary.md) 的负矩界得到
$$
 \int_p^1 |(\partial_c+1/c)K_\nu(t)|\,dt
 \le C_{A,c}\,e^{-3B^2/8}/\sqrt p,\quad p>0 .
$$
对任意 $u=1,1/2,\ldots$，在 $(u/2,u]$ 上，$t f(t)^2\le 2\|g\|_\infty^2 R(u)^2/(A^2 u)$。相乘得
$$
 \begin{aligned}
 \int_{u/2}^u t f(t)^2 |(\partial_c+1/c)K_\nu(t)|\,dt
 &\le C\,e^{-3B^2/8} R(u)^2/u^{3/2}\\
 &\le C'\,e^{-B^2/4} R(u)/u .
 \end{aligned}
$$
最后一步用 $R(u)\le B\sqrt u$。按 $u$ 求和，$\sum_{u\ge p}1/u\le 2/p$，而
$\mathbb E\int e^{-B^2/4}p^{-1}d\nu(p)<\infty$ 已由 [664 第 1 节之前](664-distributed-variation.md) 的共同相关下界论证得到。右侧因此绝对可积。左侧是右侧减去已知可积的 $2\mathcal A_\nu(F,F)$，故也可积。

## 3　一个可直接检查的弱化条件

给定数据，$s<y$ 时 $y-s\le1-t_s$，因为 $s=t_s-V(t_s)$。从 [666 式 (2)](666-uniform-calibration.md) 的有符号密度或 [645 第 3 节](../636-649/645-split-density.md) 的右段可得，几乎处处
$$
 (\partial_c+1/c)K_\nu(t)
 \le \left(H+\frac1c-\frac{c}{1-t}\right)K_\nu(t).
$$
所以若扰动以正概率改变分布，必有
$$
 c\,\mathbb E\int_0^1 \frac{t f(t)^2}{1-t} K_\nu(t)\,dt
 <
 (H+1/c)\,\mathbb E\int_0^1 t f(t)^2 K_\nu(t)\,dt .
$$
两积分的可积性与第 2 节相同，因 $k_c(z)$ 和 $k_c(z)/z$ 有界。这迫使非零变化在 $t<1-c/(H+1/c)$ 也有正贡献。这里的结论由最小性推出，尚未证明能在每个候选模型中找到违反 (1) 的合法 $g$。
