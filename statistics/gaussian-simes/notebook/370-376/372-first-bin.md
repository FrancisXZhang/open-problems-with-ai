# 372　从第一个泊松区间提取平方平均余量

2026-12-13。局部证明草稿，待独立复核。沿用 [370](370-continuous-prefix.md)、[371](371-poisson-survival.md)，证明
$$
 \boxed{\qquad
 \frac1m\sum_i C_i=\mathbb E[(1-A_2)\psi_2]
 \ge c\,g/h-O(m^{-\gamma/2}),\qquad c>0 .
 \qquad}\tag{1}
$$
常数可以依赖固定参数 $b,\gamma,\kappa$。本篇只用第 2 名所对应的第一个区间 $[0,\lambda_2]$ 做定量估计。

## 1　同时让区间增量成为凸函数

原有的 $\lambda_l$ 虽凸，差 $\lambda_l-\lambda_2$ 不一定凸。为单独估计 (1)，引入新的上界。定义
$$
 d(y)=\begin{cases}\phi(y)&y\le-1,\\(y+2)\phi(1)&y>-1,\end{cases}
 \qquad L^+(y)=\int_{-\infty}^y d(u)\,du .
$$
$d$ 非负、非减且凸。其右段为密度在 $-1$ 处的切线，左段有 $\phi''(y)=(y^2-1)\phi(y)\ge0$。在 $[-1,0]$ 切线在密度上方，在 $[0,\infty)$ 有 $d(y)\ge2\phi(1)>\phi(0)$。故 $L^+\ge L$，其中 $L$ 为 370 的延长函数。

在 370 的 $M_s$ 中把 $L$ 换成 $L^+$，在 $s=x_l$ 处所得函数记为 $M_l^+$。令 $\lambda_l^+=lM_l^+/h$。当 $l\ge2$，$\lambda_l^+-\lambda_2^+$ 非负、偶且凸。事实上，$l/h=mG(x_l)$，分母消去。每个有符号输入 $w=\pm b X_i$ 的差为
$$
 L^+((w-x_l)/\sigma)-L^+((w-x_2)/\sigma)
 =\int_{x_l}^{x_2}d((w-s)/\sigma)\,ds/\sigma ,
$$
它是 $w$ 的凸函数。求和并对独立噪声取期望即得。相同证明给所有区间的单调性。

对每个 $1\le l\le J$，有
$$
 0\le\mathbb E(M_l^+-A_l)\le C_b m^{-\gamma}.\tag{2}
$$
写 $x=x_l$。对标准正态 $X_i$ 用非负积分换序，左侧期望为
$$
 \int_{-1}^{\infty}(d(y)-\phi(y))
 \frac{G((x+\sigma y)/b)}{G(x)}\,dy .
$$
当 $m$ 充分大时 $(x-\sigma)/b\ge x$。由正态风险率至少为自变量，这个尾比至多
$$
 \exp\big(-\sigma^2 x^2/(2b^2)-\sigma xy/b^2\big).
$$
在 $[-1,0]$ 及 $[0,\infty)$ 分别积分，用 $d(y)-\phi(y)\le C(1+|y|)$，得到 $O_b(\exp(-\sigma^2 x^2/(2b^2)+O_b(x)))$。按 370 式 (3) 后的指数比较，$\sigma^2/b^2\ge2\gamma$ 且 $1-\gamma/8\ge31/32$，故有 (2)。

## 2　分离第一个区间

令 $\psi^+$ 为把 371 的 $\psi_2$ 中所有 $\lambda_l$ 换成 $\lambda_l^+$ 后得到的条件概率，保留相同的 $K$。同一个泊松过程上，若两事件不同，至少有一个 $l$ 的区间 $(\lambda_l,\lambda_l^+]$ 出现了点。故
$$
 0\le\psi_2-\psi^+\le\sum_{l=2}^J(\lambda_l^+-\lambda_l),\qquad
 \mathbb E(\psi_2-\psi^+)\le C_b J^2 m^{-\gamma}/h .\tag{3}
$$
令 $X=M_2^+,\ u=2/h$，则 $\psi^+=e^{-uX}B_0$，其中
$$
 B_0(Y)=\mathbf1_K\Pr_N\{N(\lambda_l^+-\lambda_2^+)\le l-2\ \text{对 }3\le l\le J\}.
$$
因为 $L_*<2$ 首先要求 $[0,\lambda_2^+]$ 没有点，之后的增量仍服从独立的单位强度泊松过程。由第 1 节的凸性和 371 第 2 节的到达时刻论证，$B_0$ 是偶对数凹函数，且 $0\le B_0\le1$。由 (3) 和 371 式 (2)，
$$
 \mathbb E B_0\ge\mathbb E\psi^+\ge p_*/2 .
