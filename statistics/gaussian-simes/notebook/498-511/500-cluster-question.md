# 500　任意多项检验聚在有限个方向附近

2026-12-14。局部证明草稿，待独立复核。一般双侧高斯 Simes 猜想未解决。本组研究 [497](../489-497/497-fixed-noise.md) 中复制族在噪声趋零时的一个问题。允许每项有不同的扰动，所有扰动可以相互依赖，项数、秩和权重比都可以无界。

## 1　两个全水平结论

令 $Y$ 为任意有限维标准高斯，$Z_i=\langle u_i,Y\rangle$，$\|u_i\|=1$，正权重 $w_i$ 合计 1。记
$$
 \begin{aligned}
 G(x)&=2\bar\Phi(x),\quad z_p=G^{-1}(p),\quad p_i=G(|Z_i|),\\
 F(\alpha)&=\Pr\{\exists\,I\ne\varnothing:\ p_i\le\alpha w(I)\ (i\in I)\},\qquad
 s(u,v)=\sqrt{1-\langle u,v\rangle^2}.
 \end{aligned}
$$
距离 $s$ 等于两个秩一正交投影之差的算子范数，满足三角不等式。把检验分成 $n$ 个非空组 $C_j$，记 $W_j=\sum_{i\in C_j}w_i\ge\lambda>0$，$\pi_i=w_i/W_j$ 为各自组内比例。固定 $n,\lambda$，组内最大距离记为 $\Delta$。

**结论 A。** 存在只依赖 $n,\lambda$ 的 $\epsilon>0$，使得
$$
 \Delta\le\epsilon,\qquad
 |\langle u_i,u_k\rangle|\le\epsilon
 \quad(i,k\text{ 分属不同组})
 \quad\Longrightarrow\quad F(\alpha)\le\alpha\quad(0<\alpha<1).
$$
有不完全重合的组或有非零组间相关时严格。

**结论 B。** 若至多两组，则只要求 $\Delta\le\epsilon(\lambda)$。跨组相关任意，结论仍覆盖全部显著性水平。等号当且仅当合并完全重合或反号的直线后，剩余方向两两正交。

两条结论都没有算出可实用的半径。它们要求每一组占固定正比例，没有对单个检验提出相应要求。例如同一组中可以有一个大权重和任意多项极小权重。等权时允许任意复制次数。

## 2　与一般问题的关系

在固定的小模型附近，有三种不同的误差尺度。

* 当 $\alpha$ 远离两端，用代表向量的加权平均，估计部分成员过线对判定的影响。[501](501-majority.md) 控制极小权重的异常成员。[502](502-interior.md) 在组中心的相关阵有固定正谱下界时给出严格的概率比较。
* 当 $\alpha\uparrow1$，给每组选择一个实有成员，直接比较不拒绝概率。[503](503-central-intervals.md) 至 [506](506-moving-bonus.md) 给出的比较允许代表阵奇异，只要求任意两组分离。
* 当 $\alpha\downarrow0$，可使用先前 [267](../262-267/267-two-pass.md) 的局部总质量条件，也可改用 [511](511-small-level-review.md) 的短证明。

[507](507-all-levels.md) 汇合证明，并给出从有限项结论向邻近模型推广的条件。[508](508-cluster-examples.md) 给出具体构造。另有一条直接比较误报率的路线。[509](509-rare-compression.md) 从小水平开始。[510](510-random-representatives.md) 证明，若代表阵有固定正谱下界，按比例随机选一项代表全组，其误报率的平均值控制原模型，且覆盖全部显著性水平。第 498 至 499 篇的确定性平滑可单独阅读。第 501 至 507 篇不假设加噪后的检验条件独立。

## 3　公共约定

代表系统把每组的 $W_j$ 放在该组某一单位方向 $h_j$ 上，$X_j=\langle h_j,Y\rangle$。对非空组集 $S$，记 $W(S)=\sum_{j\in S}W_j$，$z_S=z_{\alpha W(S)}$，$a=z_\alpha$。代表系统的拒绝概率记作 $F_h$。

以下用序列形式证明邻域存在性。取 $\Delta\to0$，保持 $n,\lambda$ 固定。每组可分别调号，使用
$$
 u_i=c_i h_j+v_i,\quad v_i\perp h_j,\quad
 s_i=\|v_i\|,\quad c_i=\sqrt{1-s_i^2},\quad
 V_i=\langle v_i,Y\rangle,\quad Z_i=c_i X_j+V_i .
$$
会选 $s_i\le 3\Delta$ 的代表，故 $c_i>1/2$。$V_i$ 与本组的 $X_j$ 独立，跨组不必独立。无组内分散时在选定代表上直接合并。常数允许依赖 $n,\lambda$ 及各命题中明确固定的参数。
