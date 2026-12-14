# 441　后续下标的相关矩阵估计

2026-12-14。解析推导，待独立复核。沿用 [439](439-neighbour-times.md) 和 [440](440-median-time.md)，记
$$
 p=\lceil30/\gamma\rceil,\qquad \rho=a^{-\lambda},\qquad
 a\ge A,\qquad a<e_0\le a+C_\gamma a^{1/2+\gamma/2} .
$$
设 $R$ 是确定性下标集，每个 $i\in R$ 满足 $T_i-\Delta(T_i)\ge e_0$。下文 $R(x)$ 有自变量时仍表示正态风险率。写
$$
 M_R(s)=e^s\sum_{i\in R}w_i\mathbf1_{\{W_i\ge s\}} a_i a_i^\top .
$$
主张除去概率至多 $C a^{-10p}$ 的一个事件，对 $a/2\le s\le e_0$ 同时有
$$
 \boxed{\qquad
 \|M_R(s)\|_{\rm F}\le \rho H_R(s)+a^{-10p}.
 \qquad}\tag{1}
$$

## 1　中间大小的相关

若 $I$ 的每个下标都满足 $U_i\ge a$，由 439 式 (1) 得到
$$
 \sum_{\substack{i,j\in I:\ \rho<r_{ij}<1/P}}
 w_iw_j e^{(5/2)ar_{ij}}
 \le \exp(P-a^{1-\lambda}/2) .\tag{2}
$$
因为 $U_{ij}^{-\lambda}\le\rho$，每项至少省下 $ar_{ij}/2$ 的指数。这一步允许 $I$ 包含本段要结束的下标。

对 $s\in[a/2-1,e_0]$，由 [332 式 (3)](../331-339/332-smoothed-count.md)，
$$
 e^{2s}\Pr(W_i\ge s,W_j\ge s)
 \le C(1+s)\exp(2sr_{ij}/(1+r_{ij}))
 \le C a e^{(5/2)ar_{ij}} .
$$
故在 $\|M_R(s)\|_{\rm F}^2$ 展开中，相关介于 $\rho$ 和 $1/P$ 的项，即使去掉因子 $r_{ij}^2$，总期望也小于 $a^{-100p}$，对充分大的 $P$ 成立。这里用了 $U_i\ge T_i$。

## 2　强邻项

对固定 $s$，令 $q_i=e^s w_i\mathbf1_{\{W_i\ge s\}}$。将 $i\in R$ 中 $N_i(s)\ge s^{-100p}$ 的列为例外。由 440 式 (3)，例外的 $q_i$ 之和的期望至多 $C s^{-100p}$，因为 $e^s\Pr(W_i\ge s)=1$。故除去概率至多 $C a^{-40p}$ 的事件，例外的总和至多 $a^{-50p}$。再用 [306 式 (4)](../305-309/306-smoothed-maximal.md) 去掉 $\mathcal M>a^{12p}$，概率至多 $e a^{-12p}$。即得
$$
 \sum_{\substack{i,j\in R:\ r_{ij}\ge1/P}}q_iq_j
 \le\mathcal M(s^{-100p}+a^{-50p}) .
$$
第一项来自非例外 $i$ 的邻域得分，第二项来自例外 $i$。

## 3　整个时间段

只在 $\lfloor a/2\rfloor,\ldots,\lfloor e_0\rfloor$ 上用上两节。对第 1 节中去掉 $r_{ij}^2$ 的和用 Markov 不等式，门槛取 $a^{-40p}$。所需网格点总数至多 $2a$，故总失败概率至多 $C a^{-10p}$。从任意 $s$ 的左整数点移到 $s$，每项 $q_i$ 至多乘 $e$。因此在整个时间段，$r_{ij}>\rho$ 的有序对的 $q_iq_j$ 总和至多 $a^{-20p}$。其余部分在
$$
 \|M_R(s)\|_{\rm F}^2=\sum_{i,j\in R}q_iq_j r_{ij}^2
$$
中至多贡献 $\rho^2 H_R(s)^2$。开平方得 (1)。证明没有对邻项个数使用上界。
