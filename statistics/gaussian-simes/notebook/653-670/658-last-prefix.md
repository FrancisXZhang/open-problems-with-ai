# 658　用最后一个失败前缀同时增加有限多个检验

2026-12-14。解析证明草稿，待独立复核。固定 $A,c>0$，$H=A+c$，$\nu=\nu_\mu$，$Q(c)=\Psi(A,c;\nu)$。给定有限个试探向量 $x_i$、$1\le i\le n$，
$$
 P_i=G(|\langle x_i,Y\rangle+\sqrt{1-\|x_i\|^2}Z_i^*|).
$$
$Z_i^*$ 联合标准正态，与 $Y$ 独立，允许任意半正定相关矩阵。给定 $h_i\ge0$，$h=\sum_i h_i$，记
$$
 Q_{\boldsymbol h}(c)=\Psi\left(A+h,c;
      \frac{A\nu+\sum_i h_i\delta_{P_i}}{A+h}\right).
$$
这仍是高斯模型，可把全部 $Z_i^*$ 看作若干个新公共坐标的单位投影。下文 $n$ 固定，各个 $h_i$ 不必按固定比例趋零。

## 1　相同的随机质量只合并一次

使用 [644](../636-649/644-insertion-mass.md) 的 $D,m,y$。在 $D$ 上记 $a_i=m(P_i)$，$0<a_i\le y$。以下用 $i$ 表示原编号。给定原数据与通过的路径，另取相互独立的 $v_i\sim f_{h_i}$，高度为零时 $v_i=0$。按 $P_i$ 递增排序，等值任意。对每个前缀，要求该前缀的 $v_i$ 总和严格小于它最后一项的 $a_i$，这一组条件恰好保证新增后的表仍通过。事实上对任一时刻 $t$，已加入的所有项都位于 $P_i\le t$ 内。最后一项的 $m(P_i)$ 不大于 $t-V(t)$。反向若某前缀的条件失败，则在该 $m(P_i)$ 的实现点，实际累计新增量至少包含该前缀。原路径若未通过，增加非负时间不可能恢复通过。

若至少一个前缀失败，选排序中最后一个失败的前缀 $I$，记它的新增时间总和为 $s$。则精确地有
$$
 I=I_s=\{i:a_i\le s\}\ne\varnothing .
$$
因为后续任一前缀都通过，其门槛严格大于 $s$。并列项不会被拆开。反过来，若 $I=I_s\ne\varnothing$，$I$ 内总和为 $s$ 且所有后续前缀都通过，则 $I$ 正是最后失败前缀。这一划分允许较早的前缀同时失败。

写 $h_I=\sum_{i\in I}h_i$，$\lambda(s)=1/(\sqrt{2\pi}s^{3/2})$。对 $0<s<y$，令 $G_{\boldsymbol h}(s)$ 为只对 $I_s$ 以外的新增时间取期望的量
$$
 \mathbb E_{\rm 后}\left[
 k_c\left(y-s-\sum_{j\notin I_s}v_j\right)
 \mathbf1_{\{\text{后续每个前缀都通过}\}}\right].
$$
这里在初始已用时间 $s$ 的条件下判定后续前缀。若没有后续项则此量为 $k_c(y-s)$。由到达时间的卷积、[650 式 (2)](../650-652/650-one-point-increment.md) 的换密度及上述互不相交的分解，
$$
 \boxed{\begin{aligned}
 Q_{\boldsymbol h}(c)&=(1+h/c)Q(c+h)-e^{Hh+h^2/2} B_{\boldsymbol h},\\
 B_{\boldsymbol h}&=\mathbb E\left[\mathbf1_D\int_0^y
    h_{I_s}\lambda(s)e^{-h_{I_s}^2/(2s)}G_{\boldsymbol h}(s)\,ds\right].
 \end{aligned}} \tag{1}
$$
严格地说，可先对非空的各 $I$ 分别积分，保留指示量 $I_s=I$。该分支只依赖 $I$ 内质量的和，故其密度为 $f_{h_I}$。若 $h_I=0$，则无法失败，按零贡献处理。空集项也按零贡献处理。

## 2　先去掉后续项

令 $B^0_{\boldsymbol h}$ 为把 (1) 中 $G_{\boldsymbol h}(s)$ 换成 $k_c(y-s)$ 的量。记 $N_i=N_{P_i}$ 如 [650](../650-652/650-one-point-increment.md)。对任意非空指标集 $J$ 写 $P_J=\max_{i\in J}P_i$，$m(P_J)=\max_{i\in J} a_i$。令
$$
 \ell_J=\mathbb E\Lambda_\nu([P_J,1])+
 \mathbf1_{\{\text{该组所有双侧检验几乎必然相同且与原表独立}\}}\,Q(c).
 \tag{2}
$$
独立条件在此处具体指相同检验的方向有 $e_\mu(x_i)=0$。取 $J=\{i,j\}$ 时简记 $\ell_{ij}$，允许 $i=j$。则
$$
 B^0_{\boldsymbol h}
 =\sum_i h_i N_i-\sum_{i,j} h_i h_j\ell_{ij}+o(h^2). \tag{3}
$$

先证明
$$
 s^{-1}\mathbb E[\mathbf1_D\mathbf1_{\{J\subset I_s\}}k_c(y-s)]
 \longrightarrow \ell_J .
$$
所有成员几乎必然相同时由 [655](655-gaussian-boundary.md) 直接成立。否则选一对绝对相关小于 1 的正态。由 [657 第 3 节](657-two-margins.md)，$\mathbb E(1/P_J)\le\mathbb E(P_iP_j)^{-1/2}<\infty$。故直接用 [654 式 (1)、(3)](654-conditional-boundary.md) 和支配收敛即可，起点项为零。

对于每个固定的非空 $I$，把事件 $I_s=I$ 按 $J\supset I$ 作容斥，这里包括 $J=I$。得到
$$
 s^{-1}\mathbb E[\mathbf1_D\mathbf1_{\{I_s=I\}}k_c(y-s)]
 \longrightarrow d_I\ge0,\qquad \ell_J=\sum_{I\supseteq J}d_I .
$$
将 (1) 中的指数先换为 1，$B^0$ 的这一部分恰为 $\sum_i h_i N_i$。再按 [651 第 4 节](../650-652/651-mass-boundary.md) 的核积分，固定 $I$ 的指数修正为 $-h_I^2 d_I+o(h_I^2)$，$h_I=0$ 时直接为零。有限求和且 $\sum_I h_I^2d_I=\sum_{i,j}h_i h_j\ell_{ij}$，得到 (3)。特别地矩阵 $(\ell_{ij})$ 半正定，因为每个 $d_I$ 乘的是集合指示向量的外积。

[下一篇](659-joint-variation.md)计算 $G_{\boldsymbol h}(s)-k_c(y-s)$ 的贡献。这一部分会改变混合项的符号，不能仅凭 $(\ell_{ij})$ 半正定推断总二阶式的符号。
