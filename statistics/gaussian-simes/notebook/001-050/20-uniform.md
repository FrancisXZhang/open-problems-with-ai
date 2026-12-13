# 20　强绝对相关时，不限制检验数与秩的精确控制

2026-12-13。这份证明草稿可独立阅读。目标仍为任意相关矩阵，本文增加了每对绝对相关的一致下界。推导需要独立复核，未判断新颖性。脚本只认证常数，不替代解析步骤。

## 1　问题和定量结论

令 $Z_i=u_i^\top Y$，$Y$ 为任意有限维标准高斯向量，$u_i$ 为任意单位向量。于是 $\rho_{ij}=u_i^\top u_j$。这包括任意半正定相关矩阵，允许秩亏、坐标重合和反号。记
$$
G(x)=2\overline\Phi(x),\qquad z_p=G^{-1}(p),\qquad
\mathcal R(x)=\phi(x)/\overline\Phi(x)\quad(x\ge0).
$$
$w_i>0$ 为给定的质量，$\sum_i w_i=1$，$w(S)=\sum_{i\in S}w_i$。对 $0<\alpha<1$，定义
$$
F=P\{\text{存在非空 }S:\ |Z_i|\ge z_{\alpha w(S)}\quad\forall i\in S\}.
$$
取 $w_i=1/m$ 即原 Simes 问题。任取质量时，它是按 p 值从小到大累计所占比例的版本。把比集合中最差 p 值更小的检验都加进去，门槛只会变松，所以子集表述等价于有序前缀表述。

**候选定理。** 若所有 $i\ne j$ 都有 $|\rho_{ij}|\ge c>1/2$，则存在只依赖 $c$ 的 $\alpha_0(c)>0$，使每个 $0<\alpha\le\alpha_0(c)$ 都有
$$
F\le\alpha .
$$
除所有直线重合之外严格。$m$、秩、最小质量及绝对相关接近 1 的程度都不受限制。以下是经过区间核验的充分条件，各行独立使用，未声称最优。

| 每对绝对相关下界 $c$ | 允许的水平上限 $\alpha_0$ | 辅助参数 $\beta$ | 辅助参数 $\tau$ |
|---:|---:|---:|---:|
| 0.85 | 0.15 | 0.72 | 2.36 |
| 0.80 | 0.10 | 0.63 | 1.95 |
| 0.75 | 0.05 | 0.54 | 1.56 |
| 0.70 | 0.01 | 0.44 | 1.26 |
| 0.65 | 0.001 | 0.42 | 1.20 |
| 0.60 | $10^{-6}$ | 0.43 | 1.20 |
| 0.55 | $10^{-20}$ | 0.44 | 1.20 |

以下可取 $c<1$，因为 $c=1$ 时所有双侧 p 值相同。先给各向量选择符号使其与 $u_1$ 的内积为正。此时任意两向量夹角不超过 $2\arccos c$，内积不小于 $2c^2-1>-c$。所以由原绝对值下界，所有内积现在至少为 $c$。这个变号不改变原问题。后面只使用定向后的 $\rho_{ij}$。

记 $a=z_\alpha$，假设 $a^2\ge2$。令 $s=\sqrt{1-c^2}$，定义
$$
t_{ij}^2=\frac{1-\rho_{ij}^2}{s^2}\in[0,1],\qquad
J=\sum_{i<j} w_i w_j t_{ij}^2 .
$$
$F_+$ 为存在 $S$ 使所有 $i\in S$ 都有 $Z_i\ge z_{\alpha w(S)}$ 的概率。全负事件与它等概率。令 $E$ 表示双侧拒绝、但全正和全负的规则均不拒绝的事件。总有
$$
F\le 2F_++P(E).
$$
下面用同一个 $J$ 分别估计 $\alpha-2F_+$ 的下界及 $P(E)$ 的上界。两个界同阶依赖于几何离散程度很重要，否则在全部方向几乎重合时会损失精确性。

## 2　全正事件的余量

取 $0<\beta<1,\ \tau>0$，要求 $\tau\mathcal R(\tau)\ge2$，令
$$
b=z_{\alpha\beta},\qquad X=(b+s\tau)/c,\qquad
\gamma=\min\left\{\frac{a^2s^2}{2},\ 1-\exp\!\left(-\frac{a^2s^2}{2c^2}\right)\right\}.
$$
证明
$$
\alpha-2F_+\ge A J,\qquad
A=G(X)\left(\frac{\gamma}{2}-\frac{G(\tau)}{1-\beta}\right). \tag{1}
$$

