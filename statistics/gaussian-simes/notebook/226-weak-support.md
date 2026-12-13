# 226　按全部越线坐标中是否有强边保留带符号项

2026-12-13。解析证明草稿，待独立复核。沿用 [224](224-partner-pairs.md)、[225](225-triangle-cost.md) 的代表系统。$\gamma=4/5,\ \delta=10^{-5},\ K_0=60$。弱集合指任意两项的绝对相关均小于 $\delta$。以下证明代表系统的拒绝概率满足
$$
 F_{\rm rep}\le \alpha-D+o(D), \tag{1}
$$
并给出以后比较合并损失时需要的非负误差界。$D=0$ 时只用独立等号。

## 1　保留到 59 阶的带符号项

记 $A=A_{[n]}$，其中 $n$ 是代表数。用 225 的 $B_T,P_{ij}$，置 $H=A-\sum_{|T|\le2}B_T$，则 $F_{\rm rep}=\alpha-D+\mathbb E H$。对独立均匀 p 值，保持原权重时 $\mathbb E A_S=\sum_{i\in S}t_i$，见 [217 第 5 节](217-standalone.md) 的强制置零证明。故独立时所有 $|T|\ge2$ 的 $B_T$ 均值为零。这里 $B_T$ 始终用未放宽的 $p_i$ 计算。

固定 $3\le k<K_0$ 及弱集合 $T$，$|T|=k$。写 $L=\max_{i\in T}W_i,\ S=\min_{i\in T}W_i$，最大和最小指定不同位置。$B_T\ne0$ 要求全部 $p_i\le\alpha\sum_{i\in T}W_i\le\min(\alpha,k\alpha L)$。此外至少有一个坐标落入长 $\alpha S$ 的某个确定区间，区间选择数至多 $k2^k$。确实，将含与不含最小权重项的子集配对，有一对在加入它后才成功。从所获成功集删除它时，至少一个门槛刚好跨过某个成员的 p 值。若成功集仅有该项，用 $(0,\alpha S]$ 即可。独立时支撑概率因而至多 $K_k\alpha^k L^{k-1}S$。

按 217 第 7.1 节的二阶导数比较，令 $\theta_k=(1+(k-1)\delta)^{-1}-1/1000$，则
$$
 |\mathbb E B_T|\le K_k(\alpha^k L^{k-1} S)^{\theta_k}
                      \sum_{i<j\in T} r_{ij}^2 .
$$
因为弱子阵的特征值在 $[1-(k-1)\delta,1+(k-1)\delta]$ 内，插值密度的相应矩统一有限。独立点的一阶导数因各坐标分别偶对称而消失。

固定一对，权重为 $u,v$。有 $(L^{k-1}S)^{\theta_k}\le\alpha^{-2\gamma(1-\theta_k)}LS$。对其余位置求和时
$$
 \sum_{T\supset\{i,j\},\,|T|=k} LS\le K_k uv\,\alpha^{-(k-2)\gamma}.
$$
按最大与最小的指定位置分组。两个带权位置或与分母相消或求和至多为 1。其余 $k-2$ 个无权位置各自最多损失 $1/w_0$ 或 $n$。由 225 小相关下界及
$$
 k\theta_k-2-\gamma(k-2+2(1-\theta_k))>1/10
$$
得 $\sum_{T\ {\rm 弱},\,3\le |T|<K_0}|\mathbb E B_T|=o(D)$。

## 2　有强边时的确定性分解

置 $I=\{i:p_i\le\alpha\}$，$N_0=|I|$。记 $\mathcal E$ 为 $I$ 内有强边的事件。取 225 的 $C_T$，本节先令 $p'_i=p_i$。成功单项数为 $N$，两个单项均失败而两项共同成功的对数为 $J_2$。有
$$
 H=A-N+\binom N2-J_2\le \sum_{|T|=3} C_T.
$$
当 $N=1,2$ 时左侧非正，$N\ge3$ 时至多 $\binom N3$，其余情形用 225 第 2 节。

令 $U=\sum_{T\ {\rm 弱},\ 3\le |T|<K_0} B_T$。$I$ 为弱集合且 $N_0<K_0$ 时，由支撑限制和容斥，$H=U$。若 $I$ 为弱集合但 $N_0\ge K_0$，则 $|H-U|\le K\binom{N_0}{K_0}$。若 $\mathcal E$ 成立，用 $H\le\sum C_T$ 和 $-U\le\sum |B_T|$。故逐样本有
$$
 H\le U+\sum_{T\ {\rm 强},\ |T|=3} C_T+
 \mathbf1_{\mathcal E}\!\!\sum_{\substack{T\ {\rm 弱}\\3\le|T|<K_0}}\!\! R_T
 +K\sum_{\substack{|T|=K_0\\T\ {\rm 弱}}}\!\!\mathbf1_{\{T\subset I\}},
\qquad R_T=|B_T|+\mathbf1_{\{|T|=3\}}C_T . \tag{2}
$$
当无强边时，第 5 节单独处理极小的 $D$，不对最后一项取粗略绝对值。

## 3　弱集合之外另有强边的概率成本

