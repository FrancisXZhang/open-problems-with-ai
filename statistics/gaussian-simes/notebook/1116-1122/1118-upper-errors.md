# 1118　一个组靠近中心时，较高门槛成功的条件代价

2026-12-15。解析证明草稿，待独立复核。完全沿用 [1117](1117-upper-comparison.md) 的设定。取 $b=m_0/8$，定义 $F_b$ 为存在原检验的成功集且其门槛至少为 $b$。记 $B_0$ 为没有均值的非空真组集成功，故 $B=B_0\cap\bigcup_i E_i$。

## 1　目标

对于任意 $i$，给定 $X_i=x,\ |x|\le2a$，以下两条估计对 $x$ 一致成立，
$$
   \Pr(F_b\cap B_0\mid X_i=x)=o(D_*),                              \tag{1}
$$

$$
   \Pr(F_b,\ \max_l|M_l|\le b/2\mid X_i=x)=o(D_*).                 \tag{2}
$$
特别地 $\Pr(F_b\cap B)=o(\delta D_*)$。在 $k\ge2$ 时，(2) 的均值限制还直接蕴含 $B_0$，因为真组集门槛至少为 $G^{-1}(1-m_0)>b/2$。这里也给出 (2) 的较短证明。

写 $H_j=Z_j-M_l$ 对 $j$ 属于组 $l$，$t_j=\operatorname{sd}(H_j)$。则
$$
     \max_j t_j\to0,\qquad
      \sum_j w_j t_j^2=\sum_lg_l d_l\le D_* .
$$
包含极小权重的成功集可能有很高的门槛，以下须对所有门槛同时控制。

## 2　只用一项回归的尾界

给定 $X_i=x$，可以写 $H_j=c_j x+R_j$，$|c_j|\le t_j$，$\operatorname{sd}(R_j)\le t_j$，残差与 $X_i$ 独立。固定正数 $e$ 和 $K$，则
$$
     \mathbb E\left[\left.\frac{\mathbf1_{\{|H_j|\ge e\}}}
                            {G(K+2|H_j|)}\ \right|\ X_i=x\right]
                        \le o(1)t_j^2 .                             \tag{3}
$$
这里的 $o(1)$ 对所有 $j,x$ 一致。事实上 $|H_j|$ 在此条件下可由 $t_j(1+|N|)$ 随机支配，$N$ 为标准正态。由 $\lambda(v)\le1+v$，倒数至多为 $C_K\exp(C_K |H_j|^2)$。对充分小的 $t_j$，其条件二阶矩一致有界，而 $|H_j|\ge e$ 的条件概率至多为 $\exp(-e^2/(8t_j^2))$。用 Cauchy–Schwarz 即得。$t_j=0$ 时计零。

在 (2) 的均值限制下，如果成功集门槛 $z\ge b$，每个成员必有 $2|H_j|\ge z$。对成功集将 $\alpha w_j/G(2|H_j|)$ 相加，结果至少为 1。用 $e=b/2$ 的 (3)、Markov 不等式和第 1 节的平方和界即证 (2)。

## 3　均值没有真组集成功时

现在处理 (1)。在 $B_0$ 上，各单组都是非空真组集，故 $|M_l|\le z(g_l)\le K=G^{-1}(m_0/2)$。取固定 $0<e\le b/4$ 使 $2e\lambda(a)\le m_0$ 对充分靠后的模型成立。对任一门槛 $z\ge b$ 的成功集，按 [1093 第 2 节](../1093-1097/1093-group-means.md) 选出满足 $|M_l|\ge z-e$ 的组，组成 $\mathcal D$。该篇确定性证明用 $e\le a$ 的地方只需 $e\le z$，因为反号成员满足 $|Z_j-M_l|\ge z$。这里仍满足所需条件。

若没有组选出，每个入选成员有 $|H_j|\ge e$ 且 $K+|H_j|\ge z$，用 (3) 的倒数估计后概率为 $o(D_*)$。若选中了组 $i$，则有 $|M_i|\ge b-e$。由 1117 式 (1) 将 $M_i-X_i$ 向 $X_i$ 投影，条件均值绝对值至多为 $C|x|\sqrt{d_i}$，条件方差至多为 $C d_i$。因此该事件概率同样是 $o(D_*)$。

余下为非空真组集 $\mathcal D$，不含 $i$。按 1093 式 (3) 中的门槛移动量，结合 $B_0$，至少有 $l\in\mathcal D$ 满足
$$
       z(g(\mathcal D))-C T\le |M_l|< z(g(\mathcal D)),
       \qquad T=\sum_j w_j |H_j|\mathbf1_{\{|H_j|\ge e\}}.
$$
这里 $C$ 是固定常数，因为 $\lambda(a)\ge g(0)>0$。对固定的 $l$ 与 $\mathcal D$，将所有 $H_j$ 同时向 $(X_i,M_l)$ 投影。该对的协方差趋于单位阵，故回归系数均为 $O(t_j)$，独立残差 $R_j'$ 的标准差至多为 $t_j$。在 $|x|\le2a,\ |M_l|\le K$ 内，
$$
      T\le T'=\sum_j w_j(C' t_j+|R_j'|)
                    \mathbf1_{\{C't_j+|R_j'|\ge e\}},
                \qquad \mathbb E T'=o(D_*) .
$$
期望界用固定正门槛的高斯尾概率，和 (3) 相同。给定 $X_i=x$ 及所有 $R_j'$ 后，$|M_l|$ 的条件密度一致有界，区间长度至多为 $C T'$。概率至多为 $C''\mathbb ET'$。对有限个 $l,\mathcal D$ 相加即证 (1)。
