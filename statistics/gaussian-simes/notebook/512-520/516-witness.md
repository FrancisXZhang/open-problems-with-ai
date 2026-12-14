# 516　从原表的一个成功集合到代表表

2026-12-14。局部证明草稿，待独立复核。用 [513](513-disagreement.md) 的 $I,s,f,D,M,K_T$。本篇无需条件独立。以下证明可以固定 $b,\beta>0$，使得
$$
 \mathbb E[I f\mathbf1_{M^c}]=o(D),\qquad
 \Pr(K_T)\le P+C D \tag{1}
$$
对所有充分小的固定 $k$ 成立。先固定参数，再令 $\Delta\to0$。

## 1　算出可用的余量

在 $I=1$ 时按固定顺序选一个成功集合，各组入选比例为 $q_j$，其入选总重为 $q=\sum_j W_j q_j>0$。每位入选者 $p_i\le\alpha q$。取小常数 $\tau>0$，分为
$$
 A=\{j:q_j\ge\tau\},\qquad
 d=\sum_{j\in A}W_j(1-q_j),\qquad
 e=\sum_{j\notin A}W_jq_j\le\tau .
$$
于是 $q=W(A)-d+e$。当 $A$ 非空，把在 $A$ 每组都抽到入选者的表称为符合选择的表。这类表的概率至少为 $\tau^n$，也至少为 $1-d/\lambda$。每张这样的表都有
$$
 \psi_T\ge\alpha(d-e). \tag{2}
$$
固定 $b=\alpha_0\lambda/4$，$\beta=\tau^n$。约定 $\tau$ 足够小使 $\tau\le\min(\lambda/8,1/4)$。

若 $A=\varnothing$，则 $q\le\tau$。取 $\tau\le q_0$，$k\le k_0$，使用 [515](515-small-shares.md) 式 (3)，$I=1,A=\varnothing$ 对 $\mathbb E[I f]$ 及 $\Pr(I=1,K_T)$ 的贡献均为 $o(D)$。因为前者可用未拒绝的 $T$ 计数，后者有 $\psi_T\le k_0$。

## 2　当 $A\ne\varnothing$ 且 $d\ge2e$

由 (2)，$f\le d/\lambda$ 且至少 $\beta$ 比例的表有 $\psi_T\ge\alpha_0 d/2\ge b f$。只要 $f>0$ 就在 $M$ 中。

若 $K_T$ 也发生，取定义中的 $x$。因为 $x\le f$，另抽一表 $B$，以至少 $\beta$ 的概率有 $\psi_B\ge bx$。所以这一部分对 $\Pr(I=1,K_T)$ 的贡献至多为 $C_b kD/\beta$，由 [514](514-radial-gaps.md) 式 (3) 得到。这里允许 $x$ 随 $T,Y$ 而变。

## 3　当 $A\ne\varnothing$ 且 $d<2e$

此时 $0<e\le\tau$。以至少 $e$ 的概率从 $A$ 之外抽到一位入选者，且以至少 $1-2e/\lambda\ge 3/4$ 的独立概率符合 $A$ 上的选择。前一个下界来自入选代表总权重的期望。因此
$$
 \Pr_B\{\psi_B\ge\alpha_0\lambda/2\mid Y\}\ge e/2 .
$$
若在 $A$ 之外抽到的一位入选者属于组 $j$，用 $A\cup\{j\}$ 即有余量至少 $\alpha(W_j+d-e)\ge\alpha_0\lambda/2$。由 515 式 (1)，在本节情形下，对任意预先规定的固定 $C_*>0$，取 $\tau$ 足够小即有
$$
 \Pr_{Y,T}\{I=1,\ A\ne\varnothing,\ d<2e,\ |\psi_T|\le C_* e\}=o(D). \tag{3}
$$
下文只需 $C_*=4$。应用 515 时取 $w=e/2$，$C_1=8$，故选 $\tau$ 不依赖 $\beta$ 和 $k$。

先看 $K_T$。若 $x>2e/\lambda$，则 $\Pr_B(\psi_B<-kx\mid Y)\ge x$ 保证有一张符合选择的表也满足 $\psi_B<-kx$。由 (2) 得 $kx<e$。若 $x\le2e/\lambda$，则 $kx\le e$，只需 $k\le\lambda/2$。两种情形都由 (3) 控制。

最后看 $f$ 在 $M^c$ 上的贡献。

* 若 $f>4e/\lambda$，至少 $f/2$ 比例的表符合选择却未拒绝。它们有 $-e\le\psi_T<0$，由 (3) 得这部分的 $\mathbb E[I f]$ 为 $o(D)$。
* 若 $0<f\le4e/\lambda$ 且 $M$ 未发生，至少 $3/4-\beta\ge1/2$ 比例的表符合选择且 $\psi_T<b f$，故 $-e\le\psi_T<4be/\lambda\le e$。由 (3) 得这部分的概率即为 $o(D)$。

在 $I=0$ 时，$K_T$ 的概率贡献至多为 $P$。三节相加得 (1)。
