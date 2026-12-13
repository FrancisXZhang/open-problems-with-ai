# 240　按中心方向分配份额及强边计数

2026-12-13。证明草稿，待独立复核。目标见 [243](243-separated.md)。[239](239-triple-obstruction.md) 的例子表明，把所有强三元组都当作误差会丢失过多信息。这里先对每个中心方向单独算一份局部拒绝概率。同向的强相关邻居可以一起参加，不要求邻居之间的相关也同向。这样许多同时过线的事件已经包含在局部积分里。

## 1　设定

设 $Z$ 为任意中心高斯向量，边际方差为 1。记 $G=2\bar\Phi,\ g=2\phi,\ z_p=G^{-1}(p),\ p_i=G(|Z_i|)$，$a=z_\alpha$。权重正且和为 1，最大权重与最小权重之比至多为固定 $R\ge1$。非空集合 $C$ 的质量为 $w(C)=\sum_{i\in C}w_i$，若其中每项都有 $p_i\le\alpha w(C)$ 则称它成功。至少一个集合成功的概率记作 $F$。取
$$
 A=\log(1/\alpha),\quad 2\le m\le\alpha^{-21/20},\quad
 X=1+\log(m)/A\in[1,U],\quad U=41/20,\quad t=\alpha/m=\alpha^X,\quad t_i=\alpha w_i .
$$
因此 $t/R\le t_i\le Rt$。令
$$
 d=0.003,\quad h=0.075,\quad \eta=0.002,\quad B=0.116,\quad s_0=\alpha^\eta .
$$
对不同项写 $r_{ij}=|\rho_{ij}|$，要求 $\sigma_{ij}=\sqrt{1-r_{ij}^2}\ge s_0$。称 $r_{ij}\ge d$ 的边为强边，其他为弱边。设
$$
 \lambda(r)=\frac{1-r}{1+r},\quad J(r)=\frac{2X}{1+r}=X+X\lambda(r),\qquad
 M_I=\sum_{i<j:\ r_{ij}\ge d,\ r_{ij}\in I}\alpha^{J(r_{ij})-2},\quad M=M_{[0,1]} .
$$
空和为零。下文沿任意 $\alpha\downarrow0$ 的序列讨论。$\alpha^{-o(1)}$ 可吸收 $A$ 的任意固定次幂和依赖 $R$ 的常数。所有幂次比较都在此意义下一致。用正态尾界得 $a\sim\sqrt{2A}$，并且 $z_{3t_i/4}<1.5a$，因 $U<1.5^2$。

## 2　两种局部规则

分别取 $\beta=\beta_0=(2a)^{-2}$ 或 $\beta=d$，最终 $\beta_0\le d$。对样本和中心 $i$，只允许 $i$ 及满足 $\rho_{ij}\operatorname{sign}(Z_i Z_j)\ge\beta$ 的邻居。令 $Q_i$ 为该范围内包含 $i$ 的成功集的最大质量，无则取零。成功集对并封闭，故最大集唯一。记
$$
 L_\beta=\sum_{i:Q_i>0}\frac{w_i}{Q_i}.
$$
参考 [217 第 2 节](217-standalone.md)，固定中心并按其符号和相关符号把邻居调号。给定独立于 $x=|Z_i|$ 的高斯残差后，允许的邻居只需 $r_j=r_{ij}\ge\beta$ 且 $Y_j(x)=r_jx+\sigma_j U_j$ 正向达到集合门槛。其中 $\sigma_j=\sigma_{ij}$，$U_j$ 为边际标准正态，允许任意联合退化。此时 $Q_i(x)$ 不减。令 $\tau$ 为首次正值位置，$b$ 为其中位数，$P=G(b)/\alpha$，$p=G(\tau)/\alpha$，有 $a\le\tau\le z_{t_i}$。定义
$$
 \Delta=1-\int_\tau^\infty \frac{g(x)}{\alpha Q_i(x)}\,dx,\quad
 D_i^\beta=\mathbb E\Delta,\quad \Lambda_\beta=\alpha^{-1}\sum_iw_i D_i^\beta,\quad
 \Lambda=\Lambda_d .
$$
由于 $Q_i(\tau)\ge p$，有 $0\le\Delta\le1$。直接积分以及 217 第 2.2 节给出
$$
 \mathbb E L_\beta=\alpha-\alpha^2\Lambda_\beta,\qquad
 \Delta\ge\frac{G(y)}{G(\tau)}\left(1-\frac p{Q_i(y)}\right)\ (y\ge\tau),\qquad
 \mathbb E|\tau-b|\le C a^2D_i^\beta . \tag{1}
