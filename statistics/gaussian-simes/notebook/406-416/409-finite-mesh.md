# 409　从少量检查点接到最小的 p 值

2026-12-14。局部解析证明草稿，待独立复核。接 [408](408-pair-path.md)。这里不假定组间平方平均趋零。全篇可只取任意确定性子集 $I$，权重仍为 $1/m$，记其和为 $\beta\le1$，$H,D$ 也只加这部分项。用 $1<h_-\le h=1/\alpha\le h_+<\infty$。

## 1　单个检查点的比较

取 $U_0=T/\log T$，$b^2=1-(\log T)^2/T$，$b>0$。令
$$
 B_t=P_b H_t=\frac{e^t}{m}\sum_{i\in I}
 \Pr_N\{|bZ_i+\sqrt{1-b^2}N|\ge z(t)\}.
$$
$N$ 为另取标准正态，每项单独积分。记 $C_t$ 为 [333 第 2 节](../331-339/333-window-bound.md) 的偶凸切线延长，对 $U_0\le t\le V$ 一致有
$$
 0\le B_t\le C_t,\qquad \mathbb E(C_t-B_t)=o(1),
 \qquad \mathbb E(D_t-B_t)_+=o(1).\tag{1}
$$
前两项由该篇的单项界及 $(1-b^2)z(t)^2\ge\log T$ 得到。下面验证第三项，特别是未截断的 $B_t$ 可以用作上界。

由 [403 第 2 节](../398-405/403-prefix-equivalence.md) 的层集表示，有概率测度 $\pi_t$ 使 $B_t=\int H_s\,d\pi_t(s)$。具体地，令 $g(x)=e^t\Pr(|bx+\sqrt{1-b^2}N|\ge z(t))$。在 0 放质量 $g(0)$，把 $G(x)\,dg(x)$ 经 $s=-\log G(x)$ 推前。若 $S\sim\pi_t$ 且 $U$ 为独立单位指数，则
$$
 z(S+U)\ \stackrel{d}=\
 |b z(t+U')+\sqrt{1-b^2}N|,
$$
右侧 $U'$ 为与 $N$ 独立的单位指数。事实上左侧是对标准正态绝对值在超过 $z(S)$ 的条件分布作混合，故相对原绝对值密度为 $g$。右侧用二元正态条件分布得到同一密度。

一方面，403 第 2 节给 $\Pr(S>t)\le 2\exp(-(1-b)z(t)^2/(2(1+b)))=o(1)$。另一方面，$z$ 递增且凹，Mills 界给
$$
 \mathbb E|z(S+U)-z(t)|
 \le (1-b) z(t)+1/z(t)+\sqrt{1-b^2}\,\mathbb E|N|
 =O((\log T)^2/\sqrt T).
$$
当 $S<t/2$ 且 $U\le t/4$ 时，$z(t)-z(S+U)\ge c\sqrt t$。所以 $\Pr(S<t/2)\le C'(\log T)^2/\sqrt{Tt}+e^{-t/4}$。在 $S\ge t/2$ 时，$z(S+U)-z(S)\le U/z(t/2)$。把 $S<t/2$ 上的 $|z(t)-z(S)|$ 用 $z(t)$ 控制，得
$$
 \mathbb E|z(S)-z(t)|=O((\log T)^2/\sqrt T).
$$
于是由 408 式 (1)、(4)，对 $s\le t$ 积分 $\mathbb E|D_s-D_t|$ 所得为 $o(1)$，因为 $\min_g\sigma_g\sqrt T/(\log T)^2\to\infty$。对 $s>t$ 只用 $\mathbb E D_t\le1$。代入 $B_t\ge\int D_s\,d\pi_t(s)$ 即得 (1)。

## 2　检查点上的停止

用间距不超过 $1/T$ 的等距网格分别覆盖 $[0,U_0]$ 和 $[U_0,V]$，每段取使间距达标的最少等分数。取固定小量 $\epsilon>0$，$h_- -3\epsilon>1$。在后一段用 408 式 (6) 取 $\eta=\epsilon^6$，代表点按时间排列。可再加固定个数的指定时刻。记所得点为 $t_1<\cdots<t_k$，$l=h-3\epsilon$，
$$
 K_0=\mathbb R^d,\qquad K_j=K_{j-1}\cap\{C_{t_j}<l\},
 \qquad A=K_k^c .
$$
这里在生成所有检验的标准高斯空间 $\mathbb R^d$ 中取集合。由 408 第 4 节，前段最大截断计数至多 $\beta+o_{\Pr}(1)$。后一段除去概率至多 $C'\epsilon^2+o(1)$ 的事件，每个细网格点与其代表的截断得分相差至多 $\epsilon$。在固定 $\epsilon$ 下代表数有界，用 (1) 可使全部代表处 $D_t\le C_t+\epsilon/2$，失败概率 $o(1)$。再用 407 式 (1) 及细网格间的 $e^{1/T}$ 倍上界，得
$$
 \Pr\{\sup_{0\le t\le V} H_t\ge h,\ K_k\}
 \le C'\epsilon^2+o(1).\tag{2}
$$

置 $B_{t_0}=\beta$，对本次检查记
$$
 J_j=\mathbb E[\mathbf1_{K_{j-1}}(B_{t_{j-1}}-B_{t_j})]\ge0.
$$
这是 [393 式 (2)](../390-397/393-moving-noise.md) 的固定噪声版本，按每一个下标都有非负性。逐次分出离开区域上的得分，用 (1) 控制有限次延长误差，在末次用 $\mathbb E[\mathbf1_{K_k}H_V]\le\mathbb E[\mathbf1_{K_k}B_{t_k}]$，得到
$$
 l\Pr(A)+\sum_{j=1}^k J_j+\mathbb E[\mathbf1_{K_k}H_V]\le\beta+o(1).\tag{3}
$$
同一比较对任意前缀也成立，故全部 $\Pr(K_j)$ 有仅依赖 $h_-$ 的正下界，先令 $\epsilon$ 足够小再取充分大的 $T$。

## 3　最后一段

$H_t$ 若在 $T+\log h$ 后过线，至少一项在 $T+\log h$ 处已经足够过线。故最后一段用 [331 式 (1)](../331-339/331-terminal-window.md)，起点 $V$，终点 $T+\log h$，初始区域 $K_k$，小参数取 $(\log T/T)^{1/3}$。得到
$$
 h\Pr\{K_k,\ \sup_{t\ge V}H_t\ge h\}
 \le\mathbb E[\mathbf1_{K_k}H_V]+o(1).
$$
合并 (2)、(3) 得
$$
 \boxed{\quad h\Pr(\sup_{t\ge0}H_t\ge h)
 \le\beta-\sum_j J_j+C'\epsilon+o(1).\quad}\tag{4}
$$
$C'$ 与 $\epsilon$ 无关，$o(1)$ 可依赖固定的 $\epsilon$。先令 $T\to\infty$ 再令 $\epsilon\downarrow0$，得 406 式 (3) 第一行及任意子集的原权重版本。该论证没有把真实计数的下水平集假设为凸集。
