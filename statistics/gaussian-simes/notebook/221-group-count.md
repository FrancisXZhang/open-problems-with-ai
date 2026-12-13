# 221　先按近乎重合的组计数，跨过权重指数二分之一

2026-12-13。解析证明草稿，未独立复核。前几篇的参数只允许 $0<\gamma<1/2$。这里改变近乎重合时的处理方式。首先只为计数选取各组代表，系统本身还没有合并。本文给出严格反例的必要条件，下一篇再比较实际合并的得失。

## 1　参数和旧估计

固定 $\gamma=101/200=0.505$，令 $\alpha\downarrow0,\ w_0=\alpha^\gamma$。假设有一列严格反例，各正权重之和为 1，每项至少为 $w_0$。排除完全重合或反号的方向，因为它们可以无损合并。使用 [217](217-standalone.md) 第 1、2 节记号，特别是 $a=z_\alpha$，$X$ 为选定参考项的局部首次成功位置，$b_i$ 为其中位数，$P_i=G(b_i)/\alpha$。这里 $P_i$ 与两项余量 $P_{ij}$ 含义不同。取 $c=(2a)^{-2}$，有 $z_{3\alpha w_0/4}<1.23a$ 对充分小的水平成立，因为 $1+\gamma<1.23^2$。

217 第 2 节只需用 $1.23a$ 代替 $1.2a$，其 $2a$ 截断、带宽和正交分解均不变。由该节式 (2) 至 (4)，对每个参考项 $i$ 有
$$
\begin{aligned}
&\sum_i w_iD_i\le K a^4\alpha,\qquad
 D_i\le K a^4\alpha^{1-\gamma},\qquad
 \mathbb E|X-b_i|\le K a^2 D_i,\\
&D_i\ge k a^{-K}e^{-\lambda(r_{ij})b_i^2/2}
\min(\sigma_{ij},w_j/P_i)\quad (i\ne j,\ r_{ij}\ge c).
\end{aligned}\tag{1}
$$
其中 $r_{ij}=|\rho_{ij}|,\ \sigma_{ij}=\sqrt{1-r_{ij}^2}$。以下 $a$ 的固定次幂可以吸收到 $\alpha^{-o(1)}$，所有误差一致。

## 2　把高于门槛的总质量转移到窄带中

取 $d=a^{-6},\ h=a^{-10}$。仍固定参考项 $i$。本节只用允许的组外坐标 $j$，即 $r_j=r_{ij}\ge c,\ \sigma_j=\sigma_{ij}>d$。写 $v_j=b_i\sqrt{\lambda(r_j)}$，则 $v_j=b_i\sigma_j/(1+r_j)\ge ad/2$。取标准残差 $U_j$，记
$$
T_j=\{v_j-4h\le U_j\le v_j-3h\},\qquad M=\sum_j w_j\mathbf1_{T_j}.
$$
有
$$
\mathbb E\min(1,M/P_i)\le K a^K D_i.\tag{2}
$$
事实上去掉 $|X-b_i|>dh/2$ 后，带内各投影都在 $[X-5h,X-2dh]$，且 $G(X)/\alpha\le2P_i$。若其中一项已经入选，则 217 式 (1) 给出 $\Delta\ge k a d h$。否则将位置提高至 $X+5h/c$，所有带内项都达到 $X$，可同时加入原集合。由 $G(X+5h/c)/G(X)\ge1/2$ 和该式得 $\Delta\ge k\min(1,M/P_i)$。去掉的例外概率由本篇 (1) 控制，得到 (2)。

定义 $M_*=\sum_j w_j\mathbf1_{\{v_j-h\le U_j\le 4a\}}$。接下来证明
$$
\mathbb E\min(1,M_*/P_i)\le K(a/h^2)\mathbb E\min(1,M/P_i).\tag{3}
$$
取独立残差副本 $U'$ 和在 $[0,1]$ 上均匀的独立变量 $\tau$。混合后的 $\widetilde U=\tau U+\sqrt{1-\tau^2}U'$ 仍有原联合分布。给定 $U_j=u\in[v_j-h,4a]$，使 $\tau u$ 在 $[v_j-3.75h,v_j-3.25h]$ 的 $\tau$ 区间完全在 $[0,1]$ 内，长度为 $h/(2u)\ge h/(8a)$。再要求 $|U'_j|\le h/4$，就有 $\widetilde U_j$ 落带，条件概率至少为 $k h^2/a$。