下列估计同时允许 225 的 $p'_i=p_i/(1+\eta_i)$，$\max\eta_i=o(1)$ 且 $\eta_i\ge0$，将 $I,\mathcal E$ 换为 $I',\mathcal E'$，$C_T$ 换为按 $p'_i$ 计算的量。仍用原 $B_T$。有 $R_T>0$ 时必有 $T\subset I'$。

在 $T$ 为弱集合且 $\mathcal E'$ 成立时，分两类求上界。

- **相邻。** 某个 $\ell\in I'\setminus T$ 与 $T$ 中至少一项成强边。指定使 $r=\max_{j\in T}r_{j\ell}$ 取到的 $j$。对每个可能的 $\ell$ 只要求 $p'_\ell\le\alpha$，记这个条件为 $E$。
- **分离。** 若没有这样的 $\ell$，则有一对 $\ell,m\in I'\setminus T$ 成强边，且二者到 $T$ 全为弱边。固定此对，写 $r=r_{\ell m}$，用 $E=\{p'_\ell,p'_m\le\alpha\}$ 表示两者都达到门槛。

对第一类令
$$
 v=\begin{cases}(1-kr)/(1-kr^2),&kr<1,\\0,&kr\ge1,\end{cases}\quad
 u=1-rv,\qquad h_k(r)=v(1-kr),\qquad
 b=k+h_k(r)-k(k-1)\delta .
$$
有 $v\in[0,1]$ 且 $u\ge0.9$。在 $kr<1$ 用 $u=(1-r)/(1-kr^2)$，所需二次式 $0.1-r+0.9kr^2$ 的判别式为负。对第二类令
$$
 u=1,\qquad v=1/(1+r),\qquad b=k+2/(1+r)-k(k+3)\delta.
$$

在每个符号分支按 $\sqrt{2\log(1/\alpha)}$ 乘如下向量作倾斜。$T$ 上各取 $u$，外部指定的一项或两项各取 $v$。所有门槛若为常数倍的 $\alpha$，逆似然在事件上的上界为 $\alpha^{b-o(1)}$。第一类对应的指数下界为
$$
 2(ku+v)-ku^2-v^2-2kruv-k(k-1)\delta u^2
 \ \ge\ b ,
$$
因为 $u=1-rv$。第二类相应主项为 $k+2/(1+r)$，损失至多为 $[k(k-1)+4k]\delta$。这种倾斜仅在原高斯空间平移，包含奇异情形。

若 $T$ 中某项的门槛为至多固定常数倍的 $\alpha V$，$w_0\le V\le1$，则相对上述界还可乘
$$
 V^{\,2u/(1+\sqrt{1+\gamma})}\le V^{2/3}
$$
并保留 $\alpha^{-o(1)}$。这是由 $z_{\alpha V}/\sqrt{2\log(1/\alpha)}=\sqrt{1+\log V/\log\alpha}+o(1)$ 及平方差分解得到，其中 $z_p=G^{-1}(p)$。因此全部 $k$ 项共用 $V$ 时至少可保留 $V^2$。结果如下。

1. 对 $|B_T|$ 可先取 $V=L$。若短区间的下端至少为 $\alpha L/2$，一维倾斜后密度界给出 $O(S/L)$。下端较小时要保留该区间自己的门槛，详见下段。
2. 对 $C_T$ 的三个单项同时成功部分，逐项取 $V=W_i$，保留 $\prod_{i\in T}W_i^{2/3}$。
3. 分散质量时 $V=Q$，保留 $Q^2\prod W_i/Q^3\le LS$，因为中间的权重不超过 $Q$。含大权重时取 $V=L$，按 225 第 3 节的窄带积分在 $L^2$ 上多出至多 $K(1+\log(1/\alpha))S/L$。

**补足第 1 条的零端点。** 记 $M$ 为第二大权重，指定的最大位置为 $i$。将窄区间写成 $(\alpha(V-S),\alpha V]$，其中 $S\le V\le kL$。在对应分支把该坐标的门槛用 $\alpha V$。若 $V\ge2S$，其正态坐标区间长度至多 $K S/V$，因为 $2\phi(z)\ge zG(z)$。若 $V<2S$，用倾斜后概率至多 1 即可。两种情形均给出 $K V^{2/3}\min(1,S/V)\le K S^{2/3}$ 的量级。若同时要用另一个不同坐标的窄区间，二者均在弱集合内，倾斜后二元边际密度有统一上界。区间到达零时只用另一坐标的一维密度。

- 若 $p_i\le\alpha L$，所有含 $i$ 的集合都有 $A_S=1$，容斥给出 $B_T=-B_{T\setminus\{i\}}$。对余下 $k-1$ 项重新用支撑性质，其最大权重为 $M$。故权重因子至多 $K L^{2/3} M^{2(k-2)/3} S^{2/3}\le K(LMS)^{2/3}$。
- 若 $p_i>\alpha L$，支撑要求 $p_i\le\alpha(L+(k-1)M)$。若最小权重给出的短区间就在 $i$，则区间在 $\alpha L$ 以上的部分给出因子 $K S/L$，所有门槛合计至少保留 $L^2$，结果为 $KLS$。否则对 $i$ 的区间用 $K M/L$，对另一项用上一段的 $K S^{2/3}$，得到 $K L^{2(k-1)/3-1} M S^{2/3}\le K(LMS)^{2/3}$。最后一步用了 $M\le L$ 和 $k\ge3$。

