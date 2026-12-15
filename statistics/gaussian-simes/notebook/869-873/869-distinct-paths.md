# 869　路径不能重复经过同一个标号

2026-12-15。解析证明草稿，待独立复核。[862](../862-868/862-tilted-threshold.md) 用几何级数估计路径，水平接近 1 时会有损失。本篇保留不重复的限制，也对互补的门槛作一次递推。

## 1　所有子表适用的估计

全表质量 $t_i>0$，总和为 $\alpha<1$，置
$$
 \delta=1-\alpha,\qquad
 d=\left(\delta^2+\sum_i t_i^2\right)^{1/2}\in(0,1].
$$
对任意子表 $J$，令 $\mathcal L(J)$ 为所有有序、无重复标号的路径的质量乘积之和，含空路径的 1。则
$$
 \boxed{\quad
 \mathcal L(J)=\int_0^\infty e^{-u}\prod_{i\in J}(1+ut_i)\,du
 \le 16/d .
 \quad} \tag{1}
$$
展开乘积，$u^l$ 的积分权重 $l!$ 正好对应所有排列。可将 $J$ 放大到全表。由 $\log(1+x)\le x-x^2/(2(1+x))$ 对 $x\ge0$ 成立及 $t_i\le d$，被积函数的对数至多为
$$
 -\delta u-\frac{u^2\sum_i t_i^2}{2(1+ud)} .
$$
当 $u\ge1/d$，若 $\delta\ge d/2$，只用第一项就最多为 $-du/2$。否则 $\sum_i t_i^2\ge3d^2/4$，第二项最多为 $-3du/16$。因此在这段用 $e^{-du/8}$，之前用 1，合计至多 $9/d$。

对 [842](../837-846/842-weighted-pair.md) 的无条件随机映射，按该篇第 1 节的路径证明，将 $\mathcal L$ 的估计改用 (1)，得到对任意不同终点集 $A$，
$$
 \mathbb E\prod_{i\in A}T_i\le(16/d)^{|A|}\prod_{i\in A}t_i . \tag{2}
$$
右边的 $d$ 始终按原始全表计算。

## 2　门槛差乘上未用质量

如 [862](../862-868/862-tilted-threshold.md)，只在子表 $J$ 上用独立标准正态 $X_i$，质量和 $\gamma$。写 $Q_b^J$ 为有偏移 $b$ 的最大可选质量加上偏移，空集可选。设 $0<a\le p\le1-\gamma$，
$$
 \Delta_J=Q_p^J-Q_{p-a}^J,\qquad
 V=\sum_{i\in J} c_i X_i,\quad \sum_{i\in J}c_i^2\le\epsilon^2,\quad\epsilon>0 .
$$
对 $p\le b\le1-\gamma$，记 $\eta=1-\gamma-b$。则
$$
 \boxed{\quad
 \mathbb E\left[\Delta_J(1-Q_b^J)e^{L V^2}\right]
 \le \frac{512}{d^2}a\eta,\qquad L=\frac{d}{4096\epsilon^2}.
 \quad} \tag{3}
$$
特别是当 $p=b$ 为星形模型一条边的两项质量之和、其余全在 $J$ 时，$\eta=\delta$。

先在 862 第 2 节的指数平移下工作，期望记作 $\mathbb E_\lambda$。对任意 $K\subseteq J$，按 862 式 (2) 展开 $\Delta_K$。每个有 $q$ 个标记位置的路径有 $q+1$ 段普通路径。标记位置的总乘积已经由前缀估计给出 $2^q/q!$ 及指数上界。放宽段与段之间的不交限制，但每段内部仍不允许重复。按 (1)，这 $q+1$ 段的总和至多 $(16/d)^{q+1}$。因此
$$
 \mathbb E_\lambda\Delta_K
 \le (16a/d)\exp(2\lambda^2\epsilon^2+256\lambda^2\epsilon^2/d). \tag{4}
$$

接着写 $1-Q_b^J=\eta+\sum_{i\in J} t_i\mathbf1_{\{i\text{ 未入选}\}}$。若 $i$ 在偏移 $b$ 时未入选，它在 $p,p-a$ 两个偏移时也都未入选。因此该事件上 $\Delta_J=\Delta_{J\setminus\{i\}}$。给定其他位置，未入选的概率为
$$
 1-F_i(Q_{b+t_i}^{J\setminus\{i\}})
 \le 1-Q_{b+t_i}^{J\setminus\{i\}} .
$$
这里 $F_i$ 是平移后双侧 p 值的分布函数，$F_i(x)\ge x$，因为正态均值离开零时落入任一中心区间的概率不增。令
$$
 D(J,b)=\mathbb E_\lambda[\Delta_J(1-Q_b^J)] .
$$
得到
$$
 D(J,b)\le\eta\,\mathbb E_\lambda\Delta_J+
                  \sum_{i\in J} t_i D(J\setminus\{i\},b+t_i).
$$
注意此次删除只增加外层的 $b$，内层的 $p,p-a$ 保持不变，且 $\eta$ 不变。展开、用 (4) 及 (1)，再还原指数平移得到
$$
 \mathbb E[\Delta_J(1-Q_b^J)e^{\lambda V}]
 \le (16/d)^2 a\eta\,\exp(512\lambda^2\epsilon^2/d).
$$
以 $\lambda=\sqrt{2L}N$ 对独立标准正态 $N$ 取平均。因 $\mathbb E e^{N^2/4}=\sqrt2<2$，即得 (3)。
