# 111　有限网格上的随机密度与正的接受余量

2026-12-13。证明草稿。接 [110](110-gaussian-mixture.md)。考察任意固定 $0<r<1$ 和 $B_0>0$，假设 $m\to\infty,\ \|R-I\|_{\rm op}\le r,\ 1/2\le\alpha<1,\ m(1-\alpha)^2\le B_0$。下述 $c,C$ 可以依赖 $r,B_0$。沿用 110 的 $\delta,t=\alpha/m,G,\tau_j,\mathcal T_{m,\alpha}$。欲证存在 $c>0$，
$$
E\mathcal T_{m,\alpha}(G)\ \ge\ 1+c\tau_1-o(1) .\tag{1}
$$
最后的误差绝对大小一致趋零，尚未写成 $o(\tau_1)$。极小的 $\tau_1$ 在 [112](112-critical-spectrum.md) 另行处理。

## 1　先作有限网格近似

令 $P_b$ 表示对 $[0,1]$ 上 $b$ 个等长区间各自取均值，$b$ 取偶数，$G_b=P_bG$。我们有
$$
\lim_{b\to\infty}\sup_{m,R,\alpha}
E|\mathcal T_{m,\alpha}(G)-\mathcal T_{m,\alpha}(G_b)|=0.\tag{2}
$$
为此对积分为零的复函数 $g$ 写
$$
B(g)=\|g\|_2+\int_0^1 |g(p)|p^{-1/2}dp+
\operatorname*{ess\,sup}_{[1/2,1]}|g|.
$$
直接推广 [108 第 3 节](108-poisson-ballot.md) 的估计，
$$
|\mathcal T_{m,\alpha}(g)|\le
C\exp\{\|g\|_2^2/2+C B(g)\} .\tag{3}
$$
具体地，取 $f=|1+g/\sqrt m|$。$\int f\le(1+\|g\|_2^2/m)^{1/2}\le1+\|g\|_2^2/(2m)$。若 $\delta\ge1/16$，直接用 $(\int f)^m$。若 $m\le128\|g\|_2^2$，接受必有一个点大于 $\alpha$，并集界给出 $m(1+B(g)/\sqrt m)(\int f)^{m-1}$。其余情形，泊松化公式的前因子至多 $C\sqrt m\,e^{\|g\|_2^2/2}$。中间区间总强度仍至少 $m/4$，因为 $\|f-1\|_2\le\|g\|_2/\sqrt m$。两段漂移估计用 $\sqrt m|f-1|\le |g|$。$m<16$ 时也可以直接用并集界。即得 (3)。

第一个区间外，$p^{-1/2}$ 在每个区间上的最大最小比至多 $\sqrt2$，而第一个区间的平均权重恰为其最小值的 2 倍。故 $B(P_b g)\le2 B(g)$。对每个 $a_j$，$B(a_j-P_ba_j)\to0$，由连续性及在 0 附近的加权可积性得到。由 108 式 (2)，一致地
$$
B(G)+B(G_b)\le C\sum_j r^j\sqrt j\,|\xi_j|=:V,\qquad
\|G_b\|_2\le\|G\|_2\le(\sum_j r^{2j}\xi_j^2)^{1/2}=:W.
$$
$B(G-G_b)$ 的逐项绝对值和上界 $\sum r^j|\xi_j| B(a_j-P_ba_j)$ 几乎处处趋零，不依赖 $m,R$。沿 $G,G_b$ 间的线段求导，以 $B$ 范数为 1 的方向在单位复圆取一次系数，由 (3) 得
$$
|\mathcal T(G)-\mathcal T(G_b)|
\le C B(G-G_b) \exp((W+1)^2/2+C V).
$$
右侧有一致可积包络，因为 $E e^{q W^2/2}<\infty$ 对某个 $q>1$ 成立（取 $qr^2<1$），$V$ 有所有线性指数矩（可按权重用 Jensen 不等式）。这证明 (2)。

## 2　比较核在每个门槛上方向正确

