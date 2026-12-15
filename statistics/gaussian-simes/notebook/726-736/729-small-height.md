# 729　总高度趋于零时的二元积分公式

2026-12-15。解析证明草稿待独立复核。沿用 [621](../615-629/621-bridge-compactness.md) 的闭单位球测度 $\mu$ 和 [622](../615-629/622-critical-minimum.md) 的 $Q_\mu(A,c)=\Psi(A,c;\nu_\mu)$。本篇固定 $c>0$，各估计的常数也可以在 $c$ 的任意紧正区间内统一。$A$ 是辅助模型的总高度，与原等权 Simes 的显著性水平不同。

## 1　积分和结论

从 $\mu$ 独立抽 $X,Y$，记 $r=|\langle X,Y\rangle|$。用 [727](727-projection-sign.md) 的二元双侧高斯分布函数 $C_r$。对 $v,w>0$、$t=v+w<1$ 定义
$$
 \begin{aligned}
 \Delta_r(v,w)&=C_r(v,t)+C_r(w,t)-C_r(t,t),\\
 \lambda(v)&=(2\pi)^{-1/2}v^{-3/2},\qquad
 D_c(y)=f_c(y)/f_c(1)=y^{-3/2}e^{(c^2/2)(1-1/y)},\\
 J_{c,h}(r)&=\int_{\min(v,w)>h,\ v+w<1}
       \Delta_r(v,w)\lambda(v)\lambda(w)D_c(1-v-w)\,dv\,dw .
 \end{aligned} \tag{1}
$$
由两项比较和保留单项，
$0\le\Delta_r(v,w)\le\min(v,w)$，且 $\Delta_0=\Delta_1=0$。在 $0<r<1$ 时严格为正。另由两个单项事件的并，$\Delta_r(v,w)\le C_r(v,w)$。

**结论。** 对 $0<A\le1,\ 0<h<1/4$，记
$$
 E(A,h)=A/\sqrt h + A(1+\log(1/h))+A^2/h,\quad
 W=\frac{Q_\mu(A,c)-1}{A^2}-\tfrac12\mathbb E J_{c,h}(r).
$$
有与 $\mu$ 无关的常数 $C$ 使
$$
 \boxed{\quad
 -C\big[E(A,h)+\sqrt h(1+\log(1/h))^2\big]
 \le W\le C\big[E(A,h)+\sqrt h/A\big].
 \quad} \tag{2}
$$
还可把上界的 $\sqrt h/A$ 换成
$$
 U_h=\mathbb E\!\left[\mathbf1_{\{r<1\}}
 \int_{\min(v,w)\le h,\ 0<v,w<1}
 C_r(v,w)\lambda(v)\lambda(w)\,dv\,dw\right] . \tag{3}
$$
特别地，任意固定 $\mu$ 都有
$$
 \liminf_{A\downarrow0}\frac{Q_\mu(A,c)-1}{A^2}
 \ge \tfrac12\mathbb E J_{c,0}(r).
$$
若 $U_h\to0$，则极限存在并取等。在 [下一篇](730-near-parallel.md) 会证明无需这一附加条件，允许极限为 $+\infty$。

## 2　有限表的质量密度

先从 $\mu$ 独立抽 $n$ 次，每个抽次分配高度 $A/n$，像 [625 第 1 节](../615-629/625-endpoint-exclusion.md) 那样使用各自的独立噪声，合并绝对相关为 1 的抽次。给定抽到的向量，剩下各组高度为 $a_i$、相关绝对值为 $r_{ij}<1$。从 [616](../615-629/616-critical-test.md) 的概率密度 $P_{a,c}$ 抽质量 $v_i$。令 $H=A+c,\ T=\sum_i v_i$，$F$ 为给定质量和方向的拒绝概率。因 $\mathbb E_P T=A/H$，有限表的比值减 1 为
$$
 (H/c)\mathbb E_P(T-F).
$$
用 [615 式 (3)](../615-629/615-critical-density.md) 合并其余项，任意一至四个不同下标组成的集合 $I$ 在 $(H/c)P_{a,c}$ 下的边际密度为
$$
 \frac Hc\frac{f_{H-\sum_{i\in I} a_i}(1-\sum_{i\in I} v_i)}{f_H(1)}
 \prod_{i\in I} a_i\lambda(v_i)e^{-a_i^2/(2v_i)}
 \le C\prod_{i\in I} a_i\lambda(v_i). \tag{4}
$$
这里 $c\le H-\sum_{i\in I} a_i\le c+1$。下文每个期望估计都可含前因子 $H/c$。

## 3　保留两项质量都超过截断值的对

暂把质量降序排列，缺项按零。比较 $T-F$ 与
$$
 S_h=\sum_{i<j:\,v_i,v_j>h}\Delta_{r_{ij}}(v_i,v_j).