给定全部 $U$，只计入 $M_*$ 中的项，令其混合后落带的质量为 $M'$。则 $\min(1,M(\widetilde U)/P_i)\ge M'/\max(P_i,M_*)$。对每个入选项使用刚才的条件概率下界并求和即得 (3)。这不要求残差之间独立，也没有把凹函数的期望换向。

## 3　中位数质量与邻域质量相当

令 $W_i(u)=\sum_{\sigma_{ij}\le u}w_j$，包含 $i$。则
$$
0.9 W_i(3d)\le P_i\le 2W_i(d). \tag{4}
$$
先证左侧。以概率 $1-o(1)$，对 $\sigma_{ij}\le3d$ 的全部项都有 $|V_j|\le 12ad$，用 $n\le\alpha^{-\gamma}$ 和标准正态尾界即可。因为 $1-r_j\le \sigma_j^2$，在 $z_{\alpha W_i(3d)}+a^{-3}$ 处这些项都达到整组门槛，$X$ 不超过该位置。中位数也有此上界，用风险率上界得左侧。

再证右侧。以概率 $1-o(1)$ 有
$$
|X-b_i|\le a^{-30},\quad \Delta\le a^{-30},\quad
\max_{j\ne i}|U_j|\le4a .
$$
由 217 式 (1) 在 $y=X$ 处的估计，$p=G(X)/\alpha$ 满足 $p\le Q(X)\le p/(1-\Delta)$，$p\ge0.9P_i$。已入选的项满足 $Y_j(X)\ge z_{\alpha Q(X)}\ge X-2a^{-31}$，最后一步用 $R\ge a$。因此若 $\sigma_j>d$，则 $U_j\ge v_j-h$。由 (1) 至 (3)，以概率 $1-o(1)$ 有 $M_*\le P_i/4$。这些事件的交集非空。在其中 $W_i(d)\ge Q(X)-M_*\ge0.65P_i$，给出 (4)。

## 4　得到真正的分组及组内距离

$\sigma_{ij}$ 满足三角不等式。用投影单位向量 $u_i$，有 $\sigma_{ij}=\|u_iu_i^\top-u_ju_j^\top\|_F/\sqrt2$。若 $\sigma_{ij}=s\le d$，取所有满足 $\sigma_{ik}\le d$ 的 $k$。由 (4) 有
$$
P_k\le2W_k(d)\le 2W_i(3d)\le 5W_i(d).
$$
对每个这样的 $k$，它到 $i,j$ 之一的距离至少为 $s/2$，至多为 $2d$。若 $s>0$，对该伙伴用 (1)，指数因子有固定正下界。乘 $w_k$ 并求和，有
$$
K a^K\alpha\ge\min(W_i(d)s,w_0).
$$
由于 $w_0\gg a^K\alpha$，得 $s\le K a^K\alpha/W_i(d)\ll d$。因此关系 $\sigma_{ij}\le d$ 具有传递性，给出互不相交的组。记组 $C$ 的权重为 $W_C$，其直径为 $s_C$，则
$$
W_Cs_C\le K a^K\alpha,\qquad 0.9 W_C\le P_i\le2W_C\quad(i\in C). \tag{5}
$$
这一步使用组内全部参考项的余量。单独一个 $D_i$ 的上界不足以推出这些结论。

## 5　对不同的组使用窄带估计

