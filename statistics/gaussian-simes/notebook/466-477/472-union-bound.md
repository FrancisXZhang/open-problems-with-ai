# 472　小组并集的概率与时间分散的 Simes 上界

2026-12-14。局部解析证明草稿，待独立复核。完成 [466 式 (1)](466-rare-union.md)，再应用于 [462](../459-465/462-window-reduction.md) 的分段。一般有限问题仍未解决。

## 1　一个组的平均损失

固定 $0<\eta,\xi\le1/2$，$p>1$，令 $d_j=(1-\xi)l_j$，采用 466 的 $D_j,P$。写 $q_j=\mathbb E(1-D_j(Y))$。当 $\mu=\max_j\beta_j\to0$ 时，一致有
$$
 q_j\le\frac{\beta_j}{l_j}\left(
         \frac{C_\eta}{1-\xi}\Gamma(1-1/p)+o(1)\right),\qquad
 C_\eta=\frac{1+\eta}{1-\eta} .\tag{1}
$$
给定 $u>0$，由 [476 式 (1)](476-single-window.md) 以 $d_j u$ 为高度直接得到
$$
 \Pr(S_{j,\eta}>d_j u)
 \le (1+o(1))\frac{\beta_j C_\eta}{d_j u} .
$$
对每个固定 $u>0$，此误差一致趋零。任意 $u>0$ 时还可以将 $1+o(1)$ 换成 $e$，由 [467 式 (1)](467-residual-scores.md) 和 [306 式 (4)](../305-309/306-smoothed-maximal.md) 即得。将概率乘 $p u^{p-1}e^{-u^p}$ 后在正轴积分，用 $p>1$ 和支配收敛得到 (1)。一致性也可先去掉两端的积分尾，再在紧区间上使用小水平估计。这里 $\Gamma(1-1/p)=\int_0^\infty p u^{p-2}e^{-u^p}\,du$。

## 2　加入噪声，估计乘积，再移除噪声

固定 $0<\tau\le1/2$，给定共同的 $Y$，取
$$
 Q_j(Y)=\mathbb E[1-D_j(\sqrt{1-\tau}\,Y+\sqrt\tau N_j)\mid Y].
$$
由条件独立性，$P(1-\tau)=\mathbb E\prod_j(1-Q_j)$。如 [463 第 1 节](../459-465/463-small-windows.md)，逐项用 $0\le e^{-x}-(1-x)\le x^2/2$ 及 Jensen 不等式，
$$
 P(1-\tau)\ge\exp(-\textstyle\sum_j q_j)-\tfrac12\sum_j\mathbb E Q_j^2 .
$$
同一组取两份独立的噪声，则两个输入的交叉协方差为 $(1-\tau)I$。用 [27 式 (3)](../001-050/27-groups.md) 的函数证明，$0\le1-D_j\le1$ 给出 $\mathbb E Q_j^2\le q_j^{2/(2-\tau)}$。也可按两个层集积分，再用 $x^{1/(2-\tau)}$ 的凹性得到同一结论。由 (1)，$\sum q_j=O(1)$ 且 $\max q_j=O(\mu)$，故二次项之和为 $o(1)$。

在原输入上，如果有 $E_j$ 发生，选取 466 第 1 节的有限网格，则该组得分至少为 $l_j$，从而 $\prod_j D_j\le \exp(-(1-\xi)^{-p})$。用 [471 第 4 节](471-noise-comparison.md) 的单向比较，得
$$
 \Pr\left(\bigcup_j E_j\right)
 \le 1-\exp\left[-\frac{C_\eta\Gamma(1-1/p)}{1-\xi}
                 \sum_j\frac{\beta_j}{l_j}\right]
    +\exp(-(1-\xi)^{-p})+C_*\sqrt\tau+o(1).
