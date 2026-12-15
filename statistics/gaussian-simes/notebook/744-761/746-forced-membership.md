# 746　强制加入一个检验后，每个旧标签入选的联合概率

2026-12-15。解析证明草稿，待独立复核。这一步只用独立均匀变量。与 [745](745-orbit-obstruction.md) 不同，这里对原项的相对位置也作平均。

## 1　记号

旧标签集合为 $D$，独立均匀 p 值为 $p_i$，正质量为 $a_i$，$a(I)=\sum_{i\in I}a_i$，$L=a(D)<1$。$A$ 表示旧表接受，即不存在非空 $I$ 满足每个 $i\in I$ 都有 $p_i\le a(I)$。强制加入一个 p 值为零、质量为 $0<h<1-L$ 的标签。记
$$
 S_h=\bigcup\{I\subseteq D:p_i\le h+a(I)\ \forall i\in I\},
 \qquad Q_h=h+a(S_h).
$$
并集仍可选，因此 $S_h$ 是唯一最大的可选集。给新增标签恢复任意 p 值 $p_*$ 后，在 $A$ 上，拒绝等价于 $p_*\le Q_h$。

独立均匀表拒绝概率恰为质量和。证明见 [62 第 2 节](../051-100/62-star-all-levels.md)，也可把拒绝指示按最大成功集中成员质量比例分配。每一项的份额在其余 p 值给定后为 $a_i\mathbf1_{\{p_i\le q\}}/q$，其中 $q$ 是强制该项为零后的最大成功质量。条件期望为 $a_i$。因此插入一个独立均匀的新项再比较前后，得到
$$
 \Pr(A)=1-L,\qquad \mathbb E[\mathbf1_A Q_h]=h. \tag{1}
$$

## 2　把几个指定标签合并到强制项

用撇号表示删去非空集合 $J\subseteq D$ 后的量。设 $k=|J|$，$b=h+a(J)$。对于任意非负可测函数 $f$，
$$
 \boxed{\quad
 \mathbb E[\mathbf1_A\mathbf1_{\{J\subseteq S_h\}} f(Q_h)]
 =\frac{h}{b}\mathbb E[\mathbf1_{A'}(Q'_b)^k f(Q'_b)] .
 \quad} \tag{2}
$$

为证此式，固定 $S\subseteq D$，令 $w=h+a(S)$。事件 $A,\ S_h=S$ 恰由两组条件组成。

- $S$ 内各 $p_i\le w$，且这些项在原质量下接受。
- 对每个非空 $I\subseteq D\setminus S$，有 $\max_{i\in I}p_i>w+a(I)$。

后一条排除了可行的扩大，因为若另有可选集，与 $S$ 的并也可选。它也排除了任何涉及外部项的原成功集。两组变量独立。内部按 $w$ 缩放，外部先要求所有 $p_i>w$ 再把 $(w,1)$ 缩放到单位区间。分别应用独立表公式，得到
$$
 \Pr(A,S_h=S)= w^{|S|}\frac h w
                    (1-w)^{|D|-|S|}\frac{1-L-h}{1-w}. \tag{3}
$$
空的内组或外组也适用。若 $S\supseteq J$，对删减后的表取强制质量 $b$ 和集合 $S\setminus J$。其 $w$ 和外组均不变，原式与新式之比为 $hw^k/b$。求和即得 (2)。

## 3　后果

把 (1) 用到 (2) 的右边，得到
$$
 \boxed{\quad\Pr(A,j\in S_h)=h,\qquad
 \mathbb E[\mathbf1_A\mathbf1_{\{J\subseteq S_h\}} f(Q_h)]
 \le h\sup_{h\le w\le L+h}w^{k-1} f(w).\quad} \tag{4}
$$
第一式是联合概率。若已知旧表接受，条件概率则为 $h/(1-L)$。各标签质量不同也成立。

作为应用，给定 $c_j\ge0$，$\sum c_j\le1$，记
$$
 v=\sum_{j\in S_h}c_j,\qquad
 D_2=\sum_{j\ne l,\ j,l\in S_h}c_j c_l .
$$
二重和按有序对计算。于是
$$
 \mathbb E[\mathbf1_A v]=h\sum c_j,\qquad
 \mathbb E[\mathbf1_A D_2]\le h(L+h)(\sum c_j)^2,\qquad
 \mathbb E[\mathbf1_A(Q_h-h)]=hL . \tag{5}
$$
这些界没有旧项数因子，也无需最小质量下界。下一步将取 $c_j$ 为高斯投影系数的平方。
