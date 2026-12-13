# 191　只需部分检验有合适的邻近方向，其余允许完全正交

2026-12-13。严格不等式的局部证明草稿，待独立核验。与 [187](187-uniform-subspace.md) 比较，这里去掉每项在指定子空间内投影长度的正下界，代价是限制检验数或相关系数的分组。与 [144 第 3 节](../142-181/144-compatible-sets.md) 相比，这里允许任意总秩，但两组参考方向须较接近。一般问题仍未解决。

## 1　小水平的充分条件

沿用 188、190 的记号。固定
$$
0<\lambda<1/3,\qquad 0<\gamma<1-3\lambda,\qquad
\eta,\beta,\nu>0,\qquad C_0<\infty .
$$
假设有总权重至少为 $\nu$ 的下标集 $I$，对每个 $i\in I$ 可以选单位向量 $e_i\perp u_i$ 满足
$$
w\{j:|\langle u_j,u_i+\sqrt\lambda e_i\rangle|\ge1+\eta\}\ge\beta . \tag{1}
$$
若另有
$$
\log(1+\log(1+\log m))\le C_0\alpha^{-\gamma}, \tag{2}
$$
则充分小的 $\alpha$ 下 $F<\alpha$，只依赖上述固定参数。还可用 190 第 1 节的另一种 $S$ 满足 $S\le C_0\alpha^{-\gamma}$ 来代替 (2)。对 $I$ 以外的项没有方向限制。

**证明。** 对 $i\in I$ 用 [176](../142-181/176-band.md) 的记号，取 $c_i=a^{-4}$。调号后 $r_j=\langle u_i,u_j\rangle\ge0$，$d_j=\langle u_j,e_i\rangle$。对 (1) 中的组 $K_i$，有
$$
r_j+\sqrt\lambda d_j\ge1+\eta,\qquad
r_j\ge1-\sqrt\lambda,\qquad
\sigma_j\ge d_j\ge\eta/\sqrt\lambda,\qquad
\frac{1-r_j}{1+r_j}<\lambda ,
$$
最后一步用 $1-r_j<\sqrt\lambda\sqrt{1-r_j^2}$。记 $x_0=G^{-1}(\alpha\beta/2)\le a+\log(2/\beta)/a$。当 $x\ge a^2$，对 $K_i$ 中每项用一维正态尾界，再按质量用 Markov 不等式，与 [186 第 2 节](186-two-direction.md) 相同得到
$$
P(X_i>x)\le2\exp(-(1-\sqrt\lambda)^2 x^2/8),\qquad E C_i\le C\alpha a^8.
$$
这里用了 176 式 (5) 并取截断点 $a^2$，若所有项都在局部规则中也可用 176 式 (4)。由于 $L_*=T(\alpha^{-1/6})\ge\alpha^{-1/3}/2$ 而 $T(a^2)=O(a^4)$，190 中的 $P(T(X_i)>L_*/4)\le P(X_i>a^2)$ 比 $\alpha$ 小任意固定幂次。

若中位数 $b_i\le x_0+1/a$，在 176 式 (3) 只算 $K_i$，用 $b_i^2\le a^2+O_\beta(1)$ 得
$$
D_i\ge k a^{-14}\exp(-\lambda a^2/2). \tag{3}
$$
若 $b_i>x_0+1/a$，固定沿 $e_i$ 的残差在 $[\sqrt\lambda a,\sqrt\lambda a+1/a]$。此时 $x=x_0$ 时各 $j\in K_i$ 的条件均值至少为 $(1+\eta)a$，条件方差至多 1。故给定该残差时，充分大的 $a$ 下以至少一半概率有过半组质量达标，连同 $i$ 即成功。积分得
$P(X_i\le x_0)\ge k a^{-1}\exp(-\lambda a^2/2)$。176 式 (2) 给出 $D_i\ge k a^{-5}P(X_i\le x_0)$，故仍有 (3)。

在 (2) 下，[190](190-retain-margin.md) 的 $S=O(\alpha^{-\gamma})$。由于 $(1-\gamma)/3>\lambda$ 且 $\alpha\le\exp(-a^2/2)$，误差 $(\alpha S)^{1/3}+\alpha a^8$ 为 (3) 右侧的小量。对 $I$ 加权后有至少 $\nu$ 的因子，故 190 式 (1) 给出严格结论。

## 2　固定两条方向的解释

固定两条不同的无向直线，锐角为 $\theta<\pi/3$。选择
$$
\tan^2(\theta/2)<\lambda<1/3 .
$$
取定向后内积为正。在第一条直线上取 $u_i$，取 $e_i$ 朝第二条直线的正交分量，则第二条的单位向量与 $u_i+\sqrt\lambda e_i$ 的内积为
$\cos\theta+\sqrt\lambda\sin\theta>1$。
由连续性，两条线各自取一个充分小的固定邻域，允许直线在任意维正交补内扰动。第一邻域的任一 $u_i$ 用第二条中心方向的正交分量归一化选择 $e_i$。当两个邻域的权重各有固定正下界时，(1) 成立。其余权重可以在任意位置。在第 1 节的增长条件下即有严格结论。

## 3　全水平推论

固定 $d\ge2,\ 0<\gamma<1$ 和 $0<C_0<\infty$。采用 [187 第 1 节](187-uniform-subspace.md) 的 $L$ 子空间、$h_i,v_i,\omega,\Delta$，此处若 $h_i=0$，则可为该项任取 $L$ 内单位向量作为 $v_i$。存在只依赖 $d,\gamma,C_0$ 的 $\delta_0>0$，使对每个 $0<\alpha<1$ 都有
$$
\boxed{\quad \omega+\Delta\le\delta_0\quad\text{且 (2) 成立}
\quad\Longrightarrow\quad F(\alpha)<\alpha .\quad} \tag{4}
$$
也可在 (2) 不成立时，改用第 1 节按相关分组的条件。这里对 $\alpha$ 处于任意固定的非零下界之上时，单由 187 第 3、4 节的证明可知，无需 (2)，允许的 $\delta_0$ 可能依赖所选下界。

反设有 $\omega+\Delta\to0$ 的反例序列。若 $\alpha$ 子列趋于 1 或内部极限，[187 第 3、4 节](187-uniform-subspace.md) 的证明没有用 $\min h_i>0$，仍排除这些情形。否则 $\alpha\to0$。取 $\lambda=(1-\gamma)/6$，再取 $L$ 内两条无向直线，固定夹角 $0<\theta<2\arctan\sqrt\lambda$。两个中心各自任意固定小邻域的权重均有严格正下界。确实，无向距离半径为 $r$ 的邻域至少包含所有满足 $s_i<r/2$ 且 $v_i$ 距中心小于 $r/2$ 的项，用 $\omega$ 及 $\Delta$ 估计质量下界即可。于是第 2 节与第 1 节给出矛盾。这里 $L$ 随模型变化时，只需保持两个中心夹角固定。

式 (4) 对每个检验水平分别使用 (2)。未得到任意 $m$ 下同一扰动门槛适用于所有水平的无条件结论，187 的全水平结果仍有独立作用。
