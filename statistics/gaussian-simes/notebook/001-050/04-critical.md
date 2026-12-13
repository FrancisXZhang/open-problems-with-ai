# 04　临界弱相关尺度上的一致上界与严格余量

2026-12-12。**研究推导，待交叉复核。** 本笔记不依赖 01 的高阶展开。用到的凸集比较思路与 [Zijian Wei (2026) 定理 2.1](https://arxiv.org/pdf/2611.40273v1#page=2) 有关。该文对数积分统计量给出一般维数的极大不等式，应用到原检验时有系数 $e$。下面只考虑特定相关尺度，直接研究原检验的大小排名。本文并未确认文献优先权。

## 0　要证的局部命题

沿用 $F_\Sigma(\alpha)=P(\exists k:p_{(k)}\le k\alpha/m)$，$p_i=2\Phi(-|Z_i|)$，$Z\sim N_m(0,\Sigma)$。本篇专用符号
$$
L=2\log m,\quad B=L\Sigma,\quad
D_m=\frac1{m^2}\sum_{i\ne j}B_{ij}^2,\qquad
\max_{i\ne j}|B_{ij}|\le C .
$$
$C>0$ 是任何固定常数，允许任意符号、稠密、奇异。下列界对于任意固定 $0<a_0\le\alpha\le a_1<1$ 一致。

1. $F_\Sigma(\alpha)\le\alpha+o(1)$，其中误差在上述矩阵上一致趋于零。
2. 每给定 $\eta>0$，若 $D_m\ge\eta$，则存在仅依赖 $C,\eta,a_0,a_1$ 的 $\delta>0,m_0$，对所有 $m\ge m_0$ 有 $F_\Sigma(\alpha)\le\alpha-\delta$。
3. 若 $D_m\to0$，则 $F_\Sigma(\alpha)-\alpha\to0$。这里**没有**断言误差有固定符号。

核心困难是各个排名尺度会共享一个随机环境。即使最小几个 p 值的联合分布已知，也不能忽略中间排名。本文将它们分别控制，并在同一概率空间上合并。

## 1　谱截断的平方误差可以一致做小

把 $B=P+R$ 按非负特征值降序作谱分解，$P$ 保留前 $d$ 项，$R$ 保留其余项。记 $\lambda_j$ 为 $B/m$ 的特征值。则
$$
\lim_{d\to\infty}\limsup_{m\to\infty}\sup_{\Sigma}
\frac1{m^2}\sum_{ij}R_{ij}^2=0. \tag{1}
$$
注意 $\sum\lambda_j=L$ 无界，仅靠迹和二阶矩不能直接推出 (1)。

写 $R_{ij}=x_i^\top x_j$，$X$ 均匀抽取一个 $x_i$，$X'$ 独立同分布，$T=E XX^\top$，$\tau=\operatorname{tr}(T^2)=\sum_{j>d}\lambda_j^2$。对每个固定整数 $k\ge1$，
$$
E(X^\top X')^{2k}\le m^{-2}\sum_{ij}B_{ij}^{2k}\le C^{2k}+L^{2k}/m.
$$
第一步来自 Schur 乘积定理。把 $(P_{ij}+R_{ij})^{2k}$ 逐项展开，每个乘积矩阵都是半正定的，所有元素之和非负。

取与 $X$ 独立的 $G\sim N(0,T)$，另取独立副本 $G'$。对张量 $E X^{\otimes 2k}$ 和 $E G^{\otimes 2k}$ 用柯西不等式，得到
$$
E(X^\top X')^{2k}
\ \ge\ \frac{[E(X^\top G)^{2k}]^2}{E(G^\top G')^{2k}}
\ \ge\ (2k-1)!!\,\frac{\tau^{2k}}{E(G^\top T G)^k}
$$
（$\tau>0$）。第二步先条件化一个向量，使用高斯偶数矩及 $E(X^\top T X)^k\ge\tau^k$。

若 (1) 不成立，能让 $d,m\to\infty$ 且 $\tau\ge\tau_0>0$。但 $\operatorname{tr}((B/m)^2)\le C^2+L^2/m$，故 $\|T\|_{\rm op}=\lambda_{d+1}\to0$。随机变量 $G^\top T G/\tau$ 是独立 $\chi_1^2$ 的加权平均，权重为 $\lambda_j^2/\tau$，最大权重趋零。其方差趋零，且由凸性各阶矩一致有界，故其固定 $k$ 阶矩趋 1。于是每个 $k$ 都满足 $(2k-1)!!\tau_0^k\le C^{2k}$，取 $k$ 足够大矛盾。

写 $P_{ij}=b_i^\top b_j$，$b_i\in\mathbb R^d$。固定 $d$ 后，坏指标集合 $J=\{i:\|b_i\|^2>C+1\}$ 满足 $|J|/m\to0$，一致于矩阵。证明如下。平均平方范数为 $\sum_{j\le d}\lambda_j\le\sqrt{d(C^2+L^2/m)}$，故可先丢掉超过任意大固定半径的一小部分。在剩余有界球内，若坏点比例不趋零，用有限个直径小于 1 的集合覆盖，就有某一簇含正比例坏点，两两内积大于 $C+1/2$。该簇上 $R$ 的所有元素之和非负，故 $B$ 的簇内平均值也大于 $C+1/2$，与非对角上界及对角项平均贡献为 $o(1)$ 矛盾。

以下记 $I=J^c$，把 $J$ 中的载荷另置为零，即 $\tilde b_i=b_i{\bf1}_{i\in I}$，$D=\sqrt{C+1}$。原统计量仍保留坏指标。可同时构造
$$
Z_i=(b_i^\top Y+\xi_i)/\sqrt L,\qquad
Y\sim N_d(0,\mathrm{Id}),\quad \xi\sim N(0,R),\quad Y\perp\xi .
$$
记 $\varepsilon_d(m)=m^{-1}\|R\|_F$，$S_b=m^{-1}\sum_i\tilde b_i\tilde b_i^\top$。若 $D_m\ge\eta$，则对充分大的固定 $d$ 以及随后充分大的 $m$，有 $\operatorname{tr}(S_b^2)\ge\eta/2$。这是因为好指标对上的 $B_{ij}$ 平方和除以 $m^2$ 至少为 $\eta-2C^2|J|/m$，而 $P$ 与 $B$ 的归一化平方范数之差的绝对值在取平方根后不超过 $\varepsilon_d(m)$。

## 2　有限因子给出的条件均值

记 $z_u=\Phi^{-1}(1-u/2)$，$s(u)=z_u/\sqrt L$，定义
$$
W_s(y)=\frac1m\sum_i
\exp(-s^2\|\tilde b_i\|^2/2)\cosh(s\tilde b_i^\top y).
$$
对每个 $s$ 有 $E W_s(Y)=1$。记 $N_H(u)=\sum_{i\in H}{\bf1}_{p_i\le u}$，$N=N_{I\cup J}$。固定 $d$ 后，当 $m\to\infty$，
$$
\sup_{a_0/m\le u\le1}
\left|\frac{E[N_I(u)\mid Y]}{mu}+\frac{|J|}{m}-W_{s(u)}(Y)\right|
\xrightarrow{P}0. \tag{2}
$$
证明只需把 $\|Y\|$ 限在任意固定大球。任一好指标的条件分布为 $N(v/\sqrt L,1-c/L)$，其中 $v=b_i^\top Y$ 和 $c=\|b_i\|^2$ 有界。以 $x=z_u$ 表示阈值，则 $0\le x\le (1+o(1))\sqrt L$。两个单侧尾部的比值分别满足
$$
\frac{\overline\Phi((x\mp v/\sqrt L)/\sqrt{1-c/L})}{\overline\Phi(x)}
=\exp\{\pm v x/\sqrt L-c x^2/(2L)+o(1)\}.
$$
可沿任意子列验证一致性。$x$ 有界时由连续性，$x\to\infty$ 时由 $\overline\Phi(x)\sim\phi(x)/x$，分母分子标准化阈值的比值趋于 1，平方差直接展开即可。两侧取平均并求和得 (2)。下文也用到 $s(\alpha j/m)\to1$ 对任意固定 $j$ 一致于 $\alpha$，且充分大时 $s(a_0/m)<1$，后者由 $2\overline\Phi(\sqrt L)<a_0/m$ 得到。

## 3　同时控制所有大排名

设 $K\ge1$ 固定，$\lambda>1$ 固定。取网格 $u_j=\min(1,\lambda^j K\alpha/m)$，从 $j=0$ 到第一次取值 1 的 $n$，$s_j=s(u_j)$。定义误差过程
$$
H_j=\frac{N_I(u_j)-E[N_I(u_j)\mid Y]+N_J(u_j)-|J|u_j}{m u_j}.
$$
存在只依赖 $C,a_0,\lambda$ 的常数 $A$ 使
$$
\left\|\max_{0\le j\le n}|H_j|\right\|_2
\le A\left[\sqrt{\varepsilon_d(m)}+|J|/m+1/\sqrt K\right]. \tag{3}
$$
这里 $\|\cdot\|_2$ 表示随机变量的二阶矩开方。证明分两步。

### 3.1　两点协方差在缩放后具有一致光滑性

对标准正态对 $(U,V)$、相关系数 $h/L$，记
$$
g_h(s,t)=
\frac{P(|U|\ge\sqrt L s,\, |V|\ge\sqrt L t)}
{4\overline\Phi(\sqrt L s)\overline\Phi(\sqrt L t)}-1 .
$$
在 $0\le s,t\le1$、$|h|\le D^2$ 上，充分大的 $m$ 有
$$
|\partial_h g_h|+|\partial_s\partial_t\partial_h g_h|\le A . \tag{4}
$$
事实上令 $x=\sqrt L s,y=\sqrt L t,\rho=h/L$。对二元高斯密度用 $\partial_\rho\phi_\rho=\partial_x\partial_y\phi_\rho$，积分得
$$
\partial_h g_h=\frac{\phi_\rho(x,y)-\phi_\rho(x,-y)}
{2L\overline\Phi(x)\overline\Phi(y)}.
$$
除去 $\phi(x)\phi(y)$ 后的密度比为
$$
(1-\rho^2)^{-1/2}
\exp\left(\frac{\pm hst-h^2(s^2+t^2)/(2L)}{1-\rho^2}\right)
$$
且一阶及混合导数有界。余下因子是两个正态风险率 $r(x)=\phi(x)/\overline\Phi(x)$ 各除以 $\sqrt L$，再乘常数。$0\le r'(x)\le1$，因为 $r'(x)=r(x)(r(x)-x)$ 且 $1-r'(x)$ 是条件于标准正态大于 $x$ 的方差，故 (4) 成立。

对好指标 $i\ne l$，条件中心化后的两个归一化指示变量的协方差等于
$$
g_{B_{il}}(s,t)-g_{P_{il}}(s,t).
$$
这是全协方差公式。条件期望的乘积可通过给定 $Y$ 后另造相互独立的残差得到，两个新坐标间的相关就是 $P_{il}/L$。坏指标之间只需 $g_{B_{il}}-g_0$。好坏两部分分别估计后用三角不等式。由 (4)，好指标的二阶差分不超过 $A|R_{il}|(s_j-s_k)^2$，坏指标的不超过 $AC(s_j-s_k)^2$。每个单独指标的归一化指示变量二阶矩为 $1/u_j$，条件中心化或去掉均值只会降低它。用 $m^{-2}\sum|R_{il}|\le\varepsilon_d(m)$ 得到
$$
E|H_j-H_k|^2\le
A\left[\left(\varepsilon_d(m)+|J|^2/m^2\right)(s_j-s_k)^2+
\lambda^{-\min(j,k)}/K\right]. \tag{5}
$$
末端取整到 $u_n=1$ 至多损失固定因子，且 $H_n=0$。

### 3.2　从单个增量到整个网格

将下标向右延长到不小于 $n$ 的最小二次幂 $N_*$，延长处均取 $s_j=H_j=0$。先单独用 (5) 控制 $H_0-H_n$。对其余正下标，从 $N_*$ 出发在每层把右端值向左传递。具体地，对步长 $b=1,2,4,\ldots,N_*/2$，本层只使用
$$
H_{(2l+1)b}-H_{(2l+2)b},\qquad 0\le l<N_*/(2b).
$$
任意正下标的值都能沿着下标逐层向右取整到二次幂倍数的路径写成上述增量之和，每层至多一项。故最大值的 $L^2$ 范数不超过每层各增量二阶矩之和开方后再对层求和。

一层内各区间不交，$\sum|\Delta s|\le1$。又 $|d z_u^2/d\log u|\le2$，所以 $\max|\Delta s|\le(2b\log\lambda/L)^{1/2}$。该层 (5) 中第一项求和再开方的贡献至多为
$$
A\left[\sqrt{\varepsilon_d(m)}+|J|/m\right](b/L)^{1/4}.
$$
由于 $N_*=O_{\lambda,a_0}(L)$，二次幂步长的几何级数有界。第二项的下标至少为 $b$，其贡献至多 $A\lambda^{-b/2}/\sqrt K$，同样可和，证明了 (3)。

**推论。** 对任意小 $\zeta>0$ 使 $(1-\zeta)/a_1>1$，记
$$
E=\{\max_{0\le s\le1} W_s(Y)\ge h\},\qquad h=(1-\zeta)/\alpha .
$$
给定任意误差容许量 $\beta>0$，可先选固定 $K$ 充分大，再选固定 $d$ 充分大，最后取 $m$ 充分大，使
$$
P(\{\exists k\ge K:N(k\alpha/m)\ge k\}\setminus E)\le\beta. \tag{6}
$$
选 $\lambda>1$ 使 $1/\lambda>1-\zeta$。任何大排名越线都使某个网格点的 $N(u_j)/(m u_j)\ge1/(\lambda\alpha)$。故 (6) 来自 (1) 至 (3) 和切比雪夫不等式。这里没有对越来越多个网格点的单点误差直接做并集估计。

## 4　小排名的条件上界

令 $A_K=\{\exists k\le K:N(k\alpha/m)\ge k\}$。给定固定的 $K,d$，对任意由 $Y$ 确定的事件 $U$，有
$$
P(A_K\cap U)\le\alpha E[W_1(Y){\bf1}_U]+A_K^*\varepsilon_d(m)+o(1).
\tag{7}
$$
这里 $A_K^*$ 只依赖 $C,a_0,K$，$o(1)$ 对固定 $K,d$ 一致趋零。关键是 $U$ 允许取第 3 节的 $E^c$。

坏指标对 $A_K$ 的影响不超过 $K\alpha|J|/m=o(1)$，删除时保持原分母 $m$。仅在好指标中，把给定 $Y$ 后的残差换成条件独立、同边际的残差，使用协方差插值
$$
\operatorname{Cov}(\xi_I\mid Y)=
(1-v)\operatorname{diag}(R_{II})+vR_{II},\qquad 0\le v\le1 .
$$
对 $v<1$，条件密度正定，因为 $R_{ii}=L-\|b_i\|^2>0$。对 $Z_I$ 的条件密度求导，对应算子为 $\sum_{i<l\in I}(R_{il}/L)\partial_i\partial_l$。对 $i,l$ 各分部积分一次，指示函数只在 $\pm z_{j\alpha/m}$（$1\le j\le K$）发生跳跃。混合跳跃的绝对值至多 2。给定 $Y$ 的每一项贡献因而可用对应二元条件密度在有限个网格点的值乘常数控制。乘 $\mathbf1_U$ 后再取期望，可以先丢去该指示函数，得到无条件二元密度，相关为 $[P_{il}+vR_{il}]/L$，绝对值至多 $D^2/L$。由第 3 节的密度比界及 $\phi(z_{j\alpha/m})=O_K(\sqrt L/m)$，各点无条件密度至多 $A_K^* L/m^2$。综合后总插值误差不超过
$$
A_K^*\,m^{-2}\sum_{i,l\in I}|R_{il}|\le A_K^*\varepsilon_d(m).
$$
可先积分至 $v<1$ 再取极限。网格边界的无条件概率为零，$Y$ 可以保持相同，故允许端点奇异。

在条件独立端，令 $R_i^K$ 为把好指标中的 $p_i$ 改为零后的最大越线排名，限为 $1,\ldots,K$，分母仍用 $m$。条件拒绝概率由笔记 01 第 1 节的逐点分摊上界控制，至多为
$$
\sum_{i\in I}\frac{\alpha}{m}
\max_{1\le j\le K}\frac{P(p_i\le j\alpha/m\mid Y)}{j\alpha/m}.
$$
因为 $R_i^K$ 给定 $Y$ 后独立于 $p_i$。第 2 节的单项尾比估计使上式在 $\|Y\|$ 有界时至多为 $\alpha W_1(Y)+o(1)$。球外直接用条件拒绝概率至多为 1，先令 $m\to\infty$，再放大球即可。得到 (7)。

## 5　共同因子上首越水平的概率比较

下面不再需要大的 $m$。只要求 $\|\tilde b_i\|\le D$。对 $h>1$ 和 $E=\{\sup_{s\le1,\ s\ge0}W_s\ge h\}$，
$$
hP(E)\le E[W_1{\bf1}_{E}]. \tag{8}
$$
若 $1<h_-\le h\le h_+<\infty$ 且 $\operatorname{tr}(S_b^2)\ge\eta/2$，则右边至少比左边大一个仅依赖 $h_-,h_+,D,\eta$ 的严格正数 $\Delta$。这一点使极限误差可以转成一类有限维的严格结论。

**基础比较。** 对任意中心对称凸集 $K_0$，标准高斯测度记为 $\gamma$，
$$
\int_{K_0} W_u\,d\gamma
=\frac1m\sum_i\gamma(K_0-u\tilde b_i)
$$
关于 $u\ge0$ 不增。这由配方及对称性得到。为说明所用的单调性，沿单位方向 $e$ 写切片质量
$q(r)=P(G_\perp+r e\in K_0)$，其中 $G_\perp$ 为正交补的标准高斯。由 Prékopa 对数凹边际定理，$q$ 偶且对数凹，故随 $|r|$ 不增。按层分解 $q$，平移后的切片积分是区间 $[-l,l]$ 在一维标准高斯平移后的质量的积分，每个均不增。开闭边界的有限端点不影响结论。

**有限网格。** 取 $0=s_0<\dots<s_n=1$，$E_j$ 表示至 $s_j$ 为止网格上已达到 $h$，$E_0$ 为空。每个 $W_s$ 是偶凸函数，故 $K_j=E_j^c$ 中心对称且凸。写 $M_j=E[W_{s_j}{\bf1}_{E_j}]$。逐步有
$$
M_j-M_{j-1}\ge hP(E_j\setminus E_{j-1})
+\int_{K_{j-1}}(W_{s_{j-1}}-W_{s_j})\,d\gamma .
\tag{9}
$$
用到了 $E W_s=1$。末项非负，故也有 $\gamma(K_j)\ge1-1/h$。先对嵌套加密网格和严格越线 $>h$ 取极限，利用 $s\mapsto W_s$ 连续，再将水平从下方趋向 $h$ 即得 (8)。使用严格越线时 (9) 同样有效。

**严格余量。** 对任何 $s_{j-1}\ge1/2$，$K=K_{j-1}$ 有质量至少 $c_0=1-1/h_->0$。在 $K$ 上
$$
y^\top S_b y\le B_0:=8e^{D^2/2}h_+ ,
$$
因为 $W_{s_{j-1}}\le h_+$ 且 $\cosh x\ge x^2/2$。至少比例 $\eta/(4D^4)$ 的 $b=\tilde b_i$ 满足 $b^\top S_b b\ge\eta/4$，因为这些数的均值为 $\operatorname{tr}(S_b^2)\ge\eta/2$，上界为 $D^4$。对任一这样的 $b$，取 $e=b/\|b\|$。有 $\|b\|$ 一致远离 0，且
$$
K\subseteq\{y: |y^\top S_b b|\le\sqrt{B_0 b^\top S_b b}\},\qquad
e^\top S_b b\ge\eta/(4D),\quad \|S_b b\|\le D^3 .
$$
故上述方向的切片质量 $q(r)$ 在某个统一的大 $r=R_0$ 处不超过 $c_0/4$。事实上切片必须使一个标准差至多为 $D^3$ 的一维中心正态落入中心偏离至少 $r\eta/(4D)$、半宽至多 $\sqrt{B_0}D^2$ 的区间，条件方差为零也允许。另取 $r_0>0$ 使 $P(|N(0,1)|\le r_0)<c_0/4$。由总质量下界和单调性有 $q(r_0)\ge3c_0/4$。

因此按层分解时至少 $c_0/2$ 的层具有半宽 $l\in[r_0,R_0]$。平移 $u b$ 后，这些区间质量关于 $u$ 的导数为
$$
-\|b\|[\phi(l-u\|b\|)-\phi(l+u\|b\|)] .
$$
在 $1/2\le u\le1$ 上由紧性一致小于一个固定负数。其余层质量不增。对有此性质的正比例方向求平均，得 (9) 末项至少为 $c(s_j-s_{j-1})$，$c>0$ 只依赖指定参数。取包含 $1/2$ 的网格后求和，保留至少 $c/2$ 的余量。水平从下方取极限时可将 $h_-$ 事先略微调小，仍严格大于 1。

## 6　合并与量词

给定一小段固定范围 $0<\zeta\le\zeta_0$，其中 $(1-\zeta_0)/a_1>1$。则 $h=(1-\zeta)/\alpha$ 位于一个固定的紧区间，严格余量 $\Delta$ 可统一选取。不假设 $D_m\ge\eta$ 时令 $\Delta=0$。令 $U=E^c$，由 (6)、(7)、(8) 依次得
$$
\begin{aligned}
F_\Sigma(\alpha)&\le P(E)+\alpha E[W_1{\bf1}_{E^c}]
+\beta+A_K^*\varepsilon_d(m)+o(1)\\
&\le\alpha+\zeta P(E)-\alpha\Delta
+\beta+A_K^*\varepsilon_d(m)+o(1).
\end{aligned}
$$
先取 $\zeta,\beta$ 任意小，选定 $\lambda$ 及 $K$ 后才能选择 $d$，使 (6) 满足要求且 $A_K^*\varepsilon_d(m)$ 也最终小于 $\beta$。最后增大 $m$。这证明命题 1。若 $D_m\ge\eta$，按第 1 节保证 $\operatorname{tr}(S_b^2)\ge\eta/2$，将各项误差之和压到 $a_0\Delta/2$ 以下就得命题 2。

最后若 $D_m\to0$，对固定 $K$ 的 $A_K$ 直接在 $\Sigma$ 与单位阵之间插值，无需因子也无需坏指标。第 4 节的二元密度界给出
$$
|P_\Sigma(A_K)-P_{\mathrm{Id}}(A_K)|\le A_K^*\sqrt{D_m}.
$$
独立时完整概率为 $\alpha$。每个 $k>K$ 的越线概率由二项分布 Chernoff 界至多为 $\exp[-k(\log(1/a_1)-1+a_1)]$，求和后随 $K\to\infty$ 一致趋零。先固定 $K$ 取大维数极限，再令 $K\to\infty$，得到所需下界，结合命题 1 得命题 3。
