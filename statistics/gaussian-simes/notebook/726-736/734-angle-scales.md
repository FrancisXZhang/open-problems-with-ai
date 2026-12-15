# 734　把相近方向在多个门槛上的增益加起来

2026-12-15。解析证明草稿待独立复核。受 [730](730-near-parallel.md) 的系数启发，以下直接从有限矩阵证明一个一致下界。证明允许方向分布、维数和相关系数同时变化。只使用 [607](../607-614/607-two-retained.md)、[609](../607-614/609-basin-sizes.md)、[733](733-three-masses.md) 等有限估计，不交换逐点渐近式与取最小值。

## 1　对有限原表的结论

设 $1/2\le\alpha<1$，$1\le k\le m$，相关矩阵为 $R_k\oplus I_{m-k}$，其中 $R_k$ 可为任意半正定相关矩阵。用 $F_{m,R}(\alpha)$ 表示等权双侧高斯 Simes 的拒绝概率。固定任意 $D>0$，要求
$$
 (1-\alpha)\sqrt m\le D,\qquad
 t=\alpha/m,\qquad a=k\sqrt t\le1,\qquad \ell=1+\log(1/a^2).
$$
对 $0\le r<1$ 令
$$
 \sigma=\sqrt{1-r^2},\qquad
 P_\ell(r)=r^2\min\{\sigma\ell^{3/2},\sigma^{-2}\},
 \qquad P_\ell(1)=0 .
$$
存在只依赖 $D$ 的 $b,C>0$，使
$$
 \boxed{\quad
 \frac{\alpha-F_{m,R}(\alpha)}{1-\alpha}
 \ge a^2\left[\frac{b}{k^2}\sum_{i<j\le k} P_\ell(|R_{ij}|)
                    - C a\ell^3\right].\quad} \tag{1}
$$
与 [611](../607-614/611-sparse-gain.md) 相比，$\sigma$ 小时的增益乘上 $\min(\ell^{3/2},\sigma^{-3})$，负项少用一次对数。当 $\sigma\asymp1/\sqrt\ell$ 时单对增益的因子达到 $\ell$ 量级。完全平行的对仍取零。

只需证明 $k\ge2$ 且 $a$ 充分小。$k=1$ 直接取等于原水平的拒绝概率。若 $a$ 有依赖 $D$ 的正下界，则 $P_\ell$ 一致有界，可由 [733 式 (4)](733-three-masses.md) 放大 $C$ 即得。由于 $\alpha\ge1/2$，$a$ 充分小自动保证 $m$ 充分大。这一水平限制在 $m\ge4D^2$ 时已由 $(1-\alpha)\sqrt m\le D$ 保证。

## 2　一个给定尺度的二元余量

置 $w_*=1/(128(1+D)^2)$，记 $Z_w=\sqrt{1+\log(1/w)}$，固定 $M\ge 2Z_{w_*/2}$。在
$$
 w\le w_*,\quad 2w\le T\le5w,\quad
 u/T\in[1/5,4/5],\qquad \sigma Z_w\le M
$$
时，有
$$
 C_r(u,T)-(u/T)C_r(T,T)\ \ge\ b_0 w r^2\sigma Z_w . \tag{2}
$$
$b_0$ 只依赖 $M$。两端点显然。其余情形置 $z=z_T$，由正态尾界 $z\asymp Z_w$ 且 $z\ge1$。像 [607 第 3 节](../607-614/607-two-retained.md) 那样，左边等于
$$
 u\int_0^1 [H(z_{uy})-H(z_{Ty})]\,dy,\qquad
 H(x)=\Pr(|rx+\sigma N|\ge z).
$$
选小常数 $b_1,b_2>0$，只依赖 $M$。对 $1-b_2\sigma z\le y\le1$ 有
$$
 z_{Ty}\le z+b_1\sigma,\qquad z_{uy}\ge z+2b_1\sigma .
$$
第二式先用 $g(x)/G(x)\le x+1/x$，在长度 $2b_1\sigma$ 上的积分小于 $\log(5/4)$。再选 $b_2$ 使 $b_2\sigma z\le1/2$ 且 $2b_2\le b_1$，由 $z_{Ty}-z\le-\log(y)/z$ 得第一式。在中间区间上，
$$
 H'(x)=\frac r\sigma\phi((z-rx)/\sigma)(1-e^{-2rxz/\sigma^2})
 \ge b_3 r^2/\sigma .
$$
因为 $(z-rx)/\sigma$ 在 $[-2b_1,\sigma z/(1+r)]$ 内，最后括号至少为 $(1-e^{-2})r$。先积 $x$ 再积 $y$ 得 (2)。

## 3　取互不相交的质量事件

先取 $a$ 充分小，故 $k\le\sqrt m$。用 [603 式 (2)](../603-606/603-random-mapping.md) 的未条件化随机映射，$V_i=tN_i$，$B$ 为给定质量后原 $k$ 项的接受概率除以 $1-\sum V_i$。于是 (1) 左边为 $\mathbb E(B-1)$。

取所有二的非负整数次幂 $L$，使 $a\le w=tL\le w_*$。对每个 $i<j$，令 $E_{ij,w}$ 为 $V_i,V_j$ 都在 $[w,2w)$ 内的事件。则
$$
 \Pr(E_{ij,w})\ge b_4/L=b_4t/w .
