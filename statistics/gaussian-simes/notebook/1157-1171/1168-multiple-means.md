# 1168　多个集中组和权重趋零的有限个外部项，内点水平

2026-12-15。解析证明草稿，待独立复核。推广 [1148](../1143-1156/1148-exterior-means.md) 的均值比较。

## 1　设定与目标

有固定 $r\ge1$ 个非空组 $D$，每组总权重 $w_D\ge\mu>0$。还有至多 $k$ 个外部单项 $Y_j$，总权重趋于零。所有权重正、合计为 1，单项权重记为 $w_i$，集合总权重记为 $w(S)$。观测联合高斯、单项标准正态。每组调号后直径趋零，各组的项数和秩可变。令 $0<\alpha\to\alpha_*\in(0,1)$，
$$
     z(q)=G^{-1}(\alpha q),\quad a=z(1),\quad
     M_D=\sum_{i\in D}\frac{w_i}{w_D}Z_i,\qquad
     d_D=1-\operatorname{Var}(M_D),\quad X_D=M_D/\sqrt{1-d_D}.
$$
成功要求集合内全体观测的绝对值至少为 $z(w(S))$。记 $F$ 为存在成功集的事件，$F_M,F_X$ 分别用 $M_D,X_D$ 替换每组内全部成员，保留各外部项。置
$$
      H_i=Z_i-M_D\quad(i\in D),\qquad
      V=\sum_D w_D d_D=\sum_D\sum_{i\in D}w_i\operatorname{Var}H_i .
$$
最后一式是组内平方差分解。组内直径趋零保证 $\max_i\operatorname{sd} H_i\to0$。有
$$
          \Pr(F\setminus F_M)=o(V),\qquad F_M\subseteq F_X .          \tag{1}
$$
若每对不同代表之间的相关都趋零，且每个代表与每个外部项的相关绝对值最终至多为某个 $h<1$，则对某固定 $c_0>0$，最终
$$
                      \Pr(F)\le\Pr(F_X)-c_0 V .                      \tag{2}
$$
没有外部项时相关限制自然省略。

## 2　选中至少一个组的情况

取固定 $e>0$，使 $e\le a$ 且 $2 e\lambda(a)\le\mu$，其中 $\lambda=g/G$。令
$$
                 T=\sum_D\sum_{i\in D}w_i|H_i|
                                         \mathbf1_{\{|H_i|\ge e\}} .
$$
对 $F\setminus F_M$ 中的成功集 $S$，记其外部部分为 $Q$，组内比例为 $p_D=w(S\cap D)/w_D$，$q=w(S)$。选出 $|M_D|\ge z(q)-e$ 的组，记组集 $\mathcal D$。对每个选中组由 [1093 式 (1)](../1093-1097/1093-group-means.md)，
$$
              |M_D|\ge z(q)-2 e(1-p_D)-4T/\mu .
$$
没有被选出的所有组对 $S$ 的贡献合计至多为 $T/e$。令
$$
   u=w(Q)+\sum_{D\in\mathcal D}w_D,\quad
   l=\sum_{D\in\mathcal D}w_D(1-p_D),\quad p=q-u+l .
$$
若 $\mathcal D$ 非空，$u\ge\mu$，由 $-z'(v)=\alpha/g(z(v))$ 在 $(0,1]$ 上至少为 $1/\lambda(a)$ 而在 $[\mu,1]$ 上至多为 $1/(\mu\lambda(a))$，
$$
                   z(q)\ge z(u)+l/\lambda(a)-p/(\mu\lambda(a)).
$$
所以选中各组均有 $|M_D|\ge z(u)-C T$，$Q$ 中的外部项也有 $|Y_j|\ge z(u)-C T$。因 $F_M$ 失败，存在这批坐标中的某个 $W$ 满足
$$
                         z(u)-CT\le |W|<z(u).
$$
共有固定有界个 $W,u$ 的选择。每个 $W$ 的标准差最终在 $[1/2,1]$ 内，$z(u)\le z(\mu)$ 一致有界。将所有 $H_i$ 向 $W$ 投影，在 $|W|<z(u)$ 内，用独立于 $W$ 的残差绝对值加 $C\operatorname{sd}H_i$ 放大 $|H_i|$，相应 $T$ 上界的期望为 $o(V)$。这使用正态一次尾矩，完全同 1148 第 1 节。再用 $|W|$ 的密度上界得到概率 $o(V)$。这里要允许 $W$ 是未达到新门槛的外部项。

## 3　没有选中组的情况

每个 $|M_D|<z(w_D)\le z(\mu)$，且所有入选组员都满足 $|H_i|\ge\kappa z(q)$，$\kappa=e/(e+\sup z(\mu))$。至少有一个组员入选，否则 $F_M$ 也成立。令
$$
       N=\alpha\sum_D\sum_{i\in D} w_i
               \frac{\mathbf1_{\{|H_i|\ge\kappa a\}}}{G(|H_i|/\kappa)} .
$$
组内成员在成功集中的总质量占比至多为 $N$。如 [1143 第 2 节](../1143-1156/1143-exterior-cutoffs.md)，若 $N<1/2$ 则 $Q$ 非空且其中有未达到 $z(w(Q))$ 的成员，离该门槛的距离至多 $2N/a$。该篇的证明只需上述占比界和 $Q$ 单独失败。无需所有 $H_i$ 取自同组，所用权重和至多为 1 即可。按 1148 第 1 节将尾矩的二次幂换为四次幂，得 $O(\sum_{D,i\in D}w_i(\operatorname{Var}H_i)^2)=o(V)$。证明 (1)。

## 4　保留方差下降

取 $d_D$ 最大的组 $D$，$d_D\ge V$，只需考虑 $d_D>0$。在
$$
            z(w_D)\le|X_D|\le z(w_D)(1+d_D/4)
$$
内，令所有其他代表和外部项投影到 $X_D$ 后的残差绝对值都小于某个充分小的固定 $\eta>0$。残差向量独立于 $X_D$，至多 $r+k-1$ 个，故该事件概率有固定正下界。其他代表与 $X_D$ 渐近不相关，最终它们的绝对值均小于 $a$。所有外部项绝对值均小于 $z(w_D)-2\eta$，因 $h<1$ 且 $z(w_D)\ge a$ 有固定正下界。只用 $D$ 与外部项的门槛至少是 $z(w_D+w(\mathrm{外部}))=z(w_D)-o(1)$，而 $|M_D|<z(w_D)$。故 $F_X$ 成立而 $F_M$ 失败。这段的概率至少为 $c d_D$，用 (1) 得 (2)。$V=0$ 时所有组内项均完全重合，事件相同。
