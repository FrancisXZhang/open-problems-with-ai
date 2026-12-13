# 307　用两次谱截断分别控制很小的 p 值与有限门槛

2026-12-13。解析证明草稿。记 $Z_i=\langle u_i,Y\rangle$，其中 $Y$ 是有限维标准正态，$\|u_i\|=1$，相关为 $\rho_{ij}=\langle u_i,u_j\rangle$。允许奇异、重复和任意符号。权重 $w_i>0$，$\sum_i w_i=1$。置
$$
 N_s=\sum_i w_i\mathbf1_{\{|Z_i|\ge s\}},\quad
 M=\sum_i w_i u_i u_i^\top,\quad
 L_i=\sum_j w_j\rho_{ij}^2=\langle u_i,Mu_i\rangle .
$$
定义低于给定强度的行质量及越过相关门槛的有序对质量，
$$
 \xi_c=\sum_{i:L_i<c}w_i,\qquad
 \zeta_b=\sum_{i,j} w_i w_j\mathbf1_{\{|\rho_{ij}|> b^2\}} .
$$
两者都按原系统计算，$L_i$ 和 $\zeta_b$ 都含对角。$P_d$ 是 $M$ 的前 $d$ 个特征向量张成空间的正交投影，维数不足时取全空间。因 $\operatorname{tr}M=1$，有
$$
 \|(I-P_d)M\|_{\rm op}\le1/(d+1),\qquad
 \sum_{i,j}w_i w_j\langle(I-P_d)u_i,(I-P_d)u_j\rangle^2\le1/(d+1). \tag{1}
$$
第二式左边等于剩余特征值的平方和。

## 1　对充分远的门槛统一控制全部排名

固定 $0<c<1,\ h_0>1$。对任意 $\varepsilon>0$，存在仅依赖 $c,h_0,\varepsilon$ 的有限 $U_0$，使得对 $U\ge U_0$，
$$
 \Pr\{\exists s\ge U:N_s\ge h_0 G(s)\}
 \le \varepsilon+2e\,\xi_c/h_0 .\tag{2}
$$
这是对任意有限项数的估计。

**证明。** 取 $d$ 使 $1/(d+1)\le c/2$。凡 $L_i\ge c$，由 (1) 和 $\|M\|_{\rm op}\le1$ 得 $\|P_du_i\|^2\ge c/2$。取固定 $A$ 足够大使 $\Pr(\|P_d Y\|>A)\le\varepsilon/2$，例如用二阶矩至多为 $d$。给定 $P_d Y$ 且其长度不超过 $A$，每个这样的 $Z_i$ 条件均值绝对值至多 $A$，方差至多 $1-c/2$。因此在 $s>A$ 处过线的条件概率至多
$$
 2\exp[-(s-A)^2/(2(1-c/2))].
