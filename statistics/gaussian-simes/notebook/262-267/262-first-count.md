# 262　两轮计数中的第一轮

2026-12-13。证明草稿，待独立复核。目标见 [267](267-two-pass.md)。要把 [261](../256-261/261-local-mass.md) 的指数提高到 $19/20$，有两个不同的障碍。旧的行计数会损失一个小幂次，[239](../239-triple-obstruction.md) 和 [251](../251-255/251-heavy-obstruction.md) 的例子还会使三项直接求和过大。本篇容许第一个损失。下一步只对带有一条不利于共同越线的边的三元组求和。

## 1　初始假设

沿 $\alpha\downarrow0$ 取任意有限维的联合标准高斯边际、正权重合计为 1。$F$ 为真实拒绝概率，$W_i(v)$ 为 $\sigma_{ij}=\sqrt{1-\rho_{ij}^2}\le v$ 的总权重，包含自身。记
$$
 \gamma=19/20,\quad U=1+\gamma=1.95,\quad \delta=1/300000,\quad
 A=\log(1/\alpha),\quad G=2\bar\Phi,\quad z(q)=G^{-1}(\alpha q),\quad a=z(1).
$$
本篇假设每个 $W_i(10^{-4})\ge\alpha^\gamma$，且 $F\ge\alpha-a^2\alpha^2$。以下 $o(1)$ 均沿这种序列使用，允许吸收 $\log(1/\alpha)$ 的固定次幂。若再增加假设，会另行说明。

按 [257](../256-261/257-neighborhood-groups.md) 和 [258 第 1 节](../256-261/258-neighborhood-count.md) 分组、选代表。用 $0.97$ 代替典型方向间的相关上限 $0.95$。逐项核对如下。

* 中位数界只需要 $\sqrt{U+0.001}<1.4$，及 $(1-10^{-8})(U+0.0005)-U>3\cdot10^{-5}$。局部积分仍只用到 $x=2a$ 以内及相同的邻域尾界。例外质量为 $\alpha^{199/200-o(1)}=o(\alpha^{\gamma+0.001})$ 的量级或更小。
* 257 第 2 节只用到 $P_i\ge\alpha^{\gamma+0.001}$、$b_i\le1.4a$ 及多项式倍的局部误差。第 3 节矛盾用 $2(U+0.001)/1.97<2$。第 4 节用 $2\cdot10^{-4}<\sqrt{1-0.97^2}$。因此组重至少为 $\alpha^\gamma$，组内直径至多为 $2.1\cdot10^{-4}$，异组的典型成员绝对相关小于 $0.97$。
* [256](../256-261/256-trimmed-radius.md) 式 (4)、(5) 只需 $z(W_C/2)\le1.4a$ 和组内直径不超过 $3\cdot10^{-4}$。258 第 1 节的残差大偏差只除以一次组重，因此该节结论不变。记代表的平均半径为 $R_i$，此后 $i$ 标记组及代表，$W_i$ 是组重，$n\le\alpha^{-\gamma}$ 是组数。真实单组成功事件记为 $A_i$。有
$$
 S=\sum_i W_i R_i\le\alpha^{199/200-o(1)},\qquad
 \sum_i(\alpha W_i-\Pr(A_i))\ge\tfrac14\alpha^{1+1/1000}S . \tag{1}
$$
下文的 $\Lambda$ 与真实系统的局部余量不同。

## 2　初始行计数

代表间绝对相关 $r_{ij}\ge\delta$ 称强边，其余为弱边。写
$$
 x_i=1+\log W_i/\log\alpha\in[1,U],\qquad
 J(x,y,r)=x+\frac{(\sqrt y-r\sqrt x)_+^2}{1-r^2}\quad(x\ge y)
$$
并对称延拓，$J_{ij}=J(x_i,x_j,r_{ij})$。令
$$
 M=\sum_{\rm 强边}\alpha^{J_{ij}-2},\qquad
 M_0=\sum_{\rm 强边,\ r_{ij}\le0.52}\alpha^{J_{ij}-2}.
