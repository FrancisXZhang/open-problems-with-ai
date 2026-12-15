# 837　保留其余变量，比较两项与合并后的拒绝率

2026-12-15。解析证明草稿，待独立复核。[833](../833-836/833-conditional-obstruction.md) 至 [835](../833-836/835-explicit-obstruction.md) 给出一个提醒，即使三元组整体在某些外部条件下取得过多份额，无条件不等式仍可能严格成立。本组笔记换一个比较对象，直接估计合并前后拒绝指示量之差，并在不利的外部配置上保留概率因子。

## 1　模型和两个合并

共有 $m\ge2$ 项，权重为正且和为 1。取 $0<\alpha<1$，每项质量 $t_i=\alpha w_i$，$G(x)=2\bar\Phi(x)$，$g=2\phi$，$z_p=G^{-1}(p)$。有非空子集 $S$ 使所有成员的双侧 p 值均不超过 $t(S)=\sum_{i\in S}t_i$ 就拒绝。用 $F$ 表示拒绝概率。

选出两项，允许调号后写成
$$
 Z_+=cU+sV,\qquad Z_-=cU-sV,\qquad
 0<s<1,\quad c=\sqrt{1-s^2}.
$$
这里 $U,V$ 是相互独立的标准正态。其余项组成向量 $B$，每项仍为标准正态，全部变量联合高斯，允许奇异阵。$U,V$ 均可与 $B$ 相关。对任意两条不同直线，调号使相关为 $\rho\ge0$ 后，取标准化的和与差即得上述表示，$s=\sqrt{(1-\rho)/2}$。

写
$$
 w=\min(w_+,w_-),\qquad p=t_++t_-,\qquad
 \lambda_\pm=t_\pm/p .
$$
把这对检验的总质量 $p$ 全部移到 $Z_+$ 或 $Z_-$，保留 $B$ 不变，所得拒绝概率记为 $F^+,F^-$。目标是给出
$$
 \boxed{\quad \mathcal D=\lambda_+ F^+ +\lambda_- F^- - F>0\quad} \tag{1}
$$
的条件。这里 $\mathcal D$ 不是 $\alpha-F$。若两个合并模型均满足各自的 Simes 不等式，(1) 才直接给出 $F<\alpha$。

## 2　给定其余检验

令 $\mathcal A$ 为只用 $B$ 按原质量不拒绝。对 $b>0$ 写
$$
 Q_b=b+\max\{t(S):S\subseteq B,\ \max_{j\in S}p_j\le b+t(S)\},
$$
空集可选。记 $W=Q_p$，$L_\pm=Q_{t_\pm}$。有 $L_\pm\le W-t_\mp$，$p\le W\le\alpha$。在 $\mathcal A$ 外，三个拒绝指示量均为 1。在 $\mathcal A$ 上，原检验拒绝恰当
$$
 p_+\le L_+\quad\text{或}\quad p_-\le L_-
 \quad\text{或}\quad \max(p_+,p_-)\le W .
$$
而两个合并版分别要求 $p_+\le W$、$p_-\le W$。这些都是按指定入选的两项成员后，允许其余项达到最大质量的直接结果。令 $D$ 为 (1) 中概率换成指示量的随机变量，$\mathcal D=\mathbb E D$。

因此 $D$ 在仅有一项达到 $W$ 时才可能非零。若只有正号项达到，则
$$
 D=\lambda_+-\mathbf1_{\{p_+\le L_+\}}
 \quad\text{在 }\mathcal A\text{ 上}.
$$
另一种情形对称。特别地，任一正贡献至少为 $w$，而负贡献需要两项绝对值相差至少
$$
 \min_{\pm}(z_{L_\pm}-z_W)
 \ge\frac{\alpha w}{g(z_\alpha)}
 \ge\frac{w}{2\sqrt A},\qquad A=1+\log(1/\alpha). \tag{2}
$$
第一步用 $g$ 在正半轴递减，第二步用 $\lambda(z)=g(z)/G(z)\le z+1$ 及 $z_\alpha\le\sqrt{2\log(1/\alpha)}$。前一界来自标准正态条件于 $X\ge z$ 的方差 $1+z\lambda(z)-\lambda(z)^2\ge0$，后一界由 $\lambda(z)\ge z$ 积分。

## 3　不利事件的两个条件

置
$$
 T=\frac{w}{4s\sqrt A},\qquad
 \delta=1-\alpha,\qquad H=\sqrt{\log\min(m,1/\delta)} .
$$
若 $D<0$，由 (2) 及两绝对值之差至多为 $2s|V|$，必有 $|V|\ge T$。同时全表至少有一项的 p 值大于 $\alpha$，否则全集成功，合并后也仍成功。对任一标准正态坐标 $Z_j$，
$$
 \Pr(|V|\ge T,\ |Z_j|<z_\alpha)\le G(T)\delta ,
$$
因为给定 $V=v$，正态落在中心区间的条件概率随 $|v|$ 不增。条件方差为零时同样成立。求和并与 $G(T)$ 取小，得到
$$
 \boxed{\qquad
 \mathbb E(-D)_+\le\Pr(D<0)\le
 \delta\exp\{H^2-w^2/(32s^2 A)\}.
 \qquad} \tag{3}
$$
其中 $x_+=\max(x,0)$。特别地，任意固定的 $\alpha<1$ 都可取 $H\le\sqrt{\log(1/\delta)}$ 而与表长无关。
