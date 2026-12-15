# 758　星形模型的小水平定理，允许任意质量比

2026-12-15。解析证明草稿，待独立复核。采用 [755](755-star-density.md) 至 [757](757-charging-pair.md) 的界，以及 [603](../603-606/603-random-mapping.md) 的独立项消去公式。以下所有常数均为绝对常数。

## 1　命题

$X_1,\ldots,X_n,N$ 是独立标准正态，$Y=\sum_i r_i X_i+\sqrt{1-R^2}N$，$R^2=\sum_i r_i^2\le1$。原项质量为 $t_i>0$，新增项 $Y$ 的质量为 $s>0$，$\alpha=s+\sum_i t_i<1$。所有 p 值均为标准正态双侧 p 值。若存在非空集，其每个 p 值不超过集合的质量和，即拒绝。记概率为 $F$。令 $F_i$ 表示保持 $r_i$、把其他相关置零并相应调整独立噪声后的同一检验，$d_i=\alpha-F_i$。

令 $\ell(x)=1+\log(1/x)$。存在 $a_0,c_0,C,\gamma>0$，只要
$$
 \boxed{\qquad \alpha\le a_0,\qquad R^2 \ell(s)\le c_0\ell(\alpha),\qquad} \tag{1}
$$
就有
$$
 \boxed{\quad
 \left|\alpha-F-\sum_i d_i\right|
 \le C \alpha^\gamma R^2\ell(s)\sum_i d_i .
 \quad} \tag{2}
$$
每个 $d_i\ge0$，若有非零相关，则 $F<\alpha$。可将 $a_0$ 取得足够小使右端系数至多 $1/2$。没有任何 $t_i$ 下界、项数上界或质量比上界。相关可以任意变号。

例如，对任意固定 $K>1$，只要 $s\ge\alpha^K$，则 $R^2\le c_0/K$ 足够。即使其余项比 $s$ 小很多也适用。若 $s$ 更小，容许的相关平方和至少有 $c_0\ell(\alpha)/\ell(s)$ 这一范围。与 [62](../051-100/62-star-all-levels.md) 的全水平充分条件相比，这里只适用于充分小的总水平。与 [64](../051-100/64-star-comparable.md) 相比，这里去掉质量可比性，但约束了相关平方和。没有给出 $a_0,c_0$ 的实用数值。

## 2　消去没有参与差分的变量

把 $F(I)$ 定义为只保留 $I$ 中相关的拒绝概率。对 $K\subseteq\{1,\ldots,n\}$ 记
$$
 C_K^{\rm full}=\sum_{I\subseteq K}(-1)^{|K|-|I|} F(I).
$$
$C_\varnothing^{\rm full}=\alpha$，$C_{\{i\}}^{\rm full}=-d_i$，且 $F=\sum_K C_K^{\rm full}$。当 $I\subseteq K$ 时，$K$ 以外的旧项与其余表联合独立。

记 $k=|K|\ge2$。依 [603 式 (2)](../603-606/603-random-mapping.md) 消去 $K$ 以外的独立项，得到只含 $Y$ 及 $K$ 的随机质量表 $\mathcal T$，令质量分别为 $s',t'_i$，总和为 $b$。其分布只由原质量和 $K$ 决定，且 $s'\ge s,\ t'_i\ge t_i,\ b\le\alpha$。对每个 $I\subseteq K$，有
$$
 1-F(I)=(1-\alpha)\mathbb E\frac{1-F_{\mathcal T}(I)}{1-b}.
$$
回顾构造，每个被消去标签独立指向任一标签或空余标号，概率分别为各质量和 $1-\alpha$。沿箭头走到保留项的质量并给该项，其余丢弃，包括进入环的情形。这里用未经无环条件化的映射。逐个消去的等价性见 603 第 1、2 节。

于是 $C_K^{\rm full}=(1-\alpha)\mathbb E[C_K(\mathcal T)/(1-b)]$。同时对每个 $i\in K$，
$$
 d_i=(1-\alpha)\mathbb E\frac{d_i(\mathcal T)}{1-b},\qquad
 d_i(\mathcal T)= b-F_{\mathcal T}(\{i\}).
$$
这些是带同一个正权重的等式，并没有把随机质量换成它们的均值。

## 3　比较同一张表上的余量

在任意 $\mathcal T$ 中，只开一条相关 $r_i$ 后可再次消去其他 $k-1$ 项。二元余量 $D(t'_i,s';|r_i|)$ 非负，见 [749](749-single-pair.md)。若其他项都没有直接指向这对标签，便不会有任何质量流进这两项。该事件概率为 $(1-t'_i-s')^{k-1}$。在它上面，二元余量换回原表的系数为 $(1-b)/(1-t'_i-s')$。因此
$$
 d_i(\mathcal T)\ge (1-b)^k D(t'_i,s';|r_i|)\ge 2^{-k}D(t'_i,s';|r_i|).
$$
同一论证直接用于整张表，证明 $d_i\ge0$，并在 $0<|r_i|<1$ 时严格。

因为 $\ell(s')\le\ell(s)$ 且 $\ell(b)\ge\ell(\alpha)$，取 $c_0$ 足够小，(1) 蕴含 [757 式 (2)](757-charging-pair.md) 的假设。在每张随机表上应用该式，允许指定标签 $j$ 随质量表改变。用上面的比较，再以所有候选标签的非负和作上界，得到
$$
 |C_K(\mathcal T)|\le C^k k!\,(\alpha^\gamma\ell(s))^{k-1}
 \sum_{i\in K}d_i(\mathcal T)\prod_{l\in K\setminus\{i\}}r_l^2 .
$$
按第 2 节的正权重取期望，完全相同的界对 $|C_K^{\rm full}|$ 和 $d_i$ 成立。

## 4　按相关条数求和

固定 $i$，对包含它的 $k$ 元集求和有
$$
 \sum_{K\ni i,\ |K|=k}\prod_{l\in K\setminus\{i\}}r_l^2
 \le\frac{(R^2)^{k-1}}{(k-1)!}.
$$
故全部 $k\ge2$ 项的绝对值和至多为
$$
 C\sum_{k=2}^\infty k(C\alpha^\gamma\ell(s)R^2)^{k-1}\sum_i d_i .
$$
由 (1)，括号内至多为 $C c_0\alpha^\gamma\ell(\alpha)\to0$，所以得到 (2)。当 $R=0$ 时等号由独立表公式直接给出。非零时 (1) 令 $R<1$，至少一个二元余量严格为正，因而 $F<\alpha$。

这一结论限制了星形模型中可能出现反例的区域。离开 (1) 后，即便完全没有复制项，也不能直接由上面的级数估计推出符号。