### 2.1　单坐标条件积分

全正规则下，所有成功子集的并仍成功，所以有唯一最大的成功集合，记为 $S_+$，若不存在成功子集则取空集。记 $Q=w(S_+)$。拒绝时将单位质量按 $w_i/Q$ 分给 $S_+$ 的成员，其余得零。未拒绝时均记零。

固定 $i$，给定 $W_i=Y-u_i Z_i$，则 $x=Z_i$ 仍为标准正态，且 $Z_j=\rho_{ij}x+v_j$，其中 $v_j=u_j^\top W_i$。每个斜率至少为 $c>0$。随 $x$ 增大，$S_+(x)$ 只增加成员。设 $x_0\ge a$ 是 $i$ 第一次入选的值，有限多个闭门槛保证该值存在。在 $x\ge x_0$ 时
$$
Q(x)\ge Q(x_0)\ge p_0=G(x_0)/\alpha>0.
$$
条件份额的期望除以 $\alpha w_i/2$ 为
$$
J_i=\int_{x_0}^\infty\frac{2\phi(x)}{\alpha Q(x)}\,dx\le 1 .
$$
换言之，$1-J_i$ 是把分母中的 $Q(x)$ 换成 $p_0$ 后增加的积分。

在固定的 $X$ 处定义未过 $b$ 的总质量
$$
D_i=\sum_j w_j\mathbf1_{\{\rho_{ij}X+v_j<b\}} .
$$
若 $D_i\le1-\beta$，则过 $b$ 的成员合起来质量至少为 $\beta$，所以它们全部成功。由于 $X\ge b$，$i$ 也在其中。此时 $x_0\le X$ 且以后 $Q(x)\ge1-D_i$。仅利用从 $X$ 开始的尾积分可得
$$
1-J_i\ge\frac{G(X)}\alpha\left(\frac1{p_0}-\frac1{1-D_i}\right)_+
\ge\frac{G(X)}\alpha(1-p_0-D_i).
$$
最后一步在 $p_0\le 1-D_i$ 时使用两分母乘积至多为 1，在相反情形右侧非正。若 $D_i>1-\beta$ 则利用 $J_i\le1$。两种情形都给出
$$
1-J_i\ge\frac{G(X)}\alpha
\left(1-p_0-\frac{D_i}{1-\beta}\right). \tag{2}
$$
这一步允许很多坐标在 $X$ 处仍未过线，不要求所有残差同时落入某个球内。

### 2.2　两个一维估计

若 $v_j\le0$ 且 $j\in S_+(x_0)$，则 $x_0\ge a/\rho_{ij}$。利用 $\mathcal R(x)\ge x$ 得
$$
1-p_0\ge 1-\frac{G(a/\rho_{ij})}{G(a)}
\ge 1-\exp\left[-\frac{a^2(1-\rho_{ij}^2)}{2\rho_{ij}^2}\right]\ge \gamma t_{ij}^2 .
$$
最后一步的验证如下。令 $f(u)=1-e^{-hu/(1-u)}$，$h=a^2/2$。$f''$ 的符号为 $2(1-u)-h$。因此 $u f'(u)-f(u)$ 从 0 开始先增后减，或一直下降。于是 $f(u)/u$ 在 $[0,s^2]$（零点用连续延拓）上的最小值在端点取得。这正给出所定义的 $\gamma$，也有 $\gamma\le1$。

对上述已入选的 $j$，加权 $\gamma t_{ij}^2$ 之和至多 $1-p_0$。所有未入选成员总质量也至多 $1-p_0$。故
$$
1-p_0\ge \tfrac12\gamma\sum_j w_j t_{ij}^2\mathbf1_{\{v_j\le0\}},
\qquad
E(1-p_0)\ge\tfrac14\gamma\sum_jw_j t_{ij}^2 .
$$
这里仅使用单个 $v_j$ 的中心对称性。

