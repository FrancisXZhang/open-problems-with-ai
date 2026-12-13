# 268　把一次成功分成主要坐标、门槛附近的坐标和其余总重

2026-12-13。证明草稿，待独立复核。目标是 [271](271-weak-expansion.md) 的弱相关结论。本篇不假设整阵有密度。各篇的常数只对预先固定的指数和阶数一致，不提供实用的起始水平。

## 1　目的与记号

$Z$ 是有限维联合高斯，各边际均为标准正态。写 $G=2\bar\Phi,\ p_i=G(|Z_i|)$，权重 $w_i>0$ 合计为 1，$w(C)=\sum_{i\in C}w_i$。对可用下标集 $S$ 定义
$$
 I_S=\mathbf1_{\{\exists\,\varnothing\ne C\subseteq S:\ p_i\le\alpha w(C)\ (i\in C)\}},
 \quad B_T=\sum_{U\subseteq T}(-1)^{|T|-|U|}I_U .
$$
删去下标时，保留其余项原权重。以下均沿 $\alpha\downarrow0$，预先固定 $L\ge1$ 和 $0\le\gamma<2$，假设
$$
 w_{\min}\ge\alpha^L,\qquad m w_{\max}\le\alpha^{-\gamma}. \tag{1}
$$
第一式蕴含 $m\le\alpha^{-L}$。第二式只限制最重项与平均项之比。若 $m\le\alpha^{-\gamma}$ 则第二式自动成立。等权时可取 $\gamma=0$。

对任意指定精度 $M>0$，将证明有固定整数 $K\ge3$ 和常数 $\delta>0$，使 $\max_{i\ne j}|\rho_{ij}|\le\delta$ 时
$$
 \left|\mathbb E\, P(Z)\left(I_{[m]}-\sum_{|T|<K}B_T\right)\right|\le C\alpha^M . \tag{2}
$$
这里 $P$ 是任意至多四次单项式，允许常数 1 和重复下标。引入它是为了在几乎独立时还能对协方差求两阶导数。式 (2) 允许 $m\alpha$ 很大。直接截去至少 $K$ 个 p 值小于 $\alpha$ 的事件将不够。

把 $u\in\{0,1\}^m$ 当成可用集的指示向量。对函数 $f$ 写
$$
 \mathcal R_K f=f(\mathbf1)-\sum_{|T|<K}\sum_{U\subseteq T}(-1)^{|T|-|U|}f(\mathbf1_U).
$$
有 $\|\mathcal R_K\|_\infty\le C_K m^K$。对一个单项式，若出现的不同变量集合恰为 $T$，其在布尔立方体上的这个算子值为 $\mathbf1_{\{|T|\ge K\}}$。所以对低于 $K$ 次的多项式，算子值为零。对任意多项式，算子值绝对值不超过系数绝对值之和。所求正是 $\mathbb E P(Z)\mathcal R_K I$ 的绝对值上界。

## 2　确定性分解

固定
$$
 e=\min(1,2-\gamma)/8,\quad b=1-e,\quad h=1-2e,\quad c=1-3e,\quad d=\alpha^c .
$$
注意 $b>h>c>0$，$1+c-\gamma\ge5e$。用下列光滑权重分配分类。对每个样本，所有分类的系数非负且合计为 1。

* 对每个 $i$，若 $p_i\le\alpha^{1-b}w_i$ 则放入 $A$，若 $p_i\ge2\alpha^{1-b}w_i$ 则不放入。在两者之间按比例变量 $p_i/(\alpha^{1-b}w_i)$ 的一个固定光滑函数取两个互补系数。各项系数相乘。称 $A$ 为主要坐标集。
* 对每个非空 $D\subseteq A$ 记 $Q=w(D)$。对 $j\notin A$ 用 $y=(p_j/(\alpha Q)-1)/d$ 分类。令 $\ell(y)$ 是取值于 $[0,1]$ 的固定光滑非增函数，$y\le-2$ 时为 1，$y\ge-1$ 时为零。低侧、高侧的系数分别为 $\ell(y),\ell(-y)$。对给定 $j$，每种全部 $D$ 都选低侧或高侧的模式取相应乘积。所有这些模式的剩余系数 $1-\prod_D(\ell(y)+\ell(-y))$ 归给一个标签，称 $j$ 在门槛附近，放入 $N$。若 $A=\varnothing$，空乘积为 1。
* 写 $H=A\cup N$，每个 $j\notin H$ 有一组低侧或高侧标签。对每个 $Q$ 记低侧下标集为 $L_Q$。系数非零时，$L_Q$ 随 $Q$ 不减，相等的 $Q$ 对应相同的集合。可以从一开始就只取这种模式。用 $\psi(Z)$ 表示某个完整分类的系数。

这些选择在应用 $\mathcal R_K$ 时始终固定，不能每换一次可用集就改分类。定义样本条件
$$
 \sum_{i:\ w_i\le\alpha^b q,\ p_i\le\alpha q} w_i\le\alpha^h q
 \quad(w_{\min}\le q\le1). \tag{3}
