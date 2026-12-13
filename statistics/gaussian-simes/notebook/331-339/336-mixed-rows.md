# 336　同一系统中同时有稠密相关和分散相关

2026-12-13。局部解析草稿，待独立复核。本篇取消 [328](../325-330/328-neighbor-profile.md) 对每一行都有足够多强相关伙伴的要求，改为对剩余部分使用 [332](332-smoothed-count.md) 的一个平均值。两部分之间的相关任意，只需整个矩阵是合法的高斯相关矩阵。

## 1　中间水平与固定水平

令 $m$ 个等权检验分为 $D,W$ 两部分，$D$ 非空。取 $T=\log m,\ \ell=\log T,\ u=T^{-1/250},\ \beta=|D|/m,\ \omega=1-\beta$。仍记 $r_{ij}=|\rho_{ij}|$。假设
$$
 \max_{i\ne j\in D}r_{ij}\le0.59,\qquad
 \min_{i\in D}\frac1m\#\{j\in D:r_{ij}\ge0.55\}\ge u,\qquad
 \frac1{m^2}\sum_{i,j\in W}e^{2Tr_{ij}/(1+r_{ij})}\le T^{1/10} . \tag{1}
$$
第一项只取 $D$ 内不同的两个下标。第二项按全部检验数归一化，故 $\beta\ge u$。对充分大的 $m$ 和 $T^{-1/4}\le\alpha\le0.05$，有
$$
 F(\alpha)\le\alpha(1-c\beta/\ell),\qquad c>0 .\tag{2}
$$
[337](337-mixed-examples.md) 给出例子和更小水平的补充。这里及下文的常数都不依赖跨两部分的相关。

## 2　在稠密部分选取凸集

令 $h=1/\alpha,\ \epsilon=T^{-1/200}$，
$$
 S^2=2(0.98\ell+\log h),\quad t_S=-\log G(S),\quad
 q_*=hG(S),\quad h_D=(h-\omega-10\epsilon h)/\beta .
$$
则 $h_D\ge19.9$，因为 $h\ge20,\ \beta\le1,\ \epsilon\to0$。又 $q_*\asymp T^{-0.98}/\sqrt\ell$，$t_S=O(\ell)$。

写 $Z_i=\langle a_i,Y\rangle$。取 $P$ 为 $m^{-1}\sum_{i\in D}a_i a_i^\top$ 的前 $\lfloor T/\ell^2\rfloor$ 个主方向的投影，秩不足时取像空间。记 $y_i=Pa_i,\ z_i=(I-P)a_i$。如 [328 第 3 节](../325-330/328-neighbor-profile.md)，
$$
 \tau=\left\|m^{-1}\sum_{i\in D}z_i z_i^\top\right\|_{\rm op}
 \le\ell^2/T,\quad I=\{i\in D:\|y_i\|^2\le0.60\},\qquad
 |D\setminus I|/m\le m^{-1/2+o(1)} .
$$
确实总迹至多 1，且在 $D$ 内绝对相关超过 $0.59$ 的有序对只有对角。用半径固定的球分区，分区个数为 $\exp(O(T/\ell^2))$，故 328 式 (6) 仍成立。

对 $D$ 使用 **组内归一化** 权重 $1/|D|$，$v_i=y_i$ 在 $I$ 上，其余 $v_i=0$。令 $K$ 为 [326 甲组](../325-330/326-horizon.md) 中共同因素 $PY$ 在 $[1.95,S]$ 始终满足 $M_x<h_D-e_x$ 的事件，拉回到底层空间。它是中心对称开凸集，且
$$
 (h-\omega-10\epsilon h)\Pr(K^c)
 \le\beta(1-10^{-8}/S^2) .\tag{3}
$$
以下实际计数均按原权重 $1/m$，记 $H_D,H_W$ 如 332 第 1 节。

## 3　实际中间排名

只需考虑 $\log h\le t\le t_S$。由 332 式 (2) 和网格间比较，除去 $O(h^{-2}T^{-1/40})$ 的概率，始终有 $H_W(t)\le\omega+3\epsilon h$。这是因为 $t_S<U$，且 $e^\epsilon(\omega+\epsilon h)\le\omega+3\epsilon h$ 对充分大 $m$ 成立。

设 $q=he^{-t}\in[q_*,1]$。由 $G(1.95)>0.05$，$z(t)\in[1.95,S]$。在 $K$ 上，$I$ 中过线的实际权重 $N_I(q)$ 的条件均值满足
$$
 \mathbb E[N_I(q)\mid PY]\le e^{-t}\beta M_{z(t)}
 \le (1-\omega/h-10\epsilon)q .
