# 1126　水平在紧区间上时，两组不需要任何权重下限

2026-12-15。解析证明草稿，待独立复核。证明用到 [1123](1123-strip-paths.md)、[1124](1124-light-reduction.md)、[1125](1125-light-window.md)。对于两组权重均不趋零的情形只需 [1096](../1093-1097/1096-lifting.md) 的紧区间结论，也可直接用 [1121](../1116-1122/1121-all-group-levels.md)。

## 1　定理

固定 $0<\alpha_-\le\alpha_+<1$。存在 $\epsilon>0$，只依赖这两个端点，使得对任意有限个联合高斯标准边际、任意正权重 $w_i$ 合计为 1，只要可以分为两组，各组内任意两项满足 $|\rho_{ij}|\ge1-\epsilon$，就对每个 $\alpha\in[\alpha_-,\alpha_+]$ 有
$$
 \boxed{\quad
 \Pr\{\exists S\ne\varnothing:\ G(|Z_i|)\le\alpha\sum_{j\in S}w_j
                           \text{ 对每个 }i\in S\}\le\alpha .
        \quad}                                                      \tag{1}
$$
其中 $G(x)=2\bar\Phi(x)$。允许任意跨组相关及奇异情形。等号恰在各组内 p 值相同，两个代表的相关绝对值为 0 或 1 时成立。具体半径未确定。

## 2　缩减到极限中的两个方向

若所称等号配置成立，合并相同 p 值后为一个均匀 p 值，或两个独立均匀 p 值。后者权重为 $1-w,w$ 时，拒绝概率为
$t+\beta-t\beta+(\alpha-t)(\alpha-\beta)=\alpha$，其中 $t=\alpha(1-w),\ \beta=\alpha w$。

反设存在一列组内最小绝对相关趋于 1 的其他配置，拒绝概率至少为 $\alpha$。取子列使小组总权重 $w$ 收敛。若极限为正，用 1096 第 4 节，将极限权重与本篇固定水平紧区间代入两组结论，就已严格。故只需考虑 $w\to0$。按 1124 第 1 节调号并选择变量。因组内距离趋零，取子列可令所有 $r_j=\operatorname{Corr}(X,Y_j)$ 一致趋于同一个 $r$。若 $|r|=1$，由 $\max_i d_i\to0,\ \sigma\to1$，两组合在一起的最小绝对相关也趋于 1，用 [1114](../1108-1115/1114-all-levels-tight.md) 得矛盾。余下可取 $h<1$ 使 $|r_j|\le h$。

沿用 1124 的全部记号。由 $a,c$ 落在 $(0,\infty)$ 的固定紧区间，
$$
      G(v_*)=G(c/\sigma)\le t-c_0 D,\qquad
      \Pr(x<u)=1-G(a/\sigma)=1-\alpha+O(D),                        \tag{2}
$$
其中 $c_0>0$。第一式由 $1/\sigma-1\ge D/2$ 及密度下界得出。

## 3　非零极限相关与零极限相关

若 $r\ne0$，则 $\min_j|r_j|b\to\infty$，1123 给出 $\Pr(S,x<u)=o(\beta)$。由 1125，$\Pr(J)\le\beta(1-\kappa)+o(\beta)+o(D)$。代入 1124 式 (1) 和本篇式 (2) 就得到
$$
       \Pr(F)\le\alpha-c_0D-\kappa\beta+o(D)+o(\beta)<\alpha
$$
对充分靠后的项成立。

若 $r=0$，令
$$
 M_2=\sum_j\omega_j\min(1,b^2r_j^2),\qquad
 W_0=\sum_{|r_j|b\le u/4}\omega_j W_j,\qquad E_b=e^{-b^2/8}.
$$
由 1123 有
$$
    \Pr(S,x<u)\le\beta\big(1-\alpha+O(D)-c_1 M_2-c_2 E_b W_0\big).
$$
对未计入 $W_0$ 的行，$\min(1,b^2r_j^2)$ 有固定正下界，且 $W_j\le1$。故 $W\le W_0+C M_2$，可以减小常数，把最后两项合为 $-c_3(M_2+E_b W)$。另一方面，
$$
   R_2\le \max\{b^{-2},\max_j r_j^2\}\,M_2=o(M_2),\qquad
   \beta=G(b)=o(E_b).
$$
所以 1125 的 $O(\beta R_2+\beta^2 W)$ 及 1124 的 $O(\beta W e^{-2b^2})$ 加起来为 $o(\beta(M_2+E_b W))$。所有 $O(\beta D)$ 项都是 $o(D)$。最终
$$
      \Pr(F)\le\alpha-\tfrac12 c_0D
                         -\tfrac12 c_3\beta(M_2+E_b W) .            \tag{3}
$$
若这三种损失都为零，则 $D=0$ 给出大组全部相同，$W=0$ 给出小组全部相同，$M_2=0$ 给出组间独立。这正是已排除的等号配置。否则 (3) 严格，矛盾。

因此 (1) 及等号分类成立。证明允许组内成员数与秩一起增长。它用到的 $a$ 的正下界和有限上界都依赖水平区间。不能从本篇推断对所有 $\alpha$ 共用同一个半径。
