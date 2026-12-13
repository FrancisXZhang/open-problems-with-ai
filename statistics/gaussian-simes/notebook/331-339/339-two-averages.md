# 339　只用两个全矩阵平均值的严格 Simes 界

2026-12-13。局部证明草稿，待独立复核。一般猜想仍未解决。本篇不要求逐行条件、固定秩、非奇异性或非对角相关绝对值的统一上限。

## 1　结论

取 $Z\sim N_m(0,R)$，任意半正定相关矩阵，$p_i=2\bar\Phi(|Z_i|)$，记 $F(\alpha)=\Pr\{\exists k:\ p_{(k)}\le k\alpha/m\}$。令 $T=\log m,\ \ell=\log T,\ r_{ij}=|\rho_{ij}|$，定义
$$
 A_*=\frac1{m^2}\sum_{i,j}m^{2r_{ij}/(1+r_{ij})},\qquad
 v=\frac{T^2}{m^2}\sum_{i,j}\rho_{ij}^2 .
$$
两个平均都包括对角。对充分大的 $m$，有
$$
 \boxed{\quad
 A_*\le T^{1/10},\qquad
 1+T^{-1/100000}\le\frac1\alpha\le\sqrt v\,\ell^{1/3}
 \quad\Longrightarrow\quad F(\alpha)<\alpha .
 \quad}\tag{1}
$$
若区间为空则没有结论。固定 5% 时，第二个上限要求 $v\ge400/\ell^{2/3}$。本篇未给出维数起点。对 $v$ 有固定正下界的情形，区间最终包含每个固定水平。与 [335](335-critical-scale.md) 相比，这里不需要逐行指数平均有界，但结论中的水平范围、余量也不同。

**例子。** 用 $k=\lfloor m^{1/3}\rfloor$ 个相同的 $Y_1$，再取 $m-k$ 个
$$
 Z_j=T^{-1/2}\langle a_j,Y\rangle+\sqrt{1-T^{-1}}\,N_j ,
$$
其中 $Y=(Y_1,Y_2)$ 和各 $N_j$ 的坐标独立标准正态，$a_j$ 尽量均匀地使用 $0^\circ,120^\circ,240^\circ$ 三个方向。后三种方向的非对角绝对相关为 $1/T$ 或 $1/(2T)$，且三个不同方向的符号乘积为负。矩阵因复制而奇异，$v\ge1/4-o(1)$。普通位置之间的非对角项对 $A_*$ 的贡献不超过 $e^2$，全部对角贡献为 1，复制项之间的非对角贡献不超过 $k^2/m$，其余跨组贡献不超过 $2ke^{2\sqrt T}/m$。故 (1) 适用。相反，每一复制项与所有普通位置的绝对相关均至少 $1/(2\sqrt T)$，所以 [334 式 (1)](334-slice-gain.md) 对任何固定 $\nu>0$ 都不成立。

## 2　证明只剩一次过线的下界

用 [332](332-smoothed-count.md)、[333](333-window-bound.md) 的全部指标，$W$ 为全体，$K$ 为全空间。设 $h=1/\alpha$，由 $v\le T^2$ 可得 $h\le T\ell^{1/3}\le e^\Delta$。取 [338](338-saturation.md) 的 $s=10^{-7}$、$j_*$ 和 $E_j$。在本篇令
$$
 t=t_{j_*}\in[sT,2sT],\quad x=z(t),\quad B=B(t),\quad M=M(t).
$$
下文证明
$$
 \Pr(M\ge h)\ge T^{-1/100000}. \tag{2}
$$
此式推出 338 式 (6)。因此由 338 式 (7) 和 333 式 (5)，
$$
 hF(\alpha)\le1-cT^{-1/1000-2/100000}+O(T^{-1/200})<1 .
$$
只需在 $t$ 的一个时间点证明 (2)，无须对任意两时刻的过线事件假设独立。

## 3　一个二次式检测平滑计数的波动

在底层标准高斯空间中写 $Z_i=\langle a_i,Y\rangle$。令
$$
 A=m^{-1}\sum_i a_i a_i^\top,\quad
 X=\frac{Y^\top A Y-\operatorname{tr}A}{\sqrt{2\operatorname{tr} A^2}} .
