# 33　对平面模型作局部比较，允许一条或两条主要直线

2026-12-13。与 [34](34-low-rank-two.md) 合起来是一份小水平证明草稿。34 说明如何从可能的反例中选出主要直线。本篇说明选定后怎样控制误差。尚未独立审查。

## 1　模型和记号

沿用 [18](18-coarsening.md) 的平面模型。有限条不同直线，单位代表 $u_i$，$Z_i=u_i^\top Y$，$Y$ 为二维标准高斯。$p_i=G(|Z_i|)$，$G=2\bar\Phi$，$z=G^{-1}$，$a=z_\alpha\to\infty$。正权重之和为 1，记 $b(q)=z_{\alpha q}$。集合成功指所有成员 $|Z_i|\ge b(w(S))$。所有成功集的并仍成功，空时记为空集，下文 $S$ 专指这个最大集合。$F=P(S\ne\varnothing)$。记 $d_{ij}=\arccos|u_i^\top u_j|$。

取主要直线的下标集合 $B$，其余下标集为 $I$，记 $v=w(I)>0$。若有主要直线，则将第一条记为 1，要求 $w_1\ge1/14$。三种使用方式如下。

| $B$ | $h$ | $b$ | 额外条件 |
|---|---|---|---|
| 空集 | $0.88$ | $a$ | 无 |
| $\{1\}$ | $0.88$ | $b(v)$ | 无 |
| $\{1,2\}$ | $0.74$ | $b(w_2+v)$ | $d_{12}>D$ 且 $v/w_2=o(1)$ |

这里 $D=2\arctan h$。表中 $b$ 带括号时是函数，单独写时是指定门槛。第三种下 $v/w_2=o(1)$ 沿反例序列解释。以下常数不依赖项数、权重和方向。为方便追踪指数，令
$$
\eta=\begin{cases}0.37&h=0.88,\\0.26&h=0.74.\end{cases}
\qquad\text{均有 }\eta<h^2/2 .
$$

## 2　每条直线的局部规则

对每个 $i$，令 $x=|Z_i|$，取独立的标准正态 $W$ 为 $Y$ 沿 $u_i$ 正交方向的分量乘 $\operatorname{sign}(Z_i)$。取每条直线相对 $u_i$ 的锐角代表，写出带符号角 $\theta_{ij}\in[-\pi/2,\pi/2]$。于是 $|Z_j|=|x\cos\theta_{ij}+W\sin\theta_{ij}|$。包含 $i$ 自身。

若 $B$ 非空且 $d_{i1}>D$，取
$$
D_i^{\rm ang}=\min(D,2\arctan(a/b)).
$$
其余取 $D_i^{\rm ang}=D$。局部规则只保留 $d_{ij}\le D_i^{\rm ang}$ 的项，并用
$x\cos\theta_{ij}+W\sin\theta_{ij}$ 本身过门槛。保留原始权重。任一局部成功集也是全局成功集。

固定 $W$，局部最大成功集随 $x$ 不减。记 $X=X_i(W)$ 为 $i$ 首次入选的 $x$，在 $x\ge X$ 时 $Q(x)$ 为局部最大成功集质量，$p=G(X)/\alpha$。有 $a\le X\le b(w_i)$，$Q(X)\ge p$。记
$$
f_i=\frac{w_i{\bf1}_{x\ge X}}{Q(x)},\quad
\delta_i(W)=1-\int_X^\infty\frac{2\phi(x)}{\alpha Q(x)}dx,\quad
D_i=E\delta_i .
$$
未入选时份额取零。记号 $D_i$ 是亏量，与角度 $D_i^{\rm ang}$ 分开。由 $Q$ 不减，
$$
0\le1-\frac p{Q(X)}\le\delta_i\le1,\qquad
E f_i=\alpha w_i(1-D_i). \tag{1}
$$

对于 $B\ne\varnothing$ 且 $d_{i1}>D$，定义
$$
H_i=\frac{E[{\bf1}_{\{|Z_1|\ge b(w_1)\}}f_i]}{\alpha w_i}.
$$
其余 $H_i=0$。只在 $i\in I$ 时计入此项。

**比较式。** 在上表对应的范围内，对充分大的 $a$，
$$
\boxed{\quad F\le\alpha-\alpha\sum_{i\in I}w_i(D_i+H_i)
                +\alpha v e^{-\eta a^2} .\quad} \tag{2}
