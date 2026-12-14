# 614　一个覆盖全部显著性水平的稀疏分块结论

2026-12-14。解析证明草稿，待独立复核。对一类包含奇异阵和任意相关符号的双侧高斯模型给出严格结论。没有假设一般猜想成立。

## 1　定理

令 $m\ge16$，$2\le k\le m$，经重排后
$$
 R=R_k\oplus I_{m-k},\qquad
 r_{ij}=|(R_k)_{ij}|,\quad \sigma_{ij}=\sqrt{1-r_{ij}^2},\qquad
 V_k=\frac1{k^2}\sum_{1\le i<j\le k}r_{ij}^2\sigma_{ij}.
$$
$R_k$ 是任意半正定相关阵。记 $Z\sim N_m(0,R)$，$p_i=2\bar\Phi(|Z_i|)$，
$F_{m,R}(\alpha)=\Pr\{\exists l:\ p_{(l)}\le l\alpha/m\}$。

**对任何固定 $\mu>0$，存在只依赖 $\mu$ 的常数 $\kappa>0$，使**
$$
 \boxed{\quad V_k\ge\mu,\quad k\le\kappa\sqrt m
 \quad\Longrightarrow\quad F_{m,R}(\alpha)<\alpha
 \quad\text{对每个 }0<\alpha<1.\quad} \tag{1}
$$
同一 $\kappa$ 适用于所有水平。没有给出数值上实用的大小。条件 $V_k\ge\mu$ 可以由前 $k$ 项中固定正比例的相关对满足 $\eta\le r_{ij}\le1-\eta$ 保证，其中 $0<\eta<1/2$ 固定。它只考察这 $k$ 项。对剩余 $m-k$ 项要求它们彼此独立且独立于这 $k$ 项。

**推论。** 固定任意有限个联合标准高斯检验，再加入足够多的独立标准高斯检验。对新表的全部等权双侧 Simes 水平，不等式均成立。如果原表含有绝对相关严格介于 0 和 1 的对，则全部水平严格。否则只由重合或反号的独立组组成，合并相同 p 值后按 [39](../001-050/39-independent.md) 递推得到全部水平取等。

## 2　两种尺度

取 $\kappa\le1$。沿用 [612](612-random-pair-moments.md) 的记号
$$
 \begin{gathered}
 t=\alpha/m,\quad \delta=1-\alpha,\quad
 L=\max(1,\lfloor\min(m,\delta^{-2})/16\rfloor),\\
 w=tL,\qquad \tau=k^2t,\qquad
 \Lambda=1+\log(1/w),\quad Q=w+\sqrt{\tau w}.
 \end{gathered}
$$
$0<w\le1/16$，$0<\tau\le\kappa^2$。下面先证明对充分小的 $w$，存在绝对常数 $c,C>0$ 使
$$
 \boxed{\quad
 \frac{\alpha-F_{m,R}(\alpha)}{1-\alpha}
 \ \ge\ \tau w
 \left[\frac{c}{k^2\Lambda^{23/2}}
 \sum_{i<j\le k}\sigma_{ij} w^{-r_{ij}/(1+r_{ij})}
 - C\Lambda^2\right].
 \quad} \tag{2}
$$
例如固定 $\alpha<1$ 而 $m$ 趋于无穷时 $w$ 趋于零。但 $\alpha$ 也可随项数变化。若 $w$ 有正下界，改用 [611](611-sparse-gain.md) 的估计。

## 3　小尺度的证明

按 [603](../603-606/603-random-mapping.md) 用未条件化随机映射删除独立部分。令 $V_i=tN_i$，$T=\sum_{i\le k} V_i$，$B$ 为给定这些质量后前 $k$ 项的归一化接受概率。则
$$
 \frac{\alpha-F_{m,R}(\alpha)}{1-\alpha}=\mathbb E(B-1).
$$
由 [608](608-secondary-mass.md)，每张表均有 $B-1\ge-C T H_2$，这笔代价的期望由 [612 式 (2)](612-random-pair-moments.md) 至多为 $C\tau w\Lambda^2$。以下只需在一部分表上增加正项。

对每一对记
$$
 D_{ij}=\{L\le N_i,N_j<2L,\ T\le C_0Q\},
$$
由 [612 式 (3)](612-random-pair-moments.md) 有 $\Pr(D_{ij})\ge c/L$。若任意 $D_{ij}$ 发生，就有
$$
 2w\le T\le C_0Q\le 2 C_0\sqrt w .
$$
取 $a=z_T$ 和 $A=\sqrt{2\Lambda}$。当 $w$ 充分小时，
$$
 2\le a\le A,\quad a^2\ge\Lambda/2 .
$$
上界由 $G(a)\le e^{-a^2/2}$ 给出。下界用 $G(a)\ge c e^{-a^2/2}/(1+a)$，结合 $T\le 2 C_0\sqrt w$ 及 $a\le A$。若 $D_{ij}$ 发生且 $r_{ij}\ge 2/\Lambda$，则 $z_{V_i}\le z_w\le A$，$r_{ij}\ge 1/(1+a^2)$。

