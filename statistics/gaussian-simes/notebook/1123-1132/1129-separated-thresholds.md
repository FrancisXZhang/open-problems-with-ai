# 1129　低水平下两道单组门槛的比值远离 1

2026-12-15。解析证明草稿，待独立复核。取 [1128](1128-tail-window.md) 的设定，但暂不要求 $u$ 比 $a$ 的任意负幂小。仍假定两组内部经调号后最小相关趋于 1、$a\to\infty,\ w\to0,\ b\ge(1+\delta)a$ 且 $|r_j|\le h<1$。记号中 $X$ 始终为大组代表而非标准化均值。

本篇证明对充分靠后的项，双侧加权 Simes 拒绝概率至多为 $\alpha$，等号只可能出现在 $u=W=0$ 且所有 $r_j=0$ 时。允许组内任意多个极小权重成员。下文以 $o(tu)$ 等表示系数趋零的界，当 $u=0$ 时该类代价为零。

## 1　高于过渡区的门槛

令 $\gamma>0$ 如 1128，取
$$
      0<\eta<\min(\gamma/100,\delta/10,(1-h)/20,0.01),\qquad
      T=(1+\eta)a,\quad q_0=G(T)/\alpha .
$$
由 $\lambda(z)\le z+1/z$，$q_0^{-1}\le e^{2\eta a^2}$ 最终成立。记 $p,m$ 为一个成功集在 $A,B$ 的组内权重，其门槛 $z=G^{-1}(tp+\beta m)$。本节在 $x\le(1+\eta/2)a$ 时处理 $z>T$。除去 $B$ 的同号事件 $S$，这类成功的概率至多为
$$
                      o(tu)+O(\beta W e^{-2b^2}).                  \tag{1}
$$
证明沿用 [1124 第 4 节](1124-light-reduction.md) 的投影移动，但需核对门槛都在增长时的条件。

采用 1128 的残差表示。每个入选的 $A$ 成员都有 $|H_i|\ge z-x\ge\kappa z$，$\kappa=\eta/4$。若 $tp\ge G(z)/2$，则
$$
      t\sum_i\pi_i\mathbf1_{\{|H_i|/\kappa\ge a\}}/G(|H_i|/\kappa)
                      \ge1/2 .
$$
由 1124 式 (2) 及 $\sum_i\pi_i s_i^2\le2u$，代价为 $o(tu)$。否则 $G(z)<2\beta$，故 $z\ge b/2$。若 $|V|>C_1 b$，取 $C_1=6/q_*$，则所有 $|H'_j|\le b$ 的成员沿 $V$ 符号达到 $2b$，因为 $x\le2b$。若 $S$ 未成立，超过一半权重必有 $|H'_j|>b$。由 1124 式 (2) 及 $\sum_j\omega_j\operatorname{Var}H'_j\le2W$，代价 $O(W e^{-4b^2})=O(\beta W e^{-2b^2})$。

