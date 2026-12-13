# 41　把极小质量项的单独越线与共同越线分开

2026-12-13。证明草稿。为 [42](42-unscaled.md) 准备。固定不同坐标数上限 $n$，所有常数可依赖 $n$。使用未归一化质量，见 [39](39-independent.md)。本篇处理一个中心与互相独立的若干坐标形成的高斯模型。所有极限均沿同一个序列。

## 1　模型、结论与一个全水平单调性

$H$ 是非空的原坐标集，$Z_i$（$i\in H$）彼此独立标准正态。再加
$$
Z_0=\sum_{i\in H}r_i Z_i+\sqrt{1-\sum_{i\in H}r_i^2}\,W
$$
其中 $W$ 是独立标准正态。记 $G(x)=2\bar\Phi(x)$，$z_u=G^{-1}(u)$，$p_i=G(|Z_i|)$。质量为 $t_i>0$，新项质量为 $s>0$，$T=\sum_{i\in H}t_i$，$T+s<1$。写 $b_i=z_{t_i}$，$b=z_s$。$I_H^s$ 表示存在非空集 $A\subseteq H$ 使 $\max_{i\in A}p_i\le s+t(A)$，$t(A)=\sum_{i\in A}t_i$。$F$ 表示全部项的常规加权 Simes 拒绝概率。

定义
$$
d_i=P(p_i\le t_i+s\mid p_0\le s)-(t_i+s),\qquad d_*=\max_{i\in H}d_i .
$$

**全水平引理。** 当 $\sum r_i^2<1$ 且 $\sum |r_i|z_{t_i+s}\le b$ 时，
$$
P(I_H^s\mid p_0\le s)-P(I_H^s)\ \ge\ (1-T-s)^{|H|-1}d_*\ge0. \tag{1}
$$

证明。由二元高斯的双尾单调性，$d_i\ge0$。从 $r=0$ 开始，每次把一个系数从零改为给定值，并相应减少独立噪声的方差，保持总方差为 1。考虑接通 $r_i$ 的一步。给定其余 $Z_j$，记已接通部分对 $Z_0$ 的贡献为 $A$。两种模型中 $p_0\le s$ 的条件概率相同，因为其余未给定的高斯变量之和方差没有改变。原先它还与 $Z_i$ 条件独立。

若其余项已有成功集，则 $I_H^s$ 恒成立，这一步无影响。否则所有 $|Z_j|<z_{t_j+s}$，故 $|A|\le b$，$I_H^s$ 等价于 $p_i\le q$，其中 $q$ 由其余项确定。接通后给定 $|Z_i|=x$，对正负号平均，$p_0\le s$ 的条件概率是
$$
\tfrac12\sum_{c\in\{b-A,b+A\}}
P(|r_i x+\sigma W|\ge c),
$$
这里两项按重数相加，$\sigma^2$ 为剩余独立噪声方差。因两个门槛都非负，结果随 $x$ 不减。两个同向单调函数的协方差非负，故 $P(I_H^s,\ p_0\le s)$ 不减。

第一步选择使 $d_i=d_*$ 的下标。在其余所有 $p_j>T+s$ 的情形，$q=t_i+s$ 且 $A=0$，这部分对条件概率差贡献恰为右侧第一项。其余情形贡献非负，得 (1)。

## 2　分位数相差无界倍时的结论

下文假定
$$
T+s\to0,\qquad \max_{i\in H} b_i=o(b),\qquad \max_{i\in H}|r_i|\to0 .
$$
我们将证明
$$
F-(T+s)\ \le\ -(1-o(1))s\,d_*+O(s e^{-b^2/4}). \tag{2}
$$
即便相关极小以至最后一项比分离出来的主项大，此式仍可作带绝对误差的估计。

先给出对 $d_i$ 的一致下界。记 $u=|r_i|$，$c=z_{t_i+s}$，$c/b_i\to1$，$b/c\to\infty$。有绝对常数 $k>0$ 使
$$
d_i\ \ge\ k\,t_i\,D_i^2 e^{D_i/8},\qquad
D_i=\min(u b c, c^2/2). \tag{3}
$$
事实上，给定 $|Z_0|\ge b$ 后的达标概率至少为 $h(u)=P(|u b+\sqrt{1-u^2}\,W|\ge c)$。在 $0\le v\le u$ 上写 $\sigma^2=1-v^2$，则
$$
h'(v)=\frac{\phi((c-vb)/\sigma)}{\sigma^3}
[(b-vc)-(b+vc)e^{-2cvb/\sigma^2}].
$$
方括号至少为常数乘 $b\min(cvb,1)$。这是因为 $vc/b=(cvb)/b^2$，在 $cvb\le1$ 时可用 $1-e^{-2cvb}\ge(1-e^{-2})cvb$，在其余情形用 $vc/b=o(1)$。因此 $h$ 不减。对 $v\le u'=\min(u,c/(2b))$ 有
$$
\log\frac{\phi((c-vb)/\sigma)}{\phi(c)}
=\frac{2cvb-v^2(c^2+b^2)}{2(1-v^2)}
\ge cvb/2 .
$$
从 $u'/2$ 积到 $u'$，用 $\phi(c)\ge c(t_i+s)/2$ 与 $D_i=u' b c$，得到 $h(u)-h(0)\ge k' t_i D_i\min(D_i,1)e^{D_i/4}$，蕴含 (3)。

