# 763　两条相关中有一个很小的旧项

2026-12-15。解析证明草稿，待独立复核。沿用 [762](762-star-noise.md)，固定 $0<\kappa<1/2$，要求 $\max_i|r_i|\le 1-\kappa$。常数可以依赖 $\kappa$，与 $d_0$ 无关。$k=2$，令 $h=t_1\le\min(s,t_2)$。

## 1　当小质量不导致过大偏移

存在充分小的固定 $\theta>0,\ \eta>0$，若
$$
 r_1^2\ell(h)\le\theta\ell(s),
$$
则 [762 式 (2)](762-star-noise.md) 在完整导数集时可改进为
$$
 \boxed{\quad
 M_J\le C d_0^{-10} b^\eta
 \left[\frac h s (b L_b)^2+h\ell(h)b L_b\right].
 \quad} \tag{1}
$$

取 $0<\lambda<\kappa/8$ 足够小，称 $p_1<h^{1+\lambda}$ 或 $p_2<b^{1+\lambda}$ 为例外。除此之外，
$$
 |x_1|\le z_{h^{1+\lambda}},\quad
 |x_2|\le z_{b^{1+\lambda}}\le(1+\kappa/4)z_b .
$$
第二式由分位数渐近 $z_p\sim\sqrt{2\log(1/p)}$ 和固定 $\lambda$ 得到。又
$|u_1 x_1|\le C\sqrt{\theta\ell(s)}\le\kappa z_b/4$，
因为 $\ell(s)\le(1+e)L_b$，可先取 $\theta$ 足够小。故 $|u\cdot x|\le(1-\kappa/2) z_b$。指标差分的支撑要求 $|y|\ge z_b$，从而 $|y-u\cdot x|\ge\kappa |y|/2$。将 762 式 (1) 的指数因子一分为二，一半仍能控制相同的全轴积分或区间长度，另一半贡献 $e^{-\kappa^2 z_b^2/32}\le C b^{\eta_1}$，其中 $\eta_1>0$ 只依赖 $\kappa$。

## 2　例外区域的宽度

对这一部分不使用 $y$ 的额外尾因子。按 [756 第 2 节](../744-761/756-pivotal-bands.md) 的带标签分类。每个 $p_i\le q$ 在 $P(x)$ 中的积分至多 $C q\ell(q)$。

* 若带标签为 $Y$，两项均可先用 $p_i\le b$。发生例外时至少有一项不超过 $b^{1+\lambda}$，于是节省 $b^\lambda$。
* 若 $p_1\le h$ 单独过线，两个积分原本使用上限 $h,b$，任一例外也至少节省 $b^\lambda$。
* 若带标签为 $X_2$，记成功集质量为 $v$。有 $p_2\in(v-h,v]$，$v\ge2h$，$p_1\le v$。当 $v\le 2b^{1+\lambda}$ 时，两项合计至多
$$
 C h\ell(v)\,v\ell(v)\le C h\ell(h)\, b^{1+\lambda} L_b .
$$
当 $v>2b^{1+\lambda}$ 时 $p_2> b^{1+\lambda}$，只能是第一项例外。其积分至多 $C h^{1+\lambda}\ell(h)$，第二项带宽贡献至多 $C h L_b$。合计也有上式的界。

令 $\eta\le\min(\eta_1,\lambda)$，即得 (1)。这里用的是每条相关分别远离复制。没有使用整个相关平方和与 1 之间的固定间隔。
