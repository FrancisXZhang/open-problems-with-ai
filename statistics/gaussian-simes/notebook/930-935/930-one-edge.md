# 930　三条负相关不相等时，按有向边分开计数

2026-12-15。解析证明草稿，待独立复核。采用 [790 第 1 节](../788-797/790-weighted-boundary.md) 的分部积分和 [924](../924-929/924-forced-increments.md) 的组外函数。三元组暂时正定，允许三项权重不同。令
$$
 R_{ij}=-r,\quad R_{ik}=-s,\quad R_{jk}=-b,\qquad
             r,s,b\ge 1/3 .
$$
在此约定下 $b$ 表示相关绝对值。设 $t_i,t_j,t_k$ 是组内的正质量，$I$ 为组外所有指标。固定组外全部 p 值向量，组内仍服从原分布。写
$$
 u=Q_I(t_i),\quad v_j=Q_I(t_i+t_j),\quad v_k=Q_I(t_i+t_k),\quad
 d=Q_I(t_i+t_j+t_k),\qquad d\le 1/20.
$$
记 $G=2\bar\Phi,\ g=2\phi,\ z=G^{-1}(d),\ y=G^{-1}(v_j)$。令 $A_q(x)=\min(1,G(x)/q)$，设 $f_x(l,w)$ 是给定 $Z_i=x$ 后 $(Z_j,Z_k)$ 的条件密度。

## 1　两个区间对应的不同质量

把 $p_i$ 强制为零，先固定 $Z_k=w$，只让 $Z_j$ 变化。若不带入 $j$，含 $i$ 的最大可选质量为
$$
 U(w)=\begin{cases}v_k&G(|w|)\le v_k,\\ u&\text{其余}.\end{cases}
$$
把 $i,j$ 都强制成功时的最大质量为
$$
 W(w)=\begin{cases}d&|w|\ge z,\\ v_j&|w|<z.\end{cases}
$$
这由分别允许及排除 $k$ 直接得到。故只强制 $i$ 时的最大质量在 $|Z_j|\ge G^{-1}(W(w))$ 时为 $W(w)$，否则为 $U(w)$。始终有 $u\le U(w)<W(w)\le d$，且在 $|w|<z$ 时 $U(w)=u$。

按照 [897](../897-903/897-triple-ratio.md) 分配最大成功集中的份额 $S_i$。由 790 的分部积分，写 $l(w)=G^{-1}(W(w))$，则
$$
 \begin{aligned}
  1-\mathbb E[S_i\mid p_I]/t_i&=D_{ij}+D_{ik},\\
  D_{ij}&=r\int_0^\infty\int_{\mathbb R}
      [A_{U(w)}(x)-A_{W(w)}(x)]\\
      &\hspace{38mm}\cdot[f_x(-l(w),w)-f_x(l(w),w)]\,dw\,dx .
 \end{aligned} \tag{1}
$$
这里 $D_{ik}$ 交换 $j,k$。为核对符号，条件均值是 $(-rx,-sx)$，故 $\partial_x f_x=r\partial_l f_x+s\partial_w f_x$。对 $l$ 在两条边界积分再取负号，恰给出 (1) 中负端点密度减正端点密度。组内正定足以使用这一步，组外没有参与求导。

## 2　第三项达到 $z$ 时的损失

当 $|w|\ge z$，有 $W(w)=d$，且
$$
 0\le A_{U(w)}(x)-A_d(x)\le A_u(x)-A_d(x)\le(d-u)/d .
$$
在 $x\le z$ 时差为零。上界可按 $G(x)$ 与 $u,d$ 的大小直接验证。只保留 (1) 的负项，将 $w$ 积分放宽到实轴。写 $\sigma=\sqrt{1-r^2}$，这部分贡献至少为
$$
 -\frac{d-u}{d}\int_z^\infty\frac r\sigma\phi((z+rx)/\sigma)\,dx
 =-\frac{d-u}{2d}G((1+r)z/\sigma)
 \ge-0.06(d-u). \tag{2}
$$
最后用 $(1+r)/\sigma\ge\sqrt2$ 以及 $G(\sqrt2 z)/G(z)$ 递减。因 $G(1.95)>1/20$，只需核验在 $z=1.95$ 时该比值小于 $0.12$。

## 3　第三项没有达到 $z$ 时的增益

当 $|w|<z$ 时，边界 $l(w)=y$，系数只依赖 $x$。令
$$
 f_\pm=\phi((y\pm rx)/\sigma)/\sigma,\qquad
 C_\pm=\Pr(|Z_k|<z\mid Z_i=x,Z_j=\pm y).
$$
这部分贡献恰为
$$
 B_{ij}=r\int_y^\infty [A_u(x)-A_{v_j}(x)]
                         (f_- C_- - f_+ C_+)\,dx . \tag{3}
$$
条件均值为 $-c x\mp e y$，其中
$$
              c=(s+rb)/(1-r^2),\qquad e=(b+rs)/(1-r^2)
$$
均为正，方差与端点符号无关。正态变量落入对称区间的概率随均值绝对值递减。所以 $C_-\ge C_+$，又 $f_-\ge f_+$，从而 $B_{ij}\ge0$。合计可得
$$
                D_{ij}\ge B_{ij}-0.06(d-u).
$$
[931](931-unequal-window.md) 将在 $v_j\ge d/10$ 时给出足够大的正下界。不满足这个条件时仍保留非负性。