$$
这是 [609 式 (5)](../607-614/609-basin-sizes.md) 同一证明在更小的 $L$ 上的应用。具体地 $L\le2mw_*\le m/16$ 且 $(1-\alpha)\sqrt L\le D\sqrt{2w_*}\le1/4$。三项分布中前两格的期望与 $L$ 同阶，目标计数与期望之差至多 $1+2L(1-\alpha+k/m)=O(\sqrt L)$，故每个指定计数组合的概率至少为常数乘 $L^{-3}$。对 $L^2$ 个组合求和即可。$L=1$ 时直接使用两项都只取自身标签的概率。

对满足 $\sigma Z_w\le M$ 的对才计入，令
$$
 \theta=r^2\sigma Z_w,\qquad v=w\theta/(2M),\qquad
 S=\sum_{l\ne i,j}V_l .
$$
跳过 $\theta=0$。选事件 $E_{ij,w}\cap\{S\le v\}$，其中 $v\le w/2$。所有入选事件互不相交，因为它们的两项必为全表最大两项且对应的半开区间不重叠。

给定 $E_{ij,w}$ 中这两项收下的具体名单，其余标签仍有 [609 式 (6)](../607-614/609-basin-sizes.md) 的截断估计，故
$$
 \begin{aligned}
 \Pr(S>v\mid\text{两份名单})&\le C a/\sqrt v,\\
 \mathbb E\left[\mathbf1_{\{S\le v\}}\sum_{l\ne i,j}
 V_l(1+\log(v/V_l))\mid\text{两份名单}\right]&\le C a\sqrt v .
 \end{aligned} \tag{3}
$$
第一式用 $\sum_{l\ne i,j}\min(v,V_l)\ge v$ 在 $S>v$ 时成立。第二式只在指示内计算。若 $S\le v$，令 $T=V_i+V_j+S,\ u=V_i+S$，满足第 2 节的条件。用 [607 式 (2)](../607-614/607-two-retained.md) 保留这一对的一个非负余量，合用 (2)、(3)，得
$$
 \mathbb E[(B-1)\mathbf1_{\{S\le v\}}\mid\text{两份名单}]
 \ge b_0 w\theta-C_M a\sqrt{w\theta}.
$$
这里损失的概率乘 $w\theta$ 也已计入。故只计 $\theta\ge K a^2/w$ 的对和尺度，其中 $K$ 为充分大的固定常数。每个这样的事件给总体期望贡献至少 $b_5t\theta$。

## 4　按尺度求和

对固定的一对，被最后一个截断删掉的 $\theta$ 之和至多
$$
 \sum_{w\ge a} K a^2/w\le2K a
$$
其中仅对上述二倍序列求和。另一方面
$$
 \sum_{a\le w\le w_*:\,\sigma Z_w\le M} r^2\sigma Z_w
 \ge b_6 P_\ell(r). \tag{4}
$$
当 $\sigma=0$ 时直接取零。否则最大的 $w$ 位于 $(w_*/2,w_*]$，因为 $t\le a$ 且 $a$ 足够小。最小的 $w$ 位于 $[a,2a)$，各 $Z_w^2$ 以 $\log 2$ 为间距，从有界常数增大到与 $\ell$ 同阶。设最大可用平方为 $U=\min(Z_{w_{\min}}^2,M^2/\sigma^2)$。因 $M\ge 2 Z_{w_*/2}$ 且 $a$ 足够小，$[U/2,U]$ 至少含有常数乘 $U$ 个格点。求平方根之和至少为常数乘 $U^{3/2}$，得 (4)。

未选中事件上的总代价不超过 $\mathbb E(1-B)_+\le C a^3\ell^3$，由 [733 式 (1)](733-three-masses.md)。总截断损失至多 $C t k^2 a=C a^3$。将所得各项代入 $\mathbb E(B-1)$ 即得 (1) 对大 $m$ 成立。

## 5　辅助问题中的推论

对 $0<A<1$、$0\le c\le D$，置 $\ell_A=1+\log(1/A^2)$。沿用 [621](../615-629/621-bridge-compactness.md) 的 $X,Y$ 独立抽自 $\mu$，$r=|\langle X,Y\rangle|$。则
$$
 Q_\mu(A,c)-1\ge A^2\left[\tfrac b2\mathbb E P_{\ell_A}(r)
                                    -C A\ell_A^3\right]. \tag{5}
$$
先取 $c>0$，用 [621 第 3 节](../615-629/621-bridge-compactness.md) 的确定表逼近，将该篇对有界连续核的抽次对平均论证同时用于 $P_{\ell_A}(|\langle x,y\rangle|)$。取 $k/\sqrt m\to A$，$\alpha=1-c/\sqrt m$。$P_{\ell_A}$ 在 $[0,1]$ 连续，且 $\ell\to\ell_A$ 时相应函数一致收敛。由抽次对相关收敛，$k^{-2}\sum_{i<j}P_\ell(|R_{ij}|)$ 趋于 $\tfrac12\mathbb E P_{\ell_A}(r)$。左边由 [618 式 (1)](../615-629/618-growing-core.md) 收敛。最后由 [622 式 (2)](../615-629/622-critical-minimum.md) 令 $c\downarrow0$。

所以，若 $Q_\mu(A,c)\le1$，则 $\mathbb E P_{\ell_A}(r)\le C_D A\ell_A^3$。例如对于 $\sigma$ 处于 $[1/(2\sqrt{\ell_A}),2/\sqrt{\ell_A}]$ 的对，充分小的 $A$ 下，其概率至多为 $C'_D A\ell_A^2$。这里允许 $\mu$ 随 $A$ 变化。完全平行、正交或极接近这些情形的方向对，仍可能不被此估计有效限制。