## 3　分解到每个子系统

在任意子系统 $U$ 中，令 $A_U$ 为按原质量、不加偏移的拒绝指示量，$A_\varnothing=0$，并记
$$
B_U=\sum_{V\subseteq U}(-1)^{|U|-|V|} A_V .
$$
则 $A_U=\sum_{V\subseteq U} B_V$。当 $U$ 中有一个质量为零时 $B_U=0$ 几乎处处。沿用 [35 式 (5)](35-weighted-weak.md) 的有限恒等式
$$
B_U=\sum_{\varnothing\ne V_1\subsetneq\cdots\subsetneq V_l=U}
(-1)^{l-1}\prod_{h=1}^l{\bf1}_{\max_{j\in V_h}p_j\le t(V_h)}, \tag{4}
$$
其中 $t_0=s$。证明是将成功集链按是否包含最大成功集配对，再在 $B_U$ 中容斥。

以 $\mathbb E_r-\mathbb E_0$ 表示当前模型与全独立模型的期望差。仅需考虑 $U=\{0\}\cup J$，$\varnothing\ne J\subseteq H$。固定这样的 $U$，按首集分成两部分
$$
B_U=P_U+L_U,\qquad P_U\text{ 取 }V_1=\{0\},\quad L_U\text{ 取其余链}.
$$
首集单独为 $\{0\}$ 的链删去首集，再从其他集合删去 0，得到按偏移 $s$ 判定的链，符号反转。故
$$
P_U=-{\bf1}_{p_0\le s}\sum_{K\subseteq J}(-1)^{|J|-|K|}{\bf1}_{I_K^s},\qquad
\sum_{J\ne\varnothing}P_{\{0\}\cup J}=-{\bf1}_{p_0\le s}{\bf1}_{I_H^s}.
$$
这里 $I_\varnothing^s$ 恒假。由 (1)，这些项的期望差之和至多 $-(1-o(1))s d_*$。

对 $L_U$ 要用每个质量的一次差分。注意 **$L_U$ 自身在零质量面上不一定消失**。若 $s=0$ 则 $P_U$ 和 $L_U$ 均为零。若 $t_i=0$ 且 $i\in J$，则 $P_U=-L_U$。把 $K$ 按是否含 $i$ 配对，添加零质量坐标只可能因它单独满足 $p_i\le s$ 而改变偏移规则。因此
$$
|L_U|\le 2^{|J|}{\bf1}_{p_0\le s,\ p_i\le s}.
$$
两种模型下联合概率均至多 $4e^{-b^2/(1+|r_i|)}=O(s e^{-b^2/4})$，用四种带符号和的尾界以及 $s\ge e^{-b^2/2}/(3b)$。故在所有坐标上取从零到当前质量的混合差分，所付出的期望误差合计为 $O(s e^{-b^2/4})$。

## 4　其余链的混合差分

令 $B=\max_{i\in J} b_i$，$u=\max_{i\in J}|r_i|$。把 $L_U$ 的期望差视为各质量的函数，记其全混合差分为 $\Delta_U$。断言
$$
|\Delta_U|\le C s\left(\prod_{i\in J}t_i\right)
  u^2 (1+B)^4 \exp(C u B^2). \tag{5}
$$
关键在于右侧只使用 $B$，没有使用更大的 $b$。

在质量盒子 $0<v_i\le t_i,\ i\in U$ 的内点，对一条链记 $C_i$ 为第一个含 $i$ 的集合，$x_i=\sum_{j\in C_i}v_j$。相应概率差换元成
$$
\int_{(0,1)^U}\left(\prod_{i\in U}x_i\right)(f_r-1)((x_i y_i)_{i\in U})\,dy,
$$
$f_r$ 是这些 p 值的联合密度。每个 $v_j$ 求导一次，导到的 $x_i$ 必有 $C_j\subseteq C_i$，因而 $x_j\le x_i$。将 $\partial_{x_i}$ 写成 $x_i^{-1}(x_i\partial_{x_i})$，每次产生的 $x_i^{-1}$ 都能用 $x_j$ 抵消。包括导到已产生的负幂时也一样。于是全混合偏导的绝对值至多为常数乘
$$
\int_{(0,1)^U}\max_{\sum k_i\le n}
\left|\prod_{i\in U}(p_i\partial_{p_i})^{k_i}(f_r-1)\right|_{p_i=x_i y_i}\,dy .
$$
关键是 $V_1\ne\{0\}$，故存在 $l\in V_1\cap J$，所有 $x_i\ge v_l$。写
$$
L=\sum_{j\in U}(\log(t_j/v_j)+\log(1/y_j)).
$$
由 $z_p^2-z_q^2\le2\log(q/p)$（$0<p\le q\le1$）得每个 $z_{x_i y_i}\le B+\sqrt{2L}$。