选每组中 $D_i$ 最小者作代表，记 $\widehat D_C=D_i+\alpha^{100}$。有 $\sum_C W_C\widehat D_C\le\alpha^{1-o(1)}$。以下 $r_{CB}$ 表示两位代表之间的绝对相关，$x_C=1+\log W_C/\log\alpha$，$\delta=1/1000$。先只用 $r_{CB}\ge\delta$ 的边。以 $C$ 的代表 $i$ 为参考，$B$ 的代表 $j$ 定义第 2 节同一事件 $T_j$，这时 $\sigma_{ij}>d$。对任意这些伙伴组的子集 $\mathcal J$，有
$$
\mathbb E\min\Big(1,\sum_{B\in\mathcal J}(W_B/W_C)\mathbf1_{T_j}\Big)
\le K a^K\widehat D_C .\tag{6}
$$
这里 $j$ 随 $B$ 变化。逐组把方向调号成与其代表正相关，距离至多 $\sqrt2 s_B$。因 $r_{CB}\ge\delta$，整组对参考方向调号时会使用相同的符号，且全部斜率至少 $\delta/2$。各残差之差的标准差至多 $\sqrt2 s_B$，斜率之差也至多 $\sqrt2 s_B$。由 (5) 和一维正态尾界，除去概率小于 $\alpha^{100}$ 的残差后，所有涉及的成员在 $a\le x\le2a$ 内与各自代表的投影之差至多 $dh/4$。这是因为 $s_B\le\alpha^{1-\gamma-o(1)}$ 且项数至多 $\alpha^{-\gamma}$。

按第 2 节证明 (2) 的步骤，当 $|X-b_i|\le dh/2$ 且 $T_j$ 成立时，整组投影落在 $[X-6h,X-dh]$。若一个带内成员已成功，使用 $\Delta\ge k a d h$。若均未成功，提高 $12h/\delta$ 即可把所有带内组加入。用 (5) 比较 $P_i$ 与 $W_C$，并将两种例外概率加回，得到 (6)。

由 (5)，$b_i^2/2=x_C\log(1/\alpha)+O(\log a)$。所以 $P(T_j)=\alpha^{x_C\lambda(r_{CB})+o(1)}$。若 $x_C\le x_B$，单用伙伴 $B$，由 (6) 乘 $W_C$ 得
$$
E_{CB}=x_B+x_C\lambda(r_{CB})\ge2-o(1).
$$
这对强边一致成立，从而 $\max_{C\ne B}r_{CB}\le\gamma+o(1)<0.51$。分格后的两事件交集仍有 218 式 (2)，因为这是代表之间的标准化残差相加所得，正态分位数估计只需上述 $b_i$ 的渐近式。

## 6　把全矩阵计数延伸到 $0.51$

在 218 第 1、2 节将 $x_i\le1.5,r_{ij}\le0.5$ 放宽为 $x_i\le1.51,r_{ij}\le0.51$。第一计数界改为 $\alpha^{-0.51}$，第二界的函数改为
$$
b_+(t)=\min(0.51,3.02/(1+t)-2).
$$
当 $t\le\delta$ 时用第一界即可，在 $t>\delta$ 时用两界之小。与 $b(t)=\min(0.5,3/(1+t)-2)$ 相比，增加量至多 $0.02$，这里允许 $b(t)$ 在 $t>0.5$ 时取负值作为代数比较。

218 式 (4) 对原 $b(t)$ 的差 $1/40$ 仍成立。$t\le1/5$ 的计算不变。$t\ge1/5$ 时 $J$ 对 $t$ 的导数至少 $1-4(0.51)^2+2/5>0.35$。$t\le1/3$ 时仍用 $0.048/(16/9)>1/40$。$t\ge1/3$ 时改用 $[0.048+0.35(1/3-1/5)]/1.51^2>1/40$。于是相对 $b_+$ 的差仍有 $1/200$。直接应用该篇二阶矩的移项论证，得到
$$
\boxed{\displaystyle
\sum_{C<B:\ r_{CB}\ge\delta}\alpha^{E_{CB}-2}\le\alpha^{-o(1)} .}\tag{7}
$$
不需要先证明真实合并无损，也未假设合并后的系统仍是反例。
