# 690　两个单位支撑方向之间转移权重时，区间必须够宽

2026-12-15。条件定理，解析证明草稿待独立复核。采用 [688](../676-689/688-uniform-interior-gap.md) 的最小元。令 $u,v$ 是两个单位范数支撑点，允许把其中一个改号使相关非负。假设不是同一条直线。记
$$
 X=\langle u,Y\rangle,\quad Z=\langle v,Y\rangle,\quad
 p=G(|X|)\wedge G(|Z|),\quad q=G(|X|)\vee G(|Z|),
 \quad F(t)=\mathbf1_{\{p\le t<q\}} .
$$
设 $K,K_2,B,B_t^+$ 如 [684](../676-689/684-cancel-first-moment.md)，记
$$
 I(u,v)=\mathbb E\int_p^q K(t)\,dt>0 .
$$
正性用 $p<q$ 几乎必然及 [647](../636-649/647-density-positive.md)。存在与两方向无关的 $\delta>0$、$C<\infty$ 及 $\eta>0$，使
$$
 \boxed{\qquad
 I(u,v)\le C\mathbb E\!\left[
   p^{-1-\eta} e^{-B^2/16}
   \mathbf1_{\{q-p\ge\delta p/(1+B)^2\}}\right].
 \qquad} \tag{1}
$$
还可取 $\eta$ 使上述权重 $p^{-1-\eta}e^{-B^2/16}$ 有一致有界的 $1+\eta$ 次矩。

## 1　集中到两个方向

由 [669](../653-670/669-variance-inequality.md)，
$$
 \mathbb E\iint_{t<r} K_2(t,r)tr(F(t)/t-F(r)/r)^2\,dt\,dr
 \le\int (H+1/c-c/z) F(t_s)^2/t_s\,d\Pi . \tag{2}
$$
具体地，对两个方向用各自范数小球上的归一化限制测度之差。它们之差相对 $\mu$ 有界且总质量为零。球心用原来的支撑点，末尾才可改号。小球趋于零时，条件分布函数之差对数据和时间按 $L^1$ 收敛到两个阈值指示量之差，见 [672 第 3 节](../671-675/672-localized-noise.md) 的耦合论证。其与 $F$ 在给定数据后至多相差一个整体符号。对平方差用 Fatou 不等式，对局部项由 [671 式 (3)](../671-675/671-near-unit-tail.md) 在这两个固定支撑点附近一致控制原点贡献，截断后用密度和支配收敛。这给出 (2)，并允许 [684 第 3 节](../676-689/684-cancel-first-moment.md) 在整个区间使用。此时积分有限性允许依赖该对方向。

## 2　比较两个时间

记 $A_*=\{q-p\ge\delta p/(1+B)^2\}$，$\beta=1/2+\eta$，其中 $\eta$ 按 [685](../676-689/685-uniform-origin.md) 选择，必要时减小。由 [684 式 (2)](../676-689/684-cancel-first-moment.md) 中的等式，抵消后的局部项准确写为
$$
 \int (R(t)/t+1/c-c/z)F(t)^2\,d\Pi,\qquad t=t_s .
$$
对 $t<r\le2t$ 使用该篇式 (4) 的第二种写法，正项用式 (3) 最后一行。对 $r>2t$ 且 $A_*^c$，取 $\delta<1$ 则 $F(t)F(r)=0$，保留 $-F(t)^2$。对 $r>2t$ 且 $A_*$，用 [685 第 2 节](../676-689/685-uniform-origin.md) 中的两项乘积上界。因此
$$
 \begin{aligned}
 \mathbb E\iint_{t<r}K_2(t,r)N(t,r)\,dt\,dr
 \le{}&\int\left(\frac{C_0(1+B)}{\sqrt t}-\frac c z\right)F(t)^2\,d\Pi\\
 &+C_1\int\mathbf1_{A_*}(1+B+B_t^+)t^{-\beta} F(t)^2\,d\Pi ,
 \end{aligned} \tag{3}
$$
其中 $N(t,r)=(F(t)-F(r))^2$ 当 $r\le2t$，其余为 $\mathbf1_{A_*^c} F(t)^2$。$C_0,C_1$ 不依赖 $\delta$。所有上界的可积性由 [685 式 (2)](../676-689/685-uniform-origin.md) 对两个方向分别使用，因 $F(t)^2\le R_u(t)+R_v(t)$。

## 3　区间很窄时

在 $A_*^c$ 且 $F(t)=1$ 的样本上，若
$z\le c\sqrt t/((C_0+1)(1+B))$，则 (3) 第一项的系数至多 $-1$。在其余这样的样本上取
$$
 h=\delta t/(1+B)^2,\qquad h\le w\le2h .
$$
选充分小的固定 $\delta$，有 $2h<z/2$ 且 $h/z^2\le C_2\delta$，因此 $k_c(z-w)/k_c(z)\ge1/2$。由 $q-t\le q-p<h$ 得 $r=t_{s+w}\ge t+w>q$，两种情况下均有 $N(t,r)=1$。按 [687 式 (2)](../676-689/687-uniform-localization.md) 对 $w$ 积分，贡献至少 $c_1(1+B)/\sqrt{\delta t}$。固定 $\delta$ 使 $c_1/\sqrt\delta>C_0+1$。由此 $A_*^c$ 上 (3) 第一项被吸收，且还多控制了 $\int\mathbf1_{A_*^c}F(t)^2\,d\Pi$。

将 $A_*$ 上的 $I$ 贡献也加进去，得到 (1) 左边至多为 (3) 最后一项积分的固定倍数。给定数据后按 [685 第 2 节](../676-689/685-uniform-origin.md) 的二进区间界，自 $p$ 往上求和，即得 (1)。最后 [655 第 1 节](../653-670/655-gaussian-boundary.md) 和共同相关下界给出 [685 式 (1)](../676-689/685-uniform-origin.md)，故 $\mathbb E[e^{-B^2/16}\mathbf1_{\{p\le t\}}]\le C t^{1+4\eta}$。由 $(1+\eta)^2<1+4\eta$，再作一次二进求和得到所述矩界。
