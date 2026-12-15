# 740　原有限加权 Simes 拒绝率与独立组的直接比较

2026-12-15。解析证明草稿待独立复核。这里不引入辅助高度或独立背景。任取 $n$ 个单位向量 $x_i\in\mathbb R^d$ 和正权重 $w_i$，$\sum_iw_i=1$。$Y$ 为标准高斯，$p_i=2\bar\Phi(|\langle x_i,Y\rangle|)$。若存在非空下标集 $I$ 满足所有 $i\in I$ 都有 $p_i\le\alpha w(I)$，则拒绝。记该概率为 $F_x(\alpha)$。取 $w_i=1/n$ 就是原问题。

## 1　结论

再取任意一张同一空间的单位方向表 $y_i$，使用相同权重和相同 $Y$。令
$$
 L_0=1+\min(d,\log n),\quad
 L=L_0+\log(1/(\alpha\delta)),\quad
 b=\sum_i w_i\sqrt{1-\langle x_i,y_i\rangle^2}.
$$
对所有 $0<\alpha<1$ 和 $0<\delta\le1/4$，有绝对常数 $C$ 使
$$
 \boxed{\quad F_x(\alpha)\le
 F_y\left(\frac{\exp(\delta)}{1-\delta}\alpha\right)
 +\alpha\left(\delta+\frac{C b L^2}{\delta^2}\right).\quad} \tag{1}
$$
当水平达到或超过 1 时，按拒绝概率为 1 解释。也可交换两张表。

令 $e=\sum_{i,j}w_i w_j\langle x_i,x_j\rangle^2\sqrt{1-\langle x_i,x_j\rangle^2}$。取 $d$ 为原相关矩阵的秩，则由 [735](../726-736/735-orthogonal-groups.md)，
$$
 \boxed{\quad
 |F_x(\alpha)/\alpha-1|\le C'\left(\delta+
       \frac{\sqrt{d e}\,L^2}{\delta^2}\right).\quad} \tag{2}
$$
这是适用于任意有限表的双侧误差界。维数小或 $n$ 小时可利用 $L_0$ 中较小的项。只有右边小时才给出有效的近似，未给出符号。

## 2　先在同一高斯样本上控制全部移动

对每对方向选择符号使其内积非负，记 $s_i=\sqrt{1-\langle x_i,y_i\rangle^2}$。则 $\|x_i-y_i\|\le\sqrt2s_i$。除去概率至多 $\alpha\delta$ 的事件，以下两条同时成立，
$$
 \begin{aligned}
 |\langle x_i,Y\rangle|,\ |\langle y_i,Y\rangle|&\le C_0\sqrt L,\\
 |\langle x_i-y_i,Y\rangle|&\le C_0\sqrt L\,\|x_i-y_i\| .
 \end{aligned} \tag{3}
$$
如果 $\log n\le d$，对至多 $3n$ 个标准化的一维投影用并集界。零向量不用标准化。如果 $d<\log n$，则由 $\mathbb E\exp(\|Y\|^2/4)=2^{d/2}$ 直接控制 $\|Y\|$。两种情形都可取 $C_0=4$。

写 $p'_i=G(|\langle y_i,Y\rangle|)$。由 $g(z)/G(z)\le C(1+z)$，(3) 保证
$$
 p_i\ge t_*:=\exp(-C_1 L),\qquad
 |\log p'_i-\log p_i|\le C_1 L s_i .
$$
取足够大的绝对常数 $C_1$。于是确定集合 $B=\{i:C_1L s_i>\delta\}$ 的总权重至多 $C_1 L b/\delta$。其余项在 (3) 成立时，$p'_i\le \exp(\delta)p_i$。

## 3　成功集内失去的权重

若 $I$ 是任意成功集，记 $q=w(I)$。在 (3) 成立时，有同时适用于所有成功集的界
$$
 \frac{w(I\cap B)}{q}\le
 \alpha\sum_{i\in B}\frac{w_i}{p_i}\mathbf1_{\{t_*\le p_i\le\alpha\}} .
$$
因为每个入选项均有 $1/q\le\alpha/p_i$。右侧无条件期望至多 $\alpha w(B) C_1 L$，这是将每项按均匀边际积分，不对 (3) 条件化。因此除去概率至多 $C_1^2\alpha b L^2/\delta^2$ 的事件，(3) 成立时每个成功集移去 $B$ 后都保留至少 $(1-\delta)q$ 的质量，且保留项在新表的 p 值至多 $\exp(\delta)\alpha q$。所以同一个删减集在 (1) 右侧的水平上成功。加上 (3) 的例外概率即证 (1)。

## 4　回到原表的两侧

按 [735 式 (1)](../726-736/735-orthogonal-groups.md) 为每项选最近正交轴作为 $y_i$，于是 $b\le9\sqrt{d e}$。目标表合并同轴成员后由 [39](../001-050/39-independent.md) 有 $F_y(\beta)=\min(\beta,1)$。记 $h=\exp(\delta)/(1-\delta)$，则 $h-1\le C\delta$。

用 (1) 得到上界。再交换两表，在水平 $\beta=\alpha/h$ 使用 (1)。由于 $\beta<1$，左边为 $\beta$，右侧先得到 $F_x(\alpha)$，再加相应误差。把 $L$ 换成 $L+\log h\le2L$，且 $1-1/h\le C\delta$，即得 (2)。

例如固定维数和固定显著性水平，在 $e\downarrow0$ 时有
$$
 |F_x(\alpha)/\alpha-1|
 =O_{d,\alpha}\left(e^{1/6}(1+\log(1/e))^{2/3}\right).
$$
直接取 $\delta$ 为括号内的量即可。即使检验数任意快地增大，该估计也成立。$e=0$ 时由 (2) 令 $\delta\downarrow0$ 得到等号。它没有要求最小权重或各组权重存在正下界。
