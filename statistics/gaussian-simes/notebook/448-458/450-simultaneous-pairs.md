# 450　同一档上两批检验的共同贡献

2026-12-14。解析推导，待独立复核。取 [448](448-variable-neighbours.md) 的条件，可使用 [449](449-median-schedule.md) 的截止时间。记
$$
 p=\lceil30/\gamma\rceil,\quad a\ge A,\quad
 a<e_0\le a+C a^{1/2+\theta+\gamma/2},\quad
 \rho=a^{-\lambda},\quad\eta=P^{-1/4}.
$$
令 $J,R$ 为不交的确定性集合，$I=J\cup R$。要求 $T_i\ge a$ 对 $i\in I$ 成立，且 $T_j-\Delta(T_j)\ge e_0$ 对 $j\in R$ 成立。记 $R(x)=T'(x)=\phi(x)/\bar\Phi(x)$，有自变量时表示正态风险率。以下使用两种得分
$$
 q_i(s)=w_i e^s\mathbf1_{\{W_i\ge s\}},\qquad
 Q_i(t)=w_i e^t\exp[-R(z(t))(z(t)-|Z_i|)_+/\eta].
$$

## 1　两项同时超过门槛

除去概率至多 $C a^{-10p}$ 的一个事件，同时有 $\mathcal M\le a^{12p}$ 及
$$
 \sum_{i\in I,\ j\in R:\ r_{ij}>\rho}q_i(s)q_j(s)
    \le a^{-30p}\qquad (a/2\le s\le e_0),\tag{1}
$$
$$
 \sum_{i\in I,\ j\in R:\ r_{ij}>\rho} Q_i(t)Q_j(t)
    \le a^{-20p}\qquad (a\le t\le e_0).\tag{2}
$$

先看 $s$ 为 $\lfloor a/2\rfloor,\ldots,\lfloor e_0\rfloor$ 中的整数。中间相关 $\rho<r=r_{ij}<a^{-\theta}$ 满足
$$
 r>U_{ij}^{-\lambda},\qquad \min(U_{ij}r,r^{-\kappa})\ge ar .
$$
因为 $U_{ij}\ge a$，且 $r^{-1/\theta}>a$。所以 448 式 (1) 给出
$$
 \sum_{\substack{i\in I,\ j\in R\\ \rho<r_{ij}<a^{-\theta}}}
 w_iw_j e^{(5/2)ar_{ij}}\le \exp(P-a^{1-\lambda}/2).
$$
由 [332 式 (3)](../331-339/332-smoothed-count.md)，
$\mathbb E[q_i(s)q_j(s)]\le C a w_iw_j \exp(2sr_{ij}/(1+r_{ij}))$，
其中 $2s\le(5/2)a$。由 $a^{1-\lambda}\ge A^{1-\lambda}\ge P^{100}$，中间相关部分的总期望至多 $a^{-100p}$。

对 $r_{ij}\ge a^{-\theta}$，固定的是后续批中的 $j$。若
$\sum_{i\in I:r_{ij}\ge a^{-\theta}}q_i(s)\ge s^{-100p}$，将 $j$ 列为例外。由 449 式 (1) 对 $j$ 条件化，例外 $j$ 的 $q_j(s)$ 之和的期望至多 $C s^{-100p}$。这里用的是对全部下标的邻项界，因此另一端 $i$ 可以属于当前批。例外总重超过 $a^{-50p}$ 的概率为 $O(a^{-50p})$。

对中间相关和也用 Markov 不等式，门槛取 $a^{-40p}$。再用 [306 式 (4)](../305-309/306-smoothed-maximal.md) 去掉 $\mathcal M>a^{12p}$。在剩余样本上，强相关部分至多 $\mathcal M(s^{-100p}+a^{-50p})$。全部整数点数至多 $2a$，且从左整数点移动到 $s$ 每项最多增大到 $e$ 倍，故 (1) 及其失败概率界成立。

## 2　从硬门槛到软门槛

由 $T$ 凸，
$$
 Q_i(t)\le w_i e^t \exp(-(t-W_i)_+/\eta).
$$
对 $W_i<t-\log a$ 的项，按 $t-W_i\in[\log a+j,\log a+j+1)$ 分层，$j=0,1,\ldots$。第 $j$ 层权重之和至多 $\mathcal M e^{-t+\log a+j+1}$，即使指数右侧大于 1 也成立。于是这些项的 $Q_i(t)$ 之和至多
$C\mathcal M a^{1-1/\eta}$。同样从 0 开始分层可得所有项的总得分至多 $C\mathcal M$。剩余每项 $Q_i(t)\le a q_i(t-\log a)$。在 (1) 中取 $s=t-\log a\ge a/2$，(2) 左边至多
$$
 a^2 a^{-30p}+C\mathcal M^2 a^{1-1/\eta}\le a^{-20p}
$$
对充分大 $P$ 成立，因为 $p$ 固定、$\eta\to0$。

## 3　后续检验的矩阵

同一事件上，取 (1) 中 $i,j\in R$，对 $a/2\le s\le e_0$ 有
$$
 \left\|\sum_{j\in R}q_j(s)a_j a_j^\top\right\|_{\rm F}
 \le \rho H_R(s)+a^{-15p} .\tag{3}
$$
平方后展开，每对乘上 $r_{ij}^2$，相关不超过 $\rho$ 的部分至多 $\rho^2 H_R(s)^2$，其余用 (1)。式 (3) 用于比较平滑前后的得分，式 (2) 则用于挑选可保留的当前项。
