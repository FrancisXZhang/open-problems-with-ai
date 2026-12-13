# 07　一个可单独检查的三组例子及其首项常数

2026-12-12。以下是针对特定矩阵族的独立推导。它不使用笔记 04 至 06 的谱截断、超收缩或高阶混合矩。本文没有确认首创，也不依赖前面较长的局部定理正确与否。

## 1　模型与拟议结论

令 $m=3n$，$L=2\log m$，$q=(\log L)^{-2}$，$\rho=q/L$，考虑 $m$ 充分大。取平面单位向量
$$
u_1=(1,0),\qquad u_2=(-1/2,\sqrt3/2),\qquad u_3=(-1/2,-\sqrt3/2).
$$
令 $Y\sim N_2(0,I)$，$\epsilon_{gi}$ 为独立标准正态且与 $Y$ 独立。设 $\bar\epsilon_g=n^{-1}\sum_i\epsilon_{gi}$，
$$
Z_{gi}=\sqrt\rho\,u_g^\top Y+
\sqrt{1-\rho}\frac{\epsilon_{gi}-\bar\epsilon_g}{\sqrt{1-1/n}},
\qquad 1\le g\le3,\quad1\le i\le n.
$$
每个坐标标准正态。组内不同项相关为 $(n\rho-1)/(n-1)>0$，组间为 $-\rho/2$。任意两项都相关。三组内部的零和方向贡献 $3(n-1)$ 维，三组均值贡献 2 维，故秩为 $m-1$，唯一线性约束为所有坐标之和等于零。

