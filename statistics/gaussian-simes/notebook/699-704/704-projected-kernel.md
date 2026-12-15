# 704　混合模型中与球面方向正交的平移

2026-12-15。条件定理，解析证明草稿待独立复核。解除 [701](701-mean-shift.md) 至 [703](703-null-directions.md) 的无球面质量假设。仍固定 [650](../650-652/650-one-point-increment.md) 的最小元。令 $\mu_{\rm in}$ 为开球内的限制测度，不作归一化。记 $E$ 为全部单位支撑方向张成的闭子空间，$P$ 为到 $E^\perp$ 的正交投影。对任意内部范数支撑点 $x_i$，有
$$
 \boxed{\qquad
 [C(x_i,x_j)]_{i,j}\succeq0,\qquad
 \int P w\, C(x_i,w)\,d\mu_{\rm in}(w)=0.
 \qquad} \tag{1}
$$
$C(x,w)=\mathbb E B_\xi(U_x,U_w)$ 用的是包含球面部分在内的完整原表 $\xi=A\nu_\mu$。如果没有内点，则本陈述为空。

## 1　哪些项随平移变化

取单位向量 $a\in E^\perp$。公共正态沿 $a$ 平移时，每个单位支撑方向的投影保持不变，对 $\mu$ 几乎处处同时成立可由 Fubini 得到。故
$$
 \xi(Y+h a)-\xi(Y)
   =A\int_{\|w\|<1}\big(R_w(Y+h a)-R_w(Y)\big)\,d\mu(w).
$$
对右边使用 [688](../676-689/688-uniform-interior-gap.md) 的统一间隔和 [701](701-mean-shift.md) 的均方结论。相应 $M_a,M_{a,b}$ 的积分都只取内部部分。仍有 $|M_{a,b}|\le b\xi$ 和 $|\xi|_1<\infty$ 几乎必然。可能有 $\mathbb E|\xi|_{1/2}^2=\infty$，无需对整份原表假设该矩有限。

[702](702-score-gradient.md) 按原证明成立。具体地，对 $(1+bh)\xi(Y)$ 处线性泛函的极限只需要逐样本连续性及 [699 式 (2)](699-positive-derivative.md) 中与负矩大小无关的算子界。对两基点之差使用 [700 式 (3)](700-gradient-control.md) 时，相关范数中的球面部分已由上式消去。故对任一 $0<\|x\|<1$，
$$
 DJ(x)[a]=-A\int\langle a,w\rangle C(x,w)\,d\mu_{\rm in}(w).
$$
在内部支撑点导数为零，给出 (1) 第二式。若 $E^\perp=\{0\}$，此式自然成立。

## 2　只共享内部部分的噪声

在 [703 第 1 节](703-null-directions.md) 中将 $f$ 在球面上置零。此时 $\eta_s-\nu$ 也完全消去了球面部分。用第 1 节相同的均方控制，只需对内部方向取小球即可得到 (1) 第一式。若内部测度恰有 $n$ 个原子，按 [703 第 2 节](703-null-directions.md)，矩阵的秩至多为
$$
 n-\dim\operatorname{span}\{P x_1,\ldots,P x_n\}.
$$
特别地，当投影后的向量线性无关时，所有内部配对都为零。球面方向本身不在这个矩阵的行列中，证明没有计算沿着改变其投影的平移所产生的导数。