$$
每条边从权重小的端点指向权重大者，同重按下标。沿用 258 第 2 节到单边结论为止。即以 $l=z(3W_i/2)$ 为参考绝对投影，向参考调号，$V_j$ 为伙伴残差。事件 $T_{ij}=\{r_{ij}l+V_j\ge z(W_j)+1/a\}$ 满足
$$
 \Pr(T_{ij})=\alpha^{J_{ij}-x_i+o(1)},\qquad
 \Pr\Big(\bigcup_{j\in B}T_{ij}\Big)\le C a^3 D_i^{\rm orig}+\alpha^{110}
 \tag{2}
$$
对每个出邻居子集 $B$ 都成立。这里 $D_i^{\rm orig}$ 是 257 的真实局部余量。并集只涉及至多 $\alpha^{-0.95}$ 个组。典型项的投影误差超出 $a^{-4}$ 时有 $\exp(-c a^4)$ 的尾界，仍足够。由代表选法，$\sum_iW_i D_i^{\rm orig}\le\alpha^{1-o(1)}$。单取一条边乘 $W_i$，得 $J_{ij}\ge2-o(1)$。

采用 [232 第 3 节](../232-two-threshold-count.md) 的二阶矩。按 $x_j=y$ 和 $r_{ij}=r$ 分宽度至多 $1/A$ 的格，令 $Y$ 为一行一格内命中数，$s=J_{ij}-x_i$ 取格内实际参数。两邻居间绝对相关 $v$ 也按格划分。相对 $\mathbb E Y$，非对角项贡献至多为
$$
 \sqrt{1+M}\,\alpha^{\,1-y/(1+v)+s(1-v)/\max(0.001,1+v-2r^2)-2\delta-o(1)}.
$$
这里对弱邻居对直接用总权重，强邻居对用 $M$ 与该行候选数平方的几何平均。残差和的方差估计中 $1-v\ge0.03$。有
$$
 s\ge\max\{2-U,(\sqrt y-r\sqrt U)_+^2/(1-r^2)\}-o(1).
$$
[区间程序](../checks/audit_two_pass_bounds.py) 的 occupancy 验证代入后指数的常数部分在 $r\le0.52$ 时至少为 $0.010$，全程至少为 $-0.005$。由 $\mathbb EY\le\Pr(Y>0)\mathbb E Y^2/\mathbb EY$，乘 $W_i$ 求和，每条边贡献 $\alpha^{J_{ij}-1+o(1)}$。于是
$$
 M\le\alpha^{-o(1)}(1+\sqrt{1+M}\,\alpha^{-0.005}),\qquad
 M\le\alpha^{-0.010-o(1)},\qquad M_0\le\alpha^{-o(1)}. \tag{3}
$$
第二步解二次不等式，第三步只加 $r\le0.52$ 的格，跨界的格在此处分开。这里故意保留 $0.50$ 到 $0.52$ 的重叠区间，供 [264 第 1 节](264-first-margin.md) 对邻居之间的相关求和。尚未使用任何三元组估计。

## 3　给多组成功集增加一小段质量

取确定量
$$
 d_i=a^2R_i,\qquad d=\sum_i W_i d_i=a^2 S,\qquad
 b_i=1+20d_i,\qquad p_i^+=G(|Z_i|)/b_i ,
$$
$Z_i$ 是代表投影。由 (1)，$d\le\alpha^{199/200-o(1)}$，$d_i\le d/W_i=o(1)$。对非空代表集 $J$ 置
$$
 V(J)=W(J)+d\,\mathbf1_{\{|J|\ge2\}},\qquad W(J)=\sum_{j\in J}W_j .
$$
辅助规则要求 $p_i^+\le\alpha V(J)$ 对全部 $i\in J$ 成立。规则对并封闭，拒绝指示为 $I^+$。$V$ 在本篇仅指辅助质量。

以 $i$ 为中心，只允许自身和满足 $\rho_{ij}\operatorname{sign}(Z_iZ_j)\ge\delta$ 的伙伴，称这些边为好边。$Q_i$ 是含 $i$ 的最大局部成功集的辅助质量，无则置零。令
$$
 L=\sum_{Q_i>0}W_i/Q_i,\qquad \mathbb E L=\alpha\sum_i b_iW_i-\alpha^2\Lambda .
