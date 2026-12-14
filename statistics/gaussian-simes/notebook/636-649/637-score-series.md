# 637　方向分数的高斯正交展开和内部导数

2026-12-14。解析证明草稿，待独立复核。固定 [634](../630-635/634-active-directions.md) 的模型 $(A,c,\mu)$，$A,c>0$，常数 $K$ 见 [636 式 (1)](636-contact-time.md)。下文不要求它达到最小值。

## 1　结论

存在实对称平方可和张量 $T_k$，$k=2,4,\ldots$，使
$$
 \boxed{\quad
 J(x)=\sum_{k\ge2,\ k\ {\rm even}}\langle T_k,x^{\otimes k}\rangle,\qquad
 \|T_k\|_2\le 16K(k+1),\qquad\|x\|<1.
 \quad} \tag{1}
$$
张量范数为全部有序坐标分量的平方和开方。每个半径严格小于 1 的闭球上，此级数及任意固定阶数的导数级数都一致绝对收敛。特别是 $J$ 在开单位球内实解析，其梯度和 Hessian 满足
$$
 \begin{aligned}
 DJ(x)[u]&=\sum_k k\langle T_k,u\otimes x^{\otimes(k-1)}\rangle,\\
 D^2J(x)[u,v]&=\sum_k k(k-1)\langle T_k,u\otimes v\otimes x^{\otimes(k-2)}\rangle .
 \end{aligned} \tag{2}
$$
这里及下文求和只取正偶数。没有在边界逐项求导。

## 2　正态基与尾系数

用生成函数
$$
 e^{az-a^2/2}=\sum_{k\ge0} \psi_k(z)a^k/\sqrt{k!}
$$
定义归一化概率型 Hermite 多项式。对标准正态 $Z$，由两个生成函数的乘积取期望知其正交归一。若两个标准正态联合高斯且相关 $r$，相应的 $k,l$ 阶多项式乘积期望为 $\mathbf1_{\{k=l\}}r^k$。完备性也可直接验证。若 $L^2$ 函数与全部多项式正交，则该函数乘标准正态密度的双边 Laplace 变换为整函数，在 0 处所有导数为零，故恒零。取虚轴后用 Fourier 变换唯一性即可。

令 $z_t=G^{-1}(t)$、$G=2\bar\Phi$。记
$$
 a_k(t)=\mathbb E[\mathbf1_{\{|Z|\ge z_t\}}\psi_k(Z)].
$$
有 $a_0=t$，奇数项为零。对正偶数，由生成函数或分部积分，
$$
 a_k(t)=\frac{2\phi(z_t)}{\sqrt k}\psi_{k-1}(z_t),\qquad
 |a_k(t)|\le\min(\sqrt t,\,3^{k/2}t^{3/4}). \tag{3}
$$
第一条上界来自 Cauchy 不等式。第二条由 Hölder 及 $\mathbb E\psi_k(Z)^4\le9^k$。为核实后者，用同一个 $Z$ 的两个生成函数相乘，把积写为以 $a+b$ 为变量的生成函数乘 $e^{ab}$。比较 $a^k b^k$ 的系数得
$$
 \psi_k(Z)^2=\sum_{j=0}^k\binom{k}{j}\sqrt{\binom{2j}j}\,\psi_{2j}(Z).
$$
取二阶矩，平方和至多 $(\sum_j\binom kj 2^j)^2=9^k$。

对 $\|x\|<1$，记
$$
 W_k(x)=\|x\|^k\psi_k(\langle x,Y\rangle/\|x\|),
$$
$x=0$ 时对正次数置零。按 [634](../630-635/634-active-directions.md) 的额外独立噪声定义 $P_x$。则
$$
 \Pr(P_x\le t\mid Y)-t=\sum_k a_k(t) W_k(x). \tag{4}
$$
对确定 $t$ 可由上述两正态的正交关系展开关于 $\langle x,Y\rangle/\|x\|$ 的条件概率。对固定 $x$，$\mathbb E\sum_k |W_k(x)|\le\sum_k\|x\|^k<\infty$。由 (3) 级数几乎必然对 $t$ 一致绝对收敛。两侧在 $[0,1]$ 上连续，先用可数稠密时刻再用连续性，故能代入依赖 $Y$ 的随机 $t_h$。

## 3　权重在零附近的处理

采用 [636](636-contact-time.md) 的条件测度 $\Lambda_h$，令 $F_{k,h}(Y)=\int a_k(t)\,d\Lambda_h(t)$。对每个 $j\ge0$，在 $2^{-j-1}<t\le2^{-j}$ 上用 (1) 的短区间界及 (3)，得
$$
 \int_{(2^{-j-1},2^{-j}]}|a_k(t)|\,d\Lambda_h(t)
 \le \sqrt2 K\min(1,3^{k/2}2^{-j/4}).
$$
对 $j<4k$ 取第一界，余下用几何级数，得到
$$
 \int|a_k(t)|\,d\Lambda_h(t)
 \le\sqrt2 K\left(4k+\frac{1}{1-2^{-1/4}}\right)
 \le16K(k+1). \tag{5}
$$
这一界对 $h$ 和几乎所有 $Y$ 一致。因而 (4) 乘以权重再积分可以逐项计算，
$$
 J_h(x)=\sum_k\mathbb E[F_{k,h}(Y) W_k(x)] .
$$
若只用 $\mathbb E w_h=O(h^{-1/2})$，则无法由此获得与截断无关的解析半径和导数估计。

## 4　张量与极限

在实对称 Hilbert 张量空间上，映射 $x^{\otimes k}\mapsto W_k(x)$ 线性延拓后是到 $L^2(Y)$ 的等距嵌入。理由是
$\mathbb E W_k(x)W_k(y)=\langle x,y\rangle^k$，而纯幂张成的线性空间稠密，这可对有限坐标用极化公式再取闭包。因此由 (5)，$x\mapsto\mathbb E F_{k,h} W_k(x)$ 是某个范数至多 $16K(k+1)$ 的对称张量 $T_{k,h}$ 作用在 $x^{\otimes k}$ 上。

令 $h$ 沿二进截断趋零。对所有次数取共同弱收敛子列可得 $T_k$。由一致的幂次上界和 [633](../630-635/633-bridge-variation.md) 的一阶公式，极限逐点给出 (1)。不同子列不能得到不同的张量，因为沿每条直线的幂级数系数唯一，再用极化公式。任意固定阶 $l$ 的导数范数至多逐项放大到 $16K(k+1)k^l\|x\|^{k-l}$，对严格内部的闭球可求和，得 (2)。在任一 $x$ 处，将 $x+u$ 的各次幂展开后，$\|x\|+\|u\|<1$ 时仍绝对可和，给出局部 Taylor 展开。

对给定内部 $x$ 和有限多个方向，$J_h$ 的各阶方向导数也收敛到 $J$ 的对应值。这里用张量弱收敛和导数级数尾部的一致上界。单独由 [634](../630-635/634-active-directions.md) 的函数一致收敛不能作这一推断。[下一篇](638-radial-support.md)给出最小元所需的径向限制。