$$
最后一式只用允许的投影斜率至少为 $\beta_0$。[217 第 2.1 节](217-standalone.md) 在 $\beta_0$ 下给出 $F\le\mathbb E L_{\beta_0}+Ca^4\alpha^2$，因为首次位置仍小于 $2a$。于是
$$
 F\ge\alpha-a^2\alpha^2\quad\Longrightarrow\quad \Lambda_{\beta_0}\le C(1+a^4). \tag{2}
$$
这里只使用加权平均。即使 $m>1/\alpha$ 也没有要求每一行的 $D_i^\beta$ 都很小。

## 3　控制每行至少一次命中

把每条强边从较轻的一端指向较重的一端，同重按下标。固定一个有出边的中心 $i$，因此 $w_i\le1/2$。令 $\ell=z_{3t_i/2}$，对任意出邻居集合 $\mathcal J$，两种规则下均有
$$
 \Pr\Big(\bigcup_{j\in\mathcal J}\{U_j\ge\ell\sqrt{\lambda(r_j)}\}\Big)
 \le C a^{100}D_i^\beta/s_0 . \tag{3}
$$
任一命中都使 $Y_j(\ell)\ge\ell$，两项质量至少为 $2w_i$，从而 $\tau\le\ell$。若 $D_i^\beta\ge s_0a^{-100}$，结论直接成立。以下证明在其余行中 $P=(1+o(1))w_i$，这就由 $g/G\le x+1/x$ 给出 $b-\ell\ge c/a$，再用 (1) 即得 (3)。

置 $H=a^{-10},\ v_j=b\sqrt{\lambda(r_j)}$，在所有允许的邻居中取
$$
 N=\sum_j w_j\mathbf1_{\{v_j-4H\le U_j\le v_j-3H\}},\qquad
 N_*=\sum_j w_j\mathbf1_{\{v_j-H\le U_j\le4a\}} .
$$
在 $|\tau-b|\le s_0H/2$ 上，带内投影位于 $[\tau-5H,\tau-2s_0H]$，且 $p\le2P$。若已有带内项入选，则 (1) 在 $y=\tau$ 给出 $\Delta\ge ca s_0H$。否则把 $x$ 提高 $5H/\beta$，全部带内项可同时加入，因 $G(\tau+5H/\beta)/G(\tau)\ge1/2$ 得 $\Delta\ge c\min(1,N/P)$。由 (1) 控制去掉的概率，得
$$
 \mathbb E\min(1,N/P)\le Ca^{12}D_i^\beta/s_0 .
$$

用独立副本 $U'$ 和独立的 $\theta\sim{\rm Unif}[0,1]$，令 $\widetilde U=\theta U+\sqrt{1-\theta^2}U'$。整个向量的分布不变。给定 $U$，每个计入 $N_*$ 的坐标落入混合后窄带的条件概率至少为 $cH^2/a$。当 $v_j\ge5H$，取 $\theta U_j\in[v_j-3.75H,v_j-3.25H]$ 和 $|U'_j|\le H/4$ 即可。当 $v_j<5H$，取 $0\le\theta\le H/(100a)$，则 $|\theta U_j|\le0.04H$，独立正态部分落入指定区间的概率至少为 $cH$。只计原来在 $N_*$ 中且混合后入带的质量，除以 $\max(P,N_*)$，所得量不超过 $\min(1,N(\widetilde U)/P)$。故
$$
 \mathbb E\min(1,N_*/P)\le C(a/H^2)\mathbb E\min(1,N/P)\le Ca^{33} D_i^\beta/s_0 .
$$
此步扩展了 [221 第 2 节](221-group-count.md) 对靠近零的窄带的处理。

由以上估计和 $m\Pr(|U_j|>4a)=o(1)$，以概率 $1-o(1)$ 同时有
$$
 |\tau-b|\le s_0a^{-30},\quad \Delta\le s_0a^{-30},\quad
 \max_j |U_j|\le4a,\quad N_*\le P/a .
$$
此时 $p=(1+o(1))P$ 且 $p\le Q_i(\tau)\le p/(1-\Delta)$，所以入选邻居的投影至少为 $\tau-2s_0a^{-31}$，使用 $g/G\ge a$。因 $\sigma_j\ge s_0$，它们都计入 $N_*$。于是 $w_i\ge p-N_*\ge(1-o(1))P$。反向 $P\ge w_i$ 由 $\tau\le z_{t_i}$ 得到，完成 (3)。

## 4　把命中概率转换为边数

