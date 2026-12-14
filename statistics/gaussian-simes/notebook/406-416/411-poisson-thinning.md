# 411　组间平方平均消失时的极限误报率

2026-12-14。局部解析证明草稿，待独立复核。在 [406 条件 (1)](406-block-transition.md) 下，设第 406 篇定义的 $v\to0$。本篇证明
$$
 \boxed{\qquad F_R(\alpha)/\alpha=\theta+o(1).\qquad}\tag{1}
$$
允许不同组相关。第 1 节控制全部排名，后面的下界只需逐个固定有限排名再取极限。

## 1　上界

由 [408 式 (5)、(6)](408-pair-path.md) 和 [407 式 (1)](407-trimmed-groups.md)，
$\sup_{0\le t\le V}H_t\le1+o_{\Pr}(1)$，故在 $h\ge h_->1$ 下这部分过线概率趋零。对末段用 [331 式 (1)](../331-339/331-terminal-window.md)，区间和参数同 409 第 3 节，这次起始凸集取第 407 篇的 $K$。故
$$
 hF_R(1/h)\le h\Pr(K^c)+\mathbb E[\mathbf1_K H_V]+o(1)
 \le\theta+o(1)
$$
由 407 式 (2) 即得。上界利用了中心投影的共同截断；在全空间直接用 $\mathbb E H_V=1$ 会丢掉因子 $\theta$。

## 2　固定个数的末端排名可以去掉组间相关

固定整数 $d\ge1$。只看事件
$$
 A_d=\{\exists k\le d:p_{(k)}\le k\alpha/m\} .
$$
将 $R$ 的组间协方差置零得 $R_0$。则
$$
 |\Pr_R(A_d)-\Pr_{R_0}(A_d)|\le C_d \sqrt v=o(1).\tag{2}
$$
这里常数还可依赖第 406 篇的固定参数。为允许两端奇异，先在两端都把矩阵换成 $(1-\delta)R+\delta I$ 和 $(1-\delta)R_0+\delta I$，$0<\delta<1$。作线性插值，正定情形的高斯密度对插值参数的导数为所有不同组无序对的混合二阶导数分别乘 $(1-\delta)R_{ij}$ 后的和，从正态密度直接求导即得。对两坐标按最多 $2d$ 个边界点逐段积分，事件指示的混合差分绝对值至多 2。积掉其余坐标后，每一对的系数至多 $8d^2$ 乘边界上二元密度的最大值。这也是 [367 第 2 节](../362-369/367-residual-comparison.md) 的积分步骤。

两坐标绝对值均至少为 $x=z(T-\log(d\alpha))$，插值中的绝对相关至多 $C/T$。故二元密度至多 $C'\exp(-x^2/(1+C/T))\le C_d T/m^2$，这里用 $x^2=O(T)$ 和 Mills 界。求和、用 Cauchy 不等式得到 (2)。最后令 $\delta\downarrow0$，边界只有有限个单坐标等式，概率为零。因此不需要插值端点本身有密度。

## 3　每个组贡献至多一个点的近似

在 $R_0$ 下各组独立，组内分布不变。把 $(0,d\alpha/m]$ 按 $k\alpha/m$ 切成 $d$ 个小格，每个小格左开右闭。先只保留满足 $B_g$ 的组。若有删掉的组贡献点，则或者 $K^c$ 发生，或者有一项在组投影窄带内且 $p_i\le d\alpha/m$。后者的期望个数至多
$$
 \frac{d\alpha}m\sum_i
 \Pr(B_{g(i)}^* \mid |Z_i|\ge z(T-\log(d\alpha)))=o(1),
$$
其中未截断的项按零计。因为 407 式 (2) 两种端点之差一致趋零，故删组改变事件的概率为 $o(1)$。

记每组截断后的总点数为 $N_g$。用 407 式 (3) 在 $t=T-\log(d\alpha)$ 处，得
$$
 \sum_g\mathbb E[N_g(N_g-1)]\le (d\alpha)^2 O_d(T^{-16}) .
$$
故可把 $N_g\ge2$ 的组全部清空，改变概率和损失的期望点数均趋零。对每个固定 $1\le k\le d$，由 407 式 (2)，清空前头 $k$ 格合计的期望点数为 $k\alpha(\theta+o(1))$。因此清空后各小格的期望点数均为 $\alpha\theta+o(1)$。

取子列使 $\alpha\theta\to\lambda\in[0,1)$。现在每组独立地贡献零个点或一个点。设落入第 $k$ 格的概率为 $r_{gk}$，则 $\sum_k r_{gk}\le d\alpha\beta_g$，最大值趋零。联合概率生成函数
$$
 \prod_g\left(1+\sum_{k=1}^d r_{gk}(u_k-1)\right)
 \longrightarrow \exp\left(\lambda\sum_{k=1}^d(u_k-1)\right)
$$
在 $|u_k|\le1$ 一致收敛，因对数展开的总余项至多 $C_d\sum_g\beta_g^2=o(1)$。逐项取固定系数可得 $d$ 个独立 $\operatorname{Poisson}(\lambda)$ 的极限。未过线时总数至多 $d-1$，因此只用到有限个系数。结合 (2) 得
$$
 \Pr_R(A_d)\longrightarrow
 \Pr\{\exists k\le d:\,Y_1+\cdots+Y_k\ge k\},
 \qquad Y_j\ \text{独立同分布于 }\operatorname{Poisson}(\lambda).
 \tag{3}
$$

## 4　循环移位计算

为便于复核，给出 (3) 右侧的直接计算。对于任意非负整数 $y_1,\ldots,y_d$，取 $x_i=1-y_i\le1$，总和为 $r$。把起始位置按编号计，即使向量有周期也逐个计数。所有部分和严格为正的循环移位恰有 $r_+$ 个。

当 $r\le0$ 由最后一步可知。若 $r>0$，把部分和 $S_j$ 双向延拓成 $S_{j+d}=S_j+r$。向正、负无穷分别趋向正、负无穷，每次向上至多加 1，因此每个整数水平都有最后一次访问。某位置后的 $d$ 步都严格高于当前位置，当且仅当所有后续时刻都严格高于它，也当且仅当它是某水平的最后访问。最后一个等价利用了将来若落到该水平以下，则最终上升时必须回来。水平加 $r$ 后对应的最后访问位置加 $d$，故每 $d$ 个位置恰有 $r$ 个合格。

将此计数用于独立同分布的 $Y_j$，利用循环对称性，右侧过线概率为
$$
 1-\mathbb E\left(1-\frac{Y_1+\cdots+Y_d}{d}\right)_+
 \longrightarrow \lambda\quad (d\to\infty),
$$
最后一步的误差至多 $\sqrt{\lambda/d}$。因为 $F_R(\alpha)\ge\Pr_R(A_d)$，先对每个固定 $d$ 取下极限再令 $d\to\infty$，得下界 $\lambda$。结合第 1 节及子列任意性，得到 (1)。连同 [409](409-finite-mesh.md) 和 [410](410-block-deficit.md)，这就完成 406 式 (3) 的推导。
