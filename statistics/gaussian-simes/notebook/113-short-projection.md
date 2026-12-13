# 113　用非负平方权重重证接受投影界

2026-12-13。对 [104 式 (1)](104-ballot-projection.md) 的第二份证明草稿。这条路线不作圆周平移的上确界估计，只用平移的精确比例、二项计数的反向鞅和 [108](108-poisson-ballot.md) 的左端生存估计。还额外保留了中间区间中的幂次。

## 1　命题

沿用 104 的记号。$m\ge16,\ 1/2\le\alpha<1,\ \delta=1-\alpha,\ t=\alpha/m$，$U_i$ 独立均匀，$A$ 为全部 $U_{(j)}>jt$。写 $s=\min(m,\delta^{-2}),\ w=s/m$。对于支撑数 $k\ge3$ 的对称 Hermite 乘积 $P=P_{\boldsymbol k}$，总次数为 $2d$，
$$
|E[\mathbf1_A P]|\le C^d\delta\,w^{6/5}.\tag{1}
$$
确实，若 $w\ge1/8$，直接用 [108 式 (5)](108-poisson-ballot.md) 即可。这里 108 仅用 104 第 3 节首个单变量界，后者从生成函数直接得到，不依赖 104 的结论。下设 $s=\delta^{-2}<m/8$。

## 2　局部投影的条件二阶矩

令 $K_0=\lceil s\rceil,\ u_0=K_0t$，$A_0$ 只检查前 $K_0$ 个排名。对 $u_0\le v\le1$，$P_v$ 为只记录 $U_i\le v$ 的值及标签时的条件期望。我们证明
$$
\| \mathbf1_{A_0} P_v\|_2\le C^d\sqrt\delta\,v^{2k/5}.\tag{2}
$$
将 $a_j(p)=h_{2j}(\Phi^{-1}(1-p/2))$ 在 $(v,1]$ 上改成其均值，得 $a_{j,v}$。仍有 $\int a_{j,v}=0$。由 $|a_j(p)|\le C^j p^{-1/20}$，
$$
\|a_{j,v}\|_2\le C^j v^{9/20},\quad
\int_0^1 |a_{j,v}(p)|p^{-1/2}dp\le C^j v^{9/20},\quad
\int_0^1 |a_{j,v}(p)|^2p^{-1/2}dp\le C^j v^{2/5}.
$$
$v\le1/2$ 时常数部分至多 $C^j v^{19/20}$，$v>1/2$ 时只需有界。对每个 $k_j>0$ 取复圆
$$
|z_j|=C_0^{-j}\sqrt{k_j/m}\,v^{-2/5},\quad
h(p)=\sum_j z_j a_{j,v}(p),\quad f(p)=|1+h(p)|^2 .
$$
取 $C_0$ 充分大，由三角不等式、几何级数和前述三界，
$$
\begin{aligned}
\|h\|_2^2&\le Ck/m,\qquad \int f=1+\|h\|_2^2,\\
\sqrt m\int_0^1 |f-1|p^{-1/2}dp
&\le C\sqrt k + Ck\,m^{-1/2}v^{-2/5}\le Ck .
\end{aligned}
$$
第二行用 $|f-1|\le 2|h|+|h|^2$ 及 $v\ge1/(2m)$。可增大 $C_0$ 使 $\|h\|_2\le1/8$，因为 $k\le m$。于是
$$
\int_{K_0t}^1 f(p)\,dp
\ge \left(\sqrt{1-K_0t}-1/8\right)^2\ge1/4.
$$

对非负 $f$ 按 108 第 3 节以强度 $mf$ 泊松化。转回恰有 $m$ 个点的系数不超过 $C\sqrt m\,e^{Ck}$。检查完前 $K_0$ 段，未检查区间内的泊松总数有至少 $m/4$ 的均值，恰好补到 $m$ 的条件概率至多 $C/\sqrt m$。左端的漂移之和满足
$$
\sum_{j=1}^{K_0}b_j/\sqrt j
\le2\delta\sqrt{K_0}+\sqrt m\int_0^{K_0t}|f-1|p^{-1/2}dp
\le Ck .
$$
用 108 式 (1) 得
$$
E[\mathbf1_{A_0}\prod_i f(U_i)]\le C^k K_0^{-1/2}\le C^k\delta .
$$
左侧正是 $\mathbf1_{A_0}\prod_i(1+h(U_i))$ 的二阶范数平方。现在对这个复多项式取系数，再除以 $\sqrt{N_{\boldsymbol k}}$，按 [103 第 3 节](103-symmetric-hermite.md) 的阶乘界，额外因子至多 $C_0^d e^{k/2}v^{2k/5}$，即得 (2)。

## 3　从第一段到全部排名

从 $K_0$ 开始不断加倍，保留 $K<m$，记 $u=Kt$，列表最后补 $u=1$。相邻 $u<v$ 有 $v\le4u$。设 $A_u$ 为前 $K$ 个排名均通过，$B_u$ 为有后续越线，$A=A_u\setminus B_u$。由 104 第 2、4 节，
$$
P(A_u\cap B_u)
=E[\mathbf1_{B_u}(1-N(u)/K)_+]\le C\delta e^{-\delta^2 K/8}.
$$
等式由对内部区间平移且 $B_u$ 不变，随后只用二阶 Cauchy 不等式、二项方差以及 $P(B_u)\le e^{-\delta^2 K/4}$。

用条件期望分解
$$
E[\mathbf1_A P]=E[\mathbf1_A P_{u_0}]
-\sum_{u<v\ {\rm 相邻}}E[\mathbf1_{A_u\cap B_u}(P_v-P_u)].
$$
因为 $\mathbf1_A$ 和各 $\mathbf1_{A_u\cap B_u}$ 的支撑都含在 $A_0$ 内，分别用 Cauchy 不等式和 (2)。首项至多 $C^d\delta u_0^{2k/5}$，每个差值至多
$$
C^d\delta\,v^{2k/5}\,e^{-\delta^2 K/16}
\le C^d\delta\,(4K/m)^{6/5}\,e^{-\delta^2 K/16}.
$$
后一步先用 $v\le1,\ 2k/5\ge6/5$，再放大 $v$。由 $\delta^2 K_0\ge1,\ K_0\le 2s$，按倍增层求和得 (1)。因此 [106](106-uniform-all-levels.md) 的 104 投影步骤可由此替代。这里仍有 $C^d$，不能据此把 106 的绝对常数提升到任意 $r<1$。
