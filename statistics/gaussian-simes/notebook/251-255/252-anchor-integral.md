# 252　对一个坐标只积分一次

2026-12-13。解析证明草稿，待独立复核。先给出任意相关阵上的一个不等式，再求 [251](251-heavy-obstruction.md) 的实际拒绝概率与水平之差的首项。这里不要求各个残差独立。

## 1　固定中心，保留其他项的总质量

有限个联合标准高斯边际。令 $G=2\bar\Phi,\ z_u=G^{-1}(u),\ p_j=G(|Z_j|)$，使用 [250](../250-fourteen-fifteenths.md) 的加权成功规则。选中心 0，权重 $L=1-V$，其余各项权重 $w_j$ 合计 $0<V<1$。设
$$
 \beta=\alpha V,\quad a=z_\alpha,\quad l=z_{\alpha L},\quad
 r_j=|\rho_{0j}|,\quad \sigma_j=\sqrt{1-r_j^2}.
$$
先合并中心的完全复制或反号项，以下假设 $\sigma_j>0$。令 $H$ 表示存在含中心的成功集，$R$ 表示存在不含中心的成功集，$I_0=\{p_0\le\alpha L\}$。在 $R$ 中可把其他权重归一为 $v_j=w_j/V$，使用水平 $\beta$。记
$$
 B_j=\min\left\{1,
 \bar\Phi\left(\frac{a-r_j l}{\sigma_j}\right)
 +\bar\Phi\left(\frac{(1+r_j)a}{\sigma_j}\right)\right\}.
$$
则
$$
 I_0\subseteq H,\qquad
 \Pr(H\setminus I_0)\le\alpha\sum_j w_j B_j,\qquad
 F\le\alpha L+\alpha\sum_j w_jB_j+\Pr(R\setminus I_0). \tag{1}
$$

证明。给定中心的绝对投影 $x$，把符号调至中心为正，并把与中心的相关调为非负。其余绝对投影写成 $|r_jx+\sigma_j E_j|$，$E_j$ 边际标准正态，整个残差向量独立于 $x$。这一表示来自正交分解及残差的整体中心对称性。

对固定残差，在 $H\setminus I_0$ 上有 $a\le x<l$。每个入选的非中心成员至少满足 $|r_jx+\sigma_j E_j|\ge a$，故必须有
$$
 E_j\ge(a-r_j l)/\sigma_j\quad\text{或}\quad E_j\le-(1+r_j)a/\sigma_j .
$$
记此条件为 $T_j$，它与 $x$ 无关。无论选了哪些成员，都有
$$
 0<p_0/\alpha-L\le\sum_j w_j\mathbf1_{T_j}.
$$
给定残差，$p_0$ 仍为均匀变量。整个允许区间的概率至多为右边乘 $\alpha$。对残差取平均得 (1)。这里即使同一中心能与许多不同的集合一起成功，仍然只计算一次区间长度。

对于单个伙伴 $j$，若只用这两项且保留原权重，联合成功而两者均未单独成功的概率也至多为 $\alpha w_j B_j$。证明中直接把求和范围缩到该伙伴即可，仍可用原 $a$。

## 2　不含中心的成功集

将 $R$ 中所有成功集取并，记其归一化质量为 $q$，空时记为零。记 $R_j$ 为 $j$ 属于此并的事件。设 $A=z_\beta\ge2,\ u_j=z_{\beta v_j}$，定义
$$
 A_j=\bar\Phi((l-r_j A)/\sigma_j).
$$
有绝对常数 $C$ 使
$$
 \Pr(R\setminus I_0)
 \le\beta\left[1-\sum_j v_j A_j+C\beta\sum_j v_j u_j^4\right].
 \tag{2}
$$
也有 $\Pr(R)\le\beta[1+C\beta\sum_j v_j u_j^4]$。

下面直接给出短证明。固定 $j$，以 $x=|Z_j|$ 为参考，写各绝对投影为 $|r_k'x+V_k|$，$r_k'=|\rho_{jk}|$。相应残差向量仍独立于 $x$。在 $R_j$ 上 $x\ge A$，故 $I_0^c$ 必须满足 $V_0<l-r_j A$，这是一个概率为 $1-A_j$ 的纯残差事件。