$$
由此，若 $F>\alpha$，在 $I$ 的归一化权重下 $D_i+H_i$ 的平均严格小于 $e^{-\eta a^2}$。最后一项的 $v$ 对下文归约极其重要。

## 3　局部规则未覆盖的事件

取每个 $u_i$ 与本次 $Y$ 内积为正的代表。若 $S$ 中每对这样的代表的向量角（取 $[0,\pi]$ 内）均不超过 $D$，且在 $B\ne\varnothing$、$1\notin S$ 时都不超过 $2\arctan(a/b)$，称为正常。空集也正常。其余为事件 $E$。当 $1\in S$ 且正常时，$S$ 内每个 $i$ 的 $d_{i1}\le D$，所以用全宽度 $D$。在正常事件上 $S$ 的每个成员的局部规则都能以整个 $S$ 成功，故 $\sum_i f_i={\bf1}_{S\ne\varnothing}$。

记 $R_B$ 为仅取 $B$ 时的拒绝事件，门槛沿用原权重，$A_j=\{|Z_j|\ge b(w_j)\}$。正常事件上 $S$ 不可能同时包含两条主要直线，故 $\mathbf1_{R_B}=\sum_{j\in B}{\bf1}_{A_j}$。若 $i\in I$ 且 $d_{i1}>D$，则 $A_1$ 与 $f_i>0$ 同时发生必在 $E$ 内。对于每个 $j\in B$，其局部规则排除了其他主要直线，故 $f_j\ge{\bf1}_{A_j} w_j/(w_j+v)$。合起来得到
$$
\begin{aligned}
F-P(R_B)
&\le E\left[\sum_i f_i-\sum_{j\in B}{\bf1}_{A_j}\right]
-\alpha\sum_{i\in I} w_i H_i\\
&\quad+P(E\setminus R_B)+
\sum_{j\in B}\frac{v}{w_j}P(E\cap A_j). \tag{3}
\end{aligned}
$$
这是逐样本的比较。在 $E$ 上，左端对应指示量至多 $\mathbf1_{E\setminus R_B}$。扣除 $H_i$ 对应的项后，其余非主要直线仍贡献非负值，主要直线的差额由最后一项控制。正常事件上各项精确相等。由 (1)，第一行的首个期望至多 $\alpha v-\alpha\sum_{i\in I}w_iD_i$。

## 4　没有仅靠主要直线拒绝时的误差

给定 $Y$ 的方向 $\theta$，各直线无向距离 $s_j\in[0,\pi/2]$。固定集合 $T$，写 $s=\max_{j\in T}s_j$。条件于方向，$T$ 成功的概率为
$$
K(q,s)=\exp[-b(q)^2\sec^2 s/2],\qquad q=w(T).
$$
在 $q=0$ 或 $s=\pi/2$ 时取零。去掉全部 $I$ 的成员后，最差角度至多为 $s$。因此 $T$ 成功且 $R_B$ 不发生的条件概率至多为 $K(q,s)-K(w(T\cap B),s)$。所有集合的成功条件都是半径下界，所以在给定方向的任意候选集合族中，上述差只需取最大，不需把各候选的概率相加。