$$
若总计过线，$D\setminus I$ 的贡献至多 $\epsilon q_*$，故必有 $N_I(q)\ge(1-\omega/h-4\epsilon)q$。从 $q_*$ 起以公比 $1+\epsilon$ 分段，末段右端截至 1。每段右端均值上界和左端目标之比至多
$$
 p=\frac{(1-\omega/h-10\epsilon)(1+\epsilon)}
 {1-\omega/h-4\epsilon}\le1-4\epsilon .
$$
残差按各自标准差归一化后的加权相关矩阵算子范数至多 $\tau/0.40$。用 [310 式 (4)](../310-312/310-restricted-ranks.md) 和 $p-1-\log p\ge(1-p)^2/2$，每段条件概率至多
$$
 \exp(-c_1 q_* \epsilon^2/\tau)\le
 \exp(-c_2 T^{1/100}/\ell^{5/2}).
$$
段数 $O(1+\ell/\epsilon)$，且 $h\le T^{1/4}$。故 $K$ 内这一范围的总概率为 $o(\epsilon/h)$。使用 $W$ 的例外概率时直接取并集，未假定它与残差条件独立。

## 4　最小的 p 值

取 $d=0.005$，$x^2=2\log(16h/u)$。当 $i\in D$ 时，至少有 $u/2$ 的原始权重来自满足 $j\in I,\ |\langle y_i,y_j\rangle|\ge0.545$ 的项。因为相关门槛为 $0.55$，而 $m^{-1}\sum_{j\in D}\langle z_i,z_j\rangle^2\le\tau$，排除的质量至多 $\tau/d^2+|D\setminus I|/m=o(u)$。这也适用于 $i\notin I$。

给定 $Z_i=v$，$|v|\ge z(t_S-1)\ge\sqrt{S^2-2}$ 时，这些投影 $\langle y_j,Y\rangle$ 的条件标准差不超过 1，均值绝对值至少为 $0.545\sqrt{S^2-2}$。记 $a=(\log h)/\ell\in[0,1/4]$。有
$$
 \frac{0.545\sqrt{S^2-2}-x}{\sqrt{2\ell}}
 =0.545\sqrt{0.98+a}-\sqrt{1/250+a}+o(1)>\sqrt{0.008}.
$$
右侧的主要部分关于 $a$ 递减，取 $a=1/4$ 仍严格成立。故每项未达到绝对值 $x$ 的条件概率至多 $T^{-0.008}/2$。若达到的总权重至少 $u/4$，则 $1.95\le x\le S$ 且由 [327 第 3 节](../325-330/327-raw-spectrum.md) 的 Jensen 估计，
$$
 M_x\ge u/(8\beta G(x))\ge 2h/\beta>h_D .
$$
因此 $K$ 中上述伙伴至少一半权重未达到，取条件期望得 $\Pr(K\mid Z_i=v)\le T^{-0.008}$。

按 [310 第 2 节](../310-312/310-restricted-ranks.md)，从 $t_S-1$ 开始在 $K$ 内比较
$$
 e^l m^{-1}\sum_{i\in D}(-\log p_i-l)_+,\qquad l\ge t_S-1 .
$$
其起点在 $K$ 内的积分至多 $\beta T^{-0.008}$。若 $t\ge t_S$ 且 $H_D(t)\ge\epsilon h$，则在 $l=t-1$ 该量至少是 $\epsilon h/e$。故
$$
 h\Pr(K,\exists t\ge t_S:H_D(t)\ge\epsilon h)
 \le e\beta T^{-0.008}/\epsilon=o(\beta/\ell). \tag{4}
$$

## 5　重叠部分

除 (4) 外，$K$ 内这段排名成功要求 $H_W(t)\ge(1-\epsilon)h$。由 [333 式 (1)](333-window-bound.md)，其概率乘 $h$ 后至多为 $\omega\Pr(K)+O(\epsilon)$。注意这里保留了 $\Pr(K)$。综合上文，
$$
 \begin{aligned}
 h F(\alpha)&\le h\Pr(K^c)+\omega\Pr(K)+O(\epsilon)+o(\beta/\ell)\\
 &=\omega+(h-\omega)\Pr(K^c)+o(\beta/\ell)\\
 &\le\omega+\beta(1-10^{-8}/S^2)+o(\beta/\ell).
 \end{aligned}
$$
最后一步用 (3) 及 $h\Pr(K^c)=O(\beta)$，同时 $\epsilon=o(\beta/\ell)$。因 $S^2\le2.46\ell$，得 (2)。
