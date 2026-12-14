# 479　用一个公共凸集选择截止时间

2026-12-14。解析证明草稿，待独立复核。沿用 [478](478-late-crossings.md)。本篇不要求 $v$ 小。

## 1　一个有界计数区域

固定 $B>2e$ 和 $0<\delta<1/2$。定义
$$
 S_i(u)=e^u(W_i-u)_+,\qquad
 K=\left\{Y:\sup_{u\ge0}\sum_i w_i S_i(u)<B\right\}.
$$
各项是输入的偶凸函数，因为 $T$ 递增且凸，见 [460 第 2 节](../459-465/460-simultaneous-cutoffs.md)。在任意紧邻域内只需对有界闭区间取上确界，故该上确界连续，$K$ 是中心对称开凸集。由 [306 第 3 节](../305-309/306-smoothed-maximal.md) 的停止比较，
$$
 \Pr(K^c)\le1/B,\qquad K\subseteq\{\mathcal M\le eB\},
 \qquad \Pr(\mathcal M>l)\le e/l\quad(l>0). \tag{1}
$$
具体地，$W_i$ 服从单位指数分布，$S_i(u)$ 均值为 1。对任意中心对称开凸集 $C$，由截面单调性，
$$
 \mathbb E[\mathbf1_C S_i(u)]
 =\int_0^\infty e^{-v}\Pr(C\mid W_i\ge u+v)\,dv
$$
随 $u$ 不增。在 $C$ 上作有限网格首次过线比较，再加密并从下方逼近门槛即可。$t\ge1$ 时 $H(t)\le e\sum_iw_i S_i(t-1)$，余下 $H(t)\le e$。

对每个 $i$ 选定 $s_i\ge1$ 使
$$
 \Pr(K\mid W_i\ge s_i)=\delta .\tag{2}
$$
左侧随门槛连续且不增，在 1 处至少为 $1-e/B$，当 $e^{s_i}w_i>eB$ 时为零。各 $s_i$ 可分别选出。由于截面概率随绝对投影不增，
$$
 K_i=\{V\in a_i^\perp: V+z(s_i)a_i\in K\}
 \quad\text{在正交补的标准高斯下概率至少为 }\delta .\tag{3}
$$
这里使用按截面直接积分的版本。

## 2　过晚项

对任意 $l>0$，
$$
 \Pr\left\{\exists t\ge0:
 H_{\{i:s_i+1\le t\}}(t)\ge l\right\}
 \le 1/B+e\delta/l .\tag{4}
$$
在 $K$ 内按 $u$ 递增检查 $\sum_{s_i\le u}w_i S_i(u)$，在 $u=s_i$ 加入第 $i$ 项。在以前未停止的区域上，原有各项的积分不增加，因为这个区域仍是中心对称开凸集。加入一项的积分至多为 $w_i\mathbb E[\mathbf1_K S_i(s_i)]\le w_i\delta$，用 (2)。因此任一包含所有加入时刻的有限网格上，首次达到 $q>0$ 的概率与 $K$ 相交后乘 $q$ 至多为 $\delta$。若 (4) 的计数达到 $l$，在 $u=t-1$ 时斜坡和至少为 $l/e$。在各段内加密网格，利用右连续性并令 $q\uparrow l/e$，最后加回 $K^c$。

## 3　残差

取 $b_i=\operatorname{sgn}(Z_i)a_i$，零点任选一号，$V_i=Y-|Z_i|b_i$。给定 $Z_i$，$V_i$ 仍为正交补标准高斯。令 $K_i^\pm$ 分别为 $K_i,-K_i$，使用与 $Z_i$ 一致的符号。由 [440 式 (2) 的证明](../439-447/440-median-time.md) 对任意 $u>0$，
$$
 \Pr\{\operatorname{dist}(V_i,K_i^\pm)>u\mid Z_i\}
 \le\delta^{-1} e^{-2u^2/\pi^2},
 \qquad
 \Pr\{\mathcal M(V_i)>l\mid Z_i\}\le e/l .\tag{5}
$$
第一式对距离函数和一个独立副本取差，用副本落入截面的概率至少为 $\delta$。第二式因残差投影方差至多 1，非零投影标准化后计数只会增大，零投影在正门槛处没有贡献。