$$

为换回原得分，注意 $\psi_2\le e^{-2 A_2/h}$。在 $A_2\le hT$ 时用 (3)，在 $A_2>hT$ 时用 $A_2\psi_2\le hT e^{-2T}$，所以
$$
 \mathbb E[A_2(\psi_2-\psi^+)]\le C_b T J^2m^{-\gamma}+hT e^{-2T}=O_b(m^{-\gamma/2}).
$$
因 $X\ge A_2$，得到
$$
 \mathbb E[(1-A_2)\psi_2]\ge
 \mathbb E[(1-X)e^{-uX}B_0]-O_b(m^{-\gamma/2}).\tag{4}
$$
新延长只在本篇用于下界。371 的停止集合及后续的截面均使用原 $M_s$。

## 3　高斯相关不等式给出的下界

记 $\mu=\mathbb E X\in[1,1+C_bm^{-\gamma}]$。使用 Royen 的高斯相关不等式，详见 [Latała 和 Matlak 的证明，第 1 页](https://arxiv.org/pdf/1512.08776#page=1)。对中心高斯分布下任意两个中心对称凸集，交集概率至少为两者概率之积。这里底层 $Y$ 非退化，非空内部凸集的边界为零测集，无内部者也为零测集。故可用于开或闭的水平集。$X$ 为偶凸函数，$B_0$ 的上水平集也是中心对称凸集。逐层积分得到
$$
 \mathbb E[(\mu-X)B_0]\ge0,\qquad
 \mathbb E[(\mu-X)_+^2 B_0]\ge\mathbb E[(\mu-X)_+^2]\,\mathbb E B_0 .\tag{5}
$$
前式把 $\{X>r\}$ 作为凸集的补集，后式直接取 $\{X<r\}$。这两条都不要求 $X$ 与其他区间的得分独立。

逐点有
$$
 (\mu-X)(e^{-uX}-e^{-u\mu})\ge u e^{-u\mu}(\mu-X)_+^2 .
$$
对 $X\le\mu$ 用 $e^y\ge1+y$，其余位置左侧非负。因 $u\le2$，由 (5) 得
$$
 \mathbb E[(1-X)e^{-uX}B_0]\ge
 \frac{c_1}{h}\big(\mathbb E(\mu-X)_+\big)^2-O_b(m^{-\gamma}) .\tag{6}
$$

## 4　用高斯二次型量出波动

设 $g>0$，令
$$
 V=m^{-1}\sum_i v_i v_i^\top,\qquad
 D=(Y^\top VY-\operatorname{tr} V)/\sqrt{2g}.
$$
$\operatorname{tr}(V^2)=g$。如 [339 第 3 节](../331-339/339-two-averages.md)，给定 $Z_i=z$ 后 $Y$ 的均值为 $zv_i$，协方差为 $I-v_iv_i^\top$。由 $\mathbb E[Z_i^2-1\mid |Z_i|\ge x]=2x\phi(x)/G(x)$，
$$
 \mathbb E[(A_2-1)D]
 =\frac{2x_2\phi(x_2)}{G(x_2)}\sqrt{g/2}\ge c_2 T\sqrt g .
$$
$D$ 是若干个独立 $N_j^2-1$ 的线性组合，系数 $r_j\ge0$ 满足 $\sum_j r_j^2=1/2$。对 $\theta=\pm1/4$，用 $|2\theta r_j|\le1/2$ 以及 $-y-\log(1-y)\le2y^2$，得
$$
 \mathbb E e^{\theta D}=\prod_j e^{-\theta r_j}(1-2\theta r_j)^{-1/2}\le C .
$$
所以 $\mathbb E[|D|\mathbf1_{\{|D|>100T\}}]\le C e^{-100T/8}$。又 $0\le A_2\le e^{t_2}\le m^2$，故
$$
 \mathbb E|A_2-1|\ge c_3\sqrt g-O(m^{-3}),\qquad
 \mathbb E(\mu-X)_+=\tfrac12\mathbb E|\mu-X|
 \ge c_4\sqrt g-O_b(m^{-\gamma}).
$$
第二式用 (2)。平方后下界至少为 $c_5g-O_b(m^{-2\gamma})$，这是由 $x\le y+z$ 推出 $x^2\le2y^2+2z^2$。代入 (6)、(4) 得 (1)。当 $g=0$ 时由 371 中 $C_i\ge0$ 直接成立。
