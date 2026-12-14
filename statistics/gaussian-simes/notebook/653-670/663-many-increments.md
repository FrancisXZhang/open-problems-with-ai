# 663　后续判定的一致误差与任意新增分布

2026-12-14。解析证明草稿，待独立复核。续 [658](658-last-prefix.md) 和 [659](659-joint-variation.md)。需要让新增项数趋于无穷，以下给出不依赖项数的误差界。仍固定 $A,c>0$，允许原表总高度为 $\beta A,\ 1/2\le\beta\le1$。使用该高度的 $k_\beta,D_\beta,m_\beta,y_\beta$，见 [661](661-moving-base.md)，本篇公式中暂略下标 $\beta$。时间密度因子记为 $\lambda(s)=1/(\sqrt{2\pi}s^{3/2})$。

## 1　将每个新增时间除以自己的剩余门槛

固定 $s$ 和后续项，写 $d_j=a_j-s>0$、$z=y-s$、$u=\sum_{\rm 后}h_j$，$v_j$ 是独立的新增时间。置
$$
 T=\sum_{\rm 后}h_j/\sqrt{d_j}.
$$
由 $d_j\le1$，$u\le T$。在 [659 式 (3)](659-joint-variation.md) 中，对 $0<h=\sum_i h_i\le1$，余项的绝对值至多为
$$
 \boxed{\qquad C_{A,c} T\min(1,T).\qquad} \tag{1}
$$

证明。首先忽略后续前缀条件，用卷积得到的光滑项的 Taylor 误差至多为 $C u^2$。下文先设 $T\le1$。令 $E_j=\{v_j\ge d_j\}$，$E$ 为某个后续前缀失败。则
$$
 \bigcup_j E_j\ \subseteq\ E\
 \subseteq \left\{\sum_{\rm 后} v_j/d_j\ge1\right\}.
$$
第二个包含关系用到 $d_j$ 按前缀次序不减。若某前缀总和达到最后一项的 $d_j$，用该前缀内各自较小或相同的分母相除后相加必至少为 1。

由缩放和卷积，最右侧之和是高度 $T$ 的到达时间。故其概率为 $2\Phi(T)-1$。同理 $\Pr(E_j)=2\Phi(h_j/\sqrt{d_j})-1$。由 $2\Phi(x)-1=\sqrt{2/\pi}\,x+O(x^3)$ 在 $[0,1]$ 一致，且两两交集概率和由独立性至多为 $C T^2$，得
$$
 \mathbb E\left|\mathbf1_E-\sum_j\mathbf1_{E_j}\right|\le C T^2 .
$$
因此加上有界权重后，也可将后续失败项改为各 $E_j$ 的贡献之和，误差至多为 $C T^2$。

在每个 $E_j$ 上把权重 $k_c(z-\sum v_i)$ 换成 $k_c(z-v_j)$。由 $k_c$ 有界且导数有界，及其余时间和的截断期望 $\mathbb E\min(1,\sum_{i\ne j} v_i)\le C u$，总误差至多为 $C u T$。这里仅对后续项求和，截断期望由反射上尾对 $t\in(0,1)$ 积分得到。最后在 $v_j\ge d_j$ 的积分里把 $f_{h_j}(v_j)$ 换成 $h_j\lambda(v_j)$，用 $1-e^{-x}\le x$ 使误差之和至多为
$C\sum_j h_j^3/d_j^{3/2}\le C T^3$。若 $T>1$，直接用有界函数和一阶项至多为 $C T$。这就证明 (1)。

## 2　给定新增分布

允许额外公共随机变量。给定全部数据后，新位置分布为随机概率测度 $\eta$，与辅助运动独立，且 $\mathbb E\eta$ 均匀。给定数据后独立抽两个位置 $P_1,P_2\sim\eta$。假设
$$
 \mathbb E[\mathbf1_D m(P_1)^{-1/2}]<\infty,\qquad
 \mathbb E[\mathbf1_D U(a,b)]<\infty,\quad
 a=m(P_1)\wedge m(P_2),\ b=m(P_1)\vee m(P_2).
