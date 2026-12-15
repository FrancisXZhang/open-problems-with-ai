# 754　把接近重合的范围接到二元余量上

2026-12-15。解析证明草稿，待独立复核。沿用 [749](749-single-pair.md)、[753](753-nearly-duplicate.md)，取一个最大系数 $r=r_j$，$\eta_0=(1-1/\sqrt2)^2/128$。仍有
$$
 t=t_j,\quad b=t+s,\quad q=\min(t,s)/b,\quad
 D=\sqrt{1-r^2}\,z_b .
$$

## 1　一个不要求其余质量可比的严格范围

存在绝对常数 $a_*>0$，对任意有限星形表有
$$
 \boxed{\begin{gathered}
 0<\alpha\le a_*,\qquad 1/2\le r<1,\qquad
 \min(1,t/s)e^{-2D^2}\ge\alpha^{\eta_0/2}
 \\[2pt]\Longrightarrow\quad
 \alpha-F\ \ge\ c\,\min(t,s,bD)e^{-2D^2}>0 .
 \end{gathered}} \tag{1}
$$
特别地，沿 $\alpha\to0$ 的序列，只要 $t/s$ 有固定正下界，$D^2=o(\log(1/\alpha))$，$0<r<1$，则最终严格。此时 $r\to1$，因为 $z_b^2\ge z_\alpha^2\sim 2\log(1/\alpha)$。若 $t/s$ 可以趋零，只要另有 $\log^+(s/t)=o(\log(1/\alpha))$，仍有相同结论。完全复制则为等号。

## 2　二元计算

对 $r\ge1/2$ 且 $r<1$，$z=z_b\ge4$，$\sigma=\sqrt{1-r^2}$，证明
$$
 s-B\ge c\, b\min(q,D)e^{-2D^2}, \tag{2}
$$
其中 $B$ 是 749 定义的二元新增概率。由该篇式 (2)，只取 $u=\max(t,s)=b(1-q)$ 对应的非负贡献可得
$$
 s-B\ge u\int_0^1 [H(z_{vu})-H(z_{vb})]\,dv,\qquad
 H(x)=\Pr(|r x+\sigma N|\ge z),
$$
$N$ 为标准正态。这是把 $C_2(u,b)-(u/b)C_2(b,b)$ 按条件 p 值积分。

取 $1-\min(1,D)/4\le v\le1$。由风险率上下界，
$$
 0\le z_{vb}-z\le C\min(1,D)/z,\qquad
 z_{vu}-z_{vb}\ge c_2 q/z .
$$
对第二式，$vu\ge3b/8$ 给 $z_{vu}\le z+\log(8/3)/z$，故在该区间风险率至多为 $Cz$，对数尾比为 $-\log(1-q)\ge q$。在 $z_{vb}$ 起长为 $c_2\min(q,D)/z$ 的子段上，
$$
 H'(x)=\frac r\sigma\phi\!\left(\frac{z-rx}{\sigma}\right)
               (1-e^{-2rzx/\sigma^2})
       \ge \frac c\sigma e^{-D^2}.
$$
因为 $x\ge z\ge4$，且
$|z-rx|/\sigma\le D/(1+r)+C\min(1,D)/D\le(2/3)D+C$。正态密度的常数可由 $(a+b)^2/2\le a^2+b^2$ 得到。对上述 $x,v$ 区间积分，得
$$
 s-B\ge c b\,\min(q,D)\frac{\min(1,D)}D e^{-D^2}
 \ge c' b\,\min(q,D)e^{-2D^2}.
$$

## 3　合并

若 $0<D\le c_0 q$，直接用 753 式 (1)。其余取 $c_0\le1$，则 (2) 至少为 $c c_0\min(t,s)e^{-2D^2}$。在 (1) 的条件下，后者至少为 $c c_0 s\alpha^{\eta_0/2}$，对充分小的 $\alpha$ 可吸收 [749 式 (1)](749-single-pair.md) 中的 $C s\alpha^{\eta_0}$，保留一半 (2) 的下界即得结果。

上述论证没有覆盖任意相关图，甚至没有给出所有星形表的通用小水平证明。式 (1) 中的指数来自尾界，多次放宽，不能把未指定的常数当作已知数值。
