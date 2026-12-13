# 138　只用小子阵的大支撑截断，不限制整阵谱或秩

2026-12-13。证明草稿。以下路线与 [129](129-bounded-spectrum.md) 和 [137](137-weaker-projection.md) 的条件展开独立。目标是在任意预先固定的水平上界 $a<1$ 下，允许所有两两相关都不太大的任意半正定阵。无需约束每行非零个数、相关平方和、谱上界或零特征值数。后续计算见 [139](139-weak-pair-expansion.md)。

## 1　符号和一个有限恒等式

固定 $0<a<1$，$0<\alpha\le a$，$t=\alpha/m,\ \Lambda=\log(1/t)$。令 $p_i=2\Phi(-|Z_i|)$，$Z\sim N(0,R)$，其中 $R$ 是任意相关阵。记
$$
r=\max_{i\ne j}|R_{ij}|,\qquad S_2=\sum_{i<j}R_{ij}^2.
$$
暂取 $m$ 足够大。$f$ 取全部排名都通过的接受指示，或仅检查最前 $J$ 个排名的接受指示 $f_J$。写 $U$ 为 $[0,1]$ 上均匀概率测度，记
$$
D_I(f)=E\int f(x)\prod_{i\in I}(\delta_{p_i}-U)(dx_i)
  \prod_{i\notin I}U(dx_i),\qquad I\subseteq[m].
$$
空集是完全独立时的期望，实际接受概率是 $\sum_I D_I(f)$，这是展开有限个测度差的结果。单点为零。对全部排名，独立接受概率为 $1-\alpha$，见 [104 第 2 节](104-ballot-projection.md)。$D_{\{i,j\}}$ 是只留一对相关后的接受概率与独立概率之差。整个矩阵即使奇异，有限恒等式也适用。

若所检事件只用 $x_i\le b$ 的坐标及其取值，所有大于 $b$ 的值可当作同一个符号 $\perp$。定义
$$
g_J(x_J)=\sum_{T\subseteq J}(-1)^{|J|-|T|} f(x_T,\perp_{[m]\setminus T}).
$$
这里 $J$ 是标签集合，与 $f_J$ 中作排名数的整数按上下文区分。有限反演给 $f=\sum_J g_J$，且
$$
|g_J|\le 2^{|J|}\mathbf1_{\{x_i\le b\ \forall i\in J\}}.
$$
若 $N=\#\{p_i\le b\}$，则截至 $|J|\le K$ 后在 $N\le K$ 时无误差。当 $N>K$，利用 $\binom Nj\le\binom NK\binom Kj$ 对 $j\le K$ 成立，实际函数和截断多项式之差的绝对值至多 $2\cdot3^K\binom NK$。

## 2　只需至多 $K$ 个位置的联合概率

设 $K\le m$ 且对全部 $|I|\le K$ 有
$$
P_R(p_i\le b,\ i\in I)\le v^{|I|},\qquad b\le v\le 1 .
$$
则
$$
\left|E_R f-\sum_{|I|\le K}D_I(f)\right|
\le 2(3emv/K)^K+\sum_{j>K}(8emv/j)^j .
\tag{1}
$$
先按第 1 节截断 $g_J$，用 $E\binom NK\le\binom mK v^K$ 控制实际期望误差。对 $|J|\le K$ 的各项，只有 $I\subseteq J$ 时 $D_I(g_J)$ 才可能非零，故其全部期望均已被 $|I|\le K$ 覆盖。还需在 $|I|\le K$ 的和中扣除所有 $|J|>K$ 的项。对每个 $I\subseteq J,\ |I|\le K$，展开测度差，保留原坐标的那个子集大小不超过 $K$，其余点独立均匀，所以
$$
|D_I(g_J)|\le 2^{|J|+|I|} v^{|J|}.
$$
再按 $I\subseteq J$ 求和，系数至多 $6^{|J|}$，放宽为 $8^{|J|}$ 便得 (1)。证明无需高于 $K$ 阶的联合命中估计。若直接将支持大小超过 $K$ 的原始差分绝对值求和，就会丢掉这个特点。

## 3　有限子阵的复密度估计

对 $k$ 个位置取相关子阵 $I_k+A$，$A$ 对角为零，$r_0$ 是其最大非对角绝对值。考虑 $I_k+zA$，$z$ 为复参数。当 $\|zA\|_{\rm op}\le\varepsilon\le1/4$ 时相应双侧 p 值密度的解析延拓 $c_z$ 满足
$$
|c_z(p)|\le e^{k\varepsilon}\prod_{i=1}^k p_i^{-2\varepsilon}.
\tag{2}
$$
理由为取 $x_i=\Phi^{-1}(1-p_i/2)$ 及其独立翻号，平均高斯密度比
$$
\det(I_k+zA)^{-1/2}
\exp(x^\top[I_k-(I_k+zA)^{-1}]x/2).
$$
行列式因子的模至多 $(1-\varepsilon)^{-k/2}$，逆阵差范数至多 $\varepsilon/(1-\varepsilon)$，且 $x_i^2\le2\log(1/p_i)$。根号分支由 $z=0$ 连续延拓。按此可积上界，积分后仍为解析函数。对原始实相关，若 $k r_0\le1/4$，取 $\varepsilon=k r_0$，任意 $0<v_0\le1$ 有
$$
P(p_i\le v_0,\ 1\le i\le k)\le
\left[v_0\,\exp\{C k r_0(1+\log(1/v_0))\}\right]^k .
\tag{3}
$$
此处 $1/(1-2\varepsilon)\le e^{4\varepsilon}$。

