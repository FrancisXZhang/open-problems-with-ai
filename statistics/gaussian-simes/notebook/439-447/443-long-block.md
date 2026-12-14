# 443　在整个区间控制后续检验

2026-12-14。解析推导，待独立复核。沿用 [441](441-future-matrix.md) 和 [442](442-moving-width.md) 的 $R,a,e_0,\rho,p,L,b_t$。令 $d=P^{-1}$。除去概率至多 $C a^{-4}$ 的一个事件，有
$$
 \boxed{\quad H_R(t)\le C_{R,a}+C d(1+\mathcal M)
       \quad(a\le t\le e_0).\quad}\tag{1}
$$

## 1　对数梯度的高次矩

对本段 $t$ 定义
$$
 U(t)=\int_0^\infty e^{-(1-d)u}H_R((t-du)_+)\,du,\quad
 f_t=\log(1+U(t)),\qquad D_t=\|\nabla f_t\|^2/R(z(t))^2 .
$$
令 $q_i=w_i e^t\exp(-(t-W_i)_+/d)$，$i\in R$。由 [391 第 1 节](../390-397/391-log-gradient.md) 有
$$
 H_R(t)\le\sum_{i\in R}q_i\le U(t),\quad
 d^2D_t\le\frac{\sum_{i,j\in R}q_i q_j r_{ij}}{(1+U(t))^2}\le1
$$
几乎处处成立。逐项 $q_i$ 不大于 $U(t)$ 中对应的贡献。对 $M_R$ 作同样的积分，则所得半正定矩阵在半正定序下控制 $\sum q_i a_i a_i^\top$，故也控制其 Frobenius 范数。对 $s=(t-du)_+\ge a/2$ 用 441 式 (1)，其余用 $\|M_R(s)\|_{\rm F}\le e^{a/2}$ 以及 $u\ge a/(2d)$。由三角不等式，在该篇的好事件上有
$$
 \left\|\sum_{i\in R}q_i a_i a_i^\top\right\|_{\rm F}
 \le \rho U(t)+C a^{-10p}.
$$
由 Cauchy 不等式，$\sum q_iq_j r_{ij}$ 至多为此范数乘 $\sum q_i$。将坏事件也计入，得
$$
 \mathbb E D_t^p\le C d^{-2p}(\rho^p+a^{-10p}) .\tag{2}
$$

## 2　转到每个时刻各自的平滑函数

以 $\theta=\arccos b_t$ 在独立高斯之间旋转，由 [392 式 (3)](../390-397/392-rotation.md)，
$$
 \Pr(f_t>\log(1+P_{b_t}U(t))+d)
 \le C d^{-2p} L^p \mathbb E D_t^p
 \le C a^{-6} .\tag{3}
$$
确实 $\theta^2 R(z(t))^2\le CL$。又 $d^{-4}\le a^{\gamma/25}$，
$L\rho=a^{-\gamma/4}$，故 $(L\rho d^{-4})^p\le a^{-21\gamma p/100}\le a^{-6.3}$。网格取左端点起间距至多 $d$ 的等分，含右端点，点数至多 $C a$。用并集界即可。

在 $a/2\le s\le t$ 保持 $b_t$ 不变，有
$$
 |\partial_s P_{b_t}H_R(s)|\le C\mathcal M/\sqrt L .
$$
用 [430 第 2 节](../428-438/430-frozen-scores.md) 的推导，那里只需 $z(s)\asymp\sqrt a$、$b_t\ge1/2$ 和 $\sigma_t^2\asymp L/a=o(1)$。故在 $U(t)$ 的积分中，$s=(t-du)_+\ge a/2$ 时可用此式，偏移量为 $du$，其余用 $P_{b_t}H_R(s)\le\mathcal M$。再用 442 式 (2)，得到
$$
 P_{b_t}U(t)\le \frac{B_{R,a}}{1-d}
 +C\mathcal M\left(\frac d{\sqrt L}+e^{-c a/d}
                  +\frac{e_0-a}{L}\right)
 \le B_{R,a}+Cd\mathcal M .
$$
最后用 $(e_0-a)/L\le C a^{-\gamma/4}\le C P^{-25}$。结合 (3)、$B_{R,a}\le C_{R,a}$ 和从左网格点至下一点计数最多增加 $e^d$ 倍，得到 (1)。

## 3　同时控制所有段

只要各段左端点间距至少 1，所有左端点不小于 $A$，每段满足以上条件，将各段失败概率求和，至多 $C A^{-3}$。同一总界可同时包括每段的 441 式 (1)。这里没有使用下标总数或最后一段所在的时间。