令 $K(p,q)=E G(p)G(q),\ K_b(p,q)=E G_b(p)G_b(q)$，均使用 $L^2$ 核。写
$$
L_b(u,w)=\int_0^u\int_0^w K_b(p,q)\,dq\,dp,\quad
D_b(u,w)=L_b(u,w)/u-L_b(w,w)/w,\qquad 0<u\le w\le1.
$$
则
$$
D_b(u,w)\ge0 .\tag{4}
$$
理由是未分箱时的二重积分核为
$$
L(u,w)=m^{-1}\sum_{i\ne l}\left[C_{R_{il}}(u,w)-uw\right],\tag{5}
$$
其中 $C_\rho$ 是双侧高斯 p 值的二元分布函数。将两个阈值指示展开于单变量正交基，使用 $E[h_j(X)h_k(Y)]=\mathbf1_{j=k}\rho^j$ 和偶性即得。对固定的 $w$，$C_\rho(u,w)$ 关于 $u$ 凹，因给定第一个 p 值后第二个不超过 $w$ 的概率随第一个 p 值不增，见 [107 第 1 节](107-spectrum-audit.md)。$L_b$ 恰是 $L$ 在网格顶点上的双线性插值，仍关于首变量凹，在 0 处为零，给出 (4)。

还需要正下界。在
$$
1/16\le w\le1/3,\qquad w/3\le u\le2w/3
$$
上，有某个 $b_0$，对全部偶数 $b\ge b_0$，
$$
D_b(u,w)\ge c\,\tau_1 .\tag{6}
$$
对未分箱的 $L$，由 [109 第 2 节](109-separated-coefficients.md) 的积分下界，每个相关对在 (5) 中对差的贡献至少 $c R_{il}^2/m$。另一方面，由二元 Hermite 展开，$[C_\rho(u,w)-uw]/\rho^2$ 在 $|\rho|\le r$ 上构成一致等度连续的族，包括 $\rho=0$ 的延拓。具体地，核算子在去除常数的双侧函数空间上范数至多 $\rho^2$，故改动首门槛 $\Delta$ 的差商绝对值至多 $\sqrt{|\Delta|}$，第二门槛同理。双线性插值的误差至多 $2\tau_1/\sqrt b$，在该紧区间除以 $u,w$ 仍足够小。这证明 (6)。

## 3　有符号乘积的精确边界恒等式

固定 $b$。写 $f(p)=1+G_b(p)/\sqrt m$，则 $\int f=1$，但 $f$ 未必非负。取外部 $m-2$ 个点，按 105 记
$$
U=Q_t,\quad W_0=Q_{2t},\qquad
Q_x=x+\max\{t|S|:p_i\le x+t|S|,\ i\in S\}.
$$
有
$$
\boxed{\quad
\delta(E\mathcal T(G_b)-1)
=(m-1)t\int D_b(U,W_0)\ E\prod_{\rm 外部} f(p_i)\,d\boldsymbol p_{\rm 外部} .\quad}\tag{7}
$$

证明直接用份额。第 $i$ 项被强制设为零后，最大成功质量记作 $Q$。恢复该项后份额为 $t\mathbf1_{\{p_i\le Q\}}/Q$。各项份额和为拒绝指示，对任意有符号乘积都可按此积分。积分第 $i$ 项并减掉名义值 $t$，留下
$$
\frac t{\sqrt m} E\int \left[\frac1Q\int_0^Q G_b(p)\,dp\right]\prod_{j\ne i} f(p_j)\,d\boldsymbol p_{-i}.
$$
对高斯向量的线性函数 $G_b$ 作一次分部积分。导数命中 $j\ne i$ 后有 $1/\sqrt m$ 和核 $K_b(p,p_j)$。固定其余变量，$p_j\le W_0$ 时 $Q=W_0$，否则 $Q=U$。利用核沿整段的积分为零，积分 $p,p_j$ 得 $L_b(W_0,W_0)/W_0-L_b(U,W_0)/U$。从拒绝转为接受变号，再按 $m(m-1)$ 种有序对相加得 (7)。所有操作均为有限维高斯多项式矩和有界区间的积分。

## 4　负值事件的总影响

