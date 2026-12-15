# 707　靠近子空间的方向几乎不会移到切点右边

2026-12-15。解析证明草稿待独立复核。采用 [705](705-close-cut.md)、[706](706-partial-scaling.md) 的输入与输出。写 $L=\log d$，$\Delta=\theta c_1/(8d\sqrt L)$。固定 $R_0,K\ge1$ 和 $k\ge4$，取
$$
 s_{\min}=\frac{\Delta}{16\sqrt{\log L}},\qquad
 m_E=\mu\{w:d_u(w)\le R_0/\sqrt d,\quad
                 s_{\min}<\sqrt{1-\|P_E w\|^2}\le K/d\}.
$$
则对每个合格输入，
$$
 \boxed{\quad
 \mathbb E[L_+(\widetilde t)\mid Y_{E^\perp}]
 \le C\sqrt d\left(\frac1{R_0}+\frac1{\sqrt K}\right)
    +\frac{C m_E}{\sqrt\Delta}+o(\sqrt d).
 \quad} \tag{1}
$$
$C$ 与 $k,R_0,K$ 无关。小量起点允许依赖三者，对合格输入及子空间一致。

## 1　比较变换前后的左右两侧

由 [706 第 3 节](706-partial-scaling.md)，只需估计 $r=d_u(w)\le R_0/\sqrt d$ 且 $s=\sqrt{1-\|P_Ew\|^2}\le s_{\min}$ 部分。$\widetilde Z_w<0$ 的贡献至多为常数。对剩余的正号部分，若误差 $|\varepsilon_w|>\Delta/4$，其概率至多 $2L^{-8}$，再对 $U$ 平均，这部分总贡献至多 $C L^{-8}/\sqrt\Delta=o(\sqrt d)$。

现在令 $|\varepsilon_w|\le\Delta/4$。给定原输入，取 [705 式 (1)](705-close-cut.md) 中任一合格切点 $t$，记 $b=\langle u,w\rangle\ge0$。由 [706 式 (2)](706-partial-scaling.md)，
$$
 \widetilde Z_w-\widetilde z=
 \theta(Z_w-Z)+(\theta X-x)(1-b)
      +\langle w,g\rangle+\varepsilon_w-\Delta U .
 \tag{2}
$$
由于 $\theta X>x$ 最终成立，若 $Z_w\ge z_t$，则第一项至少 $8\Delta$，从而输出不会落在切点右边。这一步使用缩小后沿中心方向平移的符号。

反过来，若 $0<\widetilde z-\widetilde Z_w\le d^{-1/4}$，则
$$
 z_t-d^{-1/5}\le Z_w<z_t
$$
对充分大 $d$ 成立。下界由 (2) 中 $z_t-Z\le X-Z\le C_1/d$、$1-b\le R_0^2/d$ 以及 $X\le C_1\sqrt L$ 得到，$\theta>0$ 已固定。特别地 $Z_w>0$。因此在输出正号且很靠近切点的情形，原位置必在 [705 式 (2)](705-close-cut.md) 的右侧小区间。这个原位置条件不依赖 $U$。

## 2　对方向和新增变量积分

[705 式 (2)](705-close-cut.md) 对原位置的质量上界同时计入方向和原来的私有正态。故上节中分位数差在 $(0,d^{-1/4}]$ 时的总贡献至多
$$
 (C/\sqrt\Delta)\sqrt L\,d^{-1/10}=o(\sqrt d).
$$
分位数差大于 $d^{-1/4}$ 时，单方向贡献至多 $C d^{1/8}$。连同第 1 节的例外，这就控制了全部 $s\le s_{\min}$ 且 $r\le R_0/\sqrt d$ 的方向。

对 $r>R_0/\sqrt d$ 用 [706 第 3 节](706-partial-scaling.md) 的 $C/r$ 界。对 $r$ 较小且 $s>K/d$ 用 $C/\sqrt s$，剩余 $m_E$ 用 $C/\sqrt\Delta$。合并得 (1)。当原私有噪声为零时，(2) 仍然是公共投影的恒等式，误差方差允许为零。
