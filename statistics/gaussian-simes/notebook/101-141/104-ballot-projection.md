# 104　独立情形的接受事件在对称 Hermite 基上的投影

2026-12-13。证明草稿。使用 [103](103-symmetric-hermite.md) 的记号。本篇仅研究独立均匀 p 值。以下 $C,c>0$ 是可改变的绝对常数。证明的关键部分是局部圆周平移，特别是对任意接近 1 的水平保留接受概率的因子。

## 1　目标

设 $1/2\le\alpha<1,\ \delta=1-\alpha,\ t=\alpha/m$，$m\ge16$。令 $U_i$ 为独立均匀 $[0,1]$，$N(v)=\#\{i:U_i\le v\}$，
$$
A=\{N(jt)<j,\ 1\le j\le m\},\qquad
s=\min(m,\delta^{-2}).
$$
将 $P_{\boldsymbol k}$ 作为 $U_i$ 的函数，单变量 $h_{2j}$ 换成 $a_j(u)=h_{2j}(z_u)$，$z_u=\Phi^{-1}(1-u/2)$。因 $h_{2j}$ 偶，$a_j$ 仍中心化且正交归一。欲证对 $k=\sum k_j\ge3,\ d=\sum j k_j$，
$$
\boxed{\quad |E[\mathbf1_A P_{\boldsymbol k}]|\le C^d\,\delta\,s/m .\quad}\tag{1}
$$

## 2　圆周平移的精确比例

长度 $u$ 的圆周上有 $r$ 个固定点。从起点顺向量每个点的距离排序为 $p_{(j)}$。令起点在圆周上均匀，所有 $p_{(j)}>jt$ 的比例恰为 $(1-rt/u)_+$。若 $rt\ge u$ 显然。否则沿反方向看点，遇到一点工作量加 $t$，有工作时按单位速度消耗。形式上把点周期延拓到实线，定义位置 $x$ 的工作量为
$$
W(x)=\max(0,\max_{1\le j\le r}\{jt-p_{(j)}(x)\}).
$$
超过一圈的候选值因每圈减少 $u-rt$ 不会改进。逆向移动起点时，两点之间按单位速度下降到零为止，经过一个点时工作量跳升 $t$，重合点按个数累计。后一结论也可用无限周期上的上确界，跨过点后将旧候选的序号全部加一。一个周期首尾相同，所以正工作量的长度恰为 $rt$。等号时刻只有有限个，不影响比例。$r=0$ 时全圆可取。

对 $u=Kt$，令 $A_u$ 表示只检查 $j\le K$。固定 $[0,u]$ 内的点数 $r$，在这个区间将所有内部点同时模 $u$ 平移，外部点保持不动。若 $r\ge K$ 则 $A_u$ 失败，否则 $A_u$ 只需检查前 $r$ 项。故平移后 $A_u$ 的比例为 $(1-r/K)_+$。对 $u=1$ 用同一办法得到 $A$ 的比例恰为 $\delta$。这些比例对每个点配置成立。

## 3　平移下的多项式上界

令 $\mathcal F_v$ 保留所有 $U_i\le v$ 的标签与值，其余只记录大于 $v$。写 $P_v=E[P_{\boldsymbol k}\mid\mathcal F_v]$，即单变量在 $(v,1]$ 改成该段均值。以下取
$$
u=Kt\ (1\le K<m)\ \text{或}\ u=1,\quad
u\le v\le\min(4u,1),\qquad M=u/t,\qquad k\le M .
$$
在 $[0,t]$ 再把各单变量改为从 $a_j(u)$ 到 $a_j(t)$ 的线性插值，记新函数 $b_j$，所得多项式记 $\widetilde P_v$，仍用原归一化系数。这样 $[0,u]$ 首尾相接，且在 $A_u$（$u=1$ 时用 $A$）上与 $P_v$ 相等，几乎处处如此。记 $\tau_\theta$ 为把 $[0,u]$ 内点平移 $\theta u$ 后模 $u$ 的变换。我们需要
$$
\left\|\sup_{0\le\theta\le1}
|\widetilde P_v(\tau_\theta U)|\right\|_{L^2}
\le C^d u^{2k/5} .\tag{2}
$$
证明如下。