$$
这里 $U$ 如 [657](657-two-margins.md)。在 $D$ 上对 $0<s<y$ 定义
$$
 F(s)=\int\mathbf1_{\{m(p)\le s\}}\,d\eta(p),\qquad
 L(s)=\int_{\{m(p)>s\}}(m(p)-s)^{-1/2}\,d\eta(p) .
$$
未写明的期望均包括数据及辅助运动。由 [657 式 (2)](657-two-margins.md)，
$$
 \mathbb E\left[\mathbf1_D\int_0^y\lambda(s) F(s)L(s)\,ds\right]
 = C_0\,\mathbb E[\mathbf1_D U(a,b)]<\infty \tag{2}
$$
其中 $C_0=1/\sqrt{2\pi}$。这是因为先对两位置积分，只取第一个门槛在 $s$ 左边、第二个在右边的部分，两种顺序对称。$F=0$ 时乘积按零计。

对该新增分布令
$$
 Q_{\eta,h}=\Psi\left(A+h,c;\frac{A\nu+h\eta}{A+h}\right)
 =(1+h/c)Q(c+h)-e^{Hh+h^2/2} B_{\eta,h}.
$$
按开头的约定，若改变原高度，则此式中所有 $A$ 都换成 $\beta A$ 且 $H=\beta A+c$。令
$$
 B_{\eta,h}^0=h\,\mathbb E\left[\mathbf1_D\int_0^y
 \lambda(s)F(s)e^{-h^2 F(s)^2/(2s)} k_c(y-s)\,ds\right].
$$
记 $D_{12},L_{12}$ 为 [659 第 1 节](659-joint-variation.md) 的积分，这次对从 $\eta$ 抽到的两个位置一起取期望。则
$$
 \left|B_{\eta,h}-B_{\eta,h}^0-\frac{h^2}2(L_{12}-D_{12})\right|
 \le C h^2 \mathbb E\left[\mathbf1_D\int_0^y
 \lambda(s)F(s)L(s)
 \left(\min(1,hL(s))+\min(1,h^2/s)\right)ds\right]. \tag{3}
$$

## 3　证明 (3)

给定数据，按 $\eta$ 独立抽 $n$ 个位置，各赋高度 $h/n$。记 $F_n,L_n$ 为经验版本。先对这些固定位置使用 [658 式 (1)](658-last-prefix.md) 和第 1 节。指数前的高度为 $h F_n$，后续标准化高度和 $T=h L_n$。由 (1)，代入 [659 式 (3)](659-joint-variation.md) 的误差乘 $h F_n$ 后至多为 $C h^2 F_n L_n\min(1,hL_n)$。一阶项的绝对值至多为 $C h L_n$，把它前面的指数换成 1 则产生 (3) 中第二个误差。对经验位置平均，交叉项由 [659 第 3 节](659-joint-variation.md) 的计数等于 $h^2(1-1/n)(L_{12}-D_{12})/2$。

固定 $h$ 令 $n\to\infty$。经验版本的 $Q_{\eta,h}$ 由条件大数定律和 [624 第 1 节](../615-629/624-bridge-comparison.md) 的连续性收敛。$B_{\eta,h}^0$ 以 $\lambda(s)F(s)$ 乘常数作条件平均后的可积上界。对右侧误差，固定数据、路径和 $s$，$F(s)=0$ 时经验乘积也几乎必然为零。否则由 (2) 几乎处处 $L(s)<\infty$。此时 $F_n,L_n$ 几乎必然收敛到各自均值。而
$$
 \mathbb E_{\rm 抽样} F_n L_n=(1-1/n) F L
$$
因为同一个位置不能同时在门槛两侧。非负乘积的期望收敛，故乘积在此条件下也在 $L^1$ 中收敛。两项截断因子有界且收敛，再用 (2) 控制外层积分，得到 (3)。

对固定的原表和 $\eta$，(3) 右侧为 $o(h^2)$。若原表高度也随 $h$ 变化，还须另证可以统一去掉最后的积分。[下一篇](664-distributed-variation.md)给出所需条件。
