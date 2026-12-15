# 1137　共同区间内较高门槛的代价

2026-12-15。解析证明草稿，待独立复核。用 [1136](1136-shared-strips.md) 的设定。记
$$
       V=\sum_{i\in A}\pi_i s_i^2,\qquad aV=o(L).
$$
最后一式由逐项比较得到。$s_i\le a$ 时 $as_i^2\le a^2s_i$，$s_i>a$ 时 $as_i^2\le(\max_{A}s_k^2)a$。小组内部如 [1134](1134-central-paths.md) 取
$$
  \rho'_{jk}=\operatorname{Corr}(R_j/s_j,R_k/s_k),\qquad
  d_{jk}=\sqrt{1-(\rho'_{jk})^2},\quad
  W_j=\sum_{k\in B}\omega_k d_{jk},\quad W=\sum_{j\in B}\omega_j W_j .
$$
这里 $j,k\in B$，有 $\max d_{jk}\to0$。本篇的较高门槛是 $z\ge0.1$，相关成功集的总质量写为 $G(z)$，质量指原权重乘 $\alpha$。

## 1　中心区间

记 $S$ 为小组单独成功，使用水平 $\beta$，允许反号。则
$$
 \Pr(F^c,x<a)\ge D-\Pr(S,x<a)-C_h e^{-c_h/\epsilon^2}L
                          -o(L)-O(\beta D e^{-2b^2} W).            \tag{1}
$$
门槛低于 $0.1$ 的成功要求 $x+E\ge a$，由 1136 式 (1) 和 $x$ 的有界密度即可扣除相应代价。下文固定 $x<a$。

若较高门槛成功集中 $A$ 的质量至少为 $G(z)/2$，则每个入选的 $A$ 成员有 $2|R_i|\ge z$，故
$$
    \alpha\sum_{i\in A}p_i\mathbf1_{\{2|R_i|\ge0.1\}}/G(2|R_i|)
                            \ge1/2 .
$$
由 [1124 式 (2)](../1123-1132/1124-light-reduction.md)，条件概率至多 $O(V)$。否则 $G(z)\le2\beta$，因此 $z\ge b/2$ 最终成立。

取 $l\in B$ 使 $W_l\le W$。写 $Y=R_l/s_l$，投影到该标准正态上有 $R_i=l_iY+K_i$，其中 $|l_i|\le s_i$，$K$ 与 $Y$ 独立。若 $j\in B$，则 $l_j=s_j\rho'_{jl}\ge q_*>0$ 且 $\operatorname{sd}K_j=s_jd_{jl}$。在 $|Y|>5b/q_*$ 时，除非 $S$ 已成立，必有超过一半的 $\omega$ 权重满足 $|K_j|>b$，否则沿 $Y$ 的符号达到 $2b$ 的项本身足以成功。这部分概率 $O(W e^{-4b^2})=O(\beta W e^{-2b^2})$，由高斯尾界得到。

在 $|Y|\le5b/q_*$ 时，入选的 $A$ 成员均有 $2|K_i|\ge z$，因为 $\max_{i\in A}s_i\to0$ 且 $z\ge b/2$。沿 $Y$ 符号反向达标的 $B$ 成员也有 $2|K_j|\ge z$。删去这两类成员，损失的质量占比不超过
$$
    R_*=\alpha\sum_i p_i\frac{\mathbf1_{\{2|K_i|\ge b/2\}}}{G(2|K_i|)}.
$$
其期望至多为 $O(V+\beta W e^{-2b^2})$，仍用 1124 式 (2)。当 $R_*\le1/2$，增加 $|Y|$ 至多 $4R_* /(q_* b)$ 后，小组保留项可沿指定符号单独成功。因为门槛上升至多为 $4R_* /b$。若原来 $S$ 未发生，固定所有残差和符号，$|Y|$ 位于长度至多为上述移动量的区间内，由正向单调性即得。用有界密度及 $\Pr(R_*>1/2)\le2\mathbb ER_*$，条件代价仍为 $O(V+\beta W e^{-2b^2})$。乘上 $D$ 并用 $DV=o(L)$，证明 (1)。

## 2　沿大组一行的整个短区间

取 $i\in A,\ s_i>0$，令 $b_i=\min(a,s_i)$。按 1136 第 4 节固定 $\bar U_i(t)=s$，
$$
       a-b_i/2\le s\le a-b_i/4,\qquad 0\le t\le s_i .
$$
最终 $s_i<0.1$。则
$$
 \Pr_K\{\exists t\in[0,s_i]:\ t\in\mathcal H,\ E(t)\le b_i/16\}
                              =o(1)                                \tag{2}
$$
一致于这些 $i,s$。这里 $\Pr_K$ 只对条件路径的高斯残差取概率。事实上
$$
       |(s-r_i z(t))/s_i|\le
            (b_i/2+(1-r_i)a+2s_i)/s_i\le4
$$
最终成立。因此所有 $A$ 成员的 $U_j^*(t)$ 在 $E(t)\le b_i/16$ 时均为 $K_j$ 加上一致趋零的量。若 $A$ 贡献一半以上，按第 1 节用 $K_j$ 替代 $R_j$ 得概率 $O(V)$，对全部 $t$ 同时有效。

否则 $z\ge b/2$。为估计小组，取一个 $l\in B$。$K_l$ 的标准差至多为 1，且 $K_j-K_l$ 的标准差至多为 $\operatorname{sd}(Y_j-Y_l)$，因为先后去掉 $X$ 及第 $i$ 行残差方向均为正交投影。因此这些差的标准差一致趋零。先舍去 $|K_l|>b/8$，概率趋零。由于 $U_j^*(t)-K_j$ 一致有界，若 $j\in B$ 入选，必有 $2|K_j-K_l|\ge z$ 最终成立。此时
$$
      \beta\sum_{j\in B}\omega_j
           \frac{\mathbf1_{\{2|K_j-K_l|\ge b/2\}}}{G(2|K_j-K_l|)}
                               \ge1/2.
$$
由 1124 式 (2) 及 Markov 不等式，概率也趋零。以上必要条件均与时间无关，故得到 (2)。

## 3　沿小组一行的整个短区间

现在取 $i\in B,\ |s|<a,\ 0\le t\le 2w$。有
$$
   \Pr_K\{\exists t\in[0,2w]:\ t\in\mathcal H,\ E(t)\le a/2\}
                \le C_h(V+\beta e^{-2b^2} W_i).                   \tag{3}
$$
事实上 $s_i\ge\sqrt{1-h^2}$，故 $(s-r_i z(t))/s_i=o(1)$ 一致。对所有标签，$U_j^*(t)-K_j=o(1)$ 在该限制下同时成立。仍按 $A$ 是否贡献一半以上分情况。第一类至多 $O(V)$。第二类使用 $\operatorname{sd}K_j=s_jd_{ji}$ 对 $j\in B$ 成立，入选者必有 $2|K_j|\ge z\ge b/2$，故由 1124 式 (2) 得 $O(\beta e^{-2b^2}W_i)$。

## 4　两类路径上的偏移量

上述两类路径均有 $|R_j(t)|\le C_h s_j+|K_j|$。在各自完整的时间区间中，
$$
        \sup_t E(t)\le E_*:=10\sum_{j\in C}p_j
                      (C_h s_j+|K_j|-a/2)_+,\qquad
        \mathbb E_K E_*\le C_h e^{-c_h/\epsilon^2}L .               \tag{4}
$$
这里选 $\epsilon$ 充分小，使 $C_h s_j\le a/4$ 对所有核心成员成立。再对 $|K_j|$ 在 $a/4$ 以上的一次矩求和即可。注意 $E_*$ 不依赖于固定的数值 $s$，故在小组的行上可以先对 $s\in(-a,a)$ 积分，免去中心区间很窄时的除法损失。
