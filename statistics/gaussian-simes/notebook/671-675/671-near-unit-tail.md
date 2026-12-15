# 671　靠近单位支撑方向时，极小 p 值的贡献比任何固定幂次都小

2026-12-15。解析证明草稿，待独立复核。固定任意高斯模型 $A,c>0$、$\mu$，以及一个单位向量 $u$。要求 $u$ 或 $-u$ 在 $\mu$ 的弱支撑上，不要求该点有原子。写
$$
 B=\sup_{0<t\le1}\frac{A\nu([0,t])}{\sqrt t},
 \quad \nu=\nu_\mu,\quad G=2\bar\Phi,\quad z_t=G^{-1}(t).
$$
$P_x$ 和 $R_x(t)=\Pr(P_x\le t\mid Y)$ 如 [634](../630-635/634-active-directions.md)。

## 1　加强相关尾界

给定 $M>0$ 和 $b>0$，存在包含 $u$ 的范数邻域及常数 $C<\infty$，使该邻域内的所有 $\|x\|\le1$ 和所有 $0<t\le1$ 满足
$$
 \boxed{\qquad
 \mathbb E[e^{-b B^2}R_x(t)]\le C t^M .
 \qquad} \tag{1}
$$
邻域和常数允许依赖 $M,b$ 和原模型。

证明。固定 $0<\theta<1$，取 $\theta'$ 在 $\theta$ 和 1 之间。由支撑条件，$\{w:|\langle u,w\rangle|>\theta'\}$ 的 $\mu$ 质量为某个 $\gamma>0$。若 $\|x-u\|<\theta'-\theta$，这些方向都满足 $|\langle x,w\rangle|\ge\theta$。

沿用 [655 第 1 节](../653-670/655-gaussian-boundary.md) 的条件正态论证。令 $v=G(\theta z_t/2)$。当 $|Z_x|\ge z_t$，上述每个 $Z_w$ 的条件均值绝对值至少为 $\theta z_t$，条件方差至多为 $1-\theta^2$。因此
$$
 \Pr\{P_x\le t,\ \nu([0,v])<\gamma/2\}
 \le 2t\exp\left[-\frac{\theta^2 z_t^2}{8(1-\theta^2)}\right].
$$
在其余部分 $e^{-bB^2}\le \exp[-b(A\gamma)^2/(4v)]$。由 $v\le\exp(-\theta^2 z_t^2/8)$，后一个上界至多为 $C_L e^{-L z_t^2}$，对每个有限 $L>0$ 都成立。取 $\theta$ 充分接近 1 使 $\theta^2/(8(1-\theta^2))\ge M$，再用 $t\ge C_0 e^{-z_t^2}$ 即得 (1)。这里先选择一个固定的正质量集合，不需要控制 $\gamma$ 随 $\theta\uparrow1$ 下降的速度。

## 2　局部积分中的极小时间

在 [666](../653-670/666-uniform-calibration.md) 的表示中记
$$
 d\Pi=\mathbf1_D\mathbf1_{\{0<s<y\}}\lambda(s) k_c(y-s)\,ds\,d\Pr ,
 \quad t=t_s,\quad z=y-s ,
$$
其中概率包含数据及辅助运动。$t_s$ 由 $m$ 的最后一个逆像定义，$z\le1-t$。对任意非负的给定数据和时间的函数 $a$，有
$\int a(Y,t_s)\,d\Pi=\mathbb E\int_0^1 a(Y,t)K_\nu(t)\,dt$。另有
$$
 \mathbb E\!\left[\mathbf1_D\int_{\{0<s<y:t_s\ge p\}}
     \lambda(s)(1+1/z) k_c(z)\,ds\ \middle|\ Y\right]
 \le C_{A,c}\,e^{-3B^2/8}/\sqrt p \qquad(0<p\le1) . \tag{2}
$$
这来自 [654 第 1 节](../653-670/654-conditional-boundary.md) 的负矩估计、$s\ge m(p)$ 和 $(1+1/z)k_c(z)$ 有界。

于是对每个 $N>0$，存在包含 $u$ 的范数邻域和 $C_N$，使其内所有试探项满足
$$
 \boxed{\quad \int_{\{t_s\le a\}}\frac{R_x(t_s)}{t_s}
        (1+1/z)\,d\Pi \le C_N a^N,\qquad 0<a\le1 . \quad} \tag{3}
$$
在 $r/2<t_s\le r$ 上用 (2) 和 $R_x(t_s)\le R_x(r)$，再选 (1) 的 $b=3/8$、$M>N+3/2$，得到至多 $C r^{M-3/2}$。取 $r=a,a/2,\ldots$ 求和即可。

此处任意高幂次估计依赖于方向趋近一个单位支撑点。对于与原表仅保持小量相关的任意试探项，没有得到同样结论。
