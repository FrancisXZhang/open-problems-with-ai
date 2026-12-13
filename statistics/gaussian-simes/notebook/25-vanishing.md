# 25　最小绝对相关可以趋于零的一致小水平不等式

2026-12-13。独立成篇的证明草稿，尚未独立审查。这里只使用标准高斯等周不等式和文中给出的估计。第 5 节直接重写了 [22](22-thinning.md) 的随机抽取论证以追踪所需常数。本文整合并加强 [23](23-positive.md)、[24](24-frustrated.md)，不预设其结论。

## 1　陈述与范围

记 $G(t)=2\overline\Phi(t)$，其中 $\overline\Phi$ 是标准正态右尾，密度为 $\phi$。设 $z_p=G^{-1}(p)$，$a=z_\alpha$。取有限个单位向量 $u_1,\ldots,u_m$，令 $Z_i=u_i^\top Y$，$Y$ 是任意有限维标准高斯向量，$\rho_{ij}=u_i^\top u_j$。这包括所有半正定相关矩阵。允许重复方向和反号。给定 $w_i>0$、$\sum_iw_i=1$，记 $w(S)=\sum_{i\in S}w_i$，考虑
$$
F=P\{\exists S\ne\varnothing:\ |Z_i|\ge z_{\alpha w(S)}\ \ \forall i\in S\}.
$$
取 $w_i=1/m$ 时拒绝事件恰为 $\exists k:p_{(k)}\le k\alpha/m$，$p_i=G(|Z_i|)$。

**命题。** 存在绝对常数 $a_0$，当
$$
a\ge a_0,\qquad |\rho_{ij}|\ge a^{-1/2}\quad (i\ne j),
$$
有 $F\le\alpha$。除所有投影直线重合外严格。整个结论对 $m$、秩、相关符号和质量一致。

因为 $a\sim\sqrt{2\log(1/\alpha)}$，允许的下界约为 $(2\log(1/\alpha))^{-1/4}$。这里“绝对常数”的意思是与所有模型参数无关，尚未算出实际可用数值。不能由此断言 5% 水平对这些模型都成立。相关为零或比给定速率小的情形仍需其他论证。

以下取 $c=a^{-1/2}$，$a$ 充分大。$C,k$ 分别表示可逐处改变的有限正上界常数、严格正下界常数，均为绝对常数。所有 $o(1)$ 均在 $a\to\infty$ 时对上述模型一致。

### 将用到的两个概率界

分部积分给出风险率
$$
t\le\mathcal R(t)=\phi(t)/\overline\Phi(t)\le t+1/t \quad (t>0).
$$
事实上 $\overline\Phi(t)=\phi(t)/t-\int_t^\infty\phi(y)y^{-2}dy$，余项介于 0 和 $\overline\Phi(t)/t^2$ 之间。特别地，对 $0<s\le t$，
$$
(s/t)e^{-(t^2-s^2)/2}\le G(t)/G(s)\le e^{-(t^2-s^2)/2}. \tag{1}
$$
并有 $\mathcal R'=\mathcal R(\mathcal R-t)>0$。

