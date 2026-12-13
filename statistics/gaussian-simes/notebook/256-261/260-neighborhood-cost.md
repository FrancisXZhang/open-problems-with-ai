# 260　少数越线成员和多组共同成功的代价

2026-12-13。解析证明草稿，待独立复核。使用 [259](259-neighborhood-overlap.md) 的全部记号。下文的 $d=a^2 S$ 和 $d_i=a^2 R_i$ 是确定量，与 257 的邻域半径无关。全程假定 $S>0$。目标是估计 259 式 (6) 的后两项。

## 1　只有一组有保留成员参加

先限制到 $\mathcal G$、$I=1,n_A=0$ 及 259 式 (8)。所去掉的 (8) 例外概率为 $O(\alpha^{150}S)$。用 $b=0.015a$ 和 $B\le\alpha^{30}$。由单组失败和 259 式 (3)，每个代表都满足
$$
 |Z_i|\le z(W_i)+3d_i/a\le 1.395a ,
$$
因为 $z(W_i)/a\le\sqrt{29/15}+o(1)$。若 $\mathcal J$ 为空，则 $q\le d\le\alpha^{199/200-o(1)}$，进而 $z/a\ge\sqrt{1+199/200}-o(1)>1.411$。但真实最大成功集的质量 $q\ge G(4a)/\alpha\ge\alpha^{16}$，故其中至少有一个成员与代表偏差至多 $b$。其代表满足 $|Z_i|\ge z-b>1.396a$，矛盾。所以只需看 $\mathcal J=\{i\}$。

记 $z_i=z(W_i),\ x=|Z_i|$。有 $q\le W_i+d$，某个保留成员入选，且单组失败。于是
$$
 z_i-o(1/a)\le z-d_i/a\le x\le z_i+3d_i/a,\qquad
 z_i-o(1/a)\le z\le z_i+4d_i/a . \tag{1}
$$
上界或由 $x<z_i$ 直接成立，或用 259 式 (3)。左端用 $d/W_i=o(1)$。因此 $q\ge W_i/2$，且 $x$ 的密度在 (1) 中至多为 $C a\alpha W_i$。

以 $x$ 为参考，给定正交残差，按组 $i$ 的正向符号取投影。对另一组的代表 $j$ 记其调号投影为 $r_{ij}x+U_{ij}$。如果该组有成员入选且与代表的偏差不超过 $b$，则 $|r_{ij}x+U_{ij}|\ge z-b$。由 (1)，这一事件蕴含只含残差的条件
$$
 E_{ij}=\{|U_{ij}|\ge(1-r_{ij})z_i-b-3/a\}.
$$
另记 259 式 (7) 中的 $B_i^*$，令
$$
 M_i=B_i^*+\sum_{j\ne i}W_jd_j\mathbf1_{E_{ij}} .
$$
入选者中，除去组 $i$ 的正向达标项，剩余总质量 $m'$ 同时满足 $m'\le M_i$ 和 $m'\le B+d=o(W_i)$。这是因为其他组只能有未保留项参加，本组逆向达标者一定偏离代表超过 $b$。不要求 $M_i$ 本身很小。

