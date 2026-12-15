# 818　三项权重相等时，把六个有向贡献合在一起

2026-12-15。解析证明草稿，待独立复核。延续 [817](../805-817/817-unequal-triangle.md)，允许三条相关互不相同、异号或部分为零。以下分组只要求组内等权，组与组之间的权重可不同。

## 1　固定组外检验

本组三个联合高斯变量 $Z_i$ 都是标准正态边际，相关矩阵 $R$ 正定。固定组外所有 p 值，组内分布不受影响。沿用 [790](../788-797/790-weighted-boundary.md) 的成功集与份额 $H_i$，每项组内质量为 $a>0$，全部检验的质量之和为 $\alpha<1$。定义
$$
 G(x)=2\bar\Phi(x),\quad z_q=G^{-1}(q),\qquad X_l\sim\mathcal L(N\mid N\ge l),\quad N\sim N(0,1)
$$
其中最后一项表示把标准正态截断到 $[l,\infty)$ 后的分布。只用组外检验定义
$$
 Q(h)=h+\max_{S}\{t(S):p_j\le h+t(S)\text{ 对每个 }j\in S\},
 \qquad (u,v,d)=(Q(a),Q(2a),Q(3a)).
$$
这里 $t(S)$ 是组外子集质量，空集可选。由同一个集合的可行性得 $0<u<v<d\le\alpha$。写
$$
 z=z_d,\qquad y=z_v,\qquad b=z_u,\qquad 0<z<y<b .
$$

给定 $Z_i=x$，令 $Y,Z$ 为组内另外两个变量。定义三种事件的条件概率
$$
 \begin{aligned}
 H_i^*(x)&=\Pr(\min(|Y|,|Z|)\ge z\mid Z_i=x),\\
 L_i^*(x)&=\Pr(\max(|Y|,|Z|)\ge y,\ \min(|Y|,|Z|)<z\mid Z_i=x),\\
 K_i^*(x)&=H_i^*(x)+L_i^*(x).
 \end{aligned}
$$
分别把三种概率对 $i=1,2,3$ 求和，记作 $H,L,K$，省略星号。这里大写 $H$ 无下标时表示概率之和，$H_i$ 无星号表示份额。记 $\langle f\rangle_l=\mathbb E f(X_l)$。

## 2　只剩三个截断期望

本组的总份额余量满足
$$
 \boxed{\quad
 \frac{3a-\sum_i\mathbb E H_i}{a}
 =\langle K\rangle_b-\langle L\rangle_y-\langle H\rangle_z
 =(\langle K\rangle_b-\langle K\rangle_y)
   +(\langle H\rangle_y-\langle H\rangle_z).
 \quad} \tag{1}
$$
事实上，把 $p_i$ 强制为零。若其他两项的 p 值都不超过 $d$，最大成功质量为 $d$。否则若有一项不超过 $v$，最大成功质量为 $v$。余下情况为 $u$。这是因为一旦指定组内选中哪些项，外部最大可用质量就是相应的 $Q(h)-h$。恢复 $p_i$ 后，若强制质量是 $q$，份额为 $a\mathbf1_{\{p_i\le q\}}/q$。对 $|Z_i|$ 积分，利用同时反号对称性，得到
$$
 \mathbb E H_i/a=\langle H_i^*\rangle_z+
 \langle L_i^*\rangle_y+1-\langle K_i^*\rangle_b .
$$
相加即得 (1)。组外 p 值可以恰好在某个门槛上。

## 3　合并有向边界

设 $f$ 为本组三元密度，$f_{ijk}(x,s,t)$ 表示按下标 $i,j,k$ 分配这三个值。对 $x,q>0$ 及 $t\ge0$ 定义
$$
 C(x,q,t)=\frac1{\phi(x)}
 \sum_{(i,j,k)}\sum_{\epsilon,\delta=\pm1}
    R_{ij}\epsilon f_{ijk}(x,\epsilon q,\delta t)
$$
其中外层和取全部六个排列。则
$$
 \begin{aligned}
 H'(x)&=\int_z^\infty C(x,z,t)\,dt,\\
 K'(x)&=\int_z^y C(x,z,t)\,dt+\int_0^z C(x,y,t)\,dt. \tag{2}
 \end{aligned}
$$
给定 $Z_i=x$ 后，另外两个变量的正态均值以速度 $(R_{ij},R_{ik})$ 平移。沿第 $j$ 个坐标积分其密度的负空间导数，在要求 $|Z_j|\ge q$ 时正好给出正门槛密度减负门槛密度。对于 $K_i^*$，$|Z_k|\ge y$ 时对 $Z_j$ 无限制，$z\le|Z_k|<y$ 时门槛为 $z$，$|Z_k|<z$ 时门槛为 $y$。这给出 (2)。正态导数在有界平移区间有可积包络。

## 4　需要的单调性

若有 $T>l$，有界函数 $f$ 在 $[l,T]$ 严格递增且在 $[T,\infty)$ 都严格大于 $\langle f\rangle_l$，则每个 $v>l$ 都有 $\langle f\rangle_v>\langle f\rangle_l$。因为 $f-\langle f\rangle_l$ 在 $[l,\infty)$ 先负后正，其总积分为零，删去任何非空的初始段后积分为正。若在全半轴严格递增也直接成立。

[819](819-triple-center.md) 处理 $z$ 较小的情形。[820](820-signed-permutations.md) 至 [822](822-triple-tails.md) 在 $z$ 大时只要求有限区间上的导数正号，再直接比较远处的概率。后者避免了对任意大的平移都要求导数为正。