另一方面 $\rho_{ij}X\ge b+s\tau$，而 $v_j$ 的标准差为 $s t_{ij}$。当 $t_{ij}=0$ 时这项一定通过。否则
$$
P(\rho_{ij}X+v_j<b)\le\overline\Phi(\tau/t_{ij})
\le t_{ij}^2\,\overline\Phi(\tau).
$$
因为 $x^2\overline\Phi(x)$ 在 $x\ge\tau$ 上不增，这由 $\tau\mathcal R(\tau)\ge2$ 及 $\mathcal R$ 递增得到。由此给 $E D_i$ 上界。将两个期望估计代入 (2)，乘 $\alpha w_i$ 后求和，利用每对出现两次，即得 (1)。

## 3　正负混合的代价

令
$$
r=\sqrt c,\qquad \kappa=(1/r-1)\log 2,\qquad \lambda=c/(1-c).
$$
本节证明
$$
P(E)\le B J,\qquad
 B=\frac{16\log 2\,\phi(0)}{r a}
\left(1+\frac{1+1/(2a^2)}{\lambda}+\frac{1}{2a^2\lambda^2}\right)
\exp\left(-\frac{a^2-\kappa}{1-c}\right). \tag{3}
$$

### 3.1　共用一个端点的区间

取所有 $u_i$ 的凸包中离原点最近的点 $p$。任一凸组合的平方范数至少为 $c$，故 $\|p\|\ge r$。沿 $p$ 到每个 $u_i$ 的线段求平方范数在起点的右导数得 $p^\top u_i\ge \|p\|^2$。所以取 $e=p/\|p\|$ 后，所有 $r_i=u_i^\top e$ 都在 $[r,1]$ 内。

写 $Y=Te+W$，其中 $T$ 标准正态，独立于 $W$。固定 $W$ 后 $Z_i(t)=r_i t+u_i^\top W$。由于所有斜率严格为正，全正拒绝恰是 $t\ge b_+(W)$，其中端点有限。

令 $E_+$ 是 $E$ 中至少有一个双侧成功集合满足正成员质量 $q_+$ 不小于负成员质量 $q_-$ 的部分，$E_-$ 则把正负互换。因没有单侧拒绝，这两种质量都严格为正。由对称性 $P(E)\le 2P(E_+)$，等质量时允许重复计数。

设固定 $W$ 下 $t\in E_+$，取上述集合，写 $q=q_++q_-$，$z=z_{\alpha q}\ge a$。将 $t$ 增加 $(z_{\alpha q_+}-z)/r$ 就保证正成员单独成功，所以
$$
0<b_+-t\le\frac{z_{\alpha q_+}-z}{r}
\le\frac{\log(q/q_+)}{r z}
\le\min\left\{\frac{\log 2}{r z},
\frac{4\log 2}{r z}\frac{q_+q_-}{q^2}\right\}.
$$
第二个上界来自对 $\mathcal R(x)\ge x$ 积分。最后一个上界用到 $v=q_-/q\in(0,1/2]$，凸性给出 $-\log(1-v)\le 2v\log2\le4v(1-v)\log2$。

对集合中每个正成员 $i$ 与负成员 $j$，差 $D_{ij}(t)=Z_i(t)-Z_j(t)$ 至少为 $2z$，其斜率的绝对值至多 $1-r$。故 $\ell\in[t,b_+]$ 时
$$
D_{ij}(\ell)\ge 2z-\kappa/z .
$$
对 $u\ge a$ 定义
$$
M_{ij}(W,u)=\sup_{\ell:\,D_{ij}(\ell)\ge 2u-\kappa/u}\phi(\ell),
\qquad h(u)=\frac{G(a)^2}{u G(u)^2}.
$$
空集的上确界取 0。可行域为半直线、空集或全线，故 $M$ 可测且随 $u$ 不增。因为 $h(z)=1/(zq^2)$，将 $q_+q_-$ 展为有序对之和，再增添其余非负项，得到
$$
\int_t^{b_+}\phi(\ell)\,d\ell\le
\frac{4\log2}{r}\sum_{i\ne j}w_iw_j\,h(z) M_{ij}(W,z).
$$
左侧各区间共用同一个右端点。无论集合如何随 $t$ 变化，$P(E_+\mid W)$ 至多是这些区间质量的上确界，因为并集只可能在左端点的包含与否上有区别。若截面为空则条件概率为 0。可用以下对每个 $z$ 都有效的界，彻底消去集合的选择。由于 $h'/h=2\mathcal R(u)-1/u>0$，有
$$
h(z)M_{ij}(W,z)\le
h(a)M_{ij}(W,a)+\int_a^\infty h'(u)M_{ij}(W,u)\,du . \tag{4}
$$
这是将 $h(z)$ 写成 $h(a)+\int_a^z h'(u)du$ 后逐项利用 $M$ 的单调性。至此没有乘上可能集合数或检验数。