在 $|V|\le C_1b$ 时，每个入选的 $A$ 成员满足 $|K_i|\ge\kappa z/2$，因 $|n_i|\le\max_i s_i\to0$。沿 $V$ 符号反向达标的 $B$ 成员有 $|H'_j|\ge z-hx\ge(1-h)z$，这里用 $z>x$。删去这些反向成员及全部 $A$ 成员，删掉的质量占比至多
$$
   R_1=t\sum_i\pi_i\frac{\mathbf1_{\{2|K_i|/\kappa\ge b/2\}}}{G(2|K_i|/\kappa)}
       +\beta\sum_j\omega_j
          \frac{\mathbf1_{\{|H'_j|/(1-h)\ge b/2\}}}{G(|H'_j|/(1-h))}.
$$
由同一尾积分界，$\mathbb E R_1$ 满足 (1)。当 $R_1\le1/2$，门槛上升至多为 $4R_1/b$。固定 $x$、$V$ 的符号、全部 $K_i,H'_j$，增加 $|V|$ 至多 $4R_1/(q_*b)$ 就能使一个沿该符号的 $B$ 集合成功。事件沿此射线单调，增加前 $S$ 未成立。故用 $|V|$ 的有界密度及 $\Pr(R_1>1/2)\le2\mathbb E R_1$ 即得 (1)。

## 2　大组的半径还不特别小时

若 $u\ge\sqrt w$，用 [1098](../1098-1107/1098-group-radius.md) 于单独的 $A$ 组，水平 $t$，只保留沿 $X$ 符号成功的事件 $S_A$。可固定任意充分小的 $\epsilon>0$ 使组内 $s_{ij}\le\epsilon$ 最终成立。取 $20\epsilon^2 c^2\le\gamma a^2/8$，则
$$
      \Pr(S_A)\le t-(t u/25)e^{-\gamma a^2/8}.                     \tag{2}
$$
在 (1) 中，$o(tu)$ 还能取为 $O(tu e^{-2a^2})$，由 1124 式 (2) 选择更大的固定指数即得。又 $\Pr(S)\le\beta$，由 1123 舍去余量且将条带半宽送至无穷得到。因 $w/u\le\sqrt w\le e^{-\gamma b^2/2}$，上述各项的代价均小于 (2) 的余量的任意固定正比例。

若 $x>(1+\eta/2)a$ 而 $S_A$ 未发生，超过一半大组权重未沿正向达到 $G^{-1}(t/2)\le(1+\eta/8)a$。这要求 $\lvert H_i\rvert\ge\eta a/8$，由正态尾界和 $s_i\to0$ 一致，概率为 $O(tu e^{-2a^2})$。若 $x<(1-\eta)a$ 且 $z\le T$，则 $tp\ge G(z)-\beta\ge G(z)/2$，每个入选的 $A$ 成员有 $|H_i|\ge\eta z$，同第 1 节仍得 $O(tu e^{-2a^2})$。

余下在 $(1-\eta)a\le x\le(1+\eta/2)a$，$z\le T$。删去所有 $B$ 成员和反向入选的 $A$ 成员，删去比例至多为
$$
     R_2=w/q_0+t\sum_i\pi_i\mathbf1_{\{|H_i|\ge a\}}/G(|H_i|).
$$
第二项期望为 $O(tu e^{-2a^2})$。第一项趋零，故 $R_2>1/2$ 的概率也为 $O(tu e^{-2a^2})$。否则沿 $x$ 增加 $4R_2/a$ 就能使沿正向入选的 $A$ 成员单独成功，因为每项斜率至少为 $1/2$。与上一节的移动同理，若 $S_A$ 原来未成立，对固定残差，$x$ 位于长度至多 $4R_2/a$ 的区间内。在此区域，$g(x)\le C a t e^{\eta a^2}$，所以代价至多
$$
    C t w e^{3\eta a^2}+O(tu e^{-a^2})=o(tu e^{-\gamma a^2/8}).
$$
这里用 $3\eta<\gamma/8$ 和 $w/u\le e^{-\gamma b^2/2}$。合并即得严格结论。

## 3　半径极小时的覆盖

以下 $u<\sqrt w\le e^{-\gamma b^2/2}$，可以使用 1127 和 1128 的全部结论。令 $B_*$ 是 1127 式 (1) 的偏移，$y=x+B_*$。只需考察 $y<c$，故 $x<c+au\le a+1/(100a)$ 最终成立。第 1 节适用于 $z>T$。在 $z\le T$ 时，$p\ge q_0/2$。

若 $p<3/4$，则 $G(z)\le3t/4+\beta$，故
$$
     z-a\ge t/(4g(a))\ge1/(10a).
$$
所以每个入选的 $A$ 成员有 $|H_i|\ge1/(20a)$。由于 $u=o(q_0)$，至少 $q_0/4$ 的权重来自 1127 的核心，那里 $s_i\le u$。若 $u>0$，用 Markov 不等式得概率上界
$$
        (4/q_0)\exp(-1/(800a^2u^2))=o(tu).
$$
例如 $q_0^{-1}\le e^{2\eta a^2}$，$1/(a^2u^2)$ 同时支配 $a^2$ 和 $\log(1/u)$。若 $u=0$，此情形不可能。

若 $p\ge3/4$，用 1127 式 (5)，其中额外质量取 $\beta m$。条件 $R\le a/4$ 的例外概率为 $o(tu)$，因为 1127 第 3 节给出 $O(e^{-a/(4u)})$，$u=0$ 时例外为空。于是
$$
      y\ge G^{-1}(t+\beta m)\ge a,\qquad
      U(y)\le m\le L ,
$$
恰在 1128 的 $J$ 内。

## 4　单独成功的额外部分

还要计入第 1 节的 $S$ 在 $y<c$ 上的贡献。$x<a$ 的部分已列入 1128 式 (4)。若 $x\ge a$ 且 $y<a$，则 $a\le x<a+au$，因为 $B_*\ge-au$。对这些 $x$，$\Pr(S\mid x)$ 一致为 $O(e^{-c_4 b^2})$，$c_4>0$。事实上 $|r_j x|\le(1-\kappa_1)b$，其中 $\kappa_1>0$ 固定，于是 $|Y_j|\ge z'\ge b$ 要求 $|Y_j-r_j X|\ge\kappa_1 z'$。若只用这个必要条件对单个标准差可达 1 的残差作反尾加权，积分未必有限。改取 $|V|\le\kappa_1 b/2$，其余概率已足够小。此时 $|q_j|\le1$，故 $|H'_j|\ge\kappa_1 z'/2$。若有门槛为 $z'$ 的成功集，则
$$
       \beta\sum_j\omega_j
       \frac{\mathbf1_{\{2|H'_j|/\kappa_1\ge b\}}}{G(2|H'_j|/\kappa_1)}
                  \ge1 .
$$
用 1124 式 (2) 得到所需条件概率界。乘上 $g(a)au$，贡献为 $o(tu)$。

余下 $x\ge a,\ a\le y<c$ 且 $J$ 未成立。若 $S$ 成立，取成功集，其门槛 $z'\ge b$。对上述集合中的任意 $j$ 与 $|Y_k|<a$ 的任意 $k$，有
$$
 |(Y_j-r_j x)-(Y_k-r_k x)|
      \ge z'-a-|r_j-r_k|x\ge\kappa_2 z'
$$
其中 $\kappa_2>0$ 固定，因为 $b\ge(1+\delta)a$、$x\le c+au$、$\max|r_j-r_k|\to0$。此处用翻转后的变量。令左侧除以 $\kappa_2$ 为 $B_{jk}$。同 1124 第 5 节，
$$
     1-U(y)<1-L\le
       \beta\sum_{j,k}\omega_j\omega_k\mathbf1_{\{B_{jk}\ge b\}}/G(B_{jk}).
$$
右侧与 $x$ 独立，期望为 $O(\beta W e^{-4b^2})$。固定所有残差时 $y=x+B_*$，$B_*$ 固定，$|dx/dU|=\beta/g(y)\le\beta/g(c)\le1$ 最终成立。故用 $x$ 的有界密度可得所需代价。这里不要求右侧与 $B_*$ 独立。

## 5　合并

在第 3、4 节的半径条件下，
$$
 \begin{aligned}
 \Pr(F)&\le\Pr(x+B_*\ge c)+\Pr(J)+\Pr(S,x<a)+o(tu)+O(\beta W e^{-2b^2})\\
 &\le \alpha-\tfrac12 c_1tu-\tfrac12 c_3\beta e^{-\theta b^2}W
           -\tfrac{\beta}{2}\sum_j\omega_j(P_j-\overline f_j).
 \end{aligned}
$$
最后一步用 1127 式 (3)、1128 式 (4) 及 $\beta a^2u=o(tu)$，对充分靠后的项成立。各损失均非负，除非 $u=W=0$ 且每个 $r_j=0$，至少一项为正。结合第 2 节即得本篇结论。两道门槛比值趋于 1 的情形尚须另证。