## 4　只检验对数个排名

沿任意 $m\to\infty,\ 0<\alpha\le a,\ r\Lambda^2\to0$ 的序列，令 $f$ 为完整接受指示。给定固定 $N_0>0$，可以先选固定 $C_0>0$，再选 $C_1>0$，令
$$
J_0=\lceil C_0\log m\rceil,\quad K=\lceil C_1\log m\rceil,
\quad b=J_0 t .
$$
则
$$
\boxed{\quad
\alpha-F_R(\alpha)=
\sum_{2\le |I|\le K}D_I(f_{J_0})+O(t^{N_0}) .
\quad}\tag{4}
$$

**晚排名。** 取 $H=\lceil H_0\log m\rceil$，$H_0$ 为固定大常数。先固定 $\epsilon>0$ 使 $a e^{2\epsilon}<1$，再令 $C_0$ 足够大使 $H/l\le1-e^{-\epsilon}$ 对 $l>J_0$ 成立。由 (3)，因 $H r(1+\Lambda)=o(1)$，$H$ 个指定位置的联合命中概率至多 $(lt\, e^\epsilon)^H$。若排名 $l$ 越线，则至少有 $\binom lH$ 个 $H$ 子集命中。故
$$
P_R(p_{(l)}\le lt)\le\frac{\binom mH}{\binom lH}(lt\, e^\epsilon)^H
\le(\alpha e^{2\epsilon})^H.
$$
令 $H_0$ 足够大使对全部 $l>J_0$ 求和后至多 $O(t^{N_0+3})$。具体地，取出 $\alpha^{N_0+3}$ 后余下的 $(ae^{2\epsilon})^{H-N_0-3}$ 抵消任意预定的 $m$ 的幂。相同证明对独立和所有只留一对的模型成立。

**早排名。** 对任意固定 $C_1$ 有 $K r(1+\Lambda)=o(1)$。由 (3)，在 $b$ 处可用第 2 节的 $v=2b$。式 (1) 的右侧至多
$$
2(6e\alpha J_0/K)^K+\sum_{j>K}(16e\alpha J_0/j)^j.
$$
把 $C_1$ 固定得足够大使 $16e J_0/K\le1/2$，且 $2^{-K}\le m^{-N_0-3}$。正因为 $C_1$ 只依赖预先选好的常数，(3) 对这一截点仍适用。右侧即为 $O(t^{N_0+3})$。将 $f_{J_0}$ 的实际和独立期望相减，再用晚排名估计，得到 (4)。此外 (4) 的所有二元项可同时换回 $D_I(f)$，误差至多 $O(m^2 t^{N_0+3})$。

## 5　低次数支撑的解析消去

在第 4 节的范围内，对 $2\le k=|I|\le K$ 令 $r_I$ 为该子阵的最大非对角绝对相关。则
$$
|D_I(f_{J_0})|\le (C_a kt)^k(C k r_I\Lambda)^k .
\tag{5}
$$
取 $r_I=0$ 时直接为零。其余设 $z$ 将该子阵的所有非对角相关同时乘以 $z$。由 (2) 可在 $|z|\le1/(8 k r_I\Lambda)$ 解析估计，此时 $\varepsilon=1/(8\Lambda)$ 可用，且圆半径最终至少为 2。相应的积分用联合密度 $c_z$，每个位置以 $\delta_{p_i}-U$ 作差，外部位置独立均匀。把接受换成拒绝并变号，按首次越线排名 $l\le J_0$ 分割。

记 $v=lt$。对每个位置，事件只区分 $p\le v$ 时的具体 p 值，其余合并为一个符号。合并后的 $\delta_p-U$ 在 $p\le v$ 时变差至多 2，在 $p>v$ 时变差为 $2v$。由 (2) 对原 $p$ 积分，单个位置的代价至多 $C v^{1-2\varepsilon}\le C' v$，最后用 $v\ge t$。在首次越线的单元中乘 $e^{\theta(N(v)-l)}\ge1$，$N(v)$ 为实际门槛计数，先已对测度取变差。每个指定位置多付 $e^\theta$，外部位置合计至多 $\exp(\alpha l(e^\theta-1))$。取固定 $\theta>0$ 使 $\theta-a(e^\theta-1)>0$，按 $l$ 求和，圆上整个积分至多
$$
\sum_{l\ge1}(C_a lt)^k e^{-c_a l}\le(C_a' kt)^k.
$$

最后证明前 $k-1$ 次 Taylor 系数和常数项均消失。在零附近把每条非对角边独立作为参数，符号翻转一个坐标使相连参数反号，双侧密度不变，故每个非零单项式在每个顶点上的总次数均为偶数。某顶点次数为零时，令其相连参数为零即可看出该系数与该点 p 值无关，作差积分为零。因此每个保留顶点的度数至少为 2，单项式的边总重数至少 $k$。取回单变量 $z$，对除以 $z^k$ 的解析函数用最大模原理，在 $z=1$ 即得 (5)。当 $k=2$ 时只有一条边，故扣去二次项后的余项满足同样的估计，第二个括号指数可从 2 换为 4。上述首次越线估计也可把 $J_0$ 换成 $m$，因 $lt\le a$ 且加总时已放宽到所有 $l$。
