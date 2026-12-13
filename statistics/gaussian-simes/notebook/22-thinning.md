# 22　用随机抽取将加权越线量与窄带质量比较

2026-12-13。解析引理，供 [23](23-positive.md) 使用。以下所有高斯向量允许奇异，全部估计与向量个数及维数无关。

## 1　一个可单独检验的命题

设 $W$ 是有限维标准高斯向量，$L_j(W)$ 是有限多个线性函数，每个系数向量的范数不超过 1。给定任意有限的非负权 $a_j$，**不要求总和有界**。令 $b\to\infty$，$t_j$ 为实数，$\xi,\zeta>0$ 为固定常数，假设 $t_j\ge \xi b$。定义
$$
B=E\min\!\left(1,\sum_j a_j \mathbf1_{\{t_j\le L_j<t_j+1/b\}}\right),\qquad
H=E\min\!\left(1,\sum_j a_j \mathbf1_{\{L_j\ge t_j+\zeta b\}}\right).
$$
则存在 $C,\lambda>0$（仅依赖 $\xi,\zeta$），使得对所有充分大的 $b$，
$$
B\le b^{-2}\quad\Longrightarrow\quad H\le C b e^{-\lambda b^2} B. \tag{1}
$$
小带质量的条件很重要。若有极多线性函数同时参与，低门槛的并集可能几乎充满空间。

## 2　随机子集的并集方差

令 $s\in[0,1]$，按概率 $1-\exp(-s a_j)$ 相互独立地选取各 $j$，与 $W$ 独立。对固定的抽取结果 $I$，记
$$
U(I)=P_W(\exists j\in I:L_j\ge t_j),\quad
U_h(I)=P_W(\exists j\in I:L_j\ge t_j+h),\qquad \mu_s=E_I U .
$$
特别地 $\mu_s=E_W[1-\exp(-s\sum_j a_j\mathbf1_{\{L_j\ge t_j\}})]$，关于 $s$ 连续，$\mu_0=0$。对宽 $1/b$ 的带和高门槛有相同公式。对任意 $s\le1$，
$$
E_I(U-U_{1/b})\le B,\qquad
E_I U_{\zeta b}\big|_{s=1}\ge (1-e^{-1})H. \tag{2}
$$
第一个不等式因低门槛并集减去较高门槛并集包含于被抽到的各带之并，且 $1-e^{-sx}\le\min(1,x)$。第二个使用 $1-e^{-x}\ge(1-e^{-1})\min(1,x)$。

写 $\epsilon=\exp(-\xi^2 b^2/2)$。每个低门槛事件的概率至多 $\epsilon$。删除 $j$ 造成的损失 $\Delta_j=U(I)-U(I\setminus\{j\})$ 非负且至多 $\epsilon$。这些损失合计至多为 $U(I)$，因为只有单独覆盖的点会被删除。故
$$
\operatorname{Var}_I U\le\sum_j E_I\Delta_j^2\le\epsilon\mu_s . \tag{3}
$$
第一步可用 Efron–Stein 不等式，也可直接验证。按顺序揭示独立指示量，记相应条件期望算子为 $E_j$，$E_0$ 为无条件期望。第 $j$ 个鞅差 $(E_j-E_{j-1})U$ 等于 $(E_j-E_{j-1})\Delta_j$，因为删去 $j$ 的函数不依赖第 $j$ 个指示量。其二阶矩至多 $E\Delta_j^2$，再用鞅差正交即可。

## 3　对每次抽取应用高斯等周不等式

使用 [高斯等周不等式的扩张形式，定理 4](https://www.math.toronto.edu/undergrad/projects-undergrad/Project05.pdf#page=17)。对于标准高斯测度 $\gamma$，可测集 $A$ 的开 $h$ 邻域满足 $\gamma(A^h)\ge\Phi(\Phi^{-1}(\gamma(A))+h)$。本文只对 Borel 集应用。低门槛并集的补集在扩张 $h$ 后仍在高门槛并集的补集中，因每个 $L_j$ 至多 1-Lipschitz。因此当 $0<U\le1/2$，记 $v=\Phi^{-1}(1-U)\ge0$，有
$$
U_h\le\overline\Phi(v+h)\le U\exp[-h^2/2],
\qquad U_{1/b}\le U\exp[-\sqrt{2/\pi}/b].
$$
这两个界分别使用正态风险率 $\mathcal R(x)\ge x$ 和 $\mathcal R(x)\ge\mathcal R(0)$。$U=0$ 时两式的结论仍成立。

若 $\mu_s\le1/4$，由 (3) 和 Chebyshev 不等式，
$$
P_I(U>1/2)\le16\epsilon\mu_s.
$$
故由 (2)，当 $b$ 充分大时
$$
B\ge(1-e^{-\sqrt{2/\pi}/b})(1-16\epsilon)\mu_s\ge C_0\mu_s/b
$$
其中 $C_0>0$ 是绝对常数。由于 $B\le b^{-2}$，不可能存在 $s$ 使 $\mu_s=1/4$。由连续性 $\mu_1<1/4$，且 $\mu_1\le b B/C_0$。最后在 $s=1$ 使用高门槛界，
$$
(1-e^{-1})H\le E_I U_{\zeta b}
\le (e^{-\zeta^2 b^2/2}+16\epsilon)\mu_1.
$$
这就证明了 (1)。特别地，右端的误差随 $B$ 一同消失。直接把抽取后并集太大的小概率用一个与 $B$ 无关的常数界住，不能推出这一结论。
