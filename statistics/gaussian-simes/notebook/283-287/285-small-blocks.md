# 285　有限个很接近的方向能留下多少余量

2026-12-13。解析证明草稿。为去掉 [284](284-singular-components.md) 的两两分离条件，先在一个小组内计算，再用 [286](286-block-crossings.md) 比较涉及其他组的变化。与 284 相比，这一分支要更严格地限制组重比。

固定 $L,H_0\ge1$。令
$$
\begin{gathered}
 U=L+2,\quad B=\lceil4H_0\rceil+2,\qquad
 d=\frac1{100B\sqrt U},\qquad d'=\frac d{100\sqrt U},\\
 \eta=d^2/100,\qquad \zeta=(d')^2/1000 .
\end{gathered}
$$
用 $t_i=\alpha w_i,\ \sum_i w_i=1,\ m\le\alpha^{-L},\
 w_{\max}/w_{\min}\le\alpha^{-\zeta}$。因此
$$
 \alpha^U\le t_{\min},\qquad t_{\min}\ge t_{\max}\alpha^\zeta,\qquad
 m t_{\max}\le\alpha^{1-\zeta}.
$$
设 $r_{ij}=|\rho_{ij}|,\ \sigma_{ij}=\sqrt{1-r_{ij}^2}$。对某个足够小的固定 $\delta\le1/2$ 假定 $\sum_{j\ne i:r_{ij}\ge\delta} r_{ij}^2\le H_0$。无需任意两项分离。距离 $\sigma$ 是两条直线对应正交投影之差的 Frobenius 范数除以 $\sqrt2$，满足三角不等式。

## 1　两种处理

先按 $\sigma_{ij}\le d$ 连边，取连通分量。每个分量至多 $B$ 个位置。否则从一个顶点开始，能沿树选出 $B$ 个其他顶点，距起点都至多 $Bd$，相关至少为 $1/2$，与行条件矛盾。故每个分量直径至多 $Bd$，不同分量间距离大于 $d$。

* 分量内若有一对满足 $\alpha^\eta\le\sigma_{ij}\le d'$，保留该分量作为一整个组，记作第一类。
* 其余分量内部再按 $\sigma_{ij}<\alpha^\eta$ 连边，得到第二类组。每组直径至多 $B\alpha^\eta$，不同组间距离大于 $d'$，因为缺少中间区间内的对。记第二类组 $C$ 的直径为 $s_C$。

设 $F_C$ 为只允许本组成员时的拒绝概率，保留原质量，$E_C=t(C)-F_C$。下面证明
$$
 \begin{aligned}
 E_C &\ge t_{\max}\alpha^{2\zeta+\eta+U(d')^2+o(1)}
               &&\text{第一类},\\
 E_C &\ge t_{\max}s_C\alpha^{2\zeta+o(1)}
               &&\text{第二类}. \tag{1}
 \end{aligned}
$$
$o(1)$ 可取与具体组无关的同一正函数，趋于零。第二式保留任意小的 $s_C$，没有在它上面截断。

## 2　同向的局部规则

对每个中心 $i$，按 [217 第 2 节](../217-standalone.md) 以其投影绝对值 $x$ 为自变量，调号后同组邻居投影为 $Y_j(x)=r_{ij}x+\sigma_{ij}U_j$。$U_j$ 是独立于 $x$ 的边际标准正态，彼此可任意相关。零距离时直接令 $Y_j=x$。规则只保留邻居正向过线的集合。设 $Q_i(x)$ 为包含 $i$ 的最大成功集的**质量**（此处已含 $\alpha$），没有则取 0。它单调不减，首次正值位置记为 $\tau$，$G=2\bar\Phi,\ z_q=G^{-1}(q)$。设 $p=G(\tau)$，
$$
 \Delta=1-\int_\tau^\infty\frac{2\phi(x)}{Q_i(x)}\,dx,\qquad D_i=\mathbb E\Delta .
$$
由 $Q_i(\tau)\ge p$，有 $0\le\Delta\le1$ 且
$$
 \Delta\ge\frac{G(y)}{G(\tau)}(1-p/Q_i(y))\quad(y\ge\tau).
$$
令 $b_i$ 为 $\tau$ 的中位数。所有斜率至少为 $1/2$，故由 217 第 2.2 节得
$$
 \mathbb E|\tau-b_i|\le C D_i .
$$
具体可在该节中用 $t(C)$ 作为水平，$t_j/t(C)$ 作为权重，邻域扩张只需斜率下界 $1/2$。此处 $z_{t(C)}\le b_i\le z_{t_i}$，因而 $b_i$ 介于 $a=z_\alpha$ 和 $C_U a$ 之间。该集中估计不使用该篇关于检验数的假设。

取同组 $\sigma=\sigma_{ij}>0$，$r=r_{ij}$，$h=\sigma/(200 b_i)$。令
$$
 T=\{(1-r)b_i-4h\le \sigma U_j<(1-r)b_i-3h\}.
$$
其概率至少为 $c b_i^{-1}\exp[-b_i^2(1-r)/(2(1+r))]$。在 $T$ 上，若 $|\tau-b_i|\le h$，则 $\tau-5h\le Y_j(\tau)\le\tau-2h$。若 $j$ 已入选，则 $Q_i(\tau)\ge G(\tau-2h)$，故 $\Delta\ge c b_i h$。若未入选，在 $y=\tau+1/(20b_i)$ 处 $Y_j(y)\ge\tau$，可将 $j$ 加入原集合，$Q_i(y)\ge p+t_j$，故 $\Delta\ge c t_j/t(C)$。若 $T$ 中至少一半的概率满足 $|\tau-b_i|>h$，则用上述中位数界。否则用另外一半上的两个下界。综上，
$$
 t_i D_i\ge c t_i b_i^{-2}\,\sigma\frac{t_j}{t(C)}
          \exp[-b_i^2(1-r)/(2(1+r))].
$$
因为 $b_i^2\le2U\log(1/\alpha)$ 及 $(1-r)/(1+r)\le\sigma^2$，右边至少为
$$
 t_{\max}\,\sigma\,\alpha^{2\zeta+U\sigma^2+o(1)}. \tag{2}
$$
这里 $t_j/t(C)\ge\alpha^\zeta/B$。

## 3　异号误差

原规则的最大成功集成员按各自质量占该集质量的比例分配拒绝指示。若某成员 $i$ 看到其他所有入选成员同向，则它的份额等于同向规则的份额。无论是否同向，只要 $Q_i>0$，原规则给它的份额不会更多。多出的贡献必须有一对在中心调号后异向过 $z_{t(C)}$。因此
$$
 E_C\ge\sum_{i\in C}t_iD_i
   -C_B\exp[-a^2/s_C^2]
$$
其中对第一类也暂用 $s_C$ 表示直径。确实，异号对之差在调号后方差 $2(1-r)\le2s_C^2$，绝对值至少为 $2a$。直径零时误差为零，完全合并给出 $E_C=0$。

对第一类，在 (2) 选定义中的一对。$s_C\le Bd$，且 $a^2\ge\log(1/\alpha)$ 最终成立，故异号误差至多 $C_B\alpha^{10000U}$。对第二类取达到直径的一对，$U s_C^2=o(1)$。对 $0<s_C\le B\alpha^\eta$，$\exp(-a^2/s_C^2)/s_C$ 随 $s_C$ 增大，故一致小于 $\alpha$ 的任意预定正幂。与 $t_{\max}\ge\alpha^U$ 合并证明 (1)。
