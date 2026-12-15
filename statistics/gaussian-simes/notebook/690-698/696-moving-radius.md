# 696　把小邻域的半径适配到加权区间的大小

2026-12-15。条件定理，解析证明草稿待独立复核。记号同 [695](695-small-endpoint.md)。给定相近的两条单位支撑直线，令 $d=-\log I(u,v)$。有固定 $\gamma,C>0$ 使得
$$
 \boxed{\qquad r_*=\frac{\gamma}{d^{3/2}\sqrt{\log d}},\qquad
 \min\{V_u(r_*),V_v(r_*)\}\le C\sqrt{\frac{\log d}{d}} .
 \qquad} \tag{1}
$$
与 [695](695-small-endpoint.md) 相比，这里将两端共同检验的半径增大。重点是该式两边都按同一个 $d$ 缩放。

## 1　在每个切点使用实际的累计高度

令 $D_t=1+R(t)/\sqrt t$，$R(t)=A\nu([0,t])$。可将 [694 式 (1)](694-spherical-samples.md) 的第一个条件加强为
$$
 q-t\ge \delta t/D_t^2 \tag{2}
$$
其中 $\delta>0$ 固定。为证明这一点，在 [690 第 2 节](690-spherical-transfer.md) 使用 [684 式 (3)](../676-689/684-cancel-first-moment.md) 的第三式时保留实际的 $R(r)$，从而在 $r$ 处的系数为至多 $C D_r/\sqrt r$。对 $r>2t$ 时 [684 式 (4)](../676-689/684-cancel-first-moment.md) 的有符号量改用
$$
 C(t,r)\le -F(t)^2+2F(t)^2\mathbf1_{\{q>2t\}} .
$$
理由是 $F$ 为区间指示量。由 [684 式 (1)](../676-689/684-cancel-first-moment.md)，$\int_{2t}^1 K_2(t,r)\,dr\le (H+1/c)K(t)/t$，且 $q>2t$ 时 (2) 自然成立。这里个别方向的 $F(t)^2 K(t)/t$ 积分有限，见 [690 第 1 节](690-spherical-transfer.md)。

因此在 (3) 的同类估计中，局部系数可用 $C D_t/\sqrt t-c/z$，另加仅在 (2) 时使用的 $C'/t$。左侧保留 $r\le2t$ 时的 $(F(t)-F(r))^2$ 和 $r>2t$ 时的 $F(t)^2$。在 $F(t)=1$ 且 (2) 不成立时，按 [690 第 3 节](690-spherical-transfer.md) 以 $D_t$ 替代 $1+B$。具体地，若 $z\le c\sqrt t/((C+1)D_t)$，局部系数至多 $-1$。否则用 $h=\delta t/D_t^2$ 和 $h\le w\le2h$，此时 $t_{s+w}\ge t+w>q$，保留的平方项为 1，$k_c(z-w)/k_c(z)\ge1/2$。取足够小的固定 $\delta$，得到的系数至少 $(C+1)D_t/\sqrt t$，足以吸收局部项。

在 (2) 成立时用 $D_t/\sqrt t\le(1+A)/t$，合并即得
$$
 e^{-d}\le C''\mathbb E\int_{\{p\le t<q:\ q-t\ge\delta t/D_t^2\}}
                         K(t)\frac{dt}{t}.
$$
由 [694 第 2、3 节](694-spherical-samples.md)，只用改变常数，即可保留 (2) 和该篇的其余三个限制。选取相应常数后，由 [695 第 1 节](695-small-endpoint.md) 的同一论证，可以再加上 $\sigma|W|\le J/d$，仍有概率至少 $e^{-C_0 d}$ 的数据满足全部条件。这些常数在选择 $\gamma$ 前已经固定。

## 2　只看较晚的端点

在这些数据和相应的切点上，一方面 $D_t\le1+C_0'\sqrt d$，另一方面 $D_t\le(1+A)/\sqrt t$。由 (2) 和 [695 式 (3)](695-small-endpoint.md) 的证明，
$$
 c_1 t/d\le q-t,\qquad c_2t^2\le q-t
        \le q-p\le C_1 t\sqrt{\log d}/d .
$$
因此 $t\le C_2\sqrt{\log d}/d$。

对两个半径为 $r_*$ 的邻域，按 [695 第 2 节](695-small-endpoint.md) 用正态尾界。可保留一份上述数据，两个邻域中除各自质量至多 $e^{-d}$ 的部分以外，投影改号后与中心之差至多 $C_3 r_*\sqrt d$。所需的 $C_3$ 只依赖数据集合的概率下界。由 $|X|+|Z|\le C_4\sqrt{\log d}$ 及尾概率对数导数界，产生的 p 值与相应端点之差至多
$$
 C_5 t\sqrt{\log d}\,r_*\sqrt d=C_5\gamma t/d.
$$
固定 $\gamma$ 足够小使其小于 $(q-t)/2$。较晚端点 $i$ 的邻域除例外都落入 $(t,t+2(q-t)]$。由 $B_t^+\le C_0'\sqrt d$，
$$
 V_i(r_*)\le e^{-d}+C_6\sqrt{d(q-t)}
     \le e^{-d}+C_7\sqrt{(\log d)/d}.
$$
这给出 (1)。较晚端点的身份可以依赖所保留的数据，但 (1) 所说的两个邻域质量及其最小值都是确定的。
