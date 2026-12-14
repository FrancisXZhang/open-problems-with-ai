# 502　固定水平区间内向加权平均方向合并

2026-12-14。解析证明草稿，待独立复核。接 [500](500-cluster-question.md)、[501](501-majority.md)。固定 $0<\alpha_*\le\alpha\le\alpha^*<1$。每组先以任一组员为参考调号，使之与各组员内积为正。取
$$
 h_j=\frac{\sum_{i\in C_j}\pi_i u_i}{\|\sum_{i\in C_j}\pi_i u_i\|}.
$$
对足够小的 $\Delta$，任意组内两人调号后内积为正且至少为 $\sqrt{1-\Delta^2}$，故 $s_i\le\Delta$，$\sum_{i\in C_j}\pi_i v_i=0$。令 $T_j=\sum_{i\in C_j}\pi_i s_i$，$T=\sum_j W_j T_j$。

**命题。** 若 $\operatorname{Cov}(X_1,\ldots,X_n)\succeq\kappa I$，$\kappa>0$ 固定，则存在 $c,\epsilon>0$，使 $\Delta\le\epsilon$ 时
$$
 \boxed{\quad F(\alpha)\le F_h(\alpha)-cT .\quad} \tag{1}
$$
常数只依赖 $n,\lambda,\alpha_*,\alpha^*,\kappa$。不加谱条件仍有 $F\le F_h+o(T)$，此时没有推出误差符号。

## 1　入选过半时的损失

取第 501 篇的 $\tau$ 与 $z_{\alpha^*}/10$ 中的较小者。501 的全部比较仍成立。我们仅在 $|X_j|\le K$ 的区域内比较，因为该区域外代表模型已经成功。用第 501 篇的 $I,t,S,L,m_j$，略去其所列 $o(T)$ 的例外。对 $j\in S$，令
$$
 M_j=\sum_{i\in C_j}\pi_i|V_i|,\qquad
 D_j=\sum_{i\in C_j}\pi_i|V_i|\mathbf1_{\{|V_i|>\tau\}} .
$$
本组入选且非异常的质量比例至少为 $1/2-L/W_j\ge 2/5$。这些成员的投影和 $X_j$ 同号，因为 $t\ge10\tau$。令 $U_i=\operatorname{sign}(X_j)V_i$，$d=|X_j|-t$，则入选且非异常的每项满足 $-U_i\le d$。加权平均为零给出
$$
 M_j/2=\sum_{i\in C_j}\pi_i(-U_i)_+\le d_++\tau m_j+D_j,\qquad
 (2/5)d_-\le \tau m_j+D_j .
$$
后式仅在 $d<0$ 时需证，此时入选且非异常者的 $U_i$ 都至少为 $d_-$，其余项必须抵消这一总和。因此 $d\ge M_j/2-4(\tau m_j+D_j)$。

由 501 式 (2)，先在 $W(S)$ 里扣除 $W_jm_j$，再添入至多 $L$ 的质量。第一步至少把门槛抬高 $\alpha_* W_jm_j$，因为 $G$ 是 1-Lipschitz 函数。第二步最多降低 $C L$，因为两端质量均不小于 $\lambda/2$，可把添完的质量截到 1。合并后
$$
 |X_j|\ \ge\ z_S+\tfrac12M_j-C(L+D_j)\qquad(j\in S). \tag{2}
$$

## 2　把随机误差移到概率上

暂把 (2) 中的误差删掉，记由这样的某个 $S$ 触发的事件为 $E'$。它包含于代表拒绝事件。当 (2) 成立而对应的无误差比较失败，至少一个 $|X_j|$ 落在以 $z_S+M_j/2$ 为上端、长 $C(L+D_j)$ 的带内。固定 $X_j$ 的正交补，$M_j,D_j$ 不变，用 501 第 1 节的 $L^*$ 同时控制 $|X_j|\le K$。由一维密度有界和 $\mathbb E D_j\le C\sum_{i\in C_j}\pi_i s_i^2=o(T)$，所有带概率之和为 $o(T)$，因只有固定多个 $j,S$。于是
$$
 F\le\Pr(E'\text{ 或存在 }|X_j|>K)+o(T)\le F_h+o(T).
$$
这一部分无需谱下界。

## 3　必然留下的单项边界

令 $j$ 为 $T_j$ 最大的一组，$b=z_{\alpha W_j}$，$a_0=z_{\alpha^*}$。写 $X_k=\rho_{kj}X_j+U_k'$，其中 $U_k'$ 是 $X_j$ 正交补上的投影。先要求
$$
 |\rho_{kj} b+U_k'|<a_0/4\qquad(k\ne j).
$$
此事件 $Q$ 的概率至少为固定 $p_0>0$。条件协方差的最小特征值至少为 $\kappa$，将二次型对缺掉的坐标取最小值即可。其最大特征值至多 $n$，且中心有界，故可直接在盒内下界密度。单组情形取 $Q$ 为全空间。

在 $Q$ 上令 $X_j$ 从 $b$ 向右走长度 $\min(a_0/4,1,M_j/4)$。其余投影绝对值均小于 $a_0$，只有第 $j$ 组单独能触发代表模型。除零长度情形外 $E'$ 失败，且所有 $|X_k|<K$。这段区间的概率至少为 $c\mathbb E[\mathbf1_Q\min(1,M_j)]$。

取固定 $l>0$ 使 $\Pr(|N|<l)<p_0/2$。每个 $s_i>0$ 的组员有 $\Pr(Q,|V_i|\ge l s_i)\ge p_0/2$，无需独立性。于是 $\mathbb E[\mathbf1_Q M_j]\ge l p_0T_j/2$，而 $\mathbb E M_j^2\le T_j^2$ 由三角不等式。截到 1 只损失 $O(T_j^2)$。因 $T\le T_j\le T/\lambda$，此增量压过第 2 节的 $o(T)$。得到 (1)。