$$
有 $\operatorname{tr} A^2=v/T^2,\ \mathbb EX=0,\ \mathbb EX^2=1,\ \mathbb EX^4\le15$。最后一条由对角化可得，$X$ 为独立的 $(N^2-1)/\sqrt2$ 的线性组合，系数平方和为 1，每项四阶矩为 15。

给定 $\widetilde Z_i=bZ_i+\sigma N$，$Y$ 的均值为 $b a_i\widetilde Z_i$，协方差为 $I-b^2 a_i a_i^\top$。因此
$$
 \mathbb E[Y^\top A Y-\operatorname{tr}A\mid\widetilde Z_i]
 =b^2\langle a_i,Aa_i\rangle(\widetilde Z_i^2-1).
$$
在双侧正态尾部 $|N|\ge x$，$N^2-1$ 的条件均值等于 $xR_{\rm haz}(x)$，其中 $R_{\rm haz}(x)=2\phi(x)/G(x)$。逐项相加，
$$
 \mathbb E[B X]=b^2 xR_{\rm haz}(x)\sqrt{\operatorname{tr} A^2/2}
 \ge c_s\sqrt v,\qquad c_s=s/(2\sqrt2). \tag{3}
$$
用了 $x^2\ge t$、$R_{\rm haz}(x)\ge x$ 和 $b^2\ge1/2$。

还需很粗的二阶矩上界。对 $r_{ij}\le1/2$，如 335 第 3 节，用联合正态密度在门槛处的支撑平面，
$$
 K_t(b^2 r_{ij})\le C\exp(x^2 b^2 r_{ij}/(1+b^2 r_{ij}))
 \le C e^{t f(r_{ij})} ,
$$
其中 $K_t,f$ 见 332。其余下标对占比至多 $T^{1/10}e^{-2T/3}$，每项至多 $e^{2t}$。因 $t\le2sT$，对 (1) 中指数平均使用凹幂得到
$$
 \mathbb E B^2\le C A_*^{2s}+o(1)\le C' T^{s/5}. \tag{4}
$$

## 4　若过线极少，截断后仍有波动

设 (2) 失败，记 $\mu=\Pr(M\ge h)<T^{-1/100000}$。取 $D=\min(M,h)$。由 $0\le B\le M$，
$$
 \begin{aligned}
 \mathbb E[|B-D|\,|X|]
 &\le \mathbb E[B|X|\mathbf1_{\{M\ge h\}}]
     +\mathbb E[|\min(B,h)-D|\,|X|]\\
 &\le \|B\|_2\,\|X\|_4\,\mu^{1/4}
     +\sqrt{h\,\mathbb E(M-B)} .
 \end{aligned}
$$
第一项为 $O(T^{s/10-1/400000})$，第二项由 333 式 (2) 比任何固定的 $T$ 的负幂都小。由于 $\sqrt v\ge\ell^{-1/3}$，二者都是 $o(\sqrt v)$。由 (3) 及 Cauchy 得
$$
 \operatorname{Var}D\ge(\mathbb E[DX])^2\ge c_s^2 v/4=:v_0 .
$$
若 $v_0>h^2$ 已矛盾。否则取 $\eta=v_0/(8h^2)\in(0,1/8]$。由 $h^2/v\le\ell^{2/3}$，有 $\eta\ge c\,\ell^{-2/3}>\mu$，最后一个比较对充分大的 $m$ 成立。

## 5　用凸集的高斯测度外推分位数

令 $a,b'$ 为 $D$ 的 $\eta$ 和 $1-\eta$ 左分位数，即分布函数首次达到相应水平的位置。因 $\mu<\eta$，有 $b'<h$。又
$$
 v_0\le\operatorname{Var}D\le\mathbb E(D-a)^2
 \le(b'-a)^2+2\eta h^2 .
$$
故 $b'-a\ge\sqrt{3v_0/4}$。令 $y=(a+b')/2$。则 $\Pr(M\le a)\ge\eta,\ \Pr(M\le y)\le1-\eta$。

