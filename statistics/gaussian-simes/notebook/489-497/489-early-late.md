# 489　把普通门槛与极小 p 值处的误报合在一起

2026-12-14。解析证明草稿，待独立复核。接 [478](../478-488/478-late-crossings.md) 至 [486](../478-488/486-late-proof.md)。本组不要求平均平方相关趋零。一般有限双侧高斯 Simes 猜想仍未解决。

## 1　两个直接使用相关矩阵的结果

令 $R=(R_{ij})$ 为任意有限半正定相关矩阵，$Z\sim N(0,R)$。取正权重 $w_i$ 合计为 1。记 $G(x)=2\bar\Phi(x)$，$p_i=G(|Z_i|)$，
$$
 F(\alpha)=\Pr\left\{\exists\,\varnothing\ne I:
  \max_{i\in I} p_i\le\alpha\sum_{i\in I}w_i\right\},\qquad
 v=\sum_{i,j} w_iw_j R_{ij}^2 .
$$
等权时为原 Simes 事件。以下的有序对和均含对角，矩阵可奇异。结论沿任意系统序列理解。

**结果 A。** 定义
$$
 J_\theta(R)=\sum_{i,j}w_iw_j\big(|R_{ij}|-\theta\big)_+ .
$$
以下两组常数都适用，
$$
 (\theta,\alpha_+)=(0.60,0.05),\quad (0.50,0.25).
$$
若 $J_\theta(R)\to0$，则
$$
 \boxed{\qquad
 \sup_{0<\alpha\le\alpha_+}
 \left(\frac{F(\alpha)}{\alpha}-1\right)_+\to0 .
 \qquad}\tag{1}
$$
若另外 $v$ 有固定正下界，则对每个 $0<\alpha_-\le\alpha_+$，存在 $c>0$，使充分靠后时整个 $[\alpha_-,\alpha_+]$ 上都有 $F(\alpha)\le(1-c)\alpha$。见 [495](495-average-condition.md)。允许一部分检验近乎独立，另一部分保持强相关。

**结果 B。** 选任意两条单位方向 $e_1,e_2$，每项任选 $x_i=b_i e_{g_i}$，其中 $-1\le b_i\le1,\ g_i\in\{1,2\}$。方向、分组和系数均可随系统变化。若
$$
 \mathcal E=\sum_{i,j}w_i w_j
       \big(R_{ij}-\langle x_i,x_j\rangle\big)^2\to0 ,
$$
则
$$
 \boxed{\qquad
 \sup_{0<\alpha<1}\left(\frac{F(\alpha)}{\alpha}-1\right)_+\to0 .
 \qquad}\tag{2}
$$
这里允许 $|b_i|=1$ 的重复项。若有固定正比例的权重满足 $\delta\le |b_i|\le1-\delta$，其中 $0<\delta<1/2$ 固定，则在 $(0,1)$ 内任一固定闭区间也有严格余量。仅用两个方向拟合相关矩阵，不要求联合分布本身具有独立残差分解。还有一类只用 $0,\pm1$ 作系数的严格结论。见 [494](494-two-line-fit.md)。

## 2　证明中的衔接

[490](490-spectral-limit.md) 把普通门槛上的检验表示为单位球中一个测度 $\mu$ 给出的条件正态尾概率平均。$\mu$ 在原点的质量 $\beta$ 在各个固定门槛上都贡献常数 $\beta$。这一部分在越来越小的 p 值上仍可能产生额外误报。

[491](491-convex-replacement.md) 证明，在估计这种额外拒绝时可以保留早期检验的结果，并将较晚的检验换成一个随机的中心对称凸继续区域。对任意预先给定的中心对称凸集，这一步最多使用对应于 $\beta$ 的概率份额。没有假设两部分独立。

[492](492-limit-rule.md) 给出两个合并办法。第一个用于仅在两条直线上的 $\mu$，见 [493](493-two-lines.md)。第二个用于支持在半径严格小于 1 的球内的某些 $\mu$，见 [495](495-average-condition.md)。[496](496-mixed-examples.md) 给出具体例子与适用范围。

[497](497-fixed-noise.md) 证明，在每个给定的显著性水平，原问题的最坏误报率等于一类带独立噪声的重复系统的极限误报率的上确界。有界秩时，去掉噪声的误差可同时控制任意多的原检验和任意复制次数。第 489 至 496 篇只控制这些系统的一部分。

两个主结果均未确定实用的起始规模。即使 (1) 或 (2) 成立，只知道超额趋零仍不能推出每个有限系统都满足猜想。
