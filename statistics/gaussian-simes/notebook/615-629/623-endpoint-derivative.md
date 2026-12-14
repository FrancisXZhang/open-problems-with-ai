# 623　有限组在零端点的精确右导数

2026-12-14。解析证明草稿，待独立复核。取 $d\ge1$ 个联合标准高斯检验，$p_i=G(|Z_i|)$，$G=2\bar\Phi$。合并所有完全相同的双侧 p 值，以下 $i\ne j$ 时 $|\rho_{ij}|<1$。不要求相关阵 $R$ 非奇异。各组参数 $a_i>0$，$A=\sum_i a_i$。使用 [615](615-critical-density.md) 的平均比值 $\mathcal B_R(a,c)$，$y=v_0$ 是空余质量。

## 1　一个导数和一个不同的平均

对 $c>0$，定义
$$
 \Xi_R(a,c)=\mathbb E_{P_{a,c}} B_R(v),
 \qquad B_R(v)=\frac{1-F_R(v)}{y},\quad
 P_{a,c}=\frac{c}{(A+c)y}K_{a,c}.
$$
这里按 [616](616-critical-test.md) 的**第二种密度**取期望，且被积函数仍是除过 $y$ 的比值。由该篇式 (5)，对 $c>0$ 有
$$
 \boxed{\quad
 \partial_c\mathcal B_R(a,c)=(A+c)\big(\mathcal B_R(a,c)-\Xi_R(a,c)\big).
 \quad} \tag{1}
$$
事实上 $\partial_c K=(A+c-c/y)K$，在任意正 $c$ 的紧邻域中 $y\downarrow0$ 处有指数衰减。结合 $B_R\le d$ 可在积分下求导。

## 2　中心投影

固定 $i$，对其余 $j$ 置
$$
 Z^{(i)}_j=Z_j-\rho_{ji} Z_i,\qquad \sigma_{ij}=\sqrt{1-\rho_{ij}^2}.
$$
残差与 $Z_i$ 独立。记 $\mathcal B^{(i)}(a_{-i},b)$ 为使用其余参数和空余参数 $b$ 的平均比值，检验用 $G(|Z^{(i)}_j|)$，保留实际标准差 $\sigma_{ij}$。空表的比值为 1。若 $b>0$，这些期望有限，因为去掉接受指示量后的期望为 $(A-a_i+b)/b$。

则
$$
 \boxed{\quad
 \lim_{c\downarrow0}\Xi_R(a,c)
 =\lambda_R(a):=\sum_{i=1}^d \frac{a_i}{A}\mathcal B^{(i)}(a_{-i},a_i),
 \qquad
 \partial_{c+}\mathcal B_R(a,0)=A\big(\mathcal B_R(a,0)-\lambda_R(a)\big).
 \quad} \tag{2}
$$

证明。固定单纯形内一点 $u$，$u_i>0$、$\sum_i u_i=1$。令 $v=(1-y)u$。接受必须有至少一个 $p_i>1-y$。在这一事件上，第 $i$ 项无法参加任何成功集，所以只需看其余项是否接受。每个此类事件概率为 $y$，两项交集为 $O_R(y^2)$，因为两坐标正态密度有界且 $G^{-1}(1-y)=O(y)$。给定 $p_i>1-y$ 后，$Z_i$ 趋于零，残差仍按原来的分布，可以将条件变量和残差独立耦合。其余任一残差的方差都为正，击中有限个门槛的概率为零。因此
$$
 \lim_{y\downarrow0} B_R((1-y)u)=
 \sum_i\Pr\{\text{用残差 }Z^{(i)}\text{ 和质量 }u_{-i}\text{ 时接受}\}. \tag{3}
$$

在 $P_{a,c}$ 下 $y$ 的密度是 $f_c(y)f_A(1-y)/f_{A+c}(1)$，故 $c\downarrow0$ 时 $y$ 依概率趋于零。给定 $y$，$u$ 在 $\sum_i u_i=1$ 上有密度
$$
 \frac{\prod_i f_{a_i/\sqrt{1-y}}(u_i)}{f_{A/\sqrt{1-y}}(1)}
 \ \longrightarrow\ P_a^\circ(u)=\frac{\prod_i f_{a_i}(u_i)}{f_A(1)}
$$
相对于前 $d-1$ 个坐标，$d=1$ 时直接取 $u_1=1$。这由缩放和 [615 式 (3)](615-critical-density.md) 得到。各密度积分为 1，点态收敛推出全变差收敛，只需对两密度的最小值用支配收敛。由 $B_R\le d$，可在 (3) 中用 $P_a^\circ$ 积分取极限。把第 $i$ 项作为余量有
$$
 P_a^\circ(u)=\frac{a_i}{A u_i} K_{a_{-i},a_i}(u_{-i}) .
$$
这给出 $\Xi_R$ 的极限。由 (1)、零端点连续性和中值定理得右导数。

## 3　排除有限组的零端点极小值

将残差各除以 $\sigma_{ij}$，双侧 p 值逐个变小或不变，接受概率只能降低。标准化后由 [622](622-critical-minimum.md)，当 $d>1$ 时
$$
 \mathcal B^{(i)}(a_{-i},a_i)\ge b(A-a_i,a_i)\ge b(A).
$$
若存在 $0<|\rho_{ij}|<1$，第一步与标准化表的比较严格。取 $v_j$ 趋于 $1/2$，其余质量趋于零。极限差等于只保留 $j$ 时接受概率之差，严格为正。其余任一残差 p 值为零或恰好击中门槛的概率为零，故差在一个内部开集上仍为正，而核在那里严格为正。

因此若 $\mathcal B_R(a,0)=b(A)<1$，各方向不可能两两正交，至少一项严格，$\lambda_R(a)>b(A)$。式 (2) 给出负右导数，与最小值矛盾。对任意固定有限组，还有一个不要求达到最小值的推论。假如删除任一方向后的所有标准化残差表都对任意权重满足 Simes，则 $\lambda_R(a)\ge1$，故 $\mathcal B_R(a,0)<1$ 时右导数严格为负。

本篇在 (3) 中使用的交集误差与 $d,R$ 有关。不能将该估计直接用于项数增长和相关逼近 $\pm1$ 的情形。[下一篇](624-bridge-comparison.md)准备任意极限测度的比较工具。