使用 [高斯等周不等式的扩张形式，定理 4](https://www.math.toronto.edu/undergrad/projects-undergrad/Project05.pdf#page=17)。标准高斯测度 $\gamma$ 下，Borel 集 $A$ 的开 $d$ 邻域包含于 $B$ 时，
$$
\gamma(A)\le\Phi(\Phi^{-1}(\gamma(B))-d).
$$
若 $\gamma(B)=\overline\Phi(v)\le1/2$，则
$$
\gamma(A)\le \gamma(B)e^{-vd-d^2/2}. \tag{2}
$$
若 $\gamma(B)=0$ 直接取零。零维退化空间仅有空集和全空间，所用结论亦成立。

## 2　局部定向与条件余量

令 $S$ 是本次样本中所有双侧成功子集的并。只要存在成功集合，就有 $S$ 成功，因为扩大质量使门槛降低。否则 $S$ 为空。令 $q=w(S)$。

固定一个指标 $i$。把 $Y$ 乘以 $\operatorname{sign}(Z_i)$，各 $u_j$ 乘以 $\operatorname{sign}(\rho_{ij})$，于是
$$
x=|Z_i|,\quad W=\operatorname{sign}(Z_i)(Y-Z_i u_i),\quad
Y_j(x)=r_j x+V_j,\qquad
r_j=|\rho_{ij}|,\quad V_j=\operatorname{sign}(\rho_{ij})u_j^\top W.
$$
$W$ 在 $u_i^\perp$ 上服从标准高斯分布，独立于密度为 $2\phi(x)$ 的 $x>0$，这是独立正交分量和中心对称性的直接推论。$|Y_j(x)|=|Z_j|$，$Y_i(x)=x$。写 $\sigma_j^2=1-r_j^2$，则 $V_j$ 是范数为 $\sigma_j$ 的线性函数。所有斜率至少为 $c$。各 $i$ 使用各自的定向，不要求存在一种能同时使全部相关为正的变号方式。

用 $Y_j(x)$ 代替其绝对值执行同一规则，称为局部全正规则。随着 $x$ 增大，局部最大成功集合单调增加。记 $X=X(W)$ 为 $i$ 首次进入的纵坐标，入选时令 $Q(x)$ 为局部最大成功集合的质量，在 $x<X$ 时令 $Q(x)=0$。有限多个闭门槛及第 $i$ 个单项保证入选起点存在。于是
$$
a\le X\le z_{\alpha w_i},\qquad p=G(X)/\alpha,\qquad Q(X)\ge p.
$$
$X$ 是 $1/c$-Lipschitz，因为改变 $W$ 造成的每项最大损失不超过扰动范数，可通过增加纵坐标来抵消。

给局部入选的 $i$ 记份额 $f_i=w_i/Q(x)$，否则记为零。定义
$$
\delta(W)=1-\int_X^\infty\frac{2\phi(x)}{\alpha Q(x)}dx,\qquad D=E\delta(W).
$$
这些量都依赖 $i$。$E f_i=\alpha w_i(1-D)$。用 $p$ 代替分母中的 $Q(x)$，积分恰为 1。因此 $0\le\delta\le1$，且对每个 $y\ge X$，
$$
\delta(W)\ge \frac{G(y)}{G(X)}\left(1-\frac{p}{Q(y)}\right). \tag{3}
$$

局部的每个成功集合都包含在双侧 $S$ 内，故入选时 $Q(x)\le q$。将 $S$ 中各项所需的 $w_i/q$ 与 $f_i$ 分别比较并取期望得
$$
F\le \alpha\sum_iw_i(1-D_i+E C_i(W)),\qquad
C_i(W)=\int_{\{x:\ i\in S,\ x<X\}}\frac{2\phi(x)}{\alpha q}\,dx. \tag{4}
$$
其中 $D_i$ 恢复了 $D$ 的下标。不同 $i$ 的局部集合可以不同，局部份额和可以超过 1。末项只需估计局部尚未选中 $i$ 时缺少的份额。以下证明 $E C_i=o(D_i)$。若所有直线重合，双侧 p 值相同，直接有等号。下文排除此情形。

## 3　两个与质量分布无关的余量估计

### 3.1　极粗的几何下界

有
$$
D\ge e^{-a^2/c^2}\sum_j w_j\sigma_j^2>0. \tag{5}
$$
先设 $V_j\le0$ 且 $j$ 在 $X$ 已经入选。此时 $X\ge a/r_j$，由 (1) 得
$$
1-p\ge1-e^{-a^2\sigma_j^2/(2r_j^2)}\ge \sigma_j^2/2
$$
因为 $1-e^{-u}\ge u/2$ 对 $0\le u\le1$ 成立且 $a^2\ge2$。这些成员的加权 $\sigma_j^2$ 之和至多 $2(1-p)$，未入选成员质量至多 $1-p$。故 $E(1-p)\ge\tfrac16\sum_jw_j\sigma_j^2$，使用了各残差的对称性。

取 $y=(z_{\alpha/2}+6)/c$，记 $L$ 为 $Y_j(y)<z_{\alpha/2}$ 的总质量。由二阶矩 $E L\le\sum_jw_j\sigma_j^2/36$。若 $L\le1/2$，则 $i$ 和其余所有通过 $z_{\alpha/2}$ 的成员组成成功集合，$X\le y$，$Q(y)\ge1-L$。故由 (3)
$$
\delta(W)\ge \frac{G(y)}{\alpha}(1-p-2L).
$$
当 $L>1/2$ 时这个界由非负性自动成立。取期望后利用 $z_{\alpha/2}\le a+(\log 2)/a$ 和 (1)，$G(y)/(9\alpha)\ge e^{-a^2/c^2}$ 对充分大的 $a$ 成立，证得 (5)。仅有此处为处理接近重合的投影而使用如此小的界。

### 3.2　入选位置的平均偏差

令 $b$ 为 $X$ 的任一中位数。证明
$$
E|X-b|\le C D/c. \tag{6}
$$
写 $z(v)=z_{\alpha v}$，$L(t)=P(X\le t)$，$A(v,x)=\{W:Q(x)\ge v\}$。因为 $A(v,z(v))=\{X\le z(v)\}$，有恒等式
$$
D=\int_0^1\frac{dv}{v^2}\int_0^v
[P(A(v,z(u)))-L(z(v))]du. \tag{7}
$$
确实，对于给定 $W$，将括号中的概率替换为相应的指示量，差值恒非负。$v\le p$ 时差为零，$v>p$ 时需 $u\le p$ 才可能非零。交换积分得到 $\int_0^p du\int_p^{Q(z(u))}dv/v^2=\delta(W)$。故可再取期望。

令 $t=z(v)$。$A(v,t+1/t)$ 包含 $\{X\le t\}$ 的开 $c/t$ 邻域，因为提高纵坐标 $1/t$ 足以保留原来入选的所有成员。对 $0\le l\le1$、$0<d\le1$ 有
$$
\Phi(\Phi^{-1}(l)+d)-l\ge k d\min(l,1-l).
$$
若 $l\ge1/2$，对右尾用 $\mathcal R\ge\mathcal R(0)>0$。若 $l<1/2$，写 $l=\overline\Phi(v_0)$，用 $\phi(-v_0+s)\ge e^{-1/2}\phi(v_0)$ 对 $0\le s\le1$ 积分即可。故在 (7) 保留 $0<u\le G(t+1/t)/\alpha$，用高斯等周不等式、(1) 中 $G(t+1/t)/G(t)\ge k$ 和 $|dv|/v=\mathcal R(t)dt$ 得
$$
D\ge k c\int_a^\infty\min(L(t),1-L(t))dt=k c E|X-b|.
$$
中位数处允许有原子。

## 4　按双侧集合门槛分段

以下固定 $i$，简记 $C(W)=C_i(W)$。在 (4) 的积分区域上令 $z=z(q)$。有 $z\le x<X$。将 $S$ 按 $Y_j(x)$ 的正负分为质量 $q_+,q_-$ 的两部分，其中 $i$ 属于正部。令
$$
s_k=\sqrt{a^2+k},\qquad k=0,1,2,\ldots
$$
第 $k$ 段取 $s=s_k,\ t=s_{k+1}$，考虑 $s\le z<t$ 的贡献 $C_s(W)$。由于 $t^2-s^2=1$，$G(s)/G(t)\le C_0$。定义
$$
q_t=G(t)/\alpha,\qquad
B_s(W)=\frac1{q_t}\sum_j w_j\mathbf1_{\{-V_j\ge(1+c)s\}}.
$$
每个负成员满足 $-V_j\ge z+r_jx\ge(1+c)s$。于是
$$
C_s(W)\le C_0\mathbf1_{\{X>s\}},\qquad
C_s(W)\le (C_0'/c)\min(1,B_s(W)). \tag{8}
$$
第一式由 $x\ge s$ 及 $\alpha q\ge G(t)$ 积分。若 $q_->q/2$，则 $B_s\ge1/2$，足够给出第二式中这部分的界。若 $q_+\ge q/2$，提高纵坐标 $(z(q_+)-z)/c$ 就使正成员单独成功。故
$$
0<X-x\le\frac{2q_-}{c z q}\le \frac{2 B_s}{cs},\qquad X-x\le\frac1{cs},\qquad Q(X+1/(cs))\ge q/2. \tag{9}
$$
这里利用 $\log(q/q_+)\le 2q_-/q\le1$ 和 (1)。这部分的全部 $x$ 共用右端点 $X$，而 $2\phi(x)/(\alpha q)\le 2\phi(s)/G(t)\le C s$，所以得到 (8)。

直接在 (8) 对 $B_s$ 取期望。由正态尾界，当 $\sigma_j>0$ 时，
$$
\frac{1}{q_t}P(-V_j\ge(1+c)s)
\le C\sigma_j\exp\left[-\frac{s^2}2
\left(\frac{(1+c)^2}{\sigma_j^2}-1\right)\right].
$$
$\sigma_j=0$ 时概率为零。故
$$
E C_s\le (C/c)e^{-cs^2}. \tag{10}
$$
另外取 $\sigma_0=c/4$。将 $B_s$ 限制在 $\sigma_j<\sigma_0$ 的项记为 $B_s^{\rm near}$。对这些项前式右端至多 $C\sigma_j e^{-s^2/(4\sigma_j^2)}\le C\sigma_j^2 e^{-s^2/(8\sigma_0^2)}$，用一半指数吸收因子 $1/\sigma_j$。由 $s_k^2=a^2+k$ 及 (5)，
$$
\frac1c\sum_k E B_{s_k}^{\rm near}
\le\frac Cc e^{-2a^2/c^2}\sum_jw_j\sigma_j^2=o(D). \tag{11}
$$
这个估计在需要用 $B_s$ 的地方可直接扣除近乎重合的项。记余下部分为 $B_s^{\rm far}$。

## 5　小余量时，在中位数附近比较窄带与高尾

本节假设 $D<e^{-c b^2/8}$。注意 $b\ge a$ 和 $c=a^{-1/2}\ge b^{-1/2}$。记
$$
p_*=G(b)/\alpha,\quad d_j=w_j/p_*,\quad
t_j=(1-r_j)b-4/b\quad(\sigma_j\ge \sigma_0).
$$
此处 $t_j$ 为第 $j$ 个残差门槛，与分段端点 $t$ 区分。在 $\sigma_j\ge\sigma_0$ 上，因 $1-r_j=\sigma_j^2/(1+r_j)$，
$$
t_j\ge\sigma_j^2 b/4,\qquad
P(V_j\ge t_j)\le e^{-k c^2 b^2}. \tag{12}
$$
第一式使用 $\sigma_0^2 b^2\ge b/16$ 对充分大的 $b$ 成立。

### 5.1　刚好未过线的质量

令
$$
B=E\min\left(1,\sum_{\sigma_j\ge\sigma_0}d_j\mathbf1_{\{t_j\le V_j<t_j+1/b\}}\right).
$$
证明
$$
B\le C(e^{C/c}+b/c)D. \tag{13}
$$
在 $|X-b|\le1/b$ 上，$p/p_*$ 介于两个绝对正常数之间。带中每项都有 $X-5/b\le Y_j(X)<X-2/b$。若 $Q(X)\ge2p$ 则 (3) 给出 $\delta(W)\ge1/2$。否则 $z(Q(X))>X-2/b$，因为 $G(X-2/b)/G(X)\ge\exp((2/b)(X-2/b))>2$。因此带中成员全未入选。把纵坐标提高到 $y=X+5/(cb)$，带内成员全部至少达到 $X$，加上原已成功集合后仍成功。记带内总质量为 $m_B$，则 $Q(y)\ge p+m_B$。由 (1)、(3) 及 $y^2-X^2\le C/c$，
$$
\delta(W)\ge k e^{-C/c}\min(1,m_B/p_*).
$$
剩下的 $|X-b|>1/b$ 概率由 (6) 至多 $C b D/c$。由此得到 (13)。

### 5.2　把带质量换成高尾质量

证明
$$
H:=E\min\left(1,\sum_{\sigma_j\ge\sigma_0}d_j
 \mathbf1_{\{V_j\ge t_j+cb\}}\right)
\le C b e^{-k c^2 b^2} B. \tag{14}
$$
这里权重 $d_j$ 的和可能极大，直接去掉最小值会损失所需控制。

令 $l\in[0,1]$，以概率 $1-e^{-l d_j}$ 相互独立地抽取各 $j$（仅限 $\sigma_j\ge\sigma_0$），独立于 $W$，得到 $I$。对固定 $I$ 令 $U_h(I)=P_W(\exists j\in I:V_j\ge t_j+h)$，$U=U_0$，$\mu_l=E_I U$。则 $\mu_l$ 连续且 $\mu_0=0$。由给定 $W$ 后的独立抽取，
$$
E_I(U-U_{1/b})\le B,\qquad
E_I U_{cb}\big|_{l=1}\ge(1-e^{-1}) H . \tag{15}
$$
第一式因两个并集之差落在抽中各带之并，且 $1-e^{-l x}\le\min(1,x)$。第二式用 $1-e^{-x}\ge(1-e^{-1})\min(1,x)$。

由 (12)，删除 $j$ 导致的损失 $\Delta_j=U(I)-U(I\setminus\{j\})$ 至多 $\epsilon=e^{-k c^2 b^2}$，且 $\sum_j\Delta_j\le U$，因为只有被单个事件覆盖的点会损失。因此
$$
\operatorname{Var}_I U\le\sum_j E_I\Delta_j^2\le\epsilon\mu_l .
$$
第一步可将抽取指示量依次揭示。第 $j$ 步条件期望之差对 $U$ 和对 $\Delta_j$ 完全相同，因为删除 $j$ 后的函数不依赖该指示量。此差的二阶矩至多为 $E\Delta_j^2$，再用鞅差正交。

若 $U\le1/2$，$U_h$ 对应集合的开 $h$ 邻域落在 $U$ 对应集合内，因为各 $V_j$ 至多 1-Lipschitz。由 (2) 得 $U_{cb}\le e^{-c^2 b^2/2}U$。对 $h=1/b$ 用 $\mathcal R\ge\mathcal R(0)$ 得 $U_{1/b}\le e^{-\mathcal R(0)/b} U$。若 $\mu_l\le1/4$，由方差界 $P_I(U>1/2)\le16\epsilon\mu_l$，故 (15) 给出
$$
B\ge(1-e^{-\mathcal R(0)/b})(1-16\epsilon)\mu_l\ge k\mu_l/b .
$$
由 (13)、$1/c\le\sqrt b$ 及本节的 $D$ 上界，$B=o(1/b)$。因此不可能存在 $l$ 使 $\mu_l=1/4$。由连续性 $\mu_1<1/4$ 且 $\mu_1\le C bB$。在 $l=1$ 分开 $U\le1/2$ 与其余部分，(15) 给出
$$
(1-e^{-1})H\le(e^{-c^2 b^2/2}+16\epsilon)\mu_1.
$$
证得 (14)。例外抽取的损失随 $\mu_1$ 一起消失，这对任意小的 $D$ 都必要。

### 5.3　应用于中间各段

取 $h=b^{-1/8}$。若 $|s-b|<h$，由 (1) 得 $p_*/q_t=G(b)/G(t)\le C\exp(C b h)$。又 $(1+c)s\ge t_j+c b$，因 $r_j\ge c$ 且 $cb\ge\sqrt b$。故 $V$ 与 $-V$ 同分布给出
$$
E\min(1,B_s^{\rm far})\le C e^{C b h}H .
$$
中间的段数至多 $4bh+2$。用 (8)、(11)、(13)、(14) 相乘相加后得到
$$
\sum_{|s-b|<h}E C_s=o(D). \tag{16}
$$
具体地，除 (11) 外，除以 $D$ 后的界至多为 $b$ 的固定次幂乘以
$\exp(-k c^2 b^2+C b h+C/c)$。这趋于零，因为 $c^2 b^2\ge b$、$b h=b^{7/8}$、$1/c\le\sqrt b$。本节对 $X$ 接近 $b$ 的要求只在估计带质量时使用，反射不要求 $X(-W)=X(W)$。

## 6　远离中位数的段

下面分两种情形，共用记号 $h$。

* 若 $D<e^{-c b^2/8}$，取 $h=b^{-1/8}$。中间段已由 (16) 处理。
* 若 $D\ge e^{-c b^2/8}$，取 $h=b/2$。由 (10) 及几何级数求和，所有 $s>b-h=b/2$ 的段合计至多 $C c^{-2}e^{-cb^2/4}=o(D)$。

### 6.1　入选位置的偏离概率

两种情形下，对每个固定 $M>0$ 均有
$$
P(|X-b|\ge h/2)=o(b^{-M}D). \tag{17}
$$
先用 (6) 得 $P(|X-b|\ge h/4)\le C D/(ch)$。在第一种情形该上界至多 $e^{-k c b^2}$，对应的正态右尾分位数至少为 $k\sqrt c\,b$，由 $\overline\Phi(v)\ge\phi(v+1)$ 即可。在第二种情形该概率亦小于 $1/2$，因为 $D\le1$ 且 $ch\ge\sqrt b/2$。由 $X$ 的 $1/c$-Lipschitz 性，外层事件的开 $ch/4$ 邻域包含于内层事件。由 (2)，第一种情形额外得到因子 $\exp(-k c^{3/2}bh)$，第二种情形得到因子 $\exp(-k c^2h^2)$。分别有 $c^{3/2}bh\ge b^{1/8}$ 和 $c^2h^2\ge b/4$。因 $1/(ch)$ 至多为 $b$ 的固定次幂，得到 (17)。

第一种情形的高段 $s\ge b+h$ 用 (8) 第一式即可。由 (2) 再将 $\{X>s\}$ 与 $\{X>b+h/2\}$ 比较，
$$
P(X>s)\le P(X>b+h/2)\exp[-c^2(s-b-h/2)^2/2].
$$
这里指数因子对 $s=s_k\ge b+h$ 的和至多 $C(1+b/c+1/c^2)$，可将递减函数的和用首项与积分上界，变量从 $k$ 换成 $s$ 后 $dk=2s\,ds$。由 (17) 高段合计 $o(D)$。

### 6.2　低段中负成员占多数

只剩下 $s\le b-h$。令 $A_s$ 是该段存在 $i\in S,\ x<X,\ q_->q/2$ 的见证 $x$ 的 $W$ 集合。各段的存在条件可测。确实，固定有限个候选集合和符号后可以用有限个线性不等式的逻辑组合给出条件，再消去实变量 $x$。

令 $R_s=z_{G(t)/2}$。由 (1)，$s\le R_s\le s+2/s$。有
$$
W\in A_s,\quad \|W'+W\|<cs\quad\Longrightarrow\quad X(W')\le R_s .
$$
因为反射后原来所有负成员的残差至少为 $(1+c)s$，再加扰动后仍至少为 $s$。在纵坐标 $R_s$ 时，每个相应值至少为 $s+cR_s\ge R_s$，最后一步利用 $cs^2\ge ca^2\to\infty$。这些成员加上 $i$ 的总质量至少为 $G(t)/(2\alpha)$，所以 $i$ 已经入选。

在低段 $b-R_s\ge(b-s)/2>0$，可分 $s<b/2$ 与 $s\ge b/2$ 两部分并用 $R_s-s\le2/s$ 验证。因此 $P(X\le R_s)\le1/2$。由 (2) 对 $-A_s$ 的开 $cs$ 邻域应用，再用 (6)，
$$
P(A_s)\le e^{-c^2s^2/2}P(X\le R_s)
\le \frac{C D}{c(b-s)}e^{-c^2s^2/2}.
$$
在 $s<b/2$，几何级数求和后至多 $CD e^{-c^2 a^2/2}/(b c^3)$，因 $c^2a^2=a$ 为 $o(D)$。在 $b/2\le s\le b-h$，同理至多 $CD e^{-c^2b^2/8}/(h c^3)=o(D)$。由每段积分至多 $C_0$，这就处理了负成员占多数的全部低段。

### 6.3　低段中正成员至少一半

由 (8) 的第一个界，每段的条件积分至多 $C_0$，低段不超过 $b^2+1$ 个。故由 (17)，$X<b-h/2$ 的样本合计贡献 $o(D)$。设 $X\ge b-h/2$，令 $d=1/(cs)$。对有见证的段由 (9)，其正成员至少一半的部分 $C_s^+$ 满足
$$
C_s^+(W)\le\frac{G(X-d)}{G(t)},\qquad
Q(X+d)\ge q/2\ge G(t)/(2\alpha).
$$
第一个界来自该段所有这样的 $x$ 都不小于 $X-d$。令 $\Delta=X^2-t^2$，则
$$
X-t\ge h/2-1/s\ge h/3,\qquad
\Delta\ge k b h,\qquad Xd=o(\Delta). \tag{18}
$$
这里当 $s\ge b/2$ 时用 $1/s\le2/b$ 且 $d\le2/(cb)=o(h)$。当 $s<b/2$ 时 $X-t\ge b/4-1/s\ge b/5$，$d\le1/(ca)=1/\sqrt a$。最后使用 $Xd/\Delta\le d/(X-t)$。所有关系在两种 $h$ 的选取下一致。

由 (1)、(3) 及 (18)，
$$
\delta(W)\ge\frac{G(X+d)}{G(X)}(1-2e^{-\Delta/2})
\ge \tfrac14 e^{-Xd-d^2/2},\qquad
C_s^+(W)\le e^{-\Delta/2+Xd}.
$$
从而 $C_s^+\le4 e^{-\Delta/4}\delta(W)$ 对充分大的 $a$ 成立。求和后不超过 $4(b^2+1)e^{-kbh}\delta(W)$，取期望即为 $o(D)$。

## 7　总计与边界

第 5、6 节的估计证得 $E C_i=o(D_i)$。每个比值上界均只涉及 $a$ 和 $b\ge a$，经 $1/c=\sqrt a\le\sqrt b$ 及各处显式估计，可在 $b\ge a$ 上一致取界。正项积分、求和可以直接交换。式 (4) 给出
$$
\boxed{\displaystyle
F\le\alpha-\alpha(1-o(1))\sum_i w_i D_i .}
$$
再用 (5)，除所有直线重合外严格。结论覆盖任意有限 $m$，包括 $m$ 随水平任意增长的序列。所用粗下界仅保证严格性和相对误差，不提供实用的检验功效估计。

**反例若存在。** 对于任何 $\alpha_n\to0$ 的反例序列，最终每个系统中至少有一对绝对相关小于 $z_{\alpha_n}^{-1/2}$。在这篇证明中不能简单让 $c$ 取零。式 (6) 依赖全部斜率的下界，式 (9) 需要把纵坐标升高有限距离就能使正成员单独成功。独立时实际等号也是必须兼容的边界。