$$
在 $v_2>h$ 时，先只取最大两项，余量 $s=\sum_{j\ge3}v_j$。加入余项后拒绝概率不会下降。若单独用前两项没有拒绝，而新增成功集合与前两项相交，则至少有一个保留项的 p 值位于长度 $s$ 的门槛扩张区间中。两个单项门槛和双项门槛一共至多四个这样的区间。若成功集合只用余项，则由 [607 第 2 节](../607-614/607-two-retained.md) 的分配积分，概率至多 $\sum_{j\ge3}v_j(1+\log(s/v_j))$，空和取零。令 $y=v_2$，用 $\log(s/y)\le s/y$ 得
$$
 |T-F-\Delta_{r_{12}}(v_1,v_2)|
 \le C\sum_{j\ge3}v_j(1+\log(y/v_j))+s^2/y.
$$
把 $s^2/y$ 中的同项平方用 $v_j$ 控制。于是第一种误差可按所有不同标签的有序三元组或四元组求和来界。对三元组，质量记作 $x,y,z$，只计 $x\ge y>h,\ z\le y$，贡献为常数乘 $z(1+\log(y/z))$。对四元组要求 $x\ge y>h,\ z_1,z_2\le y$，贡献为 $z_1z_2/y$。这是因为其中包括 $x,y$ 恰为最大两项的那些组。

第二种误差是 $S_h$ 中其余的对，合计至多 $\sum_{j\ge3:\,v_j>h}(j-1)v_j$。当 $v_j>h$ 时，前面任意两个标签也都超过 $h$，可与它构成上述三元组。由 $j-1\le2\binom{j-1}2$，故此误差只需三元组。

用 (4)，三元组的质量积分至多为常数乘
$$
 \int_h^1 y^{-3/2}\left(\int_y^1 x^{-3/2}dx\right)
 \left(\int_0^y z^{-1/2}(1+\log(y/z))dz\right)dy
 \le C/\sqrt h .
$$
四元组将最后一个括号换成 $y^{-1}(\int_0^y z^{-1/2}dz)^2=4$，得 $C/h$。不同标签的高度乘积之和至多为相应的 $A$ 次幂。因此
$$
 (H/c)\mathbb E_P[\mathbf1_{\{v_2>h\}}|T-F-S_h|]
 \le C(A^3/\sqrt h+A^4/h). \tag{5}
$$

## 4　第二大质量没有超过截断值

若 $v_2\le h$，则 $S_h=0$。由 [608 式 (1)](../607-614/608-secondary-mass.md)，
$$
 (F-T)_+\le C\sum_{i\ne j}v_i v_j(1+\log(1/v_i))^2\mathbf1_{\{v_i\le h\}},
$$
因为对非最大项有 $v_i\le T/2$。用 (4) 得期望至多 $C A^2\sqrt h(1+\log(1/h))^2$。

另一侧由保留最大项得 $T-F\le\sum_{v_i\le h}v_i$，期望至多 $C A\sqrt h$。另由所有单项事件的并得到
$$
 T-F\le\sum_{i<j} C_{r_{ij}}(v_i,v_j)\mathbf1_{\{\min(v_i,v_j)\le h\}} ,
$$
这里每对都至少有一个质量不超过 $h$。后者用 (4) 并对抽次取期望即得到 (3) 的界。

## 5　取出二元系数

对 $I=\{i,j\}$，在 (4) 中乘积外面的因子与 $D_c(1-v_i-v_j)$ 相差 $O(A)$，因为 $f_b(y)$ 及其参数导数在 $c\le b\le c+1,0<y\le1$ 一致有界。两个指数的乘积与 1 相差至多 $C A^2(1/v_i+1/v_j)$。用 $\Delta_r\le\min(v,w)$，在 $h<v\le w<1$ 先积 $w$ 再积 $v$，得
$$
 \left|\frac Hc\mathbb E_P S_h-
 \sum_{i<j}a_i a_j J_{c,h}(r_{ij})\right|
 \le C A^2\big[A(1+\log(1/h))+A^2/h\big].
$$
这里已恢复原标签次序。把 $a_i a_j$ 展开成抽次对，因为 $J_{c,h}(1)=0$，再对抽次平均得到
$\frac12 A^2(1-1/n)\mathbb E J_{c,h}(r)$。对 (3) 用相同的展开，已合并的对不计入。

令 $n\to\infty$，条件独立抽样的经验分布弱收敛，[622 第 1 节](../615-629/622-critical-minimum.md) 给出比值收敛。合用 (5) 和第 4 节、除以 $A^2$ 即得 (2)。先固定 $h$ 令 $A\downarrow0$，再令 $h\downarrow0$，由非负积分的单调收敛即得所述下极限和有条件的等式。
