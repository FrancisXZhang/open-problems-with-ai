# 1128　带随机偏移的过渡区与另一组的单独拒绝

2026-12-15。解析证明草稿，待独立复核。把 [1127](1127-paired-shift.md) 的偏移量与 [1123](1123-strip-paths.md) 的截断路径合用。下文的偏移量改记为 $B_*$，以便把 $B$ 用作组名。

## 1　记号

令 $a\to\infty,\ \alpha=G(a),\ w\to0,\ \beta=\alpha w=G(b),\ t=\alpha-\beta=G(c)$，并设固定 $\delta>0$ 使 $b\ge(1+\delta)a$。于是
$$
   0\le c-a\le2w/a,\quad w\le e^{-\gamma b^2},\qquad
   \gamma=\tfrac12(1-(1+\delta)^{-2})>0 ,
$$
因为 $\lambda(y)\ge y$。用 $A$ 表示 1127 的大组，权重 $1-w$，代表 $X$，半径 $u$ 比 $a$ 的任意负幂都小，$x=|X|$。组 $B$ 权重 $w$，其标准正态成员 $Y_j$ 的组内相关经调号后一致趋于 1，$|r_j|=|\operatorname{Corr}(X,Y_j)|\le h<1$。两组联合高斯。沿用 [1124 第 1 节](1124-light-reduction.md) 的 $B$ 组记号 $s_{jk},\omega_j,W_j,W,l,\tau,q_j$，这里只将那里的 $X$ 换为大组代表。按 $X$ 的符号一起翻转后，
$$
     Y_j=r_j x+q_j V+H'_j,\qquad H_i=n_i V+K_i\quad(i\in A).
$$
其中 $V$ 是独立于 $x$ 的标准正态，$Y_l=r_l x+\tau V$，各 $q_j\ge q_*>0$，$|n_i|,\operatorname{sd}K_i\le s_i$，$\operatorname{sd}H'_j\le\sqrt2s_{jl}$，所有剩余残差与 $(x,V)$ 独立。$H_i$ 是 1127 的大组残差。定义
$$
 L=\sum_j\omega_j\mathbf1_{\{|Y_j|\ge a\}},\qquad
 y=x+B_*,\qquad U(y)=(G(y)-t)/\beta,\qquad
 J=\{a\le y<c,\ U(y)\le L\}.
$$
令 $S$ 为 1123 在组 $B$ 上定义的同号成功事件，水平为 $\beta$。

## 2　过渡区

记 $f_j(z)=\Pr(|N(r_j z,1-r_j^2)|\ge a)$，令 $\overline f_j=\int_0^1 f_j(y(U))\,dU$，其中 $y(U)=G^{-1}(t+\beta U)$。本节证明
$$
      \Pr(J)\le\beta\sum_j\omega_j\overline f_j+
                     O(\beta w W)+O(\beta a^2 u).                  \tag{1}
$$
固定所有残差（含 $V$）后，$x$ 密度为 $g(x)$。改用 $y$ 并只在 $[a,c]$ 上积分，上界中可将密度换为 $g(y)$，额外代价至多
$$
        \beta\,\mathbb E(e^{c|B_*|}-1)=O(\beta a^2u)
$$
由 1127 第 3 节的指数矩得到。若 $y-B_*<0$，原密度记零，仍可作上述上界。此时 $U$ 带测度 $\beta\,dU$。

再按 [1125](1125-light-window.md) 的办法用 $v=r_l y+\tau V$ 作积分坐标。写 $k_j=q_j/\tau,\ \delta_j=r_j-k_j r_l$，有 $|k_j-1|+|\delta_j|\le C s_{jl}$。从 1127 式 (2)，
$$
     |B_*|\le C(u(a+|v|)+R_0),\qquad
     R_0=\sum_i\pi_i |K_i|,\qquad \mathbb E R_0\le2u.
