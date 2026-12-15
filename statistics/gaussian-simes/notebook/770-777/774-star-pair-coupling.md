# 774　当新增项接近复制时，与只保留一条相关的表比较

2026-12-15。解析证明草稿，待独立复核。沿用 [753](../744-761/753-nearly-duplicate.md)，令
$$
 X=X_j,\quad Y=rX+\sigma Z,\quad 0<\sigma=\sqrt{1-r^2}\le10^{-6},\quad
 r>0,\qquad t=t_j,\quad b=s+t,\quad D_s=\sigma z_s,\quad D=\sigma z_b.
$$
$X$ 与其余旧表和 $Z$ 独立。$Z$ 是其余旧项和独立噪声的标准化线性组合。$F_j$ 表示仅保留相关 $r$ 的原质量表的拒绝概率。以下 $a=1/64$。假定总水平 $\alpha$ 充分小，所有旧项质量至多 $s^{1-a}$。

## 1　对两张表的直接比较

用除 $j$ 外的旧项定义 $A',U=Q'_t,V=Q'_s,W=Q'_b$。有
$$
 \boxed{\quad |F-F_j|\le C b s^{1/8} .\quad} \tag{1}
$$
用 [773](773-coupled-residual.md) 的第一种测度 $\nu$，其中 $h=b$，$M=s^{3/4}$。给定 $S_b$ 和内部数据，$U,V,W$ 都已确定。令 $Z'$ 为该篇的耦合变量，它在此条件下仍为标准正态。再取 $X$ 独立于这些变量。记
$$
 B(z)=\Pr_X\{U<p\le W,\ |rX+\sigma z|\ge z_W\}
       +\Pr_X\{p>W,\ |rX+\sigma z|\ge z_V\},
 \qquad p=G(|X|).
$$
由 [749 式 (3)](../744-761/749-single-pair.md)，用原测度到 $\nu$ 的密度变换，
$$
 F-F_j=b\mathbb E_\nu[(B(Z)-B(Z'))/W].
$$
核心在于只需 $Z'$ 与三个门槛独立，$Z'$ 可以与其余数据有关。

移动 $z$ 时，$X$ 的过线端点是 $(\pm z_v-\sigma z)/r$，其中 $v=V,W$。沿线段积分，保留 $X$ 的额外区间限制只会降低对称差的上界。对 $z,z'$ 绝对值至多 $100 z_s$，有
$$
 |B(z)-B(z')|
 \le C W D_s \exp(200\sigma z_s^2)|z-z'| .
$$
因为 $z_v\le z_s$，$\phi(z_v)\le C W z_s$，且端点正态密度与 $\phi(z_v)$ 的比至多 $\exp(2D_s |z|)$。由 $z_s^2\le2\log(1/s)$ 及 $\sigma\le10^{-6}$，有 $D_s\exp(200\sigma z_s^2)\le C s^{-1/48}$。代入 773 式 (1) 得该部分贡献至多 $Cb s^{1/6-1/48}$。例外部分由 $W\ge b$ 和同篇尾界至多为 $Cs^8$。故得 (1)。

## 2　当旧项质量不低于 $s^{1+a}$

若 $t\ge s^{1+a}$，则 $F<\alpha$。令 $q=\min(t,s)/b\ge s^a/2$。当 $D\le c_0 q$，用 753 式 (1)。以下设 $D>c_0 q$。

只保留相关 $r$，用 [758 第 2 节](../744-761/758-star-logarithms.md) 直接消去其余独立项，得到这两项的新质量 $t'\ge t,\ s'\ge s$。由 [770 式 (3)](770-root-moments.md)，同时有 $t'\le2t,\ s'\le2s$ 的概率至少 $1-2\alpha/(1-\alpha)$。在这部分，$b'=t'+s'\in[b,2b]$，$D'=\sigma z_{b'}\in[D/2,D]$。其余部分二元余量非负，且消去公式的权重至少为 $1-\alpha$。用 [754 式 (2)](../744-761/754-star-range.md)，
$$
 \alpha-F_j\ge c \min(t,s,bD)e^{-2D^2}
         \ge c' b s^{a+4\sigma^2} .
$$
因 $a+4\sigma^2<1/8$，这个下界足以吸收 (1)。本篇未要求 $s$ 与总水平之间有幂次下界。