**单变量。** 令 $\beta=1/20$。由 Hermite 生成函数在复圆 $|z|=\sqrt{2j}$ 上取系数，$\sqrt{(2j)!}\le(2j)^j$，并用 $x\sqrt{2j}\le \beta x^2/2+j/\beta$，得
$$
|a_j(w)|\le C^j w^{-\beta},\qquad
|a'_j(w)|\le C^j w^{-1-\beta}.
$$
导数用 $h'_{2j}=\sqrt{2j}h_{2j-1}$，$z_w^2\le2\log(1/w)$ 及 $2\phi(z_w)\ge c w$。插值后，$|E b_j|\le C^j t^{1-\beta}$。对 $p=2,4$，
$$
\begin{aligned}
\|b_j\|_p&\le C^j u^{1/p-\beta},\\
\|b_j\circ\tau_\theta-b_j\circ\tau_{\theta'}\|_p
 &\le C^j u^{1/p-\beta}D_p(l),\qquad l=|\theta-\theta'|,\\
D_p(l)&=\begin{cases}
l^{1/p-\beta},&l\ge1/M,\\
l\,M^{1+\beta-1/p},&l<1/M .
\end{cases}
\end{aligned}\tag{3}
$$
第一式中 $v\le1/2$ 时 $(v,1]$ 的常值由原均值为零可界为 $C^j v^{1-\beta}$，$v>1/2$ 则 $u>1/8$，用 Jensen 即可。为证第二式，在 $[0,u]$ 缩放到 $[0,1]$ 后，函数及导数各由 $C^j u^{-\beta}$ 乘 $(x\vee M^{-1})^{-\beta}$ 和 $(x\vee M^{-1})^{-1-\beta}$ 控制。短步长用导数 $L^p$ 范数乘 $l$。长步长在跨过 0 或离 0 小于 $2l$ 的区间直接积函数的 $p$ 次方，在其余位置积 $l^p x^{-p(1+\beta)}$。二者均为 $O(C^{jp}u^{-p\beta}l^{1-p\beta})$，再乘原区间长度 $u$。

**对称乘积。** 仍以 Cauchy 系数界同时提取全部变量。对所有 $k_j>0$ 取 $|z_j|=C_0^{-j}\sqrt{k_j/m}\ u^{-2/5}$，$C_0$ 大于 (3) 中常数的两倍。写
$$
f_\theta=\sum_j z_j b_j\circ\tau_\theta,\qquad
g=f_\theta-f_{\theta'}.
$$
按 (3)、$M=u/t\le2mu$ 和 $t\le u$，
$$
\begin{aligned}
m|E f_\theta|&\le C\sqrt k,\quad E g=0,\\
m\|f_\theta\|_2^2&\le C k,\qquad
m\|f_\theta\|_4^4\le C k^2/M,\\
m\|g\|_2^2&\le Ck D_2(l)^2,\qquad
m\|g\|_4^4\le C(k^2/M)D_4(l)^4 .
\end{aligned}
$$
例如第一式用 $\sqrt m\,t^{1-\beta}u^{-2/5}\le1$，四阶矩用 $u^{1-4\beta-8/5}=u^{-4/5}\le u^{-1}$。取
$$
D_*=D_2(l)+(k/M)^{1/4}D_4(l).
$$
当 $|w|\le 1/D_*$ 时，$b=f_{\theta'}+wg$ 满足 $m(|E b|+\|b\|_2^2+\|b\|_4^4)\le Ck$。用 $|1+b|^4\le1+4\operatorname{Re} b+C(|b|^2+|b|^4)$ 及独立性，
$$
\left\|\prod_{i=1}^m(1+b(U_i))\right\|_4\le C^k.
$$
不用增量时对 $b=f_\theta$ 单独成立。若 $D_*<1/2$，在 $w$ 圆上取 Cauchy 系数界并加总所有正次幂，得 $w=1,0$ 两值之差的 $L^4$ 范数至多 $2 C^k D_*$。否则用两个单点界也有同阶上界，零增量平凡。再对各 $z_j$ 取系数，和 103 第 3 节一样除以 $\sqrt{N_{\boldsymbol k}}$。Cauchy 积分与范数用积分三角不等式交换。得到
$$
\|\widetilde P_v(\tau_\theta U)\|_4\le C^d u^{2k/5},\qquad
\|\widetilde P_v(\tau_\theta U)-\widetilde P_v(\tau_{\theta'} U)\|_4
\le C^d u^{2k/5} D_* .\tag{4}
$$

**取上确界。** 平移后的函数在圆周上连续。取二进网格，将新节点与上一层邻点之差的最大值逐层相加。第 $l_0$ 层至多 $2^{l_0}$ 个增量，最大值的 $L^4$ 范数由最大单项范数乘 $2^{l_0/4}$ 控制。令 $l=2^{-l_0}$，对所有层
$$
\sum l^{-1/4}D_2(l)\le C,\qquad
\sum l^{-1/4}D_4(l)\le C M^{1/20}.
$$
两式把 (3) 在 $1/M$ 两侧分别求几何级数即得。第二式乘 $(k/M)^{1/4}$ 后至多 $C k^{1/4}$，吸收到 $C^d$。连同初值证明 (2)，实际上得到 $L^4$ 界。

## 4　只在需要的长度上投影

首先在 $u=v=1$ 使用第 2 节的比例和 (2)。平移不改变独立均匀分布，所以
$$
|E[\mathbf1_A P_{\boldsymbol k}]|\le C^d\delta .\tag{5}
$$
若 $d\ge\log m$，则 $m/s\le m\le e^d$，已得 (1)。若 $s=m$，也已足够。以下 $s=\delta^{-2}<m,\ d<\log m$。

令 $K_0=\lceil\max(s,\log m)\rceil$。若 $K_0\ge m$，此时 $s>m-1$，用 (5) 即可。否则从 $K_0$ 起逐次加倍，只取 $K<m$，列出 $u=Kt$，最后补 $u=1$。相邻两项 $u<v$ 满足 $v\le4u$，因为最后一个 $K\ge m/2,\ \alpha\ge1/2$。每层有 $M=K\ge k$。设 $u_0=K_0 t$，写
$$
E[\mathbf1_A P_{\boldsymbol k}]
=E[\mathbf1_A P_{u_0}]
+\sum_{u<v\ {\rm 相邻}}E[(\mathbf1_A-\mathbf1_{A_u})(P_v-P_u)].\tag{6}
$$
这是条件期望塔式法则，$A_u\in\mathcal F_u$。

首项以 $E[\mathbf1_{A_{u_0}}|P_{u_0}|]$ 控制。若 $r=N(u)$，则
$$
\|(1-r/K)_+\|_4\le C(\delta+K^{-1/2})\le C\delta.
$$
因为 $r$ 为均值 $\alpha K$ 的二项变量，居中四阶矩至多 $3K^2+K$。在内部区间平移并取平均，代入第 2 节比例、(2) 及 Cauchy 不等式，首项绝对值至多 $C^d\delta\,u_0^{2k/5}$。

定义 $B_u=\{\exists j>K:N(jt)\ge j\}$。此事件在内部平移下不变，且 $\mathbf1_{A_u}-\mathbf1_A=\mathbf1_{A_u}\mathbf1_{B_u}$。有
$$
P(B_u)\le e^{-\delta^2 K/4}.\tag{7}
$$
确实，按 $v=mt,(m-1)t,\ldots,Kt$ 递减，$N(v)/v$ 是鞅。每步给定区间外部的所有点和内部标签，内部位置仍独立均匀。对其取指数 $\exp(\theta u N(v)/v)$ 得非负次鞅。若 $B_u$ 出现，最大值至少 $e^{\theta K}$。用首次越线处的条件期望和末端均值比较，
$$
P(B_u)\le e^{-\theta K}E e^{\theta N(u)}
\le\exp\{K[-\theta+\alpha(e^\theta-1)]\}.
$$
取 $\theta=\delta/2$，用 $e^\theta\le1+\theta+\theta^2$ 得 (7)。

于是 (6) 每个差值的绝对值至多
$$
\begin{aligned}
&E\left[\mathbf1_{B_u}(1-r/K)_+
\sup_\theta\left(|\widetilde P_v(\tau_\theta U)|+
|\widetilde P_u(\tau_\theta U)|\right)\right]\\
&\qquad\le C^d \delta\, u^{2k/5} e^{-\delta^2 K/16},
\end{aligned}
$$
分别使用 $4,4,2$ 阶 Hölder 界。两项插值都按本层 $u$ 取，且只在 $A_u$ 上代替原函数。对 $k\ge3$，$u^{2k/5}\le u^{6/5}$。因为 $\delta^2 K_0\ge1$，所有倍增层求和，连同首项得到
$$
|E[\mathbf1_A P_{\boldsymbol k}]|\le C^d \delta (K_0/m)^{6/5}.
$$
最后 $(K_0/m)^{6/5}\le C s/m$。若 $s\ge\log m$ 直接成立，否则用 $(\log m)^{6/5}m^{-1/5}$ 有界和 $s\ge1$。这就证明 (1)。

**范围。** 全篇不对相关高斯向量作平移。只在独立基准上估计事件的系数。最后的 $6/5>1$ 使用了支撑大小至少三，因此必须在 [105](105-independent-pair.md) 中单独计算支撑为二的贡献。
