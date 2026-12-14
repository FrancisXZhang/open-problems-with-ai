# 392　用高斯旋转在一张网格上比较计数

2026-12-14。局部解析推导，待独立复核。接 [391](391-log-gradient.md)。目标是避免对每个门槛分别使用同一个概率误差。

## 1　参数和结论

使用 [390](390-count-energy.md)、391 的 $Y,H_t,A(t),U_t,f_t,M_B$。设 $h\ge1$，$B\ge100$，$0<d\le d_0$，$d_0\le1/100$ 是充分小的绝对常数，且
$$
 B d^8\ge100\log(1+B),\qquad M_B/h\le\exp(Bd^8/2).
 \tag{1}
$$
令
$$
 V=(1-d^3)B,\qquad \rho=d^5,\qquad L=1000\log(1/d),\qquad
 b_t^2=(1-L/A(t))_+,\quad b_t\ge0.
$$
用高斯算子 $P_b$ 定义
$$
 s(t,u)=\max(t/2,t-du),\qquad
 B_t=\int_0^\infty (1-d)e^{-(1-d)u} P_{b_t} H_{s(t,u)}\,du .
$$
下标 $t$ 区分得分 $B_t$ 与终点 $B$。存在确定的有限网格，含 $0$，其余点在 $(0,V)$，相邻间距和末点到 $V$ 的距离都不超过 $d$。除去概率至多 $Cd/h$ 的事件，对每个 $0\le t\le V$，以 $v$ 表示不超过 $t$ 的最近网格点，有
$$
 \boxed{\quad H_t\le e^{4d} B_v+4dh .\quad}\tag{2}
$$
这里 $B_0=\omega$。网格末点不必等于 $V$。

## 2　把随机旋转产生的误差积分

$Y'$ 与 $Y$ 独立同分布。对于每个固定 $t$，取 $\theta=\arccos b_t$。令 $X_u=Y\cos u+Y'\sin u$，则 $X_u$ 和 $\dot X_u$ 独立且都为标准高斯。固定 $t$ 时 $f_t=\log(h+U_t)$ 是 Lipschitz 函数。沿旋转路径积分，先对路径用 Jensen，再利用独立性，得到对任意正整数 $k$
$$
 \mathbb E|f_t(Y)-f_t(X_\theta)|^{2k}
 \le (2k-1)!!\,\theta^{2k}\mathbb E\|\nabla f_t(Y)\|^{2k}.
$$
导数在几乎所有样本和几乎所有路径参数处存在，由有限个投影及 Fubini 定理即可。因为 $P_{b_t}f_t\le \log(h+P_{b_t}U_t)$，再一次条件 Jensen 给出
$$
 \mathbb E\left[(f_t-\log(h+P_{b_t}U_t))_+^{2k}\right]
 \le C_k L^k\mathbb E D_t^k .\tag{3}
$$
这里 $\theta^2\le(\pi/2)^2(1-b_t^2)\le(\pi/2)^2 L/A(t)$，且 $D_t=\|\nabla f_t\|^2/A(t)$。

取 $k=10$。把 $f_t>\log(h+P_{b_t}U_t)+d$ 的概率记作 $p(t)$。由 [391 式 (3)](391-log-gradient.md)，
$$
 \frac1d\int_0^V p(t)\,dt
 \le \frac{C L^{10}}{h d^{41}}\left(
 d^{45}+(1+B)^2 e^{-Bd^8/2}\right)\le C'd/h .\tag{4}
$$
这里 $(1+B)^2 e^{-Bd^8/2}\le(1+B)^{-48}\le d^{45}$，并且 $d^3L^{10}$ 有界。令网格为 $0$ 加上 $r+jd<V$ 的所有非负整数 $j$，其中 $0<r<d$。将各正网格点的 $p$ 值之和对 $r$ 取均匀平均，结果等于 (4) 左端，故存在固定偏移量使该和至多为右端。起点没有误差，因为 $U_0$ 是常数。用并集界，除去所述小概率事件，所有网格点同时有
$$
 H_v\le U_v\le e^d P_{b_v}U_v+(e^d-1)h .
$$
这里只用网格的确定性存在，不根据实际样本挑选偏移量。

## 3　把卷积截到前半段

若 $b_v=0$，则 $P_{b_v}U_v=B_v/(1-d)$，因为每个 $H_s$ 均值为 $\omega$。其余情形 $A(v)>L$，故 $v>L/2-1$。在 $u\le v/(2d)$ 时，$s(v,u)=(v-du)_+$。后面的积分直接用 $H_s\le e^v$（$0\le s\le v$），得到
$$
 P_{b_v} U_v\le B_v/(1-d)+
 e^v e^{-(1-d)v/(2d)}/(1-d)\le B_v/(1-d)+d^2 .
$$
选择较早的网格点给 $H_t\le e^d H_v$，从而得到 (2)，使用 $e^{2d}/(1-d)\le e^{4d}$、$e^{2d}d^2+e^d(e^d-1)h\le4dh$。