给定全部质量，在 [613 式 (1)](613-moving-band.md) 只选这些对，每对取 $i<j$ 一个方向。它允许对所有入选对**同时**计算增益，不要求 $D_{ij}$ 互斥。对每对用 $\lambda=(1-r_{ij})/(1+r_{ij})$，有
$$
 \frac{V_iV_j}T e^{-\lambda a^2/2}
 \ge w^2 T^{\lambda-1}
 \ge c w^2 w^{-r_{ij}/(1+r_{ij})}.
$$
第一步用 $T\le e^{-a^2/2}$，第二步用 $T\le2 C_0\sqrt w$。没有入选对时保留原来的 $-C T H_2$。取期望并用 $\Pr(D_{ij})\ge c/L$。由于 $w^2/L=t^2 L=\tau w/k^2$，得到 (2) 中 $r_{ij}\ge2/\Lambda$ 的部分。其余对的 $w^{-r_{ij}/(1+r_{ij})}\le e^2$，补齐的代价可吸收进 $C\Lambda^2$，即得 (2)。

## 4　覆盖全部水平

设 $V_k\ge\mu$。只需考虑 $0<\mu<1$。满足 $r_{ij}^2\sigma_{ij}\ge\mu$ 的对至少有 $\mu k^2/2$ 个，因为其余对的总贡献至多 $\mu k^2/2$，且每对的贡献至多 1。对这些对 $r_{ij}\ge\sqrt\mu$，$\sigma_{ij}\ge\mu$。因此 (2) 的方括号至少为
$$
 c'\mu^2\Lambda^{-23/2} w^{-\sqrt\mu/(1+\sqrt\mu)}
 - C\Lambda^2 .
$$
可只依赖 $\mu$ 取 $w_0>0$，在 $w<w_0$ 时严格为正。

对 $w\ge w_0$，用 [611 式 (1)](611-sparse-gain.md)，只保留指数因子中的下界 1，得到
$$
 \frac{\alpha-F_{m,R}(\alpha)}{1-\alpha}
 \ge \tau\left[c w_0\mu-C\sqrt\tau(1+\log(1/\tau))^4\right].
$$
先前已确定 $w_0$。现在只依赖 $\mu$ 再取 $\kappa>0$ 足够小，让 $0<\tau\le\kappa^2$ 时方括号严格为正。这就证明 (1)。

## 5　离开接近 1 的区间时，分块还可以扩大

对任意固定 $\mu>0$、$D>0$ 和 $0<\nu\le1/2$，有以下推论。沿任意 $m\to\infty$ 的序列，若
$$
 V_k\ge\mu,\qquad w\to0,\qquad
 k t\sqrt L\le D w^\nu ,
$$
则充分大时 $F_{m,R}(\alpha)<\alpha$。这里允许 $k$ 大于 $\sqrt m$。

确实，[609](609-basin-sizes.md) 的条件抽样和尾界以及 [612](612-random-pair-moments.md) 的矩估计本身都只需 $k\le m$。要重查的是 [609 式 (5)](609-basin-sizes.md) 的概率下界。若 $L=1$，仍有 $(1-2t)^{m-k}\ge c$。若 $L\ge2$，则 $\alpha\ge1/2$，因而
$$
 k\sqrt L/m\le 2D w^\nu\longrightarrow0 .
$$
故 $m-k\ge3m/4$ 最终成立，在三项分布的两格中误差仍至多 $1+2L(\delta+k/m)\le C\sqrt L$。所需概率下界不变。

在第 3 节，改用 $T\le C_0 Q\le C_0(1+D)w^\nu$。于是最终 $a^2\ge\nu\Lambda$，从 $r_{ij}\ge1/(\nu\Lambda)$ 起均可提取增益。式 (2) 中 $w^{-r_{ij}/(1+r_{ij})}$ 相应换为 $w^{-2\nu r_{ij}/(1+r_{ij})}$，常数允许依赖 $D,\nu$。同样的幂次和对数比较给出结论。

两个具体范围如下，均要求 $V_k\ge\mu$。

* 若 $k=O(\sqrt m)$ 且 $(1-\alpha)\sqrt m\to\infty$，则 $w\to0$ 且 $kt\sqrt L=\sqrt{\tau w}=O(\sqrt w)$。这里 $\sqrt m$ 前的常数可以任意固定。
* 固定 $0<\alpha<1$，若 $k=O(m^{1-\epsilon})$，$\epsilon>0$ 固定，则 $L$ 有界，$w$ 与 $1/m$ 同阶，可取 $\nu=\min(1/2,\epsilon)$。

## 6　还差什么

[606 第 4 节](../603-606/606-sparse-diagonal.md)中从假定反例构造出的分块表有 $k=O(\sqrt m)$，但该构造所需的比例常数可以很大，且加入的噪声可能很小。在 $(1-\alpha)\sqrt m$ 有界时，本篇的全水平结论要求 $k/\sqrt m\le\kappa(\mu)$。这两个要求不能直接拼成一般猜想的证明。若要用这条路线完成一般问题，仍需跨过任意固定的比例常数。
