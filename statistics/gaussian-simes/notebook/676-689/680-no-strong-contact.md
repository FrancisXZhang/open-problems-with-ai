# 680　内部范数支撑点不能按范数趋于单位向量

2026-12-15。条件定理，解析证明草稿待独立复核。假设有限双侧高斯 Simes 不等式有严格反例，选取 [650 第 2 节](../650-652/650-one-point-increment.md) 的最小元。记 $S_{\rm n}$ 是 $\mu$ 的范数支撑，$\mathbb S$ 为单位球面。则
$$
 \boxed{\qquad
 \overline{\{x\in S_{\rm n}:\|x\|<1\}}^{\,\|\cdot\|}\cap\mathbb S
 =\varnothing .
 \qquad} \tag{1}
$$
这里对朝向同一单位点的方向分布没有集中程度的假设。

## 1　早段的贡献限制近邻质量

反设有这样的序列 $x\to u$。写 $\tau,l,d,a,\eta,I$ 如 [679](679-early-contribution.md)。特别地 $d/l\to\infty$，$d\le C_0/\tau$。取
$$
 r=\frac{\gamma}{\sqrt{d l}},\qquad
 m_* = M_x(r)=\mu\{w:1-\langle x,w\rangle^2\le r^2\},
$$
其中 $\gamma>0$ 为下文固定的充分小常数。则 $r\to0$，$r/\tau\to\infty$。将证明
$$
 m_*^2\le C\,a d . \tag{2}
$$

取独立私有噪声产生 $Z_x$。对任意 $0<p\le a$，给定 $|Z_x|\ge z_p$ 的具体正态取值，对每个被计入 $m_*$ 的 $w$，用另一份私有噪声产生的 $Z_w$ 的条件均值绝对值至少 $(1-r^2)z_a$，标准差至多 $r$。当 $2a<1$ 时，
$$
 z_a-z_{2a}\ge c_1/\sqrt l,\quad z_a\le C_1\sqrt l .
$$
这由 [678 第 2 节](678-narrow-levels.md) 对正态尾概率比值的估计得到。因 $r^2 l\to0$，条件均值绝对值超过 $z_{2a}$ 至少 $c_1/(2\sqrt l)$。故给定这样的 $Z_x$，
$$
 \Pr(P_w>2a\mid Z_x)\le \exp[-c_2/(r^2 l)]\le e^{-6d}
$$
只须固定 $\gamma$ 使 $c_2/\gamma^2\ge6$。若 $m_*>0$，在 $\nu([0,2a])<m_*/2$ 时，近邻组产生大于 $2a$ 的条件概率积分至少 $m_*/2$。按 [671 第 1 节](../671-675/671-near-unit-tail.md) 的平均论证，
$$
 \Pr(P_x\le p,\ \nu([0,2a])<m_*/2)\le 2p e^{-6d}.
$$
在其余样本上若 $P_x\le p$，则 $B^2\ge A^2m_*^2/(8a)$，其中 $B=\sup_t A\nu([0,t])/\sqrt t$。

如果 $m_*^2>C a d$，取固定 $C$ 使 $3A^2 C/64\ge6$，得到对所有 $p\le a$，
$$
 \mathbb E[e^{-3B^2/8} R_x(p)]\le3p e^{-6d}.
$$
同一个期望由 [671 式 (1)](../671-675/671-near-unit-tail.md) 至多为 $C_3 p^5$，沿序列最终一致成立。取两上界的几何平均，得 $C_4 p^3 e^{-3d}$。在 $p/2<t_s\le p$ 上用 $F(t_s)^2\le R_x(p)$ 和 [671 式 (2)](../671-675/671-near-unit-tail.md)，这段对 $I_1(x)$ 的贡献至多为 $C_5 p^{3/2}e^{-3d}$。按 $p=a,a/2,\ldots$ 求和，得
$$
 I(\{t_s<a\})\le C_6 a^{3/2}e^{-3d}<\eta e^{-d}
$$
对充分小的 $\tau$ 成立，违反 [679 式 (1)](679-early-contribution.md)。于是 (2) 成立，$m_*=0$ 时也成立。

## 2　选取偏移尺度

保持同一个 $r$，取
$$
 \delta=\tau(d l)^{1/4}.
$$
由 $d\le C_0/\tau$ 得 $\delta\to0$，由 $d/l\to\infty$ 得
$$
 \frac{a}{\delta}=C_*(l/d)^{1/4}\to0,\qquad
 (\delta/\tau)^2=\sqrt{dl}=o(d),\qquad
 1/r=o(d).
$$
又 $\log(1/\delta)\le l=o(d)$，由 (2) 有 $m_*^2/\delta\le C d\,a/\delta=o(d)$。应用 [677 式 (1)](677-offset-interval.md)，取负对数得到
$$
 d\le \log(C'/\delta)+C'\left(1+(\delta/\tau)^2+
             m_*^2/\delta+1/r\right)=o(d),
$$
与 $d\to\infty$ 矛盾。这就证明了 (1)。

## 3　推论与边界

* 在任意固定有限维子空间内，所有内部范数支撑点的范数有严格小于 1 的共同上界。否则由紧性可选出违反 (1) 的子列。特别地，若 $\mu$ 支持在某个有限维子空间上，整个模型都有此间隔，且弱支撑与范数支撑相同。
* 沿每条射线的范数支撑点只有有限个。内部点先用上述间隔再用 [638 式 (1)](../636-649/638-radial-support.md)，球面上至多另有一点。[675](../671-675/675-logarithmic-band.md) 的两组序列都被排除。
* 若 $u\in\mathbb S$ 属于弱支撑，它的每个范数邻域都有正质量，因为单位球中 $\langle u,w\rangle>1-\epsilon^2/2$ 蕴含 $\|u-w\|<\epsilon$。由 (1) 它有一个邻域内几乎所有方向都在球面上。这里没有断言球面方向之间彼此孤立。

无限维中，范数趋于 1 的序列可能只弱收敛到内部点。(1) 本身未排除此情形。也没有排除全部由单位向量构成的模型、全部远离球面的内部模型或两者的混合。一般猜想的证明和严格反例仍未得到。
