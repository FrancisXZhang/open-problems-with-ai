# 570　任意项数下最后三档的一个显式高水平区间

2026-12-14。解析证明草稿，待独立复核。令 $m\ge4$，$Z$ 服从任意半正定相关矩阵 $R$ 对应的中心高斯分布，双侧 $p_i=2\bar\Phi(|Z_i|)$。记
$$
 t=\alpha/m,\quad \delta=1-\alpha,\qquad
 \beta=(m-1)t,\quad \gamma=(m-2)t .
$$
本篇与 [571](571-last-groups.md)、[572](572-last-pairs.md) 证明以下**局部命题**。
$$
 \boxed{\quad
 0<\delta\le\frac1{4096m^4}
 \ \Longrightarrow\
 \Pr\{p_{(m)}\le\alpha\ \text{或}\ p_{(m-1)}\le\beta\
               \text{或}\ p_{(m-2)}\le\gamma\}\le\alpha .
 \quad} \tag{1}
$$
这是三档联合概率的一条界。$m=4$ 时还缺最小 p 值那一档，$m$ 更大时缺更多。三项等权的同一事件已经是完整 Simes 事件，见 [567](567-three-overlap.md)，该处允许 $\alpha\ge0.9$。任意 $m$ 的最后两档在所有水平都可由 [553](../553-558/553-joint-tail.md) 控制。本组不声称显式水平起点最优。

## 1　从一次条件化得到下界

写 $E_i=\{p_i>\alpha\}$，$B_i=\{p_i>\beta\}$，$C_i=\{p_i>\gamma\}$。这些记号在本组重新定义。未触发三档的事件 $V$ 等价于至少一个 $E$、至少两个 $B$ 和至少三个 $C$。在 $E_i$ 内，只需余下 $m-1$ 项中有至少一个 $B$、至少两个 $C$。下界为
$$
 P(V\mid E_i)\ \ge\
 \frac{1}{m-1}\sum_{j\ne i} P(B_j\mid E_i). \tag{2}
$$
**证明。** 在余下坐标中，零个 $B$ 时必失败，至少两个时必成功。恰好一个 $B_j$ 时，唯一的失败要求其余所有 $p_l\le\gamma$。条件 $E_i B_j$ 是两个中心薄层之交，故 [553 式 (1)](../553-558/553-joint-tail.md) 对 $L$ 取剩余 $m-2$ 项给出
$$
 P(E_iB_j,\ p_l\le\gamma\ (l\in L))
 \le \frac{\gamma}{\beta}P(E_iB_j,\ p_l\le\beta\ (l\in L)).
$$
因此该部分至少保留 $1-\gamma/\beta=1/(m-1)$。合并得到 (2)。重合和奇异也在该引理范围内。

## 2　参数及二元增量

写 $G=2\bar\Phi,\ g=2\phi,\ z_q=G^{-1}(q)$。令
$$
 a=z_\alpha,\quad b=z_\beta,\quad c=z_\gamma,\qquad
 h=\frac1{8m^2},\quad d_{ij}=\sqrt{1-\rho_{ij}^2}.
$$
有 $a\le2\delta<0.001$，$0.99/m\le t$，$1/m\le b<c\le0.7$，$c\ge 2/m$，$b-a\ge t$。由 $g\le1$、$g(0.001)>1/2$、$\gamma\ge0.49$ 及 $G(0.7)<0.49$ 即得。

对 $v=b,c$，$r=|\rho_{ij}|$，
$$
 P(|Z_j|<v\mid E_i)\ge (1-G(v))(1+r^2/8). \tag{3}
$$
先设 $u=r^2\le1/2$。用 [568 第 1 节](568-three-separated.md) 的联合密度与 Jensen 下界，在两个中心区间 $[0,a],[0,v]$ 得到相对独立概率的比值至少
$$
 (1-u)^{-1/2}\exp\left(-\frac{u(a^2+v^2)}{6(1-u)}\right)
 \ge e^{0.3u}\ge1+0.3u.
$$
二元中心盒概率随绝对相关不减。确实，对相关系数求导相当于对两个坐标各求一次导，再对中心矩形积分给出 $2(\phi_r(a,v)-\phi_r(a,-v))\ge0$，$\phi_r$ 是二元高斯密度。完全相关时取连续极限。因此 $u>1/2$ 时相对增量至少 $0.15>u/8$。

## 3　两项几乎重合时

调号表示 $X=Z_i,\ Y=\pm Z_j=rX+dU$，其中 $d=d_{ij}\le 2h$，$U$ 独立标准高斯。若 $d=0$，下式右边按零计。令 $\epsilon_m=e^{-2m^2}$，则
$$
 P(E_i B_j^c)/\delta\le G((b-a)/d)
 \le \epsilon_m\,d/(2h). \tag{4}
$$
这是因为 $(b-a)/(2h)\ge 3.96m>2m$，$G(v)\le e^{-v^2/2}$，且 $G(k/d)/d$ 在 $0<d<k$ 上递增。若 $0<d\le h$，则还有
$$
 P(E_i E_j^c)/\delta>0.075\,d/h . \tag{5}
$$
在 [569 式 (7)](569-three-coincident.md) 的事件上可用下界
$0.99\min(1,0.38d/a)(\Phi(0.85)-\Phi(0.4))$。因 $a<0.38h$，这至少为 $0.99(d/h)(\Phi(0.85)-\Phi(0.4))$，足够。之后会用 $m\epsilon_m<1/(10^6m^2)$，只须在 $m=4$ 核对并对 $m^3 e^{-2m^2}$ 求导。

按 $d_{ij}\le h$ 连边。若有两个边共用顶点 $i$，另两端为 $j,k$，可取 $d=d_{ij}\ge d_{ik}$。由 $d_{jk}\le2d$，这三项只要其中一项在 $E$ 而其余两项都在 $B$，就必有 $V$。这里三角不等式来自 $d_{ij}=\|u_i u_i^\top-u_j u_j^\top\|_{\rm op}$，$u_i$ 是高斯表示中的单位向量，公式在两向量张成的平面上直接对角化即可。若 $d=0$，$E_i$ 已足够。否则在 $E_i\cup E_j$ 上用 (4) 四次、(5) 一次，得
$$
 P(V)\ge\delta\big(1+0.075\,d/h-4\epsilon_m\,d/h\big)>\delta .
$$
剩下的图只有单点和不相交的边，见 [571](571-last-groups.md)。