$$
固定正交残差，把参考投影调为正并令 $x=|Z_i|$，各伙伴向参考调号。则只需 $r_{ij}\ge\delta$ 且正向达到相应门槛。$Q_i(x)$ 不减。置
$$
 X=\inf\{x:Q_i(x)>0\},\quad p=G(X)/(\alpha b_i),\quad
 \Delta=1-\int_X^\infty\frac{2\phi(x)}{\alpha b_i Q_i(x)}\,dx,\quad D_i^+=\mathbb E\Delta .
$$
因 $Q_i(X)\ge p$，$\Delta\ge0$，$\Lambda=\alpha^{-1}\sum_i b_iW_i D_i^+\ge0$。若 $m_i$ 为 $X$ 的中位数，则
$$
 \mathbb E|X-m_i|\le C D_i^+,\qquad
 \Delta\ge\frac{G(y)}{G(X)}\left(1-\frac p{Q_i(y)}\right)\quad(y\ge X).
$$
这里常数可依赖固定的 $\delta$。第一式用 [176 第 2 节](../142-181/176-band.md)，积分上限 1 改为 2，逆函数改为 $G^{-1}(\alpha b_i v)$。该证明只用 $Q_i$ 不减、$X$ 处的自洽条件及对正向投影统一加大时可覆盖残差邻域。每个伙伴的门槛由各自 $b_j$ 给定，改变残差时同一个成功集的这些门槛保持不变。以上性质均成立。

## 4　强边计数与辅助规则自身的余量

对辅助规则，式 (2) 的并集上界可换为 $C a^C D_i^+$，无附加误差。证明只需考虑 $D_i^+<a^{-100}$ 的行。先有
$$
 P=G(m_i)/(\alpha b_i)=(1+o(1))W_i .
$$
说明变门槛时的细节。每个异组伙伴的残差标准差至少 $\sqrt{1-0.97^2}$。设 $H=a^{-10}$，标准化残差为 $U_j$，$v_j=m_i\sqrt{(1-r_{ij})/(1+r_{ij})}$。在 $|X-m_i|\le H/100$ 时，$v_j-4H\le U_j\le v_j-3H$ 的伙伴投影低于 $X$ 至少 $H/2$，又不低于 $X-5H$。若已经入选，因 $b_j/b_i=1+o(a^{-100})$，风险率给 $\Delta\ge c aH$。若未入选，把 $X$ 加大 $6H/\delta$ 后这些伙伴都能加入，辅助质量增加至少为它们的真实质量，给出 $\Delta\ge c\min(1,N/P)$，$N$ 是窄带内总重。用中位数界去掉例外。按 [240 第 3 节](../240-local-row-count.md) 的独立副本混合，令 $N_*$ 是 $v_j-H\le U_j\le4a$ 的总重，得到 $\mathbb E\min(1,N_*/P)\le C a^{33}D_i^+$。

于是以概率 $1-o(1)$ 有 $|X-m_i|,\Delta\le a^{-30}$、$N_*\le P/a$ 及所有标准残差至多 $4a$。首次成功时入选的伙伴投影至少为 $X-O(a^{-31})$，因此全部计入 $N_*$。所以 $(1-o(1))P\le W_i+d+N_*$。反向 $P\ge W_i$ 来自单项规则。由 $d=o(W_i)$ 得到所求关系。

对有出边的行，$m_i-z(3W_i/2)\ge c/a$。任意 $T_{ij}$ 发生时，两项在该位置就能成功，因此由中位数界得所需并集估计。重复第 2 节二阶矩求和，使用已得的 (3)。非对角项对强伙伴对可用 $\sqrt M$，弱伙伴对的贡献用 1 代替 $\sqrt M$，在弱伙伴对上指数也至少为 $0.01$，见程序的第三段检查。故
$$
 M\le\Lambda\,\alpha^{-o(1)}(1+\sqrt M\,\alpha^{-0.005}),\qquad
 M\le\Lambda\,\alpha^{-0.010-o(1)},\qquad M_0\le\Lambda\,\alpha^{-o(1)} . \tag{4}
$$
无强边时计数直接为零。这些界在 $\Lambda$ 很小时仍含它的一次因子。
