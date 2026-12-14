# 425　从一批近邻得到严格余量

2026-12-14。解析推导，待独立复核。本篇完成 [417 式 (2)](417-near-partners.md) 的局部证明。仍先令 $m\to\infty$，再令 $K\to\infty$。设有确定集合 $I$，$|I|/m\ge\beta>0$，每个 $i\in I$ 选一个确定的 $j(i)$，满足 $0<a\le\lambda_{i,j(i)}\le A<\infty$。不要求各个 $j(i)$ 不同。

## 1　前段没有过线时仍有一对点明显不同

由 [419 第 3 节](419-prefix-rotation.md) 有 $\Pr(D)\ge p_0>0$。在 [420 式 (3)](420-terminal-intensity.md) 取 $\xi=p_0/2$，得到 $\mathbb E[\mathbf1_D\Lambda^0_I]\ge c>0$。写 $x_i=mp_i(Z)$，由 [422 式 (3)](422-local-ratios.md) 在 $[1/2,1]$ 上的比较，
$$
 \mathbb E\left[\mathbf1_D\sum_{i\in I}\mathbf1_{\{1/2\le x_i\le1\}}\right]
 =\tfrac12\mathbb E[\mathbf1_D\Lambda^0_I]+o(1).
$$
给定 $x_i=x\in[1/2,1]$ 及符号，在原分布下令 $\lambda=\lambda_{i,j(i)}$，对某个标准正态 $N$，
$$
 \log(x_i/x_{j(i)})=-2\lambda+2\sqrt\lambda N+o_{\Pr}(1)
$$
且误差一致。这直接用 $r z_x+\sqrt{1-r^2}N$ 表示对齐后的另一项，按 422 式 (4) 所用的 Mills 展开，注意 $z_x^2(1-r^2)=4\lambda+o(1)$。右边主项的密度一致有界且尾概率一致趋零。故先选足够小的 $\eta>0$ 和足够大的 $u>2$，再取充分大的 $m$，加入
$$
 x_{j(i)}\in[1/u,u],\qquad
 |\log(x_i/x_{j(i)})|\ge\eta
$$
这两个限制后，以上期望仍有固定正下界。扣除的是不附带 $D$ 的失败期望，未假定给定 $D$ 后正态分布不变。

由 [421 第 1 节](421-local-generating.md)，$(0,u]$ 的点数 $N_u$ 有一致二阶矩上界。用 Cauchy 不等式，$D$ 中至少有这样一对的概率有固定正下界。再选足够小的 $\epsilon>0$，可要求所有 $x_k\ge\epsilon$，其代价至多 $\epsilon$。

## 2　转为泊松模型中的正速率

取固定 $K>A$。除去概率 $o_*(1)$ 的事件，421 第 4 节所述的活跃等价类成立，且没有 422 第 1 节舍弃的活跃中心。上述一对属于同一类，分给同一个中心 $i_0$。该中心本身也分给自己，并有 $x_{i_0}\in[\epsilon,u]$。因此在 $D$ 中满足这些条件的中心的期望数至少为 $c_1-o_*(1)$，其中 $c_1>0$ 与 $K$ 无关。

现在对每个保留中心只检查以下局部事件。中心位置在 $[\epsilon,u]$，分给自己的点包含自身，另有一对分给它的点（可含中心）都在 $(0,u]$，且对数位置相差至少 $\eta$。该事件足以覆盖上一段所数的中心。给定中心位置及符号后，用 422 第 2 节的归属比较与式 (4)。对固定 $K$，除去求和积分为 $o_m(1)$ 的误差，近似批必有 $q_{i_0i_0}^s=1$ 被保留，且有两个比例均至少为 $\epsilon/(2u)$，其对数相差至少 $\eta/2$。这里仅需要比较固定至多 $D_K$ 个点，相差条件放宽后无需对其边界作无原子假设。

令 $\eta_0=(\epsilon/(2u))\min(1,e^{\eta/2}-1)>0$。在归一化后的 [423](423-ray-payment.md) 记号中，令 $\mathcal R$ 为具有两个值都至少为 $\eta_0$、差至少为 $\eta_0$ 的批类型。上一段转移来的批最大比例已为 1，故速率不变。把中心位置的积分长度上界为 $u$，用 422 式 (3)，得
$$
 \mathbb E\left[\mathbf1_D\sum_{r\in\mathcal R} l_r\right]\ge c_1/u-o_*(1).\tag{1}
$$
这里下界针对生成一批的速率，避免按一批里可选的伙伴数重复计入。

## 3　统一截断

由 422 式 (5)，$\limsup_m\mathbb E B$ 一致有界，且对任意事件 $S$，
$$
 \mathbb E[\mathbf1_S\sum_r l_r]\le
 \mathbb E[\mathbf1_S\Lambda]\le C\sqrt{\Pr(S)}+o_*(1).
$$
后一式用 420 式 (1)。因此可先取小的固定 $\delta>0$，再取大的固定 $B_0$，从 (1) 去掉 $\Lambda>h-\delta$ 或 $B>B_0$ 的环境，仍保留固定正下界。这里用 [424 第 1 节](424-terminal-formula.md) 的窄带估计和 Markov 不等式。再去掉 $B_r>L_0$ 的类型，代价至多 $\mathbb E B/L_0$。取 $L_0$ 充分大，仍有至少 $c_1/(2u)-o_*(1)$ 的速率。

由 423 第 4 节，这些类型都有 $L_r-\max_j j q_{rj}\ge\eta_0$。应用其式 (2) 并在剩余环境使用非负性，得到
$$
 \mathbb E[\mathbf1_D(\Lambda-h\Psi)]\ge c_2-o_*(1),\qquad c_2>0 .
$$
由 424 式 (2) 得 $\liminf_m(1-hF_R(\alpha))\ge c_2$，因为左端与 $K$ 无关。这就给出 417 的结论及其子列推论。
