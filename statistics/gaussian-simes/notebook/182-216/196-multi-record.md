# 196　首次命中时，单项得分和近乎正交的多项乘积

2026-12-13。证明草稿，未独立复核。这里有三个估计。前两个按单项条件化，最后一个同时指定若干项。所有常数 $C,c>0$ 都是绝对常数，可逐行改变。

## 1　得分和首次命中

沿用 [188](188-records.md) 的 $G,T,R$ 和标准高斯投影 $Z_i$，权重合计 1。改用投影门槛 $z$ 给有限个档位编号，对应 $t=T(z)$。令 $B\ge 2,\ 0<\delta,\epsilon\le1/4$，
$$
f_z(y)=e^{-R(z)(z-y)_+/\delta},\qquad
a_i(z)=\frac{f_z(|Z_i|)}{G(z)},\qquad S_z=\sum_i w_i a_i(z).
$$
独立于样本取 $h$ 在 $[(1-\epsilon)B,B]$ 均匀，令 $Z_*$ 表示按 $z$ 递增首次 $S_z\ge h$ 时的门槛。如果没有这样的档位，则以下所有含 $Z_*$ 的得分按零。定义
$$
J_i=a_i(Z_*)\mathbf1_{\{|Z_i|\ge Z_*/2\}} .
$$
这里的 $J_i$ 仍含随机高度，且分配时删除了很小的投影。选择 $Z_*$ 则始终使用全部得分。

## 2　单项区间

取 $2\le s\le v$。对于只依赖于第 $i$ 项正交残差的任意事件 $E$，有
$$
\mathbb E[J_i\mathbf1_{\{s\le Z_*\le v\}}\mathbf1_E]
\le\frac{P(E)}{1-\delta}
+\frac{C(1+\log(v/s))(1+\log B)}{\delta\epsilon B}. \tag{1}
$$
同一档区间内还可由下式控制稀有事件及过大投影，
$$
\begin{split}
\mathbb E[J_i\mathbf1_{\{s\le Z_*\le 2s\}}\mathbf1_E]
&\le\frac{C}{\delta\epsilon}\sqrt{P(E)},\\
\mathbb E[J_i\mathbf1_{\{s\le Z_*\le 2s\}}\mathbf1_{\{|Z_i|>(d+4)s\}}]
&\le\frac{C}{\delta\epsilon}e^{-c(d+1)^2s^2}\qquad(d\ge0).
\end{split} \tag{2}
$$