令 $E_b=\{\|G_b\|_\infty\le\sqrt m/2\}$。在该事件上每项 $f\ge1/2$。对固定 $b$，$\|G_b\|_\infty\le\sqrt b\,W$，故 $P(E_b^c)\to0$ 且有指数尾界。将 (7) 右端内的期望限到 $E_b^c$，所得积分的绝对值为 $o_b(\delta)$，其中对 $b$ 只要求先固定再令 $m\to\infty$。核的绝对值有有限上界 $C_{b,r}$，例如用 $\|G_b\|_\infty\le\sqrt b W$。分两类检查。

- 若 $W_0=\alpha$，因核的第二变量积分为零，$D_b(U,\alpha)\le2 C_{b,r}\delta$。
- 若 $W_0<\alpha$，必有一个外部 p 值在 $(\alpha,1]$。用并集界，对这个成员的绝对积分至多 $\delta(1+\sqrt b W/\sqrt m)$，其余成员的绝对积分乘积至多 $e^{W^2/2}$。

所以除去 $\delta$，只需估计 $C_{b,r}m E[\mathbf1_{\{W>\sqrt{m/(4b)}\}}(1+\sqrt b W)e^{W^2/2}]$，由第 1 节的 $q>1$ 指数矩趋零。这里保留 $\delta$ 的一次方使 $\alpha$ 没有接近 1 的速度限制。

## 5　好事件上不依赖网格精细程度的余量

对固定的外部数据，利用 $E_b$ 对高斯整体翻号不变，$\log(1+x)\ge x-2x^2$ 对 $|x|\le1/2$，当 $P(E_b)\ge1/2$ 时 Jensen 不等式给出
$$
E[\mathbf1_{E_b}\prod_{\rm 外部} f(p_i)]
\ge \tfrac12\exp\left(-\frac4m\sum_{\rm 外部} K_b(p_i,p_i)\right).\tag{8}
$$
确实，条件于 $E_b$ 后各 $G_b(p_i)$ 仍中心化，二阶矩至多无条件二阶矩的两倍。

在 (7) 中按独立外部均匀点分组。只取
$$
\lceil m/8\rceil\le l\le\lfloor m/4\rfloor,\qquad
l/3\le a\le2l/3,\qquad W_0=lt,\quad U=at .\tag{9}
$$
此处 $w=lt\in[1/16,1/3]$，$u=at\ge1/48$。给定 (9) 的一档及各段标签，前 $a-1$ 个点在 $[0,u]$ 内仍独立均匀。其余点都在 $[u,1]$。有
$$
\int_0^1 K_b(p,p)\,dp\le\sum_j r^{2j},\qquad
\sup_{p\ge1/48}K_b(p,p)\le C_r
$$
对一切充分大的 $b$ 一致。第一式由 $L^2$ 投影不增范数，第二式因分箱只需用 $p\ge1/96$，在该区间 [108 第 2 节](108-poisson-ballot.md) 的复圆界同样给出 $|a_j(p)|\le C j^{1/4}$。因此 (8) 指数内的平均对角核在每一档中期望有统一上界。再对外部点用 Jensen，(8) 在每一档中的平均至少为 $c_r>0$，与 $b$ 无关。

由 105 的 (2)、(3) 和第 3 节中阶乘比较，(9) 的总概率至少 $c_{B_0}\delta$。具体地，$l\delta^2\le B_0$ 使每个 $l$ 的概率至少 $c e^{-4B_0}\delta/\sqrt l$，给定 $l$ 后中间三分之一的概率至少 $c/\sqrt l$，而该区间的 $\sum 1/l$ 有正下界。由 (4) 可放弃好事件上的其余所有档。将 (6)、(8)、(9) 和第 4 节代回 (7)，用 $(m-1)t\ge1/4$ 得
$$
E\mathcal T(G_b)\ge1+c_{r,B_0}\tau_1-o_{b,r}(1).
$$
正系数不依赖 $b$。先按 (2) 将固定偶数 $b$ 取得足够大，再令 $m$ 充分大，得到 (1)。所有范围中 $\delta>0$，没有直接把 $\alpha=1$ 代入。

**关键次序。** 均匀网格只用于比较模型。原始 p 值仍取连续分布。第 4 节对每个固定网格有界，第 5 节下界统一于充分细的所有网格，两者的常数依赖不同。