### 3.2　对每一对取期望

固定 $i\ne j$。写 $\rho=\rho_{ij},\ d=r_i-r_j$，则 $D_{ij}(\ell)=d\ell+V$，其中 $V=(u_i-u_j)^\top W$ 是中心正态，方差 $2(1-\rho)-d^2$，允许方差为 0。对任何 $\theta\ge0$，由 $-\ell^2/2+\theta d\ell\le \theta^2d^2/2$ 得
$$
M_{ij}(W,u)\le
\phi(0)\exp\left[-\theta(2u-\kappa/u)+\theta V+\theta^2d^2/2\right].
$$
若 $\rho=1$，则差恒为零，$M$ 为零。否则取期望后对 $\theta$ 优化，得
$$
E M_{ij}(W,u)\le\phi(0)\exp\left[-\frac{(2u-\kappa/u)^2}{4(1-\rho)}\right]
\le\phi(0)e^{-(u^2-\kappa)/(1-\rho)}.
$$
这里 $2u-\kappa/u>0$。又 $u^2-\kappa>1$，而 $2x(1-x)/(1+x)<1$ 对 $x\in[c,1)$ 成立，故
$$
\frac{d}{dx}\log\frac{e^{-(u^2-\kappa)/(1-x)}}{1-x^2}
=-\frac{u^2-\kappa}{(1-x)^2}+\frac{2x}{1-x^2}<0.
$$
从 $c$ 到 $\rho$ 比较可知
$$
E M_{ij}(W,u)\le
\phi(0)t_{ij}^2\,e^{-(a^2-\kappa)/(1-c)}e^{-(u^2-a^2)/(1-c)} . \tag{5}
$$

### 3.3　剩余的一维积分

标准正态风险率满足 $x\le\mathcal R(x)\le x+1/x$（$x>0$）。事实上对尾积分分部积分得到 $\overline\Phi(x)=\phi(x)/x-\int_x^\infty\phi(t)t^{-2}dt$，用 0 及 $\overline\Phi(x)/x^2$ 夹住余项即得。于是积分上界给出
$$
h(a)=1/a,\qquad
h(u)\le\frac{u}{a^2}e^{u^2-a^2},\qquad
h'(u)\le\frac{2u^2+1}{a^2}e^{u^2-a^2}.
$$
由非负性可直接交换 (4) 中积分与期望。代入 (5) 后剩余的积分满足
$$
\begin{aligned}
\int_a^\infty(2u^2+1)e^{-\lambda(u^2-a^2)}du
&=\frac{a}{\lambda}+
(1+1/\lambda)\int_a^\infty e^{-\lambda(u^2-a^2)}du\\
&\le\frac a\lambda+\frac{1+1/\lambda}{2a\lambda}.
\end{aligned}
$$
等式由对 $u e^{-\lambda(u^2-a^2)}$ 求导给出。不等式用 $u^2-a^2\ge 2a(u-a)$。将各项合并，$E_+$ 换为 $E$ 给出因子 2，有序对和换成 $J$ 再给出因子 2，得到 (3)。

## 4　从单点到整段水平

合并 (1) 和 (3) 得
$$
\boxed{\alpha-F\ \ge\ (A-B)\,J.} \tag{6}
$$
取 $\alpha_0$，$a_0=z_{\alpha_0}$，并固定 $\beta,\tau$。如果在 $a_0$ 有
$$
a_0^2\ge 2,\quad \tau\mathcal R(\tau)\ge 2,\quad
\frac{z_{\beta\alpha_0}+s\tau}{a_0}\le\frac{2c^2}{1-c},
\quad A(a_0)>B(a_0)>0, \tag{7}
$$
则对全部 $0<\alpha\le\alpha_0$ 都有 $A>B$。

