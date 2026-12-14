# 463　每个时间段只承担少量权重时的上界

2026-12-14。局部解析证明草稿，待独立复核。接 [462](462-window-reduction.md)。在各组能分出一部分独立高斯噪声时得到相对误差趋零。未得到任意有限维数的精确不等式。

## 1　如何限制组间的关系

沿用 462 的 $J_j,\beta_j,B_j,E_j,h'$，只取非空组。在这些组的并上令 $R$ 为相关阵，$R_{jj}$ 为相应的组内主子阵。允许这些阵奇异。设
$$
 R\succeq \tau\,\operatorname{diag}(R_{11},R_{22},\ldots),\qquad
 0<\tau\le1 .\tag{1}
$$
这里的对角是按组分块。只须对保留项验证，组内相关系数不必小。式 (1) 允许将输入写成 $Z_j=X_j+\sqrt\tau N_j$，其中 $N_j$ 相互独立、各有协方差 $R_{jj}$，与共同高斯向量 $X$ 独立。$X$ 的协方差取 (1) 两侧之差。向量 $Z_j$ 在本篇按组编号。

设 $p_j=\Pr(E_j)$，$Q_j=\Pr(E_j\mid X)$。则
$$
 \boxed{\qquad
 \Pr\left(\bigcup_j E_j\right)
 \le 1-\exp\left(-\sum_j p_j\right)
       +\tfrac12\sum_j p_j^{2/(2-\tau)} .
 \qquad}\tag{2}
$$
事实上，给定 $X$ 后各事件独立。对 $0\le u\le1$ 有 $0\le e^{-u}-(1-u)\le u^2/2$。对乘积逐项替换再用 Jensen 不等式，
$$
 \mathbb E\prod_j(1-Q_j)\ge
 \mathbb E\exp(-\textstyle\sum_j Q_j)-\tfrac12\sum_j\mathbb E Q_j^2
 \ge \exp(-\textstyle\sum_j p_j)-\tfrac12\sum_j\mathbb E Q_j^2 .
$$
用独立的 $N'_j$ 和同一个 $X_j$ 重做第 $j$ 组，两个副本同时成功的概率为 $\mathbb E Q_j^2$。副本之间的交叉协方差为 $(1-\tau)R_{jj}$，只在 $R_{jj}$ 的像空间上将各自白化后，交叉协方差为 $(1-\tau)I$。用 [27 式 (3)](../001-050/27-groups.md) 得到 $\mathbb E Q_j^2\le p_j^{2/(2-\tau)}$，即得 (2)。

## 2　小组的概率

设 $h'\ge1+c$ 且 $c>0$ 固定，$\mu=\max_j\beta_j$。若没有非空组，所有涉及并集的界都直接成立。由 [200 式 (1)](../182-216/200-constants.md) 的任意权重小水平估计，$\mu$ 充分小时
$$
 p_j\le (1+\eta)\frac{\beta_j}{h'-B_{j+1}},\qquad
 \eta=12\left(\frac{\mu}{c}\log\frac{c}{\mu}\right)^{1/3} .
$$
因为第 $j$ 组权重除以 $\beta_j$ 后，即使检查所有时间，所用水平也只有 $\beta_j/(h'-B_{j+1})\le\mu/c$。这里要求 $\mu/c\le 10^{-12}$，用于渐近推论。由 $B_j-B_{j+1}=\beta_j$ 及被积函数递增，
$$
 \sum_j p_j\le(1+\eta)\int_0^{B_0}\frac{dx}{h'-x}
 =(1+\eta)\log\frac{h'}{h'-B_0} .\tag{3}
$$
若 $\mu\to0$ 且 $\tau\log(1/\mu)\to\infty$，则
$$
 \sum_j p_j^{2/(2-\tau)}
 \le\left(\frac{(1+\eta)\mu}{c}\right)^{\tau/(2-\tau)}\sum_jp_j=o(1).
$$
因此 (2)–(3) 给出
$$
 \Pr\left(\bigcup_j E_j\right)\le B_0/h'+o(1).\tag{4}
$$
单独使用 (3) 可以去掉 (1)，代价是把 (4) 的主项换成 $\log(h'/(h'-B_0))$。

## 3　序列结论

考虑任意 $v\to0$ 的序列。对每个固定的 $K,\delta$，按 460 选择一组解。假定这些选择满足
$$
 \sup_{x\ge1}\sum_{i:x\le s_i+1<2x}w_i\ \longrightarrow0 .\tag{5}
$$
对于每组固定的 $b,M$，按 462 式 (2) 选取相位后，每个组的权重至多为 (5) 左边乘 $M$，故 $\mu\to0$。若可令这些分组满足 (1) 且 $\tau\log(1/\mu)\to\infty$，则
$$
 \boxed{\qquad
 \limsup \sup_{0<\alpha<1}F(\alpha)/\alpha\le1 .
 \qquad}\tag{6}
$$
确实，对 $h\in[h_-,h_+]\subset(1,\infty)$，取 $6d<(h_--1)/2$，在 (4) 中用 $c=(h_--1)/2$。代入 462 式 (3)，按其第 3 节的次序取参数，最后让 $d\downarrow0$，得到此闭区间上的结论。若 $h\to1$，用 $hF(1/h)\le h$。若 $h\to\infty$，用 200 式 (1)。三种子列情形覆盖所有可能的显著性水平。

只保留 (5) 和 $v\to0$，允许任意组间相关时，用 (3) 和并集界可得对每个固定 $0<\alpha<1$，
$$
 \limsup F(\alpha)\le\min\{1,-\log(1-\alpha)\}.\tag{7}
$$
在 5% 水平，(7) 约为 5.12933%，尚不能判定是否超过 5%。(6) 也没有排除随规模增大而趋零的正超出量。两条结论均为附条件的渐近界。