所以两种外部配置都有
$$
 \mathbb E[\mathbf1_E R_T]\le
 \alpha^{b-o(1)}\big[LS+(LMS)^{2/3}\big]. \tag{3}
$$
其中 $L,M,S$ 是三个不同位置的权重，允许相等。式 (3) 的权重次幂总和为 2，各位置的幂在 $[0,1]$ 内。

## 4　将 (3) 与强边余量比较

对每个 $0\le q\le1$，有 $\sum_i W_i^q\le n^{1-q}\le\alpha^{-\gamma(1-q)}$。故按各位置排列求和，(3) 的方括号总和至多 $K_k\alpha^{-(k-2)\gamma}$。固定其中一项 $j$ 时，除以 $W_j$ 仍有此上界，原因是 $W_j^{q-1}\le\alpha^{-\gamma(1-q)}$。

分离情形固定 $\ell,m$ 后按上式求和。由 225 式 (1)、(2)，$P_{\ell m}\ge W_\ell W_m\alpha^{2/(1+r)+o(1)}$。因此误差对该余量的比值至多是 $\alpha$ 的以下次幂减 $o(1)$，
$$
 k-k(k+3)\delta-k\gamma>1/10 .
$$

相邻情形固定 $j,\ell$，用 $r=r_{j\ell}$。令 $x=x_j,\ y=x_\ell$。由 225 式 (2) 有
$$
 P_{j\ell}\ge W_j\alpha^{J(1,1+\gamma,r)+o(1)}.
$$
事实上 $J(x,y,r)-(x-1)$ 对 $x$ 单调不增，对 $y$ 单调不减。正部非零时 $\partial_x J=(1-r\sqrt{y/x})/(1-r^2)\le1$，因为此时无论 $x,y$ 的次序均有 $\sqrt{y/x}\ge r$。正部消失时导数为 0 或 1。于是固定对的总误差除以 $P_{j\ell}$ 后，幂次下界为
$$
 k+h_k(r)-k(k-1)\delta-(k-2)\gamma-J(1,1+\gamma,r)-o(1).
$$
对 $7\le k<60$ 用 $h_k\ge0,\ J\le2+\gamma$，主项仍大于 $1/10$。对 $3\le k\le6$，主项至少为 $1/250$。后者由[有理数程序](checks/audit_four_fifths_bounds.py) 的 extra 核对。$h_k(r)$ 与 $J$ 都随 $r$ 不增，前者用小区间右端，后者用左端并将 $\sqrt{1+\gamma}$ 向下取整。见[输出](results/four-fifths-bounds-checks.txt)。

以上上界均可逐对相加。故允许放宽后仍有
$$
 \boxed{\mathbb E\left[\mathbf1_{\mathcal E'}
       \sum_{T\ {\rm 弱},\ 3\le|T|<K_0} R_T\right]=o(D).} \tag{4}
$$

## 5　60 项尾部

任意 60 个互为弱边的代表都满足 $p'_i\le\alpha$ 时，某个带符号和至少为 $60a(1-o(1))$，方差至多 $60(1+59\delta)$。所以这些 60 元组的预期个数至多
$$
 \alpha^{60/(1+59\delta)-60\gamma-o(1)}. \tag{5}
$$
当最大绝对相关 $\mu\ge\alpha^2$ 时，若有强边则 $D\ge\alpha^{2+2\gamma+o(1)}$，否则 $D\ge k a^2\alpha^{2+2\gamma+4}$。由 $60/(1+59\delta)-60\gamma>2+2\gamma+4$，(5) 为 $o(D)$。结合 (2)、(4)、225 式 (6) 和第 1 节得 (1)。

最后设 $0<\mu<\alpha^2$，此时全体互为弱边。令 $H_{60}=H-U$，有 $|H_{60}|\le K\binom{N_0}{60}$。在全阵与单位阵之间插值，非对角部分的算子范数至多为 $n\mu=o(1)$。按 217 第 7.2 节对密度的二阶导数估计，用 $K n^2\mu^2(n+\|Z\|^2)^2$ 乘当前密度作上界。后面平方因子的百次范数至多 $K n^2$。对每个 60 元组用 Hölder，带符号和尾界在整条插值线上都是 $\alpha^{60-o(1)}$。于是
$$
 \left|\frac{d^2}{db^2}\mathbb E_b H_{60}\right|
 \le K n^{64}\mu^2\alpha^{60\cdot0.99-o(1)}=o(D),
$$
因为 $60\cdot0.99-64\gamma>2+2\gamma$。独立点均值和一阶导数为零，积分两次得 (1)。若 $\mu=0$ 或仅一项，则独立等号成立。

式 (5) 单独只是绝对概率上界。在 $D$ 可以任意小时，未将 (5) 直接说成 $o(D)$。
