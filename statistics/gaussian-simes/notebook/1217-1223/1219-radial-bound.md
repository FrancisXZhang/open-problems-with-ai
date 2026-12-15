# 1219　任意维度下分离同次公共系数的充分条件

2026-12-15。解析推导，待独立复核。考虑 $m\ge2$ 个等权检验，联合中心高斯，边际标准正态。令
$$
  R=I+\rho U,\quad \|U\|_{\rm op}=1,\quad U_{ii}=0,\quad
  0<\rho\le r<1,\qquad \delta=1-\alpha,\qquad
  S_R=\sum_{i<j}R_{ij}^2=\rho^2 S .
$$
$\rho=0$ 用独立等式。$F_R$ 是至少有一个 $p_{(j)}\le j\alpha/m$ 的概率。本篇给出 $F_R$ 的可计算界，未证明所有维度或半径都能通过。相较于 [1212](../1209-1216/1212-block-transfer.md)，这里不要求分组，允许不同的正负相关结构。

## 1　系数

使用 [1188 第 1、2 节](../1188-1195/1188-star-series.md) 的 $b_j,f_j,w_j=v_j$ 和中心区间差分 $\mathcal Q$。门槛为 $z_{(m-j)\alpha/m}$，$j=0,\ldots,m-1$。对非负指标 $t$ 定义
$$
 x_t=\frac{\mathcal Q(w_{t_1},\ldots,w_{t_m})}{\delta},\qquad
 \beta_t=\prod_i b_{t_i}.
$$
则 [1217](1217-signed-projection.md) 的 $M_n(2t)=\delta\sqrt{\beta_t}\,x_t$，奇次坐标上的系数为零。各层贡献除以 $\delta$ 后恰为 $\sum_{|t|=n}x_t D_t$，见 [1218](1218-radial-mass.md)。$x_t$ 在不同排列下不变。

取偶数 $N\ge6$。只涉及一条边的所有层合成
$$
    P(z)=\sum_{j=1}^{N/2} b_j x_{(0,\ldots,0,j,j)} z^{j-1}.
$$
在 $\sum_{n=2}^N\rho^n\sum_{|t|=n}x_t D_t$ 中，这部分正好为 $\sum_{i<l}R_{il}^2 P(R_{il}^2)$。除以 $S_R$ 得到 $P$ 在 $[0,r^2]$ 上的加权平均。

## 2　每层允许选择一个实数

设 $\mathcal T_n$ 包含非降的 $t$，要求 $|t|=n,\ 2t_m\le n$ 且至少三个正分量。记 $o_t$ 为不同排列数。定义
$$
 H_t(y)=
 \begin{cases}
       \max(0,-y),&2t_m=n\text{ 或 }n\text{ 为偶数且恰有三个正分量},\\
       |y|,&\text{其他}.
 \end{cases}
$$
对每个 $n\ge3$，任选实数 $\gamma_n$。令 $J_{mn}$ 如 1218 第 2 节，四维取其第 3 节给出的 $1/2$。定义
$$
 \begin{split}
 W_n={}&\sqrt{ B_{mn}\sum_{t\in\mathcal T_n}o_t\beta_t
                  H_t(x_t-\gamma_n)^2}\\
       &+J_{mn}\begin{cases}
               \max(0,-\gamma_n),&n\text{ 为偶数},\\
               |\gamma_n|,&n\text{ 为奇数}.
               \end{cases}                                           \tag{1}
 \end{split}
$$
本层混合项之和至少为 $-SW_n$。事实上先取出公共部分 $\gamma_n D_n^{\rm mix}$，由 1218 式 (2)、(3) 得第二行。对剩下的部分，在 $D_t$ 确定非负的位置可以把 $x_t-\gamma_n$ 的正部删去。构造系数向量，分量为删减后的系数乘 $\sqrt{\beta_t}$，其他位置置零。这个向量仍在 $\Pi$ 的像中。与 $K_n(U)$ 的内积等于与 $\Pi K_n(U)$ 的内积，故 [1217 式 (1)](1217-signed-projection.md) 及 Cauchy–Schwarz 给出第一行。这里操作和界均在每层内进行，无须不同阶共用同一 $\gamma_n$。

以下两层可直接用 [1218 式 (4)、(5)](1218-radial-mass.md) 代替 (1)，本次程序也这样做。
$$
 \begin{aligned}
 W_3&=\frac{m-2}{3(m-1)} |x_{(0,\ldots,0,1,1,1)}|,\\
 W_5&=\frac{|x_{(0,1,2,2)}+x_{(1,1,1,2)}|}{9}
         +\frac{|x_{(0,1,2,2)}-x_{(1,1,1,2)}|}{4}
              &&(m=4\text{ 时}).
 \end{aligned}
$$
某个水平区间上无需求得最优公共系数。只要对一个具体的数核验上界即可，也可以尝试多个并取已验证上界中最小的一个。

## 3　两种尾部估计

设 $a=(N+1+m/2)/(N+2)$，取 $ra<1$。则
$$
 \boxed{\begin{aligned}
       \frac{\alpha-F_R}{\delta S_R}
       &\ge \min_{0\le z\le r^2}P(z)
                        -\sum_{n=3}^N W_n r^{n-2}-T,\\
       T&=r^{N-1}\sqrt{B_{m,N+1}}\,
         \min\left\{\sqrt{\frac{\alpha}{\delta(1-ar^2)}},
                        \frac{2m}{1-ar}\right\}.
 \end{aligned}}                                                      \tag{2}
$$
由 [1217 式 (5)](1217-signed-projection.md)，余项除以 $\delta S_R$ 后，绝对值至多为
$$
       \delta^{-1}\sum_{n>N}r^{n-2}\sqrt{B_{mn}}\|M_n\|_2 .
$$
对 $n\ge N+1$，有 $B_{m,n+1}/B_{mn}=(n+m/2)/(n+1)\le a$。先用 Cauchy–Schwarz 和 $\sum_{n\ge1}\|M_n\|_2^2=\alpha\delta$，得第一个尾界。

另有 $\|M_n\|_2\le 2m\delta$。如 [1212 第 4 节](../1209-1216/1212-block-transfer.md)，独立测度下将接受指示按第一个 $p_i>\alpha$ 分成至多 $m$ 个乘积。固定其他各坐标次数后，中心坐标次数由总阶唯一确定，其余指示的系数平方和至多为 1。中心指示的每个归一化 Hermite 系数的绝对值至多 $2\delta$。当 $\delta\ge1/2$ 时直接用范数至多 1。当 $\delta<1/2$ 时 $z_\alpha<1$，由 [1188 第 3 节](../1188-1195/1188-star-series.md) 的导数界，绝对值至多 $g(0)z_\alpha\le e^{1/2}\delta$。这说明每个乘积在指定阶的范数至多 $2\delta$。代回余项，用 $\sqrt a\le a$ 得第二界。

若 (2) 的下界严格为正，就同时得到谱在 $[1-r,1+r]$ 内的全部相关矩阵的严格结论，独立矩阵除外。若下界非正，不能从中判定原猜想的真假。
