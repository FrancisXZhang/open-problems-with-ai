# 109　谱偏差可任意接近 1 时，控制由三项以上产生的总误差

2026-12-13。证明草稿。依赖 [103](103-symmetric-hermite.md)、[105](105-independent-pair.md)、[107](107-spectrum-audit.md)、[108](108-poisson-ballot.md)。这里不需要 [104](104-ballot-projection.md) 的最大值估计，仅用其圆周比例和单变量界。

## 1　命题

任意固定 $0<r_*<1$，设 $m\ge16,\ 1/2\le\alpha<1$，$R$ 为相关阵，
$$
\|R-I\|_{\rm op}\le r_*,\qquad
S_2=\sum_{i<j}R_{ij}^2,\quad \mu=S_2/m,\quad\delta=1-\alpha.
$$
$F_R$ 为等权双侧高斯 Simes 拒绝概率。记 $F_{R_{ij}}$ 为只保留该对相关、仍检验全部 $m$ 项时的概率。存在只依赖 $r_*$ 的正数 $C_*,c_*,a_*$，使
$$
\boxed{
\begin{split}
\left|\alpha-F_R-\sum_{i<j}(\alpha-F_{R_{ij}})\right|
 &\le C_*\delta\mu(\mu+m^{-1/2}),\\
\sum_{i<j}(\alpha-F_{R_{ij}})&\ge c_*\frac{\delta\mu}{1+m\delta^2}.
\end{split}}\tag{1}
$$
因而当 $(1+m\delta^2)(\mu+m^{-1/2})\le a_*$ 时有 $F_R\le\alpha$，有相关则严格。

例如允许任意固定 $r_*<1$，若总相关平方和有固定上界，$\delta=o(m^{-1/4})$，则对足够大的 $m$ 成立。$\delta=O(m^{-1/2})$ 时只需 $\mu\to0$。与 [106](106-uniform-all-levels.md) 相比，谱偏差上限可以取为 $0.9$ 或任何预先固定的小于 1 的数，但上述额外条件不能删去。这里没有给出 $C_*,c_*$ 的数值，允许它们在 $r_*\to1$ 时退化。

## 2　单对余量

取绝对值 $\rho\le r_*$。沿用 105 第 2 至 3 节和 [107 式 (1)](107-spectrum-audit.md)，只需在 $w\le1/2,\ w/3\le u\le2w/3$ 时给出同阶下界。写 $z=G^{-1}(w)\ge1/2,\ \sigma=\sqrt{1-\rho^2}$。选固定 $b>0$ 使 $r_*(1+b)\le1$，再取 $0<\eta<1/4$ 使 $e^{-((1+b)^2-1)/8}\le1-\eta$。平移尾积分给出 $G((1+b)z)\le(1-\eta)w$。故
$$
(1-\eta)w\le G(x)\le(1-\eta/2)w
\quad\Longrightarrow\quad
z\le x\le(1+b)z,\qquad J(x)\ge\eta/2.
$$
这时 $0\le z-\rho x\le(1-\rho)z\le\sigma z$，其余密度差下界与 105 相同，区间长至少 $\eta w/(4\phi(z))$。得到 $\alpha-F_\rho\ge c_*\rho^2\delta\min(m,\delta^{-2})/m^2$。对各对相加得 (1) 第二行。

## 3　高斯侧系数再分离一对