$$
先取 $\mu\to0$ 时与目标上界之差的上极限，再令 $\tau\downarrow0$。然后固定 $\xi,\eta$ 让 $p\to\infty$，此时 $\Gamma(1-1/p)\to1$ 且第二项趋零。最后让 $\xi,\eta\downarrow0$。因 $\sum_j\beta_j/l_j\le1/c$，得到 466 式 (1)。每次使用比较时参数均固定，无需 $C_*$ 对 $\eta,p$ 一致有界。

## 3　时间分散时的结论

沿用 [460](../459-465/460-simultaneous-cutoffs.md) 的时间 $s_i$ 与 $u_i=s_i+1$，此处 $s_i$ 属于每项，区别于 466 中按组编号的投影门槛。假设对每个固定的允许参数 $K,\delta$ 能选到一组解使
$$
 \sup_{x\ge1}\sum_{i:x\le u_i<2x}w_i\ \longrightarrow0 .\tag{2}
$$
则不要求独立噪声或任意额外的组间相关条件，有
$$
 \boxed{\qquad \limsup \sup_{0<\alpha<1} F(\alpha)/\alpha\le1 .\qquad}\tag{3}
$$
这里 $F$ 是对所有项、全部时间的原始误报概率。先说明 (2) 已蕴含 $v=\sum w_iw_l r_{il}^2\to0$。任意固定 $B$ 以下的 $s_i$ 总质量趋零。在其余下标上用 $r^2\le32 e^{z(B)^2r/4}/z(B)^4$ 及 460 式 (1)，其中 $z(t)=T^{-1}(t)$。先取上极限再令 $B\to\infty$ 即得。

固定 $h=1/\alpha$ 的取值区间 $[h_-,h_+]\subset(1,\infty)$，取 $6d<(h_--1)/2$。按 462 选段，固定所用 $K,\delta,b,M$。每个当前组质量至多为 (2) 左边乘 $M$，趋于零。可先删去 $s_i$ 在任意固定时间之前的检验，代价由 306 式 (4) 控制。具体地，将所有 $a_j<10$ 的当前组加入丢弃集，这些组有 $u_i<10\cdot2^M$，故额外代价趋零。对其余组，令 $l_j=h-6d-B_{j+1}$。这些数落在 $(0,\infty)$ 的固定紧区间内。462 的时间段 $[a_j,a_{j+1})$ 所对应的投影门槛均在
$$
 [z(a_j),\,\sqrt{2^{M+1}}\,z(a_j)]
$$
之内，因为 $z(a)^2\ge a$ 对 $a\ge10$ 成立，且 $z(a)^2\le 2a$。把半开区间扩到右端不会影响上界。用 466 式 (1) 及 $B_j-B_{j+1}=\beta_j$，有
$$
 \sum_j\frac{\beta_j}{h-6d-B_{j+1}}
 \le \int_0^{B_0}\frac{du}{h-6d-u}
 =\log\frac{h-6d}{h-6d-B_0}.
$$
所以 462 式 (3) 中的并集概率至多为 $B_0/(h-6d)+o(1)$。余下误差按 462 第 3 节取参数，最后令 $d\downarrow0$，得到此闭区间上的相对上界。$h\to1$ 时用 $hF\le h$，$h\to\infty$ 时可用 [200 式 (1)](../182-216/200-constants.md)，得到 (3)。也可独立使用 [477 第 4 节](477-many-simes.md) 的单组推论，该推论只需本篇第 1–2 节所证的并集界。

## 4　不必求出截止时间的推论

[464 式 (1)](../459-465/464-layer-criterion.md) 的三个条件单独就足以得到 (3)。该篇第 2 节已经证明它们蕴含 (2)。无需每个二倍区间内的层数有界，也无需第 464 篇的分块矩阵下界，因此允许不同层由同一批高斯变量生成。

(2) 仍是实质性限制。例如等权独立项可在共同门槛附近集中，这时不可以仅从本篇推导精确上界。即使 (3) 适用，也不能排除有限系统中趋于零的正超出量。