$M$ 是底层高斯向量的连续凸函数。由 [Shenfeld 与 van Handel 所列的 Ehrhard–Borell 不等式，定理 1.1](https://arxiv.org/pdf/1709.00061#page=2)，
$$
 L(u)=\Phi^{-1}(\Pr(M\le u))
$$
在分布函数介于 0 和 1 时为凹函数。确实，较低和较高两个闭凸下水平集按相应比例作 Minkowski 和，包含于中间的下水平集。这里 $M$ 沿任一 $a_i$ 的射线无界，故在 $[a,h]$ 上两端分位数均有限。令 $z_\eta=\Phi^{-1}(1-\eta)$，则
$$
 L(h)\le L(y)+\frac{h-y}{y-a}(L(y)-L(a))
 \le z_\eta\left(1+\frac{2h}{y-a}\right)
 \le C\sqrt{\log(1/\eta)}\,h/\sqrt{v_0}.
$$
所以 $L(h)_+^2=O(\ell^{2/3}\log\ell)=o(\ell)$。由正态尾部下界，
$$
 \Pr(M>h)=\bar\Phi(L(h))\ge e^{-o(\ell)}>T^{-1/100000}
$$
对充分大的 $m$ 成立，与 $\mu<T^{-1/100000}$ 矛盾。这就证明了 (2)，从而得到 (1)。本篇无需小显著性水平的前置引理，也未将截断后的 $D$ 当作凸函数。

## 6　把第一个条件放宽到略早的门槛

式 (1) 中其余条件不动，将 $A_*\le T^{1/10}$ 放宽为
$$
 A'=\frac1{m^2}\sum_{i,j}e^{(T-\Delta)f(r_{ij})}\le T^{1/10},
 \qquad \Delta=T^{49/50},\quad f(r)=2r/(1+r) .\tag{5}
$$
则结论仍成立。以下逐处检查门槛的改动。网格终点 $V$ 由 $T-\Delta$ 改为 $T-2\Delta$。$T,\ell$ 和所有幂次保持原定义。

* 在 332 式 (4)、(5) 后，将用于平均的指数换成 $(T-\Delta)f(r)$。现在 $t\le V$，故 $T-\Delta-t\ge\Delta$。小相关项仍由 $r^2 e^{tf(r)}\le C(T-\Delta-t)^{-2}e^{(T-\Delta)f(r)}$ 控制，在第一网格上分母仍为 $T^2$ 的量级。大相关项仍有 $e^{-2\Delta/3}$。两段方差、网格点数和失败概率的阶均不变。
* 333 式 (4) 用到的宽度至多为 $3\Delta$，除以 $V\epsilon^2$ 后仍是 $O(T^{-1/100})$。338 第 5 节的 $[sT,2sT]$ 仍在网格内。
* 在 338 式 (5) 中以 $A'$ 替代 $A_*$，把 $1024s/6$ 乘以 $T/(T-\Delta)$。因 $1024s/60<2/1000000$ 且 $T/(T-\Delta)\to1$，原来右端的幂次仍成立。
* 本篇式 (4) 中小相关项的平均至多 $C(A')^{2sT/(T-\Delta)}\le C T^{2s/5}$，大相关项计数比例至多 $A'e^{-2(T-\Delta)/3}$。因此第 4 节第一项至多 $O(T^{s/5-1/400000})$，该幂次仍为负。其余推导只用 $v$ 和已核对过的估计。

第 1 节的例子可换成 $k=\lfloor\sqrt m\,e^{\Delta/4}\rfloor$ 份完全相同的检验。此时 $k/m\to0$，跨组项贡献至多 $2ke^{2\sqrt T}/m\to0$。原 $A_*$ 中仅这些复制项之间的贡献就为 $k^2/m\sim e^{\Delta/2}$，不满足原上界。它们在 $A'$ 中只贡献 $(k^2/m)e^{-\Delta}\to0$。普通位置仍有 $v\ge1/4-o(1)$，所以放宽后任意固定显著性水平均最终适用。

[有限核验](../checks/certify_window.py)与[记录](../results/window-checks.txt)涉及前文的标量关系、插值及构造。[局部实代数](../window.smt2)及[输出](../results/window-algebra.txt)只检查部分代数蕴含。这些计算不验证本节的极限论证或完整解析证明。