令 $D=(R-I)/r_*$，$\|D\|_{\rm op}\le1$，$R_u=I+uD$，$0\le u\le1$。令 $s_i^2=\sum_{l\ne i}D_{il}^2\le1,\ \nu=\sum_i s_i^2/m=2\mu/r_*^2$。对 103 的任一分拆，设 $k\ge3$，次数为 $2d$。我们将证
$$
|E_R P_{\boldsymbol k}|\le
r_*^d \exp(C\sqrt d\log(2+d))\ \nu(\nu+m^{-1/2}).\tag{2}
$$
始终使用 107 第 2 节的齐次乘积，$k_0=m-k,\ |z_j|=\sqrt{k_j/m}$，写
$$
F=\sum_{j\ge0}z_j h_{2j},\quad
g=\sum_{j\ge1}z_j\sqrt{2j/(2j-1)}\,h_{2j-2},\quad
L_T(u)=E_{R_u}\prod_{l\in T}F(Z_l).
$$
有 $\|F\|_2=1$，$\|F^{(a)}\|_2\le(2d)^{a/2}/\sqrt m$ 对 $a=1,2,3$ 成立，$\|g\|_2,\|g'\|_2\le2\sqrt{d/m}$。用 $T$ 的主子阵重做 107 第 2 节，仍在相同的复圆取值，有
$$
|L_T(u)-z_0^{|T|}|\le Cd^{3/2}\,\nu.\tag{3}
$$
确实，重复邻居给出至多 $\frac12\sum_i s_i^2\|g\|_2\|F''\|_2$，这里用 $\|g\|_2\le\sqrt{2k/m}$ 和 $\|F^{(2)}\|_2\le2d/\sqrt m$，故至多 $C d^{3/2}\nu$。不同邻居用带 $vD_{il}F'$ 的乘积二次系数，每行至多 $C\|g\|_2 s_i^2 d/m$。仅对此部分用 $\|g\|_2\le\sqrt 2$ 即足够。求和并在 $[0,u]$ 积分即得 (3)。空乘积取 1。

对 $T=[m]$，不同邻居部分现在保留 $\|g\|_2\le2\sqrt{d/m}$，总绝对值至多 $Cd^{3/2}\nu/\sqrt m$。重复邻居部分为
$$
\frac u2\sum_{i\ne j} D_{ij}^2
 E_{R_u}\left[g(Z_i) F''(Z_j)\prod_{l\notin\{i,j\}}F(Z_l)\right].\tag{4}
$$
在每一个期望内部，将 $\{i,j\}$ 与外部 $T=[m]\setminus\{i,j\}$ 的交叉协方差再乘 $v$，从 $0$ 到 $1$ 插值。沿途是原阵和块对角阵的凸组合，谱上界仍为 2，所以 103 的高斯乘积界始终成立。多项式期望对协方差为多项式，端点退化也无碍。

每次对 $v$ 求导，作用在 $i$ 上的一组项正是
$$
u\,[w^1]\, E_{u,v}\left[g'(Z_i)F''(Z_j)
\prod_{l\in T}\left\{F(Z_l)+wD_{il} F'(Z_l)\right\}\right],
$$
其中 $[w^1]$ 取一次系数。作用在 $j$ 上的项将 $g'F''$ 换为 $gF'''$，并用 $D_{jl}$。在 $|w|=\sqrt{m/d}$ 上，外部位置的二阶范数乘积至多 $\exp(\sum_l D_{il}^2)\le e$，这是因奇偶正交。故每个期望在插值前后的差至多
$$
C\sqrt{d/m}\,(\|g'\|_2\|F''\|_2+\|g\|_2\|F'''\|_2)
\le C d^{5/2}/m^{3/2}.
$$
代回 (4) 总误差至多 $Cd^{5/2}\nu/\sqrt m$。

分离后期望是 $E_{R_u}[g(Z_i)F''(Z_j)] L_T(u)$。用 (3) 把第二因子换成 $z_0^{m-2}$，总误差至多
$$
C m\nu\,\|g\|_2\|F''\|_2 d^{3/2}\nu\le C d^3\nu^2 .
$$
留下的多项式含因子 $z_0^{m-2}$，绝不贡献 $k\ge3$ 的目标系数。$L_{[m]}(0)=z_0^m$ 也不贡献。因此将所有误差在 $u$ 上积分，按 107 的阶乘界取系数并归一化，再由 103 的齐次性乘回 $r_*^d$，得 (2)。

## 4　求和

把 (2) 乘 [108 式 (5)](108-poisson-ballot.md)，按 $d$ 和分拆求和。所有常数可由
$$
C_{r_*}\sum_{d\ge3}r_*^d e^{C d^{3/4}}<\infty
$$
控制，因为分拆计数和 (2) 的次指数因子都可吸收进指数。由 106 的支撑恒等式 (2) 得本篇 (1) 第一行。取 $a_*=c_*/(2C_*)$ 即可。这里通过半径 $r_*$ 而非实际算子范数缩放，故在矩阵任意接近独立时常数仍一致。

**尚缺。** 平均相关平方和 $\mu$ 不趋零、谱偏差又大于 106 的绝对常数时，(1) 的误差仍可能超过单对下界。一般谱外和奇异情形也没有由此处理。