置 $c=u_j^{-2}$。在轻项系统中只允许 $r_k'\ge c$ 且正向投影 $r_k'x+V_k$ 达标者，使用归一化权重 $v_k$。设含 $j$ 的局部最大成功质量为 $Q(x)$，无则为零。固定残差时 $Q$ 不减，首次正值位置 $X\le u_j$，且 $Q(X)\ge G(X)/\beta$。在 $x\ge X$ 时 $q\ge Q(x)$，于是对每个残差
$$
 \int_X^\infty\frac{2\phi(x)}{\beta Q(x)}\,dx\le1 .
$$
加上纯残差条件后，这一部分对 $\beta^{-1}\mathbb E[\mathbf1_{R_j\setminus I_0}/q]$ 的贡献至多为 $1-A_j$。

在 $x<X$ 且 $R_j$ 成立时，按 $s^2=A^2+n,\ t^2=s^2+1,\ n\ge0$ 整数，对 $z=z_{\beta q}$ 取 $s\le z<t$。这里 $s\le z\le x\le u_j$。从最大成功集中删去不符合局部条件的成员，保留质量 $q_+$，含 $j$。删去者需满足 $|V_k|\ge s-1/u_j$，故
$$
 1-q_+/q\le M_s=\frac{\beta}{G(t)}
 \sum_k v_k\mathbf1_{\{|V_k|\ge s-1/u_j\}},\qquad
 \mathbb E M_s\le C\beta .
$$
最后用各残差方差至多 1，以及风险率上界 $x+1/x$ 在 $[s-1/u_j,t]$ 的积分有界。若 $M_s<1/2$，把 $x$ 提高 $(z_{\beta q_+}-z)/c$ 后，保留部分足以成功，所以
$$
 0<X-x\le\frac{\log(q/q_+)}{cs}\le\frac{2M_s}{cs}.
$$
此段的积分密度 $2\phi(x)/(\beta q)\le2\phi(s)/G(t)\le Cs$。若 $M_s\ge1/2$，直接用整段积分至多 $G(s)/G(t)\le C$。两种情形都至多贡献 $CM_s/c$。共至多 $1+u_j^2$ 段，取平均即得每行额外误差至多 $C\beta u_j^4$。乘 $v_j$ 后求和，用 $\sum_j v_j\mathbf1_{R_j}/q=\mathbf1_R$ 即得 (2)。不加纯残差条件就得到关于 $\Pr(R)$ 的断言。空集上的分式一律按零计。这里仅在 $x<X$ 的部分丢弃残差条件。

## 3　251 的首项

沿用 [251 的模型及式 (1)](251-heavy-obstruction.md)，记 $T=N\Pr(I_0\cap I_1)=\alpha^{h+o(1)}$。全部轻项与中心有相同的固定相关 $r$，$l/a\to1$。故
$$
 \alpha\sum_j w_j B_j\le\alpha^{1+\gamma-b+(1-r)/(1+r)-o(1)}=o(T).
$$
这里的指数超过 $2.07878$。由第 1 节末尾的单伙伴界，中心与轻项的两项余量之和为 $T+o(T)$。轻项之间的余量和至多为 $\alpha^{d+o(1)}=o(T)$，故 $D\sim T$。

再令 $J=\bigcup_{j=1}^N I_j$。由 Bonferroni，
$$
 \beta-o(T)\le\Pr(J)\le\beta,\qquad
 T-o(T)\le\Pr(I_0\cap J)\le T.
$$
两处都只需减去全部轻项两两交集。第 2 节给出 $\Pr(R)\le\beta+o(T)$，因为 $u_j=O(a)$ 且 $2(1+\gamma-b)>2.57$。由 $J\subseteq R$ 知 $\Pr(R\setminus J)=o(T)$。又有 $\Pr(H\setminus I_0)=o(T)$，故
$$
 F=\Pr(H\cup R)=\Pr(I_0\cup J)+o(T)
 =\alpha-T+o(T).
$$
综上，
$$
 \boxed{\qquad \alpha-F\sim D\sim N\Pr(I_0\cap I_1).\qquad}
$$
这一步对照 251 的发散结果，说明把中心的可用区间合在一起后，可以恢复两项余量给出的首项。以上数值间隔见 [精确检查](../results/anchor-gap-checks.txt)。该渐近等式只对 251 的模型作出断言。
