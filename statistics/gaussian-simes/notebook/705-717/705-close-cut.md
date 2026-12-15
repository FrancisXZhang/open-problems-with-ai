# 705　从相近的两条单位支撑直线选出可缩放的正态样本

2026-12-15。条件定理，解析证明草稿待独立复核。取 [650 第 2 节](../650-652/650-one-point-increment.md) 的最小元。$S$ 为单位支撑方向。对其中两条不同直线，写
$$
 \sigma=\sqrt{1-\langle u,v\rangle^2},\qquad
 d=-\log I(u,v),\quad L=\log d,\quad h=\frac1{d\sqrt L} .
$$
$I(u,v)$ 是 [690](../690-698/690-spherical-transfer.md) 的加权区间积分。以下均假设 $\sigma$ 充分小，故由 [691 式 (1)](../690-698/691-close-unit-pair.md)，$d\to\infty$、$L$ 与 $\log(1/\sigma)$ 同阶，且 $\sigma\le C/d$。常数可依赖最小元，与所取两方向无关。

## 1　固定早、晚端点

可选择两条直线的顺序和符号，使 $\rho=\langle u,v\rangle\ge0$，且在概率至少 $\exp(-C_0d)$ 的数据事件上，令 $X=\langle u,Y\rangle,\ Z=\langle v,Y\rangle$，有
$$
 \begin{gathered}
 C_1\sqrt L\ge X>Z\ge c_1\sqrt L,\qquad
 0<X-Z\le C_1/d,\\
 p=G(X)\le t<q=G(Z),\qquad
 t\le C_1\sqrt L/d,\qquad z_t-Z\ge c_1 h,\\
 B+B_t^+\le C_1\sqrt d
 \end{gathered} \tag{1}
$$
对某个切点 $t$ 成立。$B,B_t^+$ 定义见 [684](../676-689/684-cancel-first-moment.md)。这里交换和改号只为表示双侧检验，所有涉及原测度的质量仍按原来的 $\mu$ 计算。

事实上由 [696 第 1 节](../690-698/696-moving-radius.md) 可保留概率至少 $\exp(-C d)$ 的数据，满足该篇式 (2)、[694 式 (1)](../690-698/694-spherical-samples.md) 的其余限制以及 $\sigma |W|\le J/d$。于是两原投影之差绝对值至多 $C/d$，且
$$
 q-t\ge c t/d,\quad q-t\ge c t^2,\quad
 q-p\le C p\sqrt L/d .
$$
得到 $q\le 2t\le C\sqrt L/d$，故原投影绝对值都至少为 $c'\sqrt L$，符号相同。按顺序和符号至多四种情形固定其一，损失常数比例。用 $-(\log G)'(x)\le1+x$，
$$
 (1+C\sqrt L)(z_t-Z)\ge\log(q/t)\ge c''/d.
$$
这证明 (1)。可以沿用 [694 第 3 节](../690-698/694-spherical-samples.md) 中积分为正的数据事件，不必作出切点的联合可测选择。

## 2　切点右侧和其他方向的控制

在 (1) 上，有
$$
 \begin{aligned}
 \nu\{p':0<z_t-z_{p'}\le d^{-1/5}\}
      &\le C\sqrt L\,d^{-1/10},\\
 \int \mathbb E_N\exp(s_0 Z_w^2)\,d\mu(w)
      &\le d^{1/8}
 \end{aligned}\tag{2}
$$
对固定充分小的 $s_0>0$ 成立。这里 $Z_w=\langle w,Y\rangle+\sqrt{1-\|w\|^2}N$，私有正态 $N$ 仅在各方向积分时抽取。

第一行用 $z_t\le C\sqrt L$ 把对应 p 值限制到 $(t,t+C t\sqrt L\,d^{-1/5}]$。再用 $B_t^+$ 和 $t$ 的上界。第二行使用 $G(|z|)\le e^{-z^2/2}$ 和 $\nu([0,p'])\le\min(1,C\sqrt{dp'})$，从而对 $2s_0<1/8$，积分至多 $C_{s_0}d^{2s_0}$。可取固定 $s_0=1/32$。

## 3　预先固定一个子空间上的投影

取任意包含 $u,v$ 的子空间 $E$，$m=\dim E\le d$。将公共高斯序列写成 $Y_E,Y_{E^\perp}$ 两个独立部分，其中 $Y_E$ 是 $m$ 维标准正态。存在 $e\in E$ 使
$$
 \|e\|\le C_2\sqrt d,\qquad
 \Pr_{Y_{E^\perp}}\{(e,Y_{E^\perp})\text{ 属于上述事件}\}
       \ge e^{-C_3d}. \tag{3}
$$
由于 $\mathbb E e^{\|Y_E\|^2/4}=2^{m/2}$，取足够大 $C_2$ 先删去概率至多 $e^{-C_0d}/2$ 的部分，然后用 Fubini 即得。可在正测度的合格投影中取 $e$，从而保留其他几乎处处成立的投影表示。现在 $X,Z$ 已固定，切点 $t$ 仍可依赖正交补的样本。
