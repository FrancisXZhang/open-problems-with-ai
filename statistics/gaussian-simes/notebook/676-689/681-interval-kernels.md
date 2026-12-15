# 681　单个区间的切点公式和零空余核的积分上界

2026-12-15。解析证明草稿待独立复核。[680](680-no-strong-contact.md) 仍允许支撑点的长度趋于 1 而没有范数收敛子列。下面改进平方差积分中靠近零的权重。先单独处理确定的障碍。

## 1　记号

在 $[0,h]$ 上给定右连续不减有界函数 $R$，$R(0)=0$。令 $V(t)=T_{R(t)}$ 为 [653](../653-670/653-weighted-time.md) 的无漂移到达时间过程。写
$$
 D=\{V(t)<t,\ 0<t\le h\},\quad y=h-V(h),\quad
 m(p)=\min_{p\le t\le h}(t-V(t)),\quad
 t_s=\max\{t:m(t)\le s\},\qquad 0<s<y .
$$
后三个有关余量的量只在 $D$ 上使用。对 $c\ge0$，本组笔记用不含总高度指数的函数
$$
 j_c(v)=v^{-3/2}e^{-c^2/(2v)}\quad (v>0),\qquad
 j_c(v)=0\quad(v\le0).
$$
记 $P_c(0,h)=\mathbb E[\mathbf1_D j_c(y)]$，$P_c(a,b)$ 使用平移到 $(0,b-a]$ 的增量 $R(a+\cdot)-R(a)$，与 [668 式 (1)](../653-670/668-three-intervals.md) 一致。空区间质量为零但长度为正时取 $j_c(b-a)$。记
$\lambda(s)=1/(\sqrt{2\pi}\,s^{3/2})$，$g(v)=1/\sqrt{2\pi v}$。

由 [645 第 2、3 节](../636-649/645-split-density.md)，对任意非负可测 $f$，
$$
 \boxed{\quad
 \frac1{\sqrt{2\pi}}\int_0^h f(t)P_0(0,t)P_c(t,h)\,dt
 =\mathbb E\left[\mathbf1_D\int_0^y \lambda(s)j_c(y-s) f(t_s)\,ds\right].
 \quad} \tag{1}
$$
确切地说，$ds$ 经 $s\mapsto t_s$ 送为 $dm(t)$，密度为 $\mathbf1_{\{m(t)=t-V(t)\}}$，在该处 $s=t-V(t)$。用左右独立增量，右边非严格通过与严格通过只差零概率。该论证对确定障碍成立，右侧取等的排除可用 [644 第 4 节](../636-649/644-insertion-mass.md) 的紧区间论证。允许无穷，零乘无穷按零计。$c=0$ 也可由 $c\downarrow0$ 单调收敛得到。

## 2　去掉右边因子后仍有积分控制

令 $D_t$ 表示仅要求通过至 $t$，写
$$
 U(t)=\mathbb E[\mathbf1_{D_t}(t-V(t))^{-1/2}].
$$
则对每个 $0<a<h$，
$$
 \boxed{\qquad \int_a^h P_0(0,t)\,dt\le2U(a)\le 2/\sqrt a .\qquad} \tag{2}
$$
事实上对 $t,t+e\in(0,h]$，$e>0$，忽略从 $t$ 至 $t+e$ 的中间约束，只保留末端。由 [615 式 (3)](../615-629/615-critical-density.md) 的卷积，
$$
 U(t+e)\le\mathbb E\!\left[\mathbf1_{D_t}
 (t+e-V(t))^{-1/2}\exp\left(-\frac{(R(t+e)-R(t))^2}{2(t+e-V(t))}\right)\right].
$$
在 $t=0$ 处将 $D_0$ 视为必然事件，同理有 $U(a)\le1/\sqrt a$。删掉指数后 $U$ 不增。将 $[U(t)-U(t+e)]/e$ 积分在 $[a,h-e]$ 上，结果至多 $U(a)$。对只保留两负半次幂之差所得的非负下界使用 Fatou 不等式，令 $e\downarrow0$，得到 (2)。

## 3　按切点分开累计时间

在 $D$ 上 $m(t_s)=s=t_s-V(t_s)$，即使 $m$ 有平坦区间也成立，因为取了最后一个逆像。因此
$$
 t_s=s+\int_{\{m(q)\le s\}}dV(q),\qquad
 h-t_s=y-s+\int_{\{m(p)>s\}}dV(p). \tag{3}
$$
对 $1/2<\beta\le1$，
$$
 t_s^\beta\le s^\beta+
     \int_{\{m(q)\le s\}}q^{\beta-1}\,dV(q).
 \tag{4}
$$
只须将第一个等式乘 $t_s^{\beta-1}$，用 $s,q\le t_s$。$\beta=1$ 取等。用 [653 式 (1)](../653-670/653-weighted-time.md) 对某个 $dV(p)$ 积分，相当于在原路径于 $p$ 增加跳跃 $v$，并按 $dR(p)g(v)\,dv$ 积分。增加后通过当且仅当原来通过且 $v<m(p)$。对 $q\ge p$，新 $m(q)=m(q)-v$，新终点余量为 $y-v$。对 $s<m(p)-v$，新 $t_s$ 不变，因为 $p$ 以后没有任何位置的余量降至 $s$。这条规则无需给 $dR$ 假设密度。
