# 265　利用第一轮余量重新估计强三元组和弱集合

2026-12-13。证明草稿，待独立复核。下文只看代表系统，$W_i$ 为组重。$B_T,P_{ij},D,C_T$ 用 [225](../225-triangle-cost.md) 的定义，$B_T$ 用原门槛，$C_T$ 允许用 $p'_i=p_i/(1+\eta_i)$，其中 $\eta_i\ge0$ 是任意一致趋零的确定量。定义 $\mathcal E'$ 表示满足 $p'_i\le\alpha$ 的坐标中有一条强边。取 $\delta=1/300000,\ \gamma=19/20,\ U=1.95,\ K=240$。本篇及 [266](266-external-tensor.md) 的输入为
$$
 W_i\ge\alpha^\gamma,\quad r_{ij}\le0.97\ (i\ne j),\quad
 M=\sum_{\rm 强}\alpha^{J_{ij}-2}\le\alpha^{\tau-o(1)},\quad \tau=0.049 . \tag{1}
$$
最后一项由 [264](264-first-margin.md) 给出。按该篇第 2 节，强边 $P_{ij}\ge\alpha^{J_{ij}+o(1)}$，所以 $\alpha^2 M\le D\alpha^{-o(1)}$。无强边时以下涉及强边的和都为零。

## 1　强三元组

目标是
$$
 \sum_{|T|=3,\ T\text{ 含强边}}\mathbb E C_T=o(D). \tag{2}
$$
由 [233 第 2 节](../233-triple-tilts.md)，每项期望至多 $\alpha^{\min(C_1,C_3)-o(1)}$，此处相关上界用所有绝对相关。若含弱边，将该边标记，用 264 第 1 节的前六种计数。固定一条强边时改用 $D\alpha^{-J_{ij}-o(1)}$，其余计数可沿用较松的 262 式 (3)。因此同一正差有效。

以下三边都强，按 $x\le y\le z$ 排列。仍用 $r,s,t$ 和 $j,k,l$ 表示 12、13、23 的绝对相关和 $J$。计数目标写成每格至多 $D\alpha^{-B-o(1)}$。在 [248](../248-two-neighbor-classes.md) 中作三处改动。

1. 每条强边都有 $j\ge 2+\tau-o(1)$，用 (1) 时其数量至多 $\alpha^{2+\tau-j-o(1)}$。固定一端，另一端权重指数 $y$、相关 $r$ 的数量幂次上界改为
$$
 n(y,r)=
 \begin{cases}
 y-1,&r<0.002,\\
 (y/(1+r^2)-1-\tau/2)_+,& r\ge0.002 .
 \end{cases}
$$
这是 264 的平均内积证明，将候选对的计数改为 (1)。因此固定 12 后可用
$$
 B_{12}=j+\min\{z-1,n(z,\max(s,t)),k-2-\tau,l-2-\tau\}.
$$
其他两对按位置置换。三种边投影数量的乘积开方，前两种用 $D$，最后一种用 (1)，给出 $B_*=(j+k+l)/2-1-\tau/2$。
2. 248 式 (3) 中的 $\nu_y$ 改为 $\min\{y-1,n(y,r),j-2-\tau\}$，对 $z$ 同样改动。对角项保留 $j$，非对角项的 $R_y(v)$ 不变，因该处用 $D$ 数两端。张量界可继续与固定对界、投影界取小。
3. [整数程序](../checks/audit_two_pass_triples.cpp)第七种边标记对 $J\ge2+\tau$ 验证 $\min(C_1,C_3)-B\ge1/2500$。$B$ 取该盒所用各上界的最小值。相关上端裁剪仍仅用 $J\ge2$。三边皆强时的角点法把 $B_*$ 减少 $\tau/2$，逐变量凹性不变。对数表以及一维矩极值的上下取整沿用 248 第 4 节。$n$ 改进门槛只在相关下端达到 $0.002$ 时使用。与 264 同理，若只保证 $J\ge2+\tau-o(1)$，仍可保留一半差值。

求和只损失 $\alpha^{-o(1)}$，证得 (2)。若全强三元组从一开始就用这些界，将缺少 (1) 中的 $\tau$。这正是要分两轮的原因。

## 2　弱集合与额外强边

对没有强边的 $T$，$3\le |T|=k<K$，记
$$
 R_T=|B_T|+\mathbf1_{\{k=3\}}C_T .
