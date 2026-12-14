# 483　先固定首次越界，再选择分段

2026-12-14。解析证明草稿，待独立复核。沿用 [478](478-late-crossings.md) 的 $A,D,h,H_*$。本篇给出与分段无关的选取规则。

## 1　公共门槛

固定足够小的 $0<\epsilon<1/100$。后续所有 $o(1)$ 均先固定 $\epsilon,H_*,\xi$ 及由它们确定的参数，再让 $A\to\infty$。取
$$
 \eta=\epsilon^3,\quad P=\epsilon^{-2},\quad B=\epsilon^{-2},\quad
 \delta=\epsilon^4,\qquad u_i=s_i+1+M ,
$$
其中 $s_i$ 由 [479](479-convex-deadline.md) 选定。用 [482](482-future-smoothing.md) 的 $Q_i(t)$ 和 $S_I(t)$。取固定正整数 $M$ 足够大，使
$$
 P e^{-M(1/\eta-1)}/(1-\eta)\le\epsilon/10 .\tag{1}
$$
在 $\mathcal M\le P$ 上，每一时刻满足 $W_i<t-M$ 的全部 $Q_i(t)$ 之和至多为 (1) 左边。事实上 $Q_i(t)\le q'_i$，而第 482 篇中单项积分的非零部分须有 $v>M/\eta$。其余各项满足 $Q_i(t)\le e^M q_i(t-M)$，此处 $t\ge A>M$。另外所有 $S_I(t)\le\mathcal M/(1-\eta)$。

取 [479 式 (4)](479-convex-deadline.md) 的例外事件，令 $l=\epsilon/10$。在其外，所有 $t\ge A$ 同时满足
$$
 S_{\{i:u_i\le t\}}(t)\le\epsilon/10+l/(1-\eta)<\epsilon/3
 \quad\text{若 }\mathcal M\le P .\tag{2}
$$
这是因为 $v\le M/\eta$ 时被积分的时间至少为 $t-M\ge s_i+1$。上述两个例外条件的并集概率 $O(\epsilon^2)$。

从 $A$ 到 $\max(A,\max_i u_i)$ 取等距网格，含两端，间距至多 $\epsilon/2$，取能满足该条件的最少等分数。退化区间只取一个点。令 $u$ 独立均匀分布在
$$
 [u_-,u_+]=[(1-2\epsilon)h,(1-\epsilon)h].
$$
在网格上找**全体**软得分 $S(t)$ 首次达到 $u$ 的点 $\tau$。若不存在则记为无穷。在上述例外之外，任一 $t\ge A$ 的原始 $H(t)\ge h$ 都保证 $\tau<\infty$。确实晚于所有 $u_i$ 的计数已由 (2) 排除，向左取网格点损失至多因子 $e^{-\epsilon/2}$。下文只考虑此固定网格，所有 $\tau$ 的计算都包含全部下标。

## 2　选择一组分点

取正整数 $n$，稍后确定。对 $d\in\{d_1,\ldots,d_n\}$，其中 $d_j=32^{1-j}/8$，再取相位 $\theta\in[0,1)$。用所有满足
$$
 a^d=\theta+k,\qquad k\in\mathbb Z,\quad \theta+k>0
$$
的分点，从 $A$ 左边最近的一个（含相等）开始，到严格超过最后网格点为止。相邻点记为 $a,b$。对有限个 $d$ 一致有
$$
 a_{\rm first}/A\to1,\qquad b-a=O_d(a^{1-d}),\qquad b-a\ge1
$$
对充分大 $A$ 成立。相应网格分配给左闭右开段 $[a,b)$，各段内网格点数至多 $a^2$。定义
$$
 J=\{i:a\le u_i<b\},\quad R_0=\{i:u_i\ge b\},
 \quad I=J\cup R_0,\quad F=\{i:s_i\ge a+a^{1-d/16}\}.
$$
充分大时 $F\subset R_0$。以前的项满足 $u_i<a$。由 (2) 它们的贡献小。接下来只在有 $\tau$ 的那一段上估计 $R_0\setminus F$。

## 3　中间一批只在首次越界处计一次

取 $d$ 均匀分布在上述 $n$ 个值上，$\theta$ 独立均匀。固定样本与 $u$，设 $\tau=t<\infty$ 且 $\mathcal M\le P$。此时 $t$ 与分点的随机性无关。给定 $d$，$b^d-t^d$ 在 $(0,1]$ 均匀。除去概率 $\lambda$，其中 $0<\lambda<1$，有 $b-t\ge\lambda t^{1-d}$，用 $d\le1$ 及均值定理。于是
$$
 i\in R_0\setminus F \quad\Longrightarrow\quad
 \lambda t^{1-d}\le u_i-t\le 2 t^{1-d/16}.
$$
固定 $\lambda,n$ 后，对充分大 $A$ 以上 $n$ 个区间两两不交，因为 $d_{j+1}<d_j/16$。因此
$$
 \Pr_{d,\theta}\{S_{R_0\setminus F}(t)>\epsilon/3\}
 \le\lambda+\frac{3P}{n\epsilon(1-\eta)} .\tag{3}
$$
取 $\lambda=\epsilon^2$，再取 $n$ 使第二项至多 $\epsilon^2$。对样本和 $u$ 取平均，就可固定一组 $d,\theta$ 使该例外与 $\{\tau<\infty,\mathcal M\le P\}$ 的交概率至多 $3\epsilon^2$。不要求分点对每个 $u$ 分别有效。

**要点。** $R_0\setminus F$ 的质量本身可以很大。以上只控制它在全系统首次越界时的得分。后面替换各段时，较早的原始检验必须仍使用全部 $S$ 和同一个高度 $u$。
