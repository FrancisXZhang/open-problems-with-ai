# 211　从局部份额的二阶矩限制每一行的相关伙伴数

2026-12-13。解析证明草稿，未独立核查。为改进 [210](210-polynomial-range.md) 中的指数，继续研究 [207](207-minimal-pair.md) 的最少项反例。仍设 $0<\gamma<2/5$，$\alpha\downarrow0$，$w_i\ge\alpha^\gamma$。

## 1　结论

对任何固定的 $1/4\le t\le 2/5$，令
$$
N_i(t)=\#\{j\ne i:r_{ij}\ge t\},\qquad \lambda(t)=\frac{1-t}{1+t}.
$$
则对整列假想反例，一致有
$$
N_i(t)\le \alpha^{-b(t)-o(1)},\qquad b(t)=\tfrac75\lambda(t)-\tfrac35.
\tag{1}
$$
后文只使用 $b(1/4)=6/25$ 和 $b(8/25)=4/33$。这里计数不含自身，可与总项数界 $n\le\alpha^{-\gamma}$ 取小。

## 2　带内的总质量

沿用 207 第 3、4 节的局部规则。固定 $i$，$u=w_i=\alpha^p$，$a=G^{-1}(\alpha)$，$c=(2a)^{-2}$，$b$ 为该行局部首次成功位置 $X$ 的中位数。已知
$$
u\le P_0=G(b)/\alpha\le 2u,\qquad
D_i\le K a^4\alpha^{1-p},\qquad
\mathbb E|X-b|\le K D_i/c,\qquad
\max_{j\ne i} r_{ij}<2/5.
$$
最后一个结论由 207 式 (1) 对固定 $\gamma<2/5$ 得到。对任意 $r_j=r_{ij}\ge1/4$ 的伙伴子集 $J$，令 $V_j=\sigma_j U_j$，其中 $U_j$ 为标准正态边际。置 $h=a^{-3}$，
$$
T_j=\{-4h\le U_j-b\sqrt{\lambda(r_j)}\le-3h\},\qquad
M=\sum_{j\in J}w_j\mathbf1_{T_j}.
$$
则
$$
\mathbb E\min(1,M/u)\le K a^K D_i . \tag{2}
$$
确实，先去掉 $|X-b|>h/2$ 的事件，概率至多 $2K D_i/(ch)$。其余情形，因 $\sigma_j\ge\sqrt{1-0.4^2}$，带内的投影全在 $[X-5h,X-2h]$ 内。若其中有局部成功成员，则 $\Delta\ge1-G(X)/G(X-2h)\ge k a h$。否则增加 $20h$ 后全体带内成员均达到 $X$，可加入原局部集合。$G(X)/\alpha\le 3u$ 且 $G(X+20h)\ge G(X)/2$，用 [176 式 (1)](../142-181/176-band.md) 得 $\Delta\ge k\min(1,M/u)$。相加得到 (2)。

## 3　二阶矩与伙伴数

把 $r_j$ 及 $q_j=\log w_j/\log\alpha$ 的范围分别按长度不超过 $1/\log(1/\alpha)$ 的等分区间切开，只需 $O(\log^2(1/\alpha))$ 个小格。选任一非空小格内且 $r_j\ge t$ 的所有成员作 $J$，记 $N=|J|$，从中选一对参数 $r,q$ 代表该格。写 $s=(1+p)\lambda(r)$。有 $b^2/2=(1+p)\log(1/\alpha)+O(\log a)$，故
$$
w_j=\alpha^{q+o(1)},\qquad P(T_j)=\alpha^{s+o(1)}.
$$
这里及下文等式中的 $o(1)$ 允许两种符号，均与行及非空小格无关。

对 $j\ne k$，给两个方向分别调号使其和 $i$ 的内积为正，记调号后的相互内积为 $\rho'_{jk}$。于是
$$
\operatorname{Cov}(U_j,U_k)
=\frac{\rho'_{jk}-r_jr_k}{\sigma_j\sigma_k}
\le\frac{2/5-1/16}{1-4/25}<\psi=\frac{41}{100}.
$$
若分子为负直接成立。对 $U_j+U_k$ 用单侧高斯尾界，可得
$P(T_j\cap T_k)\le\alpha^{2s/(1+\psi)-o(1)}$。退化成零时交集为空。故
$$
\begin{aligned}
\mathbb E M&=N\alpha^{q+s+o(1)},\\
\mathbb E M^2&\le\alpha^{-o(1)}
(N\alpha^{2q+s}+N^2\alpha^{2q+2s/(1+\psi)}).
\end{aligned}
$$
由柯西不等式
$$
\mathbb E\min(1,M/u)\ge \mathbb E\frac{M}{u+M}
\ge \frac{(\mathbb E M)^2}{u\mathbb E M+\mathbb E M^2}.
$$
将它与 (2) 及 $D_i$ 的上界比较，得到
$$
\min\left\{N\alpha^{s+(q-p)_+},\
\alpha^{2s\psi/(1+\psi)}\right\}
\le\alpha^{1-p-o(1)}. \tag{3}
$$
由于 $s\le(7/5)(3/5)$，第二项的指数至多 $(21/25)(82/141)<3/5\le 1-p$。因此第二项严格大于右侧，第一项必须受控。于是
$$
N\le\alpha^{1-\max(p,q)-s-o(1)}
\le\alpha^{3/5-(7/5)\lambda(t)-o(1)} .
$$
对小格求和，吸收对数因子，得到 (1)。本篇只用到残差之间的相关上界，没有要求它们独立。