对违反第一种角度限制的 $T$，必有 $s>\arctan h$。对违反第二种限制且 $1\notin T$ 的 $T$，必有 $s>\arctan(a/b)$，且 $q\le1-w_1$。分别使用如下统一记号。第一种取 $b_0=a,\ t_0=h a$，第二种取 $b_0=b,\ t_0=a$。则 $s\ge\arctan(t_0/b_0)$，$b(q)\ge b_0$。对 $0<q'\le q$，
$$
K_q(q',s)=\alpha\sqrt{\pi/2}\ b(q')\sec^2s\,e^{-b(q')^2\tan^2s/2}.
$$
因为 $b_0\tan s\ge t_0>1$，把 $b(q')$ 换成 $b_0$ 给出上界。又因 $b_0\ge\sqrt2$，所得上界随 $s$ 不增。用 $s\ge\max(s_j,\arctan(t_0/b_0))$ 对每个 $j\in I\cap T$ 估计，得到
$$
K(q,s)-K(w(T\cap B),s)
\le C\alpha\sum_{j\in I} w_j b_0\sec^2 s_j^*\,e^{-b_0^2\tan^2 s_j^*/2},
\quad
s_j^*=\max(s_j,\arctan(t_0/b_0)).
$$
右侧与候选 $T$ 无关。每一项的角度平均（去掉 $C\alpha w_j$）至多 $C(1+t_0)e^{-t_0^2/2}$。在截断区用 $b_0\arctan(t_0/b_0)\le t_0$ 和 $t_0/b_0\le1$，其余区间用 $u=b_0\tan s_j$ 积分。这个步骤避免留下可能无界的因子 $b/a$。在 $E$ 上，实际 $S$ 是上述两类中至少一类的成功集合。于是
$$
P(E\setminus R_B)\le C\alpha v (1+a)e^{-h^2 a^2/2}. \tag{4}
$$

## 5　主要直线的损失

若 $1\in B$，在 $E\cap A_1$ 上 $1\in S$，必是第一种角度限制被违反。因此 $\|Y\|^2\ge a^2+h^2 a^2$。由平面半径尾概率、$w_1\ge1/14$ 和正态尾界，
$$
\frac v{w_1}P(E\cap A_1)\le C\alpha v(1+a)e^{-h^2a^2/2}. \tag{5}
$$

剩下只需处理 $B=\{1,2\}$。先看 $E\cap A_2$ 中 $1\notin S$ 的部分。两种角度限制任一被违反都要求 $\|Y\|^2\ge b^2+h^2 a^2$，因为 $b\ge a$。但是 $b$ 可以非常大，需再利用 $A_2$。写 $b_2=b(w_2)$。由 $-\frac{d}{dt}\log G(t)\ge t$，
$$
0\le b_2^2-b^2\le2\log(1+v/w_2)=o(1).
$$
给定 $A_2$，非负随机变量 $Z_2^2-b_2^2$ 的尾概率至多为 $e^{-s/2}$（门槛为 $s\ge0$），所以它被两自由度卡方随机变量随机支配。正交方向仍为独立标准正态，故 $\|Y\|^2-b_2^2$ 被三自由度卡方随机变量支配。其尾界由密度积分得到，故
$$
\frac v{w_2}P(E\cap A_2,\ 1\notin S)\le C\alpha v(1+a)e^{-h^2a^2/2}. \tag{6}
$$

当 $1\in S$ 时，$|Z_1|\ge a$。记 $J=P(A_1\cap A_2)$，有
$$
P(|Z_1|\ge a,\ A_2)\le C_0 J . \tag{7}
$$
确实，给定 $Z_2$，第一坐标是均值任意、标准差 $\sin d_{12}\ge\sin D$ 的正态。以均值绝对值所在的方向计单侧，双侧尾至多为该侧两倍。门槛从 $a$ 提到 $b(w_1)\le a+\log(14)/a$，标准化门槛增长 $O(1/a)$，且途中始终小于 $C a$。正态风险率在 $(-\infty,Ca]$ 上至多 $C'(1+a)$，故该侧尾概率之比有绝对上界。条件积分即得 (7)。

**用二元余量吸收 (7)。** [18 第 5 节](18-coarsening.md) 的二元不等式给出 $P(R_B)\le\alpha(w_1+w_2)$。另外
$$
P(R_B)\le \alpha(w_1+w_2)-J+C\alpha w_2(1+a)e^{-h^2a^2/2}. \tag{8}
$$
因为单项并集概率等于前两项。两项共同成功而单项均未成功的概率至多为第 4 节的角度增量，具体用 $T=\{1,2\}$，去掉第 2 项，$s\ge d_{12}/2>\arctan h$。在 (8) 和二元不等式之间取凸组合，给 (8) 的系数取 $C_0 v/w_2$，对足够大的 $a$ 不超过 1。于是
$$
P(R_B)+C_0(v/w_2)J
\le\alpha(w_1+w_2)+C'\alpha v(1+a)e^{-h^2a^2/2}.
$$
结合 (3) 至 (7)，总误差至多 $C''\alpha v(1+a)e^{-h^2a^2/2}$，由 $\eta<h^2/2$ 得 (2)。只有一条或没有主要直线时不需要 (6) 至 (8)，$P(R_B)=\alpha(1-v)$。