令 $F_m(\alpha)$ 为双侧 p 值按 Simes 规则拒绝的概率。对任何固定 $0<a_0\le\alpha\le a_1<1$，拟证以下一致展开
$$
\boxed{\quad \alpha-F_m(\alpha)=
\frac{\alpha^2 g'(\alpha)}{2L(\log L)^4}
+o\!\left(\frac1{L(\log L)^4}\right),\qquad g'(\alpha)>0 .\quad} \tag{1}
$$
常数完全由一维级数给出。对 $0<x<1$，令
$$
\pi_k(x)=(1-x)e^{-kx}\frac{(kx)^{k-1}}{(k-1)!}\ (k\ge1),\qquad
g(x)=\sum_{k=1}^\infty \pi_k(x)\log k .
$$

## 2　泊松过程的最后越线时间

令 $M_j$ 是前 $j$ 个独立参数 $x$ 的泊松变量之和。定义
$$
T_\infty=\max\{j\ge1:M_j\ge j-1\},\qquad
T_K=\max\{1\le j\le K:M_j\ge j-1\}.
$$
第一档必然合格。若 $x$ 在 $(0,1)$ 的固定紧子区间内，Chernoff 界给出 $P(M_j\ge j-1)\le C e^{-cj}$，故 $T_\infty$ 有一致指数尾，且 $E\log T_K=E\log T_\infty+O(e^{-c'K})$。最后越线时必有 $M_j=j-1$，否则第 $j+1$ 档也合格。此后各增量独立，故
$$
P(T_\infty=j)=P(M_j=j-1)\ P(M_l<l\ \forall l\ge1).
$$

最后一因子等于 $1-x$。为自足，取 $N$ 个独立均匀 p 值，用水平 $x$ 的 Simes 检验。令 $R$ 为最大越线排名，$R_i$ 是把第 $i$ 项改为零后的最大越线排名。若 $R>0$，恰有 $R$ 项过 $Rx/N$，这些项的 $R_i=R$。且 $p_i\le R_i x/N$ 保证原检验在 $R_i$ 越线。故拒绝指示为 $\sum_i {\bf1}_{p_i\le R_ix/N}/R_i$。每一份期望为 $x/N$，总拒绝概率为 $x$。前 $J$ 个长度为 $x/N$ 的相邻区间计数，固定 $J$ 后令 $N\to\infty$，收敛到独立参数 $x$ 的泊松变量，可由多项式概率生成函数直接看出。第 $J$ 档之后的越线概率由二项 Chernoff 界对 $j>J$ 求和，一致为 $O(e^{-cJ})$。先令 $N\to\infty$ 再令 $J\to\infty$，得到最后一因子的值。

因此 $P(T_\infty=k)=\pi_k(x)$，$E\log T_\infty=g(x)$。在紧子区间内任意固定次求导仅带来关于 $k$ 的多项式增长，指数尾保证可逐项求导。由对数导数
$$
\frac{d}{dx}\log\pi_k(x)=\frac{1-x}{x}k-\frac1x-\frac1{1-x}
$$
及 $\sum_k\pi_k(x)=1$，得到
$$
g'(x)=\frac{1-x}{x}\operatorname{Cov}_x(T_\infty,\log T_\infty)>0 .\tag{2}
$$
严格性由取独立副本后写成两个差的乘积再取期望得出，因 $T_\infty$ 非常数。

## 3　暂时去掉组内去均值

令 $X_{gi}=\sqrt\rho\,u_g^\top Y+\sqrt{1-\rho}\epsilon_{gi}$，记其拒绝概率为 $F^0_m$。先计算这个量，给定 $Y$ 时全部 $X_{gi}$ 独立。令 $t=\alpha/m$，$z_r=\Phi^{-1}(1-r/2)$，
$$
d_g=\sqrt q\,u_g^\top Y,\qquad
H_g(r)=P(2\Phi(-|X_{gi}|)\le r\mid Y)/r,\qquad
H(r)=\tfrac13\sum_g H_g(r).
$$
用
$$
W_s=\tfrac13\sum_g e^{-s^2q/2}\cosh(s d_g),\qquad W=W_1,\quad V=W'_1.
$$
令好事件 $A=\{\|Y\|\le\sqrt{40\log L}\}$。因 $\|Y\|^2$ 服从两自由度卡方分布，$P(A^c)=L^{-20}$。取 $K=\lceil B\log L\rceil$，其中 $B$ 仅依赖水平区间，稍后固定。以下条件估计在 $A$ 上一致。

**尾比公式。** 对所有 $t\le r\le\alpha$，$H_g(r)=1+o(1)$。对 $1\le j\le K$，有
$$
H(jt)=W+O(\log L/L),\qquad
H(jt)-H(t)=-\frac{\log j}{L}V
+O((\log L)^2/L^2).\tag{3}
$$
为证此式，令 $z=z_r$，$s=z/\sqrt L$，$\sigma=\sqrt{1-q/L}$，$z_\pm=(z\mp d_g/\sqrt L)/\sigma$。$H_g$ 是两个单侧比 $\overline\Phi(z_\pm)/\overline\Phi(z)$ 的平均。在 $A$ 上 $|d_g|=O(1/\sqrt{\log L})$，所有 $z$ 均 $O(\sqrt L)$。由正态风险率 $\mathcal R(z)=\phi(z)/\overline\Phi(z)=O(1+|z|)$，单侧对数比为 $o(1)$。若 $r\in[t,Kt]$，则 $s=1+O(\log L/L)$，且
$$
\log\frac{\overline\Phi(z_\pm)}{\overline\Phi(z)}
=\pm sd_g-qs^2/2+O(1/L),\qquad
\frac{d}{d\log r}\log\frac{\overline\Phi(z_\pm)}{\overline\Phi(z)}
=\frac{\mathcal R(z_\pm)}{\sigma\mathcal R(z)}-1
=\frac{q\mp d_g/s}{L}+O(L^{-2}).
$$
第一式用 $\log\overline\Phi(z)=-z^2/2-\log z-\tfrac12\log(2\pi)+O(z^{-2})$。第二式须保留一阶抵消，使用 $\mathcal R(z)=z+z^{-1}+O(z^{-3})$，因 $z_\pm-z=O(L^{-1/2})$，两个相对修正项 $z_\pm^{-2}$ 和 $z^{-2}$ 相差 $O(L^{-2})$。这些尾展开均由正态积分分部积分得到。将比值乘其对数导数，平均两侧和三组，得 $dH/d\log r=-V/L+O(\log L/L^2)$。积分得 (3)。

## 4　用拒绝份额把条件概率展开到一阶

本节所有计数均指 $X$ 的 p 值。记 $N(r)$ 是命中数。在 $A$ 上，$E[N(jt)\mid Y]\le a'j$ 对所有 $1\le j\le m$ 成立，其中 $a_1<a'<1$。条件独立使 Chernoff 界可用，$P(N(jt)\ge j\mid Y)\le e^{-cj}$。令 $R_i^K$ 为强制第 $i$ 项取零后的最大越线排名，限 $1\le j\le K$，现在 $i$ 遍历三组的 $m$ 项。记
$$
G_K=\sum_i{\bf1}_{p_i\le tR_i^K}/R_i^K.
$$
若截至 $K$ 有越线，最大越线排名为 $R$，则 $G_K=N(Rt)/R$，否则为零。故 $G_K$ 是截至 $K$ 的越线指示加 $(N(Kt)-K)_+/K$。由前述尾界及 $E[N(Kt)^2\mid Y]=O(K^2)$，溢出项条件均值为 $O(e^{-cK/2})$。更高排名的越线概率也是指数小。

令 $\widehat T=\max\{j\le K:N(jt)\ge j-1\}$。条件独立给出
$$
E[G_K\mid Y]=\tfrac{\alpha}{m}\sum_i E[H_{g(i)}(tR_i^K)\mid Y]
=\alpha E[H(t\widehat T)\mid Y]+O(K/m).
$$
第二个等号使用 $R_i^K$ 与 $\widehat T$ 仅在 $p_i\le Kt$ 时才可能不同。该条件概率为 $O(K/m)$，且尾比一致有界。用 (3) 得
$$
E[G_K\mid Y]=\alpha H(t)-\frac{\alpha}{L} V E[\log \widehat T\mid Y]
+O((\log L)^2/L^2+K/m).
$$
前 $K$ 档实际计数分布与独立参数 $\alpha W$ 的泊松计数分布的总变差至多
$$
O(K^2/m)+2\alpha\sum_{j=1}^K j|H(jt)-W|
=O(K^2/m+K^2\log L/L).
$$
事实上对每个指标，是否掉入前 $K$ 档是参数 $w_i=O(K/m)$ 的伯努利变量。用参数 $w_i$ 的泊松总数替换，单项总变差为 $O(w_i^2)$，每次命中再按其原条件档位概率独立标记。结果各档独立泊松。改变独立泊松均值的代价至多为均值变化绝对值之和，第 $j$ 档的原均值为 $\alpha[jH(jt)-(j-1)H((j-1)t)]$，首档第二项按零计。

因 $\log\widehat T\le\log K$，且 $\alpha W$ 在 $A$ 上留在 $(0,1)$ 固定紧子区间，用第 2 节可换成 $g(\alpha W)$，代价至多为上述总变差乘 $\log K$ 再加 $O(e^{-c'K})$。选 $B$ 足够大使各指数尾均为 $O(L^{-4})$。$V$ 在 $A$ 上有界。因此
$$
F^0_m(\alpha)=\alpha-\frac{\alpha}{L} E[{\bf1}_A V g(\alpha W)]+o(q^2/L).\tag{4}
$$
这里还使用 $E H(t)=1$ 和 $E[{\bf1}_{A^c}H(t)]=O(L^{-10})$。后者来自柯西不等式和 $E H(t)^2=O(1)$。具体地，同一组的尾比平方期望是构造两个独立残差副本后相关为 $\rho$ 的双侧联合尾概率除以 $t^2$。二元高斯密度与独立密度之比至多 $C'\exp[C'\rho(x^2+y^2)]$，尾积分比至多 $C''\exp(C''\rho z_t^2)=O(1)$。对三组用平方凸性即可。式 (4) 中 $g$ 只在 $A$ 上求值。

## 5　算出首项

令 $B_0=\|Y\|^2/4-1/2$。由 $\frac13\sum_g u_g u_g^\top=I/2$，
$$
W=1+q B_0+O_{L^p}(q^2),\qquad
V=2q B_0+O_{L^p}(q^2)
$$
对每个固定有限 $p\ge1$ 成立。直接展开指数和双曲余弦，余项被 $Cq^2(1+\|Y\|^6)e^{\|Y\|}$ 控制。又 $EV=0$ 因 $EW_s=1$，且 $E B_0^2=1/4$。在 $A$ 上对 $g(\alpha W)$ 在 $\alpha$ 处做带二阶余项的一阶展开。常数项乘 $V$ 的期望为 $O(qL^{-10})$，一次项给出
$$
\alpha g'(\alpha)E[V(W-1)]=\alpha g'(\alpha)(q^2/2+O(q^3)),
$$
其中取掉 $A$ 的限制只损失 $O(q^2 L^{-10})$。二阶余项贡献 $O(q^3)$。代入 (4) 即证 $F^0_m$ 的 (1)。

## 6　恢复奇异协方差

在定义的共同样本上耦合 $Z,X$。以概率至少 $1-O(m^{-3})$，每组均值绝对值至多 $C'\sqrt{\log m/n}$，全部 $\epsilon_{gi},X_{gi}$ 绝对值至多 $C'\sqrt{\log m}$，由正态尾界和并集界得到。于是
$$
\max_i|Z_i-X_i|=O(\sqrt{\log m/n}),\qquad
\max_i|\log p_i(Z)-\log p_i(X)|\le\eta_m=C''\log m/\sqrt m .
$$
后者由风险率上界逐坐标积分得到。因此
$$
F^0_m(\alpha e^{-\eta_m})-O(m^{-3})\le F_m(\alpha)
\le F^0_m(\alpha e^{\eta_m})+O(m^{-3}).
$$
对稍宽的紧子区间使用已证的均匀展开，$\eta_m=o(q^2/L)$，$g'$ 连续，得到 (1)。由 (2)，紧区间上的首项系数有正下界，所以对充分大的维数确有 $F_m(\alpha)<\alpha$。

## 7　为什么正依赖条件不能直接处理本例

各组选一个坐标，记为 $Z_1,Z_2,Z_3$，三者两两相关均为 $-c$，$c=\rho/2\in(0,1/2)$。以下固定 $m$，令 $T$ 趋于无穷，设 $B_T=\{|Z_2|\ge T,\ |Z_3|\ge T\}$。在 $B_T$ 条件下，$Z_2+Z_3\to0$ 依概率成立。为验证，令 $S=(Z_2+Z_3)/\sqrt2,D'=(Z_2-Z_3)/\sqrt2$，二者独立且方差依次为 $1-c,1+c$。$B_T$ 等价于 $\big||D'|-|S|\big|\ge\sqrt2 T$。对任意固定 $\epsilon>0$，
$$
P(B_T,|S|>\epsilon)\le P(|D'|\ge\sqrt2 T+\epsilon)+P(|S|\ge\sqrt2 T),
$$
而 $P(B_T)\ge P(|S|\le1/T)P(|D'|\ge\sqrt2 T+1/T)$。由正态尾渐近，分子两项相对于这个下界均趋零。

线性回归给出
$$
Z_1\mid Z_2,Z_3\sim
N\left(-\frac{c}{1-c}(Z_2+Z_3),\ 1-\frac{2c^2}{1-c}\right).
$$
对任意固定 $0<r<1$，$P(p_1\le r\mid B_T)$ 的极限严格小于 $r$，因为条件方差严格小于 1，条件均值趋零。于是充分大的 $T$ 满足
$P(B_T\mid p_1\le r)<P(B_T)$。$B_T$ 关于 p 值坐标单调递减，故此式违反下尾条件式的 PRDS 要求，逐点条件式也会推出下尾式，故两者均失败。

## 8　结论的限度

[Zhang (2026) 定理 4.1、5.2、6.1](https://arxiv.org/pdf/2611.02513v1#page=12) 的稀疏图或独立小块假设不成立，且 [Wei (2026) 附录 S5](https://arxiv.org/pdf/2611.40273v1#page=32) 的固定秩均匀球面设计和固定维度独立点局部结论也不能直接给出 (1)。这些比较只说明具体定理的条件或结论不同。本文没有证明所有其他方法或未检索到的论文都无法得到 (1)。本例的零和约束和三组相同大小都是明确的特定结构。

## 9　水平为 5% 时常数的有理数证书

对 $x=1/20$，第 2 节的对数导数对所有 $k\ge2$ 为正且不超过 $20k$。相邻两项的概率比为
$$
\pi_{k+1}/\pi_k=xe^{-x}(1+1/k)^k<3/20.
$$
于是 $g'(x)$ 在 $k>40$ 的尾和至多为 $\sum_{k>40}20 k^2(3/20)^{k-1}$，可用从第 41 项起的最大相邻比求几何界。前 40 项中 $e^{-1/20}$ 用交错级数第 21、22 次部分和夹住。把 $k=2^j z$ 分解为 $1\le z<2$，用
$\log z=2\sum_{l\ge0}[(z-1)/(z+1)]^{2l+1}/(2l+1)$
及同样的 $\log 2$ 级数，保留 32 项后余项由公比至多 $1/9$ 的几何级数控制。用 [audit_bridge.py](../checks/audit_bridge.py) 的有理数运算得到
$$
0.001836487479143858 < \tfrac12 x^2 g'(x)
<0.001836487479143859 .
$$
独立用 50 位十进制精度对前 90 项求导得约 $0.00183648747914385824188$，用于核对程序。只有有理数计算带有尾界。这是渐近公式中的系数区间，不能将其当成已知某个具体 $m$ 的误报概率。