**证明。** 使用 188 的 $x=|Z_i|$ 和残差表示 $|Z_j|=|r_jx+V_j|$。令 $M=\sup_{y\ge0}\sum_j w_j\mathbf1_{\{|V_j|\ge y\}}/G(y)$，则 $P(M>t)\le\min(1,e/t)$，见 [189](189-log-scales.md) 式 (3) 及 [194](194-transfer.md) 第 3 节。将 $S_z(x)$ 截断为
$$
P_z(x)=\min\{\epsilon B,(S_z(x)-(1-\epsilon)B)_+\}.
$$
与 194 第 3 节相同，只有 $r_j x+V_j<0$ 的项能有负导数。对满足 $r_j R(z)x\ge q$ 的这些项，得分和至多 $2M e^{-q}$，由 188 式 (4)。在未截断处另有总分上界 $B$。对乘数 $r_j R(z)x$ 按层积分，得
$$
(-P_z'(x))_+\le\frac{I(M)}{\delta x},\qquad
I(M)=\int_0^\infty\min(B,2M e^{-q})\,dq .
$$
由 $M$ 的尾界对截断变量积分，$\mathbb E I(M)\le C(1+\log B)$。又 $I(M)\le B(1+\log_+(2M/B))$，故 $\|I(M)\|_2\le C B$。

令 $A_z(x)$ 为固定样本时选到 $z$ 的高度长度。换元 $b=T(x)-T(z)$，记 $x_z=T^{-1}(T(z)+b)$。只对 $s\le z\le v,\ x_z\ge z/2$ 求和，未定义的 $x_z$ 略去。按 188 式 (3) 只连接高度长度为正的相邻记录。它们的 $x_z$ 递增，并在 $[s/2,v+\sqrt{2b_+}]$ 内，故
$$
\sum_z\frac{A_z(x_z)}{\epsilon B}
\le 1+\frac{I(M)}{\delta\epsilon B}\log\frac{v+\sqrt{2b_+}}{s/2}.
$$
计算左侧 $A_z$ 时仍要用所有原始早档。将上式乘 $\mathbf1_E$ 后对残差取期望，再按 188 式 (2) 用 $b_\delta(b)=e^{-b-(-b)_+/\delta}$ 积分，得到 (1)。当 $v=2s$ 时，改用 $I(M)$ 的二阶矩和柯西不等式得 (2) 第一行。对第二行，只列入 $x_z>(d+4)s$ 的档，它们满足 $b\ge((d+4)^2-4)s^2/2$，取 $b$ 的指数尾即可。

## 3　同一个首次命中档上的乘积

设 $s\ge2$，有 $k\ge1$ 个不同下标 $i_1,\ldots,i_k$ 满足
$$
|\rho_{i_l i_m}|\le \frac1{4k^2s^2}\quad(l\ne m).
$$
则
$$
\boxed{\quad
\mathbb E\!\left[\mathbf1_{\{s\le Z_*\le2s\}}\prod_{l=1}^k J_{i_l}\right]
\le \frac{C^k}{\delta\epsilon}.
\quad} \tag{3}
$$
这里只限制所列的 $k$ 个下标，其他项对首档的影响完全保留。不能把各项的单项上界直接相乘。

**固定象限的换元。** 对所选 $k$ 项的符号分类并相应调号，记调号后子向量为 $x$，其协方差为 $Q$。下面在 $x_l\ge z/2$ 上积分。$Q$ 的特征值在 $[1-\lambda,1+\lambda]$，$\lambda=1/(4ks^2)$，因为每行非对角元的绝对值之和至多为 $\lambda$。在每一个档上分别作换元
$$
x_l=z+y_l/s,\qquad y\in\mathbb R^k .
$$
令 $\phi_Q$ 表示高斯密度。则
$$
s^{-k}\phi_Q(x)\prod_l\frac{f_z(x_l)}{G(z)}
\ \le\ C^k\exp\left(-\sum_l |y_l|\right). \tag{4}
$$
详细地，$\phi_Q/\prod\phi(x_l)\le(1-\lambda)^{-k/2}\exp(\lambda\sum x_l^2/2)$。对标准正态因子有
$$
\frac{\phi(x_l)}{s G(z)}
=\frac{R(z)}{2s}
\exp\left(-zy_l/s-y_l^2/(2s^2)\right).
$$
$1\le z/s\le2$，$R(z)/(2s)\le2$。对 $y_l<0$，$f_z(x_l)$ 额外给出 $\exp(-R(z)|y_l|/(s\delta))$，故线性项至多为 $-|y_l|$，对 $y_l\ge0$ 也成立。用 $\sum x_l^2\le 8ks^2+2\sum y_l^2/s^2$，密度比的代价被绝对常数和剩余二次项吸收。这给出了 (4)。

**固定 $y$ 时的记录比较。** 条件于所选向量为 $x$，其余投影和所选投影都可用同一残差写为
$$
Z_j=b_j^\top x+V_j,\qquad b_j^\top Q b_j\le1,\qquad\|b_j\|\le2 .
$$
这里可在调号后写全部投影，反正使用绝对值。$V$ 是与 $x$ 独立的联合高斯残差，每项方差至多 1，允许为零。对固定 $y,V$，沿参数 $p$ 令 $x(p)=p\mathbf1+y/s$，则各投影为
$$
Z_j(p)=\beta_j p+W_j,\qquad
\beta_j=b_j^\top\mathbf1,\qquad W_j=V_j+b_j^\top y/s .
$$
保留档位 $z$ 不动，在 $p\ge z$ 处考察其得分。能使得分下降的项满足 $\beta_j Z_j(p)<0$。此时
$$
|Z_j(p)|\le |V_j|+2\|y\|/s-|\beta_j|p .
$$
用 188 式 (4) 的指数变量证明，对这些项中 $|\beta_j|R(z)p\ge q$ 者，其加权得分和至多为
$2M\exp(C\|y\|-q)$，因为 $R(z)\le 3s$。这里 $M$ 用新残差 $V$ 定义，仍有同一尾界。因此沿 $p$ 的截断得分下降速率至多为
$$
\frac{B}{\delta p}\left(1+\log_+(2M/B)+C\|y\|\right).
$$
这一步无需对 $\beta_j$ 加正下界或上界。

在每个 $z$ 用 $p=z$ 计算被选中的高度长度。只保留 $s\le z\le2s$ 且全部 $x_l(z)\ge z/2$ 的档。沿这些档按 188 式 (3) 比较，所用区间全在 $[s,2s]$。故高度比例的总和至多为
$$
1+\frac{\log 2}{\delta\epsilon}
\left(1+\log_+(2M/B)+C\|y\|\right).
$$
对残差取期望，乘 (4) 并在 $y$ 上积分，使用 $\|y\|\le\sum |y_l|$。积分代价至多 $C^k$。最后对 $2^k$ 种符号相加，增大 $C$ 仍为 $C^k$，得到 (3)。整个矩阵可以奇异，只有特意选出的这 $k$ 项须满足前述接近正交的条件。
