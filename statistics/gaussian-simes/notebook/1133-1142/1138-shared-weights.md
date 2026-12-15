# 1138　同一批样本中两种分摊积分的下界

2026-12-15。解析证明草稿，待独立复核。使用 [1136](1136-shared-strips.md) 和 [1137](1137-high-cost.md) 的设定。第 1 节下界大组的 $I_A$。第 2、3 节是小组的确定性时间积分。对小组所需的变密度积分留给下一篇。

## 1　大组的贡献

有某个与 $\epsilon$ 无关的 $c_h>0$，使得在 $\epsilon$ 充分小且序列充分靠后时，
$$
                         I_A\ge c_h L.                             \tag{1}
$$
取任意 $i\in A$ 且 $s_i>0$。如 1137 第 2 节，记 $b_i=\min(a,s_i)$。只用
$$
        a-b_i/2\le s\le a-b_i/4,\qquad 0\le t\le s_i .
$$
在这段上 $f_{i,z(t)}(s)\ge\phi(4)/s_i$。取满足 $E_*\le b_i/16$ 且整段均不出现 $\mathcal H$ 的路径。则 $i$ 在整段激活。由 1137 式 (2)、(4)，不合要求的路径概率至多为
$$
                 o(1)+C_h e^{-c_h/\epsilon^2}L/b_i                \tag{2}
$$
其中第一项一致。上界超过 1 时仍有效。

对保留的路径，若 $\mathcal G$ 整段成立，$Q_i(t)\ge1/2$，积分至少为 $s_i/2$。否则令 $T$ 为首次失效时刻，取 $0\le m\le T$ 使 $N_m(T)\le m$。$i$ 在 $T$ 激活，故 $m\ge v_i>0$。根据 1136 式 (7)，对所有标签 $j$，右侧的斜率因子至多为 $12/s_i$，因为 $L\le a<1$。所以当
$$
               T-s_i m/32\le t<T
$$
时，在 $t$ 激活的成员必在 $T$ 满足 $|U_j^*(T)|<z(m)$。这里 $z(T)-z(t)\le2(T-t)$ 且 $z(m)-a\ge m$。故 $P_A(t)+P_B(t)\le m$。这段上 $t\in\mathcal G$，所以 $Q_i(t)\ge1/(2m)$，积分至少为 $s_i/64$。

乘上密度下界并对 $s$ 积分，每行在计入 $\alpha v_i$ 前至少贡献
$$
    \frac{\phi(4)}{256}
        \left[b_i(1-o(1))-C_h e^{-c_h/\epsilon^2} L\right].
$$
乘上 $\alpha v_i$ 后相加。因 $v_i=(1-w)\pi_i/2$ 且 $\sum_i\pi_i b_i=L$，取 $\epsilon$ 充分小即得 (1)。$s_i=0$ 的行原本贡献非负，可以不使用。此处的正系数可以先固定，再进一步缩小 $\epsilon$。

## 2　小组的时间积分

固定 $i\in B,\ |s|<a$，按 1136 第 4 节取条件路径。只用 $0\le t\le2w$。假设 $i$ 在整段激活，记
$$
         q_i(t)=\mathbf1_{\mathcal G}(t) Q_i(t)
                   =\frac{\mathbf1_{\mathcal G}(t)}
                          {P_B(t)+\min(P_A(t),P_B(t))}.
$$
将证
$$
 \boxed{\quad
    \int_0^{2w} q_i(t)\,dt\ge
       \max\left(\tfrac12,\ 1-C_h(r_i^2+L)\right).
       \quad}                                                       \tag{3}
$$
若整段没有失效，分母至多为 $2w$，得下界 1。否则仍设 $T$ 为首次失效时刻，$0<v_i\le m\le T$ 且 $N_m(T)\le m$。在 $B$ 组，由 $\rho'_{ij}\to1$ 和 $s_i$ 的一致正下界，1136 式 (7) 中斜率因子一致趋于零，因为 $l_j=s_j\rho'_{ij}$ 而 $r_j-r_i\to0$。所以
$$
             P_B(t)\le m\qquad(\max(0,T-2m)\le t<T).                \tag{4}
$$
确实 $z(T)-z(t)\le4m$ 而 $z(m)-a\ge m$。由 $q_i\ge1/(2m)$ 在此区间成立，立得下界 $1/2$。若 $T\ge2m$，甚至得到 1。

## 3　当 $m\le T<2m$ 时

令 $d=T-m\in[0,m)$。对 $j\in A$，1136 式 (7) 的斜率因子有上界
$$
      |r_j-l_j r_i/s_i|+10L/s_i
           \le 1+C_h(r_i^2+L)=:1+\eta .
$$
理由是 $|r_j|+|l_j r_i|/s_i\le\sqrt{r_j^2+l_j^2}/s_i\le 1/s_i$，且 $1/s_i-1\le C_h r_i^2$。由 $z''$ 一致有界，
$$
      z(T)-z(d)\le z(m)-a+C m d .                                  \tag{5}
$$
将 $z'(d+v)-z'(v)\le C d$ 对 $0\le v\le m$ 积分即可。取
$$
     l=d+C m d+2\eta m ,
$$
其中 $C$ 至少是 (5) 中的常数。若 $l<T$，则 $z(l)-z(d)\ge l-d$，所以
$$
       (1+\eta)(z(T)-z(l))\le z(m)-a.
$$
这用 $(z(m)-a)\eta/(1+\eta)\le2\eta m$。因此对 $l\le t<T$，在 $t$ 激活的所有大组成员也都满足 $|U_j^*(T)|<z(m)$，从而 $P_A(t)+P_B(t)\le m$，$q_i(t)\ge1/m$。

而在 $0\le t<\min(l,T)$ 时，(4) 始终给出 $q_i(t)\ge1/(2m)$。合计即使 $l\ge T$ 也有
$$
    \int_0^{2w}q_i(t)\,dt
           \ge\frac{T-l/2}{m}
           =1+\frac{d(1-Cm)}{2m}-\eta\ge1-\eta .
$$
最后一步用 $m\le2w\to0$，证毕 (3)。这里需要把 $P_A$ 对小组分母的贡献截在 $P_B$，以便失效点之前的整个初段都有可用的下界。
