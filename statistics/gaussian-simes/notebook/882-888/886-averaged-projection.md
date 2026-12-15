# 886　先按随机质量分割积分，再平均

2026-12-15。解析证明草稿，待独立复核。沿用 [885](885-hit-times.md) 的随机映射和 $s_b$，以及 [884](884-log-spectrum.md) 的 $d,y_i,\ell,\theta=1/(32\ell)$。设 $\nu=2r$，$|r|=n\ge3$，支撑为 $J$，$k=|J|\le n$。本篇给 [883](883-signed-marks.md) 提供不含 $\ell$ 的投影常数。

## 1　多尺度权重

对每个标号 $i$，定义
$$
 \begin{aligned}
 a&=31/32,\qquad x_{ij}=\min(1,s_{n2^j} t_i),\quad j\ge0,\\
 u_i&=x_{i0},\\
 b_i&=\min\left(1,\ \sum_{j\ge0}2^{-aj} x_{ij}\right).
 \end{aligned}
$$
此处 $b_i$ 表示新的确定性权重，885 中的时限将另行指定。我们证明独立投影满足
$$
 \boxed{\qquad |\Pi_\nu|\le \delta\,2^{50n}\prod_{i\in J} b_i .\qquad} \tag{1}
$$

由 [870 第 1 节](../869-873/870-normalized-integral.md) 的随机质量公式，$\Pi_\nu$ 是 $-\delta$ 乘以仅在指定项上检验时的归一化接受积分的期望。给定一次映射结果 $T$，在该积分中用 [853](../853-861/853-analytic-split.md) 的混合差分及 870 的归一化 Jacobian，分割尺度现在取 $nT_i$。在从 0 到 $T_i$ 的整个质量长方体上它都固定。所有解析指数取 $1/32$，只有 $nT_i<1$ 时才求导。若求导位置共 $q$ 个，则该步的 $q^q\prod_{i\ {\rm 求导}}T_i$ 不超过相应的 $\prod_{i\ {\rm 求导}} nT_i$。不再需要取随机质量的混合矩。由 870 第 2 节相同的常数，得到
$$
 |\Pi_\nu|\le\delta\,2^{42n}
            \mathbb E\prod_{i\in J}\min(1,nT_i)^a .
$$
对任意 $z>0$，
$$
 \min(1,z)^a\le2\sum_{j\ge0} 2^{-aj}\min(1,2^j z).
$$
取第一个满足 $2^j z\ge1$ 的项即可。在 $b_i=1$ 的位置先将左侧因子去掉，余下各项展开后用 885 式 (1)，分别取时限 $n2^{j_i}$。若去掉部分终点，映射本身保持不变。885 的证明仍适用，只须在第 1 节仅要求剩余终点被命中，其他终点仍按终点计数。合计额外因子至多为 $2^{7k}$，即得 (1)。非负级数可逐项处理。

## 2　两个幂次的求和

设 $p=6$ 或 $12$，令 $c=p-2$。则
$$
 \boxed{\qquad
 \left(\sum_i b_i^p/u_i^{c(1+\theta)}\right)^{1/p}
 \le2^{11}n^{1/p}.
 \qquad} \tag{2}
$$
由 $g$ 的凸性及 $g(0)=0$，$s_{n2^j}\le2^j s_n$。再用 [878 式 (3)](../874-881/878-disjoint-moments.md) 在 $n2^j$ 处的估计和 $c\theta\le1/\ell$，得到
$$
 x_{ij}\le2^j u_i,\qquad u_i\le4n y_i,\qquad
 \sum_i x_{ij}^{2-c\theta}\le12n\,2^j .
$$
因此
$$
 \sum_i x_{ij}^p/u_i^{c(1+\theta)}
 \le 12n\,2^{j(1+c(1+\theta))}.
$$
在加权 $p$ 范数下用三角不等式，因
$$
 a-\frac{1+c(1+\theta)}p\ge1/64,
$$
(2) 左端至多为 $(12n)^{1/p}\sum_{j\ge0}2^{-j/64}\le2^{11} n^{1/p}$。

## 3　端点补偿

定义
$$
 A_i=b_i/u_i^{1+\theta},\quad
 W_i=2^{-36} b_i A_i^2,\qquad
 v_i=2^{-36} b_i A_i^2/u_i^{(1+\theta)/2}.
$$
这里 $A_i$ 是标量。由 $b_i\ge u_i$，有 $A_i\ge1$。且 $A_i$ 对 $t_i$ 不增，即 $t_h\le t_i$ 时 $A_h\ge A_i$。事实上 $u_i=1$ 时 $A_i=1$。在 $u_i<1$ 时，$x_{ij}/u_i=\min(1/u_i,s_{n2^j}/s_n)$ 不增，从而 $b_i/u_i$ 不增。

我们有
$$
 0<W_i\le v_i\le1,\qquad
 \sum_i W_i^2\le12n,\qquad\sum_i v_i^4\le12n . \tag{3}
$$
对逐项界，由 $x_{ij}\le\min(1,2^j u_i)\le(2^j u_i)^{15/16}$，有 $b_i\le 2^7 u_i^{15/16}$。所以
$$
 v_i=2^{-36} b_i^3/u_i^{5(1+\theta)/2}
 \le 2^{-15} u_i^{45/16-5(1+\theta)/2}\le1 .
$$
两个和式直接由 (2) 给出，分别用 $p=6,12$，所得额外常数为 $2^{66-72}$ 和 $2^{132-144}$。

仍按权重从大到小排序，$h=\max J$。若 $e,f$ 是 $J$ 内的两个无序对且 $h\notin e$，沿用 883 的端点集与 [884](884-log-spectrum.md) 的边权 $C_e$。则
$$
 \boxed{\quad
 |A_e A_f|\prod_{i\in J} b_i
 \le 2^{36k}(4n)^3 C_e C_f
       \prod_{i\in U_{ef}}v_i
       \prod_{i\in J\setminus D_{ef}}W_i .
 \quad} \tag{4}
$$
$A_e,A_f$ 仍是相关矩阵的非对角元。对出现两次的端点 $i$，$b_i=u_i^{1+\theta} A_i$，多出来的 $A_i$ 至多为 $A_h$。这样的端点最多两个且都不是 $h$。故只须在 $h$ 处将 $b_h$ 放大到 $b_h A_h^2$。所有其他只出现一次或未出现的位置也可作相同放大。在每个只出现一次的端点取出 $u_i^{(1+\theta)/2}$，其余正好由 (3) 的 $v_i$ 或 $W_i$ 表示并乘回 $2^{36}$。四次端点出现共用 $u_i\le4n y_i$，损失至多 $(4n)^{2+2\theta}\le(4n)^3$。这就证明了 (4)。