将强边按 $r$ 分成宽度至多 $1/A$ 的格，在下表端点处分开。固定一格，代表值写作 $r$，格内的和写作 $M_*'$。令 $s=X\lambda(r)$，第 $i$ 行格内出边数为 $n_i$，事件 (3) 中的命中次数为 $Y_i$。单项概率为 $\alpha^{s+o(1)}$，由一维尾界在 $r\to1$ 时也成立。于是
$$
 T=\sum_i t_i\mathbb E Y_i=\alpha^{2+o(1)} M_*',\qquad
 T^2\le\alpha^{2-\eta-o(1)}\Lambda_\beta\sum_i t_i\mathbb E Y_i^2. \tag{4}
$$
第二式为带权 Cauchy 不等式和 (3)。

同一行两个不同邻居间的绝对相关记作 $v$，也按 $1/A$ 分格并在 $d$ 处分开。对任一非空格的极限参数，半正定性要求 $2r^2\le1+v$。两次同时命中的概率至多为
$$
 \alpha^{s+X E(r,v)-o(1)},\qquad
 E(r,v)=\lambda(r)\frac{1-v}{\max(0.001,1+v-2r^2)} .
$$
确实，若极限 $r<1$，标准残差和的方差至多为 $2(1+v-2r^2)/(1-r^2)+o(1)$。对和用正态尾界，分母未截断时指数为 $2X\lambda(r)(1-r^2)/(1+v-2r^2)$。将增量的分母向上截断至至少 $0.001$ 只减小指数。方差趋零时可用任意固定幂次。若极限 $r=1$，所需指数趋零。由紧性取子列，这些带 $o(1)$ 的上界一致。

* 若 $v<d$，每行对数至多 $m n_i$。相对 $T$ 的指数为 $1-X+XE\ge1-0.4U>0$。
* 若 $v\ge d$，每行对数至多为 $n_i^2$，也至多为 $2M\alpha^{2-2X/(1+v)-o(1)}$。用两界的几何平均，或单用第二界并利用 $\sum_i t_i=\alpha$，对这一格给出两种上界
$$
 T\sqrt M\,\alpha^{C-o(1)},\qquad
 \alpha^2M\,\alpha^{D-o(1)},\qquad
 C=1-X/(1+v)+XE,\quad D=1+s+XE-2X/(1+v).
$$

先用 $1/(1+v)-E\le0.515$ 及对角项 $T$，在 (4) 约去非零的 $T$ 后求和，得
$$
 M\le\alpha^{-\eta-o(1)}\Lambda_\beta(1+\sqrt M\,\alpha^{1-0.515U}). \tag{5}
$$
在 (2) 的前提下先取 $\beta_0$ 再取 $d$，得到
$$
 M\le\alpha^{-B-o(1)},\qquad M\le\Lambda\alpha^{-B-o(1)} . \tag{6}
$$
第一式用 $2(\eta+0.515U-1)=0.1155<B$，第二式用 $\eta+0.515U-1+B/2<B$。

## 5　分段改进

仍假设 (2) 的前提。下表每一段均有 $M_I\le\Lambda\alpha^{-\omega-o(1)}$。

| $I$ | $[0,.2]$ | $[.2,.245]$ | $[.245,.28]$ | $[.28,.312]$ | $[.312,.35]$ | $[.35,1]$ |
|---|---:|---:|---:|---:|---:|---:|
| $\omega$ | .002 | .031 | .058 | .076 | .087 | .116 |

最后一段由 (6) 得到。其余各段对 $v\ge d$ 至少有一条成立
$$
 C\ge\eta+B/2-\omega,\qquad D\ge\eta+B-2\omega .
$$
用 (6) 的第一式配合 $C$，第二式配合 $D$，得
$$
 \sum_i t_i\mathbb E Y_i^2\le
 \alpha^{\eta-\omega-o(1)}T+\alpha^2\Lambda\,\alpha^{\eta-2\omega-o(1)}.
$$
代回 (4) 取 $\beta=d$，解二次不等式并对格求和即得表中结论。以上标量界的有理区间核验见 [243](243-separated.md)。

由于在每段的强边上 $2X-J(r)\ge2r/(1+r)>\omega+0.002$，可得
$$
 a^2\sum_{\rm 强}w_iw_jr_{ij}^2=o(\Lambda),\qquad
 \sum_{\rm 强}\Pr(p_i,p_j\le 2Rt,\ \rho_{ij}Z_i Z_j<0)=o(\alpha^2\Lambda). \tag{7}
$$
第二式在每种符合要求的符号下，两项的带符号相关非正，故单对概率至多 $\alpha^{2X-o(1)}$。这两项在没有强边时都为零。