$$
条件方差为零时也成立。除以 $G(s)$，由 Mills 界，对充分大的 $s$ 此比值至多 $C\exp(-c' s^2)$，其中 $c'>0$ 只依赖 $c$，$C$ 及起点可依赖 $A,c$。

按 $G(s_k)=2^{-k}G(U)$ 取 $k=0,1,\ldots$。若 $L_i\ge c$ 的位置在某个 $s\in[s_k,s_{k+1}]$ 合计过线质量至少为 $h_0G(s)/2$，则在 $s_k$ 处也至少达到 $h_0G(s_k)/4$。按条件期望用 Markov 不等式再求和，条件概率至多
$$
 (4C/h_0)\sum_{k\ge0}e^{-c's_k^2}.
$$
对 $U\ge1$，$R(s)\le 2s$，故 $s_k^2\ge U^2+k\log 2$。级数一致趋零。取 $U_0$ 使这一部分至多 $\varepsilon/2$。剩余 $L_i<c$ 的位置单独用 [306 式 (4)](306-smoothed-maximal.md)，门槛取 $h_0/2$。两者相加即得 (2)。

## 2　在有限门槛上用条件平均值逼近

给定 $0<b\le1/\sqrt2$、有限的正门槛集 $\mathcal S$、精度 $\delta>0$ 和容许概率 $\varepsilon>0$。存在只依赖这些量的 $\zeta_*>0$，只要 $\zeta_b\le\zeta_*$，便可在原概率空间上取共同高斯因素 $Y_*$ 和固定向量 $v_i$，$\|v_i\|\le b$，使 [306](306-smoothed-maximal.md) 的 $B_s$ 满足
$$
 \Pr\left\{\max_{s\in\mathcal S}|N_s-G(s)B_s(Y_*)|>\delta\right\}<\varepsilon .\tag{3}
$$
这里不需要关于 $L_i$ 的条件。用到的特征向量个数可以大于第 1 节的 $d$。

**证明。** 先取一个整数 $D$，稍后指定。记 $y_i=P_Du_i,\ z_i=(I-P_D)u_i$，$Y_*=P_DY$ 在其子空间中为标准正态。选 $0<\tau<1/4$。将 $\|y_i\|^2>b^2+\tau$ 的位置标为例外集 $J$。分三步估计。

**条件波动。** 对 $i\notin J$，$\|z_i\|^2\ge1-b^2-\tau\ge1/4$。给定 $Y_*$ 后，两项过线指示的协方差绝对值至多 $4|\langle z_i,z_j\rangle|$。确实对相关为 $r$ 的一对标准正态，任意两个中心化的平方可积函数的协方差绝对值至多 $|r|$ 乘二者 $L^2$ 范数。把它们按归一化 Hermite 多项式展开，同阶 $k$ 的乘积期望为 $r^k$，不同阶为零，直接用 Cauchy 即得。这对 $|r|=1$ 仍成立。于是由 (1)，
$$
 \operatorname{Var}\left(\sum_{i\notin J} w_i\mathbf1_{\{|Z_i|\ge s\}}\ \middle|\ Y_*\right)
 \le4/\sqrt{D+1}.
$$
取 $D$ 充分大，Chebyshev 不等式和有限并保证每个门槛的偏差都至多 $\delta/3$，失败概率小于 $\varepsilon/2$。这个选择对 $\tau$ 一致。

**例外质量。** 现在固定 $D$。把 $D$ 维单位球分成 $H<\infty$ 个直径至多 $\sqrt\tau$ 的可测部分。对 $J$ 中同一部分内的位置 $i,j$，有 $\langle y_i,y_j\rangle>b^2+\tau/2$。若这部分的位置集合为 $I$，权重为 $w(I)$，则
$$
 \sum_{i,j\in I}w_iw_j\rho_{ij}
 =\left\|\sum_{i\in I}w_i y_i\right\|^2+
  \left\|\sum_{i\in I}w_i z_i\right\|^2
 \ge (b^2+\tau/2)w(I)^2 .
$$
上式左边至多为 $b^2 w(I)^2$ 加上本部分内绝对相关大于 $b^2$ 的有序对质量。因此 $w(J)\le\sqrt{2H\zeta_b/\tau}$。固定 $\tau$ 后可使它小于 $\delta/3$。这是用相关阵半正定性处理负号抵消的地方。

**削短载荷。** 对 $i\notin J$，将 $y_i$ 沿径向截到半径 $b$，所得向量记为 $v_i$。在 $J$ 中置 $v_i=0$。对非例外位置用同一独立标准正态 $N$ 构造
$$
 X_i=\langle y_i,Y_*\rangle+\sqrt{1-\|y_i\|^2}\,N,\qquad
 X_i'=\langle v_i,Y_*\rangle+\sqrt{1-\|v_i\|^2}\,N .
$$
二者各自为标准正态，$\mathbb E(X_i-X_i')^2\le2\tau$，用的是 $(\sqrt u-\sqrt v)^2\le|u-v|$。若在 $s$ 处过线指示不同，则 $||X_i|-s|\le\tau^{1/4}$ 或 $|X_i-X_i'|>\tau^{1/4}$。概率至多 $C\tau^{1/4}$。由条件期望的 $L^1$ 收缩性，非例外项的加权条件均值变化的绝对值期望也至多 $C\tau^{1/4}$，不需要把其余残差改成独立。例外项用 $w(J)$ 直接估计实际人数与新条件均值之差。

先按波动估计选 $D$，再选 $\tau$ 使削短造成的偏差在所有门槛上至多 $\delta/3$，失败概率小于 $\varepsilon/2$，最后选 $\zeta_*$ 使 $w(J)\le\delta/3$。这给出 (3)。