以下给出密度估计的细节，避免把 $(1+B)^4$ 换成依赖项数的高次幂。只用 $U$ 内的高斯边际。令 $R_\lambda=I+\lambda M$，$M$ 为中心到各叶子相关构成的对称非对角矩阵，$\|M\|\le C u$，$0\le\lambda\le1$，$P=R_\lambda^{-1}$。对每一个符号配置 $z_i=\pm z_{p_i}$，似然比为
$$
f=(\det R_\lambda)^{-1/2}\exp[\tfrac12 z^\top(I-P)z].
$$
$p$ 密度为其符号平均，在 $\lambda$ 上为偶函数。由 $P'=-PMP$，$\|P\|\le2$ 得
$$
\begin{aligned}
|f|&\le C e^{C u\|z\|^2},\\
\partial_\lambda\log f&=-\tfrac12\operatorname{tr}(PM)+\tfrac12 z^\top PMP z,\\
\partial_\lambda^2\log f&=\tfrac12\operatorname{tr}(PMPM)-z^\top PMPM Pz.
\end{aligned}
$$
后两项及其任意固定阶 $z$ 导数分别至多为 $C u(1+\|z\|)^2$ 与 $C u^2(1+\|z\|)^2$。而 $f$ 的 $\le n$ 阶 $z$ 导数至多是 $f$ 乘 $C(1+u\|z\|)^n$，因 $\|I-P\|\le Cu$。对 $\partial_\lambda^2 f$ 用乘积法则，额外的 $(1+u\|z\|)^n$ 用 $C e^{C u\|z\|^2}$ 吸收。算子 $p_i\partial_{p_i}$ 变成关于绝对正态分位数的导数乘 $-G(z_{p_i})/(2\phi(z_{p_i}))$，该系数及固定阶导数在非负轴有界，见 35 第 5.2 节。符号平均后积分 $\lambda$ 的二阶余项，得到上面最大值的界
$$
C u^2(1+B+\sqrt L)^4 e^{Cu(B^2+L)}
\le C' u^2(1+B)^4 e^{CuB^2} e^{L/2}.
$$
最后一步使用 $u\to0$。$e^{L/2}$ 关于 $y$ 积分给 $2^{|U|}$，关于 $v$ 在盒内积分给 $2^{|U|}\prod t_i$。低阶混合偏导也满足同样的可积上界，因为还有未被配对且至多为 1 的 $x_i$。因此在任意内点小邻域可逐次交换求导与积分。先在严格正下端点的盒上使用微积分基本定理，再令下端点趋零。链事件的概率在零质量面也连续，因为边际没有原子。得到 (5)。

## 5　比较损失与增益

若 $u=0$，则 (5) 为零。否则选 $i\in J$ 使 $u=|r_i|$。证明 (5) 右侧为 $o(s d_i)$。

* 若 $b_i<B/2$，乘积中除 $t_i$ 外还有一项等于 $G(B)$。由 (3) 和 $u\le1$ 得 $d_i\ge k' t_i u^2$。因 $u\to0$，$G(B)(1+B)^4 e^{Cu B^2}\to0$，得到所需。
* 若 $b_i\ge B/2$，令 $c=z_{t_i+s}$，则 $c\ge B/3$ 且 $B/b\to0$。若 $ub\le c/2$，由 (3) 比值至多
$$
C\,\frac{B^4}{b^2 c^2}\exp(CuB^2-u b c/8)=o(1).
$$
指数最终非正，前因子趋零。若 $ub>c/2$，则 $d_i\ge k' t_i c^4 e^{c^2/16}$，同样足够。

故全部 $L_U$ 的期望差之和至多 $o(1)s d_*+O(s e^{-b^2/4})$。全独立时概率为 $T+s$，可用 39 式 (1) 归纳得到。合并第 3 节的首集贡献得 (2)。

**范围。** (1) 对任何符合条件的水平都成立。(2) 处理的是 $B/b\to0$ 的情形。若 $u$ 极小，最后的绝对误差不能直接用来判定 (2) 左侧符号。
