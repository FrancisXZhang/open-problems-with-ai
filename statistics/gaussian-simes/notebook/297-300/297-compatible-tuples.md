# 297　从已过线的指标中挑一列两两弱相关的指标

2026-12-13。证明草稿。沿用 [292](../292-296/292-grid-tail.md) 的成功集、强制质量和截断规则，用下面的计数代替高阶中心矩。[300](300-row-tradeoff.md) 给出这组笔记的结论。

## 1　参数和适用的子系统

原始 $m$ 个双侧高斯 p 值 $p_i=G(|Z_i|)$，$G(x)=2\bar\Phi(x)$，$z_v=G^{-1}(v)$，$b=z_t$。相关阵半正定，边际方差均为 1。置
$$
 t=\alpha/m,\quad T=\log(1/t),\quad\delta=1-\alpha,\quad
 a_{ij}=|\rho_{ij}|,\quad \mu=10^{-7}\delta^2/T^2 .
$$
以下 $t$ 充分小，所有常数一致。假设对某个实数 $D\ge1$，
$$
 \begin{aligned}
 \max_i\#\{j\ne i:a_{ij}>\mu\}&\le D,\qquad
 M=\max_i\sum_{j\ne i}a_{ij},\\
 K=10^5 DT/\delta^2&\le t^{-1/200},\qquad tM\le K^{-60}.
 \end{aligned} \tag{1}
$$
取 $\lambda=Kt$。这里 $T\le K,\ DT\le K,\ \delta\ge K^{-1/2},\ \mu^{-1}\le100KT$。称 $a_{ij}>\mu$ 为强边。式 (1) 的最后一个条件用于后两篇。

每个原始位置的质量为 $t$。对子系统允许各位置质量 $t_i=w_i t$ 为它的正整数倍，总质量不超过 $\alpha$。所需的局部条件为
$$
 w_i+\sum_{j\ne i:\ a_{ij}>2\mu} w_j\le 2D . \tag{2}
$$
删去位置或减小绝对相关仍保留 (2)。[298](298-moving-scales.md) 将核对合并后的情形。下文中下标不包括已删位置。

## 2　带权计数

取强制质量 $0\le h\le4Dt$ 且 $h+\sum_i t_i\le\alpha$。定义
$$
 Q_h(c)=h+\max\Big\{t(S): p_i\le c(h+t(S))\ \text{对所有 }i\in S\Big\},
 \quad t(S)=\sum_{i\in S}t_i,\quad 1\le c\le1+\delta/4 ,
$$
允许空集，$Q_h=Q_h(1)$。我们声称
$$
 \Pr(Q_h(c)>\lambda)\le t^{20}. \tag{3}
$$

按 [292 第 2 节](../292-296/292-grid-tail.md) 取 $x=\lambda(1+\delta/8)^j\le\alpha$，$j$ 为非负整数。若 $Q_h(c)\in[x,x(1+\delta/8)]$，写 $v=c(1+\delta/8)x,\ k=x/t\ge K$，就有
$$
 A=\sum_i w_i\mathbf1_{\{p_i\le v\}}\ge k-4D,\qquad
 v\sum_i w_i\le(1-\delta/2)k,\qquad t\le v\le1-\delta/2.
$$
末两个不等式用 $(1-\delta)(1+\delta/4)(1+\delta/8)\le1-\delta/2$。若 $\lambda>\alpha$，(3) 直接成立。

令 $n=\lceil200T/\delta\rceil$。对所有有序的 $n$ 元组求和，要求下标互异且任意两点绝对相关不超过 $2\mu$。记
$$
 U=\sum_{(i_1,\ldots,i_n)}\prod_{j=1}^n w_{i_j}\mathbf1_{\{p_{i_j}\le v\}}.
$$
每选中一个位置，下一步被禁止的总权重至多另增 $2D$，因为要同时排除它自身和它在 (2) 中的邻居。逐层把各分支的可用权重相加，得到
$$
 A\ge k-4D\quad\Longrightarrow\quad
 U\ge\prod_{j=0}^{n-1}(k-4D-2Dj)\ge [(1-\delta/100)k]^n . \tag{4}
$$
确实 $4D+2Dn\le406DT/\delta\le0.00406\,\delta k$。这一步也处理项目太少而根本选不出 $n$ 项的情形。

反过来，任一允许元组的协方差与单位阵的算子范数差至多 $\varepsilon=2n\mu\le1/4$。由 [138 式 (2)](../101-141/138-low-rank-cutoff.md) 的实数情形，p 值密度至多 $e^{n\varepsilon}\prod_j p_{i_j}^{-2\varepsilon}$。积分到 $v$，联合概率至多
$$
 \left[\frac{e^\varepsilon v^{1-2\varepsilon}}{1-2\varepsilon}\right]^n
 \le[v\exp(7\varepsilon T)]^n
 \le[v\exp(\delta/100)]^n .
$$
这里 $-\log(1-2\varepsilon)\le4\varepsilon$，$7\varepsilon T\le14\cdot201\cdot10^{-7}\delta$。于是 $\mathbb E U\le[e^{\delta/100}(1-\delta/2)k]^n$。用 (4) 和 Markov 不等式，
$$
 \Pr(A\ge k-4D)\le
 \left[e^{\delta/100}\frac{1-\delta/2}{1-\delta/100}\right]^n
 \le e^{-0.4 n\delta}\le t^{80}.
$$
最后对 $O(T/\delta)=O(K)$ 个网格点取并，得到 (3)。整阵即使奇异，也只需上述小子阵的密度。

## 3　条件区间和截断

取一个标准正态投影，按同一组独立于它的残差 $V$ 把它的取值改为 $x$。其余各投影都是 $x$ 的仿射函数，斜率绝对值至多 1。记 $Q_h^x$ 为对应的最大质量。则
$$
 \Pr_V\{\exists x\in[z_\lambda,b+1/b]:Q_h^x>\lambda\}\le t^{16}. \tag{5}
$$
在这样一个 $x$ 的 $t^2$ 邻域内，原来成功的每项在 $c=1+\delta/4$ 仍成功，因为 $G$ 在 $[0,b]$ 的对数导数绝对值至多 $C(1+b)$，且 $(1+b)t^2=o(\delta)$。该邻域的标准正态测度至少为 $ct^3$（此处小写 $c$ 表示正绝对常数）。按残差积分并用 (3) 得 (5)。

将门槛 $v$ 换成 $\min(v,\lambda)$ 称为截断。截断后最大成功集只可能缩小。由 (3) 的 $h=0$ 情形，任一个取值在 $[0,1]$ 的最大成功集函数，其期望变化至多 $t^{20}$。所有门槛都来自同一单位 $t$ 的网格以及 $\lambda$，至多 $K+1$ 个。