证明如下。令 $a$ 从 $a_0$ 开始增加，$b=z_{\beta G(a)}>a$，则 $b'=\mathcal R(a)/\mathcal R(b)\le1$，这里使用 $\mathcal R'=\mathcal R(\mathcal R-x)>0$。所以 $(b+s\tau)/a$ 递减。(1) 中乘在 $G(X)$ 后面的括号在起点为正且不减。由前面的风险率上界，
$$
\frac{d}{da}\log G(X)=-\mathcal R(X)b'/c
\ge-\frac{b+s\tau}{c^2}-\frac1{b+s\tau}
\ge-\frac{2a}{1-c}-\frac1a
\ge \frac{d}{da}\log B .
$$
最后一步用 (3) 中的括号不增。于是 $A/B$ 不减，证明完毕。$J=0$ 恰当所有直线重合，此时 $F=\alpha$。

对任意固定 $1/2<c<1$，取 $\beta=1/2,\tau=2$。当 $a\to\infty$，$b/a\to1$（由 $0<b-a\le\log2/a$），$\gamma\to1$，(1) 括号趋于 $1/2-2G(2)>0$。由正态尾界，
$$
\log A=-a^2/(2c^2)+o(a^2),\qquad
\log B=-a^2/(1-c)+o(a^2).
$$
由于 $2c^2>1-c$，(7) 的各项最终同时成立。这里没有让 $m$ 或维数保持固定。

## 5　有限证书与适用边界

[certify_uniform.py](../checks/certify_uniform.py) 用 240 位精度的 Arb 区间运算，从有理数输入检查表中七行的 (7)，含 $\tau\phi(\tau)>G(\tau)$。输出在 [uniform-checks.txt](../results/uniform-checks.txt)。例如取 $c=3/4$、$\alpha_0=1/20$，在该端点有
$$
A>1.98114\cdot10^{-6},\qquad B<1.18153\cdot10^{-6},
\qquad 0.05-F\ge 7.99\cdot10^{-7}J.
$$
在更小的水平用 (6) 中随水平变化的系数，不能把端点的绝对差值照搬过去。

这里的数学负担分成两部分。第 2 节只用各残差自己的边际，不需要残差向量的范数较小。第 3 节用共同方向及高斯线性差的方差，避免为每种可能的入选集合分别花费概率。两点合起来去除了 [19](19-signs.md) 的秩限制。该证明仍需要所有方向能同时定向、相关足够大。带奇数条负边的非零相关三角形就无法同时定向。并且在 $c\le1/2$ 时即便能定向，末尾两个指数的严格比较也失效。原猜想的其余情形尚待处理。

## 6　可以手算的例子，逐点条件正依赖失败

取相互独立的标准正态 $X,Y$，先令
$$
Z_0=X,\qquad Z_+=(4X+Y)/\sqrt{17},\qquad Z_-=(4X-Y)/\sqrt{17}.
$$
两条外侧投影的相关是 $15/17$，其余两对均为 $4/\sqrt{17}$，全部超过 $0.85$。因而本篇第一行条件覆盖 $0<\alpha\le0.15$。

令 $A=\{|Z_+|\ge b,\ |Z_-|\ge b\}$，取任意固定 $b>0$。给定 $|Z_0|=x$，由 $||4x|-|Y||=\min(|4x+Y|,|4x-Y|)$，当 $0<x<b\sqrt{17}/4$ 时
$$
P(A\mid |Z_0|=x)=G(b\sqrt{17}+4x).
$$
它随 $x$ 严格下降。对绝对值向量，$A$ 是递增事件。对 p 值向量，它是递减事件，而条件概率随给定的 $p_0=G(x)$ 严格增加。因此不满足要求对每个给定坐标值作条件化的 PRDS。此处仅讨论逐点条件版本，未借此判断只条件于 $p_0\le t$ 的较弱版本。

可以令检验数和秩任意大。对每个 $m\ge3$，在上述三个坐标后补 $m-3$ 份 $X$，保持第一个坐标为 $X$，把其余每一项 $Z$ 换成 $\sqrt{1-\eta^2}Z+\eta E$，其中各 $E$ 为相互独立且与 $X,Y$ 独立的标准正态，$0<\eta\le1/8$。矩阵正定，所有相关仍至少为 $(1-1/64)15/17>0.85$。在前述开区间中固定两点 $x_1<x_2$。令 $\eta\downarrow0$，两点的条件概率都趋于原值，因为极限下恰好落在门槛上的概率为零。故充分小的同一个 $\eta>0$ 仍使这两个条件概率严格反序，与补充了多少坐标无关。条件概率关于 $x$ 连续，反序在两段小区间上保留，不依赖零测集上的版本选择。