$$
对 $q$ 略大于 1 不需要条件。固定一个非零系数的分类。在 (3) 下，对每个可用集 $S$，拒绝等价于存在 $C\subseteq S\cap H$，$C\cap A\ne\varnothing$，满足
$$
 p_i\le\alpha\left[w(C)+\sum_{j\in L_Q} w_j u_j\right]\quad(i\in C),
 \qquad Q=w(C\cap A). \tag{4}
$$
事实上，若有原成功集，令其质量为 $q$，取与 $H$ 相交的部分为 $C$。不在 $A$ 的入选项均有 $w_i\le\alpha^b q$，所以 $Q\ge(1-\alpha^h)q>0$。因 $(1-\alpha^h)^{-1}<1+d$，原成功集中在 $H$ 外的成员只能在低侧，故 (4) 成立。反之，补入所有可用的 $L_Q$ 成员即可成功，因为它们都通过 $\alpha Q$。反向不需要 (3)。

此外，$w(L_Q)\le\alpha^h Q$，直接用 (3) 在 $q=Q$ 处的估计。后面仅保留满足这个确定的质量限制的分类。固定分类和 $u$，(4) 中成功的 $C$ 对并封闭，因为右边随 $C$ 增大不减。

## 3　只用有限个坐标控制坏事件

选任意固定正整数 $J$，将用于限制 $|H|$ 或矩阶。对所有下文需要的有界大小的子阵，同时取足够小的相关上界 $\delta$。置
$$
 \epsilon=\frac e{8(1+L)} .
$$
若只用到 $k\le k_0$ 个坐标，可取 $(k_0-1)\delta\le\epsilon/4$。子阵相对于独立正态的密度比在独立分布下的 $2/\epsilon$ 次矩一致有界。事实上子阵特征值落在 $[1-\epsilon/4,1+\epsilon/4]$，代入密度比即可。因此用这些坐标分别规定 p 值落入长 $v_i$ 的区间，事件概率至多为
$$
 C\left(\prod_i v_i\right)^{1-\epsilon/2}. \tag{5}
$$
若再乘任一在实际高斯分布下 $2/\epsilon$ 次范数有界的随机因子，期望绝对值至多为 $C(\prod v_i)^{1-\epsilon}$。该因子可涉及其余全部变量。

**主要坐标。** 存在至少 $J$ 项满足 $p_i\le 3\alpha^{1-b}w_i$ 的概率至多 $C_J\alpha^{Je/2}$。用 (5) 取 $J$ 个不同下标求和，每个下标付出
$$
 \sum_i(3\alpha^{1-b}w_i)^{1-\epsilon}
 \le C\alpha^{e-(e+L)\epsilon}\le C\alpha^{e/2}.
$$

**门槛附近。** 若 $|A|<J$，任意选 $J$ 个不同外部下标，每个满足 $|p_i/(\alpha Q)-1|\le C_0 d$，$Q$ 可分别取 $A$ 的某个非空子集质量，$C_0$ 为固定常数。再要求 $A$ 中各项满足上述主要坐标条件。此类配置存在的概率至多 $C_J\alpha^{Je/2}$。因为在给定主要位置后，每个额外下标在 (5) 中按全部位置求和付出至多
$$
 C_J m(\alpha^{1+c}w_{\max})^{1-\epsilon}
 \le C_J\alpha^{1+c-\gamma-(1+c+L)\epsilon}
 \le C_J\alpha^{e/2}.
$$
最后再对主要位置求和。这里只用了至多 $2J$ 个坐标。上述两种估计也允许不同外部下标中一部分满足主要坐标条件，另一部分在门槛附近。每个指定位置只计一种条件。

**小权重总和。** 对 (3) 用 $q\le Q<2q$ 的二进制上端，允许最后取到 2。把左边放宽到 $w_i\le\alpha^b Q,\ p_i\le\alpha Q$ 后除以 $Q$，所得量记作 $Y$。展开 $J$ 次矩，用 $l$ 表示不同下标数。由 $w_i/Q\le\alpha^b$、$\sum_iw_i=1$ 和 (5)，
$$
 \mathbb E Y^J\le C_J\sum_{l=1}^J
 \alpha^{b(J-l)}(\alpha Q)^{(1-\epsilon)l}Q^{-l}
 \le C'_J\alpha^{bJ}.
$$
最后一步用 $Q\ge\alpha^L$ 及 $1-(1+L)\epsilon>b$。因此 (3) 失败概率至多 $C_J(1+\log(1/\alpha))\alpha^{eJ}$。这里不需要枚举 $2^m$ 个候选质量。

综上，除去概率至多 $C_J\alpha^{Je/2}$ 的事件，所有非零分类都满足 $|A|,|N|<J$ 和各个 $w(L_Q)\le\alpha^h Q$，且 (4) 对所有 $S$ 同时准确。设 $\widetilde I_S$ 为只保留满足这三个限制的分类、将 (4) 的指示量按 $\psi$ 加权求和的结果。它总在 $[0,1]$ 内。由 Cauchy 不等式及算子粗界，
$$
 |\mathbb E\,P(Z)\mathcal R_K(I-\widetilde I)|
 \le C_{J,K}\alpha^{Je/4-LK}. \tag{6}
$$
下一篇 [269](269-window-integral.md) 处理保留分类中的条件积分。