记 $\tau_i$ 为固定残差时，组 $i$ 内首次出现正向成功集的参考位置。这里只在该组内寻找任意成功集，不要求代表也参加。所有组内正向斜率都超过 $1/2$，故 $\tau_i$ 存在且与 $x$ 无关。真实单组失败保证 $x<\tau_i$。剩下的正向达标项质量为 $q-m'$，故
$$
 0<\tau_i-x\le2(z(q-m')-z(q))\le C M_i/(aW_i).
$$
最后用 $q\ge W_i/2,\ m'=o(W_i)$。在 (1) 的区间内积分，按 $i$ 求和，得到该部分概率上界 $C\alpha\sum_i\mathbb E M_i$。

这里需要固定被求和的**第二个**位置 $j$。对每个 $i\ne j$，由 $r_{ij}<0.95$ 及 $z_i/a=\sqrt{x_i}+o(1)$，
$$
 \Pr(E_{ij})\le\alpha^{x_i\lambda(r_{ij})-0.043-o(1)} .
$$
事实上门槛为正，平方后损失至多 $2\sqrt U\cdot0.015/(1+r_{ij})+o(1)<0.043$。按 $x_i,r_{ij}$ 分格，强边由 258 式 (5) 的全矩阵计数和 $J\le\max(x_i,x_j)+\lambda(r_{ij})\min(x_i,x_j)$ 得
$$
 2-J(x_i,x_j,r_{ij})+x_i\lambda(r_{ij})-0.043\ge 1/15-0.043 .
$$
弱边由 $n\le\alpha^{-\gamma}$ 和 $\lambda(\delta)-\gamma-0.043>0.02$ 处理。故 $\sup_j\sum_{i\ne j}\Pr(E_{ij})\le\alpha^{0.02}$。连同 $\mathbb E B_i^*\le\alpha^{200}S$，得
$$
 \Pr(\mathcal G,\ I=1,\ n_A=0,\ |\mathcal J|\le1)
 \le C\alpha(n\alpha^{200}S+d\alpha^{0.02})+O(\alpha^{150}S)
 =o(\alpha^{1+1/1000} S). \tag{2}
$$
这一步把少量未保留成员的贡献按实际可能出现的组求和。若直接让每个代表都得到同一份 $d$，单组时会多出因子 $n$。

## 2　至少两组有保留成员参加

现在还要求 $I^0=0$。由 259 式 (5) 及其证明，令
$$
 \eta_i=20(d_i+d/W_i),\qquad p_i'=p_i/(1+\eta_i).
$$
则 $\max\eta_i=o(1),\ \eta_i W_i\le40d=o(\alpha^\gamma)$，且 $\mathcal J$ 在 $p'$ 下成功。确实，保留成员的代表偏移至多 $d_i/a$，在门槛 $z(W(\mathcal J)+d)$ 处由风险率上界 $2a$ 得相对因子 $e^{2d_i}$，再用 $d/W(\mathcal J)\le d/W_i$。在 $\mathcal J$ 内选一个放宽后成功、大小至少二且在此范围内基数最小的集合 $T$。记 $k=|T|,\ Q=W(T)$。

若 $k\ge3$ 且 $T$ 含强边，它没有成功对，故此部分概率为 $o(D)$，见 258 第 3 节。其余先处理 $k=2$ 和 $3\le k<K=240$ 的弱集。因为 $I^0=0$，可选 $i\in T$ 使
$$
 \alpha Q<p_i\le(1+\eta_i)\alpha Q .
$$
另有 $\ell\ne i$ 满足
$$
 \alpha(Q-W_i)<p_\ell\le (1+\eta_\ell)\alpha Q .
$$
当 $k\ge3$ 时删去 $i$ 后连放宽条件也失败，得到更强的 $p'_\ell>\alpha(Q-W_i)$。当 $k=2$ 时使用未放宽的单项失败。

固定 $T,i,\ell$。第一个窄区间在正态投影坐标中的长度至多 $C\eta_i$。若 $W_i<Q/2$，第二个窄区间在投影坐标中的长度还至多为 $C W_i/Q$。对于 $k\ge3$，要用 $p'_\ell$ 的较强下界。对于 $k=2$，$W_\ell>Q/2$ 保证 $\eta_\ell Q\le80d=o(W_i)$。按 [227 第 4 节](../227-all-groups.md) 做高斯平移，上述一个或两个区间在倾斜后给额外因子 $C\eta_i W_i/Q\le C'd/Q$。每个二元边际的密度一致有界，因为绝对相关小于 $0.95$。只用一两个边际的密度，不要求全阵可逆。

**强对。** 置 $x=\min(x_i,x_\ell),\ y=\max(x_i,x_\ell),\ r=r_{i\ell}$。在每种符号下对两项取相同倾斜系数 $z(Q)/(1+r)$，阈值放宽只改变 $o(1)$ 幂次。得到
$$
 \Pr(\text{该对的两个区间条件})\le
 \alpha^{2x/(1+r)-o(1)} C d/Q
 \le\alpha^{y+x\lambda(r)+1+199/200-y-o(1)} .
$$
最后用 $Q\ge\alpha^{x-1}$。因 $y+x\lambda(r)\ge J(x,y,r)$ 且 $1+199/200-U>0.06$，对强对求和为 $o(D)$。

**弱集，包括弱对。** 对 $k$ 项用共同倾斜系数 $z(Q)/(1+(k-1)\delta)$。全部符号求和后概率至多为
$$
 C_K d\,\alpha^{-o(1)}(\alpha Q)^{k/(1+(k-1)\delta)}/Q .
$$
此式用于 $k\ge3$ 时 $k/(1+(k-1)\delta)\ge2$。对 $k=2$，$Q^{2/(1+\delta)-1}\le Q\alpha^{-2\gamma\delta}$，因为 $Q\ge\alpha^\gamma$。统一保留 $Q\alpha^{-2\gamma\delta}$，再用 $\sum_{|T|=k}W(T)=\binom{n-1}{k-1}\le n^{k-1}$。因此总概率至多为
$$
 C_K d\,\alpha^{k/(1+(k-1)\delta)-(k-1)\gamma-2\gamma\delta-o(1)}
 =o(\alpha^{1+1/1000} S).
$$
这里幂次减 1 至少为 $(k-1)(1-\gamma)-k(k-1)\delta-2\gamma\delta>0.06$。保留 $Q$ 的求和是允许每个位置都使用 $d/W_i$ 放宽的原因。

## 3　很大的弱集

若 $k\ge K$ 且 $T$ 全弱，取其中原 p 值最大的 $i$，再取含它的 $K$ 项。每项均满足 $p_j\le2\alpha$。如 259 第 4 节，给定代表 $i$ 的残差与符号，$Q_i(x)$ 为原 p 值不超过 $p_i$ 的代表总重，至多有 $n$ 种值。它至少为 $Q$，由 $I^0=0$ 及 $p_i\le(1+\eta_i)\alpha Q$ 得
$$
 0<p_i-\alpha Q_i(x)\le\alpha\eta_i,\qquad p_i>\alpha W_i .
$$
在每种符号下对选出的 $K$ 项作共同倾斜，系数为 $G^{-1}(2\alpha)/(1+(K-1)\delta)$。逆似然至多 $\alpha^{K/(1+(K-1)\delta)-o(1)}$。倾斜只改变高斯均值，参考坐标与原来的正交补依然独立。固定正交补后，由 $g(x)\ge a p_i$ 对 $x\ge a$ 成立，且 $G^{-1}(2\alpha)\ge a/2$，每个区间在投影坐标中的长度至多 $C\eta_i/W_i$。条件密度有常数上界，得额外因子
$$
 C n\eta_i/W_i\le C n d\alpha^{-2\gamma}.
$$
把 $i$ 作为第一个位置，选法至多 $n^K$。因 $K/(1+(K-1)\delta)-(K+3)\gamma>10$，总和为 $o(\alpha^{1+1/1000}S)$。这一步不论 $S$ 多小都保留它的一次因子。

由三部分、259 式 (4)、(6)、(9)，可得
$$
 \boxed{\ \mathbb E H\le o(\alpha^{1+1/1000} S+D).\ } \tag{3}
$$
以上仍依赖代表系统的强三元组和弱集比较。这里只对极小的组内扰动另外使用了前缀区间。