$$
目标为
$$
 \sum_{T\ {\rm 弱},\ |T|=k}\mathbb E[R_T\mathbf1_{\mathcal E'}]=o(D) . \tag{3}
$$
若 $T$ 的某个位置与集合外满足 $p'_\ell\le\alpha$ 的 $\ell$ 强相关，称为相邻情形，否则 $\mathcal E'$ 提供一个向 $T$ 全部弱相关的外部强对。后一情形按 [226 第 3、4 节](../226-weak-support.md) 的分离估计，差值 $k(1-\gamma)-k(k+3)\delta>0.1$。相邻且 $22\le k<K$ 时直接按 [234 第 1 节](../234-many-neighbors.md) 固定一条强边，差值 $(k-2)(1-\gamma)-\gamma-k(k-1)\delta>0.04$。

以下固定 $3\le k\le21$。设 $L,M',s$ 是 $T$ 的最大、第二大、最小权重，来自三个不同位置。用 226 第 3 节的三种支撑和短区间估计，忽略 $\mathcal E'$ 后有
$$
 \mathbb E R_T\le\alpha^{k-k(k-1)\delta-o(1)}
 \big[Ls+(LM's)^{2/3}\big].
$$
权重次幂合计 2，各次幂至多为 1。对所有位置求和，右边至多为 $\alpha^{2+(k-2)(1-\gamma)-k(k-1)\delta-o(1)}$。故 $k=4$ 且 $D\ge\alpha^{2+0.098}$ 时已足够。$5\le k\le21$ 且 $D\ge\alpha^{2+0.14}$ 同理。剩下的相邻情形有
$$
 M\le\alpha^{T_0-o(1)},\qquad
 T_0=\begin{cases}
 0.049,&k=3,\ D\ge\alpha^{2+0.14},\\
 0.14,&k=3,\ D<\alpha^{2+0.14},\\
 0.098,&k=4,\\
 0.14,&5\le k\le21 .
 \end{cases} \tag{4}
$$
特别地第一行只用 (1)，不要求 $D$ 有上界。

## 3　固定一个外部位置后可节省的计数

按 [234](../234-many-neighbors.md) 将 $T$ 的权重指数排列为 $x_1\le\cdots\le x_k$，记 $r_i$ 为第 $i$ 个位置至 $\ell$ 的绝对相关，把弱的外部相关记为 0。定义
$$
 d(x,r)=x-\frac{(\sqrt x-r\sqrt U)_+^2}{1-r^2},\qquad
 l(x,r)=
 \begin{cases}
 0,&r<0.002,\\
 \min\{x-1,xr^2/(1+r^2)+T_0/2\},&r\ge0.002.
 \end{cases}
$$
计数基准取
$$
 D\alpha^{-\{1+U+\sum_i(x_i-1)\}-o(1)} . \tag{5}
$$
称右边再乘 $\alpha^b$ 为节省 $b$。固定强边 $i,\ell$ 时由 $J(x_i,x_\ell,r_i)\le x_i+U-d(x_i,r_i)$ 节省 $d(x_i,r_i)$，其余每个位置 $j$ 按第 1 节的候选数节省 $l(x_j,r_j)$，把 $\tau$ 换成 $T_0$。以下为简便总允许放弃第一位置的 $l$。

对于 $0\le v\le1$，外部用系数 $v$，内部各项取 $u_i\ge4/5$，均按 $\sqrt{2A}$ 缩放。记
$$
 h_i=2u_i-u_i^2-1-2r_i u_i v,\quad
 B_k=(k-2)(1-\gamma)-\gamma-[k(k-1)+2k]\delta .
$$
以下始终 $u_i\le1$。由 234 式 (2) 的推导，概率因子为
$$
 \alpha^{k+2v-v^2+\sum h_i-[k(k-1)+2k]\delta-o(1)}
 \big[Ls+(LM's)^{2/3}\big]. \tag{6}
$$
关键为 $2(4/5)/(1+\sqrt U)>2/3$。该式适用于单项都成功、分散质量的共同门槛、集中质量的短区间以及 $B_T$ 的支撑。短区间涉及至多两个弱相关的内部位置。与 (5) 合乘再除以 $D$ 后，下界指数为
$$
 B_k+2v-v^2+\sum h_i+\text{计数节省}+\text{权重修正} . \tag{7}
$$
记 $e_i=U-x_i$。权重修正在 $Ls$ 部分为 $\sum_{i=2}^{k-1}e_i$，在另一部分为 $(e_1+e_2+e_k)/3+\sum_{i=3}^{k-1}e_i$，都至少为 $\sum_{i=2}^k e_i/3$。

对可能取 $1\le x_i\le V$ 的非首位置，$V\le U$，因此可用
$$
 \begin{aligned}
 D_V(r)&=\min\{d(1,r)+\gamma/3,d(V,r)+(U-V)/3\},\\
 L_V(r)&=\min\{\gamma/3,Vr^2/(1+r^2)+T_0/2+(U-V)/3\}
 \quad(r\ge0.002)
 \end{aligned} \tag{8}
$$
分别作为 $d+e_i/3$ 和 $l+e_i/3$ 的下界，$r<0.002$ 时置 $L_V=0$。这是逐段仿射凹函数或凹函数在区间端点取最小，见 234 第 3 节。$r=0$ 不能用于固定强边，但 $D_V(0)$ 仍是相应标量下界。

## 4　五至二十一项

取 $V=U$，给非首位置使用 $\tilde l_i=\min(l_i,d_i)$，此处 $l_i=l(x_i,r_i),\ d_i=d(x_i,r_i)$。第一位置令 $\tilde l_1=0$。设
$$
 Z=\max_i(d_i-\tilde l_i).
$$
这个非负最大值可在强边上取得，因弱边给 0。固定该边使节省至少 $Z+\sum_i\tilde l_i$。若 $Z\ge\gamma$，取 $v=0,u_i=1$ 已足够。其余 $0\le Z\le\gamma$。以 $h_v(r)$ 表示 $u=\max(4/5,1-rv)$ 时的 $h_i$，(7) 的下界可取
$$
 \begin{aligned}
 B_k+2v-v^2
 &+\min_{r}\{h_v(r)+\max(Z,d(1,r))\}\\
 &+(k-1)\min_r\{h_v(r)+\max(\min(L_U(r),D_U(r)),D_U(r)-Z)\}.
 \end{aligned} \tag{9}
$$
事实上 $Z\ge d_1\ge d(1,r_1)$，且 $\tilde l_i\ge d_i-Z$。当改用 $D_U(r)-Z$ 时，$e_i/3$ 仍只计一次。

[有理数程序](../checks/audit_two_pass_bounds.py) 中的 many 将 $r$ 以 $0.001$ 为宽度切分，把 $Z$ 自适应二分，$v$ 在 $0,0.05,\ldots,1$ 中选取。每段使用共同的 $v$，在各 $r$ 格的右端算 $h$ 下界、左端算 (8) 下界。对每个 $k$ 的所有区间，(9) 都超过 $0.001$。这就证明了这些阶数的 (3)。剩余两种阶数另见 [266](266-external-tensor.md)。