$$
注意这里 $v$ 使用的是 $y$ 而非 $x$。于是 $Y_j=k_j v+\delta_j y+H'_j-r_j B_*$，并有 $L\le L^+(v)$，右侧定义为
$$
 \sum_j\omega_j\mathbf1_{\{|k_j v+\delta_j a+H'_j|\ge a-E_j(v)\}},
 \qquad
 E_j(v)=C\left(\frac{w}{a}s_{jl}+u(a+|v|)+R_0\right).
$$
固定 $v$ 及剩余残差，此上界不依赖 $U$。

记 $I(v)=\mathbf1_{\{|v|\ge a\}}$，$p_z(v)=\phi((v-r_l z)/\tau)/\tau$。有
$$
 \begin{aligned}
 \mathbb E\int L^+(v)p_a(v)\,dv
       &\le\sum_j\omega_j f_j(a)+C((w/a)W+a u),\\
 \mathbb E\int |L^+(v)-I(v)|\,dv &\le C a(W+u).
 \end{aligned}                                                     \tag{2}
$$
说明两式中的长度估计。第 $j$ 项忽略 $E_j$ 时的补区间端点为
$v_\pm=(\pm a-\delta_j a-H'_j)/k_j$，各自偏离 $\pm a$ 至多 $C(a s_{jl}+|H'_j|)$。放宽后新增的点在原区间内，故 $|v|\le C(a+|H'_j|)$，且这些点到至少一个端点的距离至多 $2E_j(v)$。取期望并用 $\mathbb E|H'_j|\le C s_{jl}$，得到新增长度期望至多为 $C((w/a)s_{jl}+a u)$。第一式再用密度有界，第二式用端点改变量及 $W_l\le W$。这一估计未假设 $R_0$ 与 $H'_j$ 独立。

将 $\mathbf1_{\{U\le L^+(v)\}}$ 乘密度 $p_{y(U)}(v)$ 积分。在指示函数中减去并加回 $I(v)$。差值部分将密度换成 $p_a$，由 $\sup_v|p_{y(U)}(v)-p_a(v)|\le Cw/a$ 和 (2) 第二式，代价 $O(w(W+u))$。这里用到在 $U$ 上积分后的指示函数差绝对值恰为 $|L^+-I|$。由 (2) 第一式，加回部分保留真实密度，合起来给出
$$
      \sum_j\omega_j f_j(a)+\overline f_l-f_l(a)+O(wW+au).
$$
最后，$f_j'(z)$ 作为相关系数的函数在 $[-h,h]$ 上的 Lipschitz 常数至多 $C a$，对 $a\le z\le c$ 一致。直接对两条正态尾求导即可，因 $\phi,\phi'$ 有界，标准差有正下界。因此
$$
  |(\overline f_j-f_j(a))-(\overline f_l-f_l(a))|
      \le C a(c-a)|r_j-r_l|\le C w s_{jl}.
$$
乘上 $\beta$ 并合并首步密度代价，得到 (1)。此处保留了 $\overline f_j$ 本身，以便在相关接近零时也有精确比较。

## 3　单独拒绝与过渡区的比较

取 $\theta>0$ 充分小，令
$$
   \theta<\gamma/2,\qquad \theta<(1-h)^2/100 .
$$
取固定 $0<\zeta<1/4$ 充分小使 $\zeta^2/(2(1-h^2))<\theta/2$。记
$$
      P_j=\Pr(|X|\ge a\mid |Y_j|\ge b),\qquad
      W_g=\sum_{j:|r_j|b\le(1-\zeta)a}\omega_j W_j .
$$
有
$$
       \Pr(S,x<a)\le\beta\sum_j\omega_j(1-P_j)
                                 -c_2\beta e^{-\theta b^2}W_g .     \tag{3}
$$
下面说明 1123 所需的两处调整。1123 中的条带半宽取 $a$。选 $0<d_0<\zeta/10$。对计入 $W_g$ 的行与 $0\le y\le(1+3d_0)b$，截断残差的允许区间包含 $[-1,1]$，因为距原均值最近的端点至少有 $\zeta a/2$ 的距离。故 1123 第 4 节的分位数区间与 (5) 仍有一致正常数。用 $T\le (1+d_0)b$ 代替 $T\le2b$，其失败概率一致趋零。理由是 $\rho_{ij}\to1$ 一致，且 $G^{-1}(\beta/2)\le(1+d_0/2)b$ 最终成立。再用实际的 $\epsilon=\max s_{ij}\to0$，加入所需的 $d=2(2b\epsilon^2+C_5\epsilon)=o(b)$，故 $T+d+1/b\le(1+3d_0)b$，积分尾比至少为 $(1-e^{-1})e^{-\theta b^2}$。其余行只用 1123 式 (3)、(4) 的非负损失。由此得到 (3)。

交换二元正态坐标可知 $P_j$ 是 $f_j(z)$ 在 $|Y_j|=z\ge b$ 下的平均。$f_j$ 在正轴不减，故
$$
       P_j\ge f_j(b)\ge f_j(c)\ge\overline f_j.
$$
若 $r_j\ne0$，严格有 $P_j>\overline f_j$。若 $|r_j|b>(1-\zeta)a$，则
$$
  P_j\ge\bar\Phi(\zeta a/\sqrt{1-h^2}),\qquad
  f_j(c)\le G(a-hc)\le G((1-h)a/2).
$$
由 $\zeta,\theta$ 的选择和正态尾界，最终 $P_j-\overline f_j\ge e^{-\theta b^2}$。这些行的 $W_j\le1$。综合 (1)、(3)，将上述差及同号余量各保留一半，利用 $w=o(e^{-\theta b^2})$，可得某个 $c_3>0$ 使
$$
 \boxed{\quad
 \Pr(J)+\Pr(S,x<a)\le
 \beta-\tfrac{\beta}{2}\sum_j\omega_j(P_j-\overline f_j)
               -c_3\beta e^{-\theta b^2} W+O(\beta a^2u).
          \quad}                                                    \tag{4}
$$
特别地，$\beta a^2 u=o(tu)$，且相关非零时仍保留严格性。这里还没有证明这些事件和大组尾事件足以覆盖原来的双侧检验，这一步留给下一篇。
