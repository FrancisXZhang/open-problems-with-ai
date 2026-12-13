# 350　控制平方较多的行在总误差中的份量

2026-12-13。局部解析草稿，待独立复核。接 [349](349-average-criterion.md)。考虑能否在条件 (ii) 中把 25 换成任意固定的正数。本篇证明一个矩阵不等式。它将 [346](346-four-labels.md) 中最坏行的估计换成带权平均。

## 1　半正定性限制了行平方和的集中程度

设 $R$ 为任意 $m$ 阶相关阵，$L>0$，令 $Y_{ij}=L|\rho_{ij}|$，**这里包括对角**。下标独立均匀抽取，写
$$
 w_i=\mathbb E_j Y_{ij}^2,\qquad \widehat v=\mathbb E_i w_i,\qquad
 b=\mathbb E_i w_i^2,\qquad N=(\mathbb E_{ij} Y_{ij}^8)^{1/8}.
$$
则
$$
 \boxed{\qquad b\le (N\widehat v)^{4/3} .\qquad}\tag{1}
$$

令 $K_{ij}=Y_{ij}^2$。取相关阵的单位 Gram 向量 $a_i$，则 $K$ 是 $L a_i a_i^\top$ 在 Frobenius 内积下的 Gram 矩阵。故由该内积的 Cauchy 不等式，
$$
 b^2=(\mathbb E_{ij} w_i K_{ij})^2
 \le \widehat v\,\mathbb E_{ij}w_i w_j K_{ij}.
$$
右端的期望用指数 $4/3,4$ 的 Hölder 不等式，再利用抽取下标独立，
$$
 \mathbb E_{ij}w_i w_j K_{ij}
 \le N^2\|w\|_{4/3}^2\le N^2\widehat v\, b^{1/2}.
$$
末步由 $\mathbb E w^{4/3}\le(\mathbb E w)^{2/3}(\mathbb E w^2)^{1/3}$。消去 $b^{1/2}$ 即得 (1)，$b=0$ 时平凡。

## 2　固定三个或四个标签的代价

设 $T=\log m\le L\le11T$，写 $X_{ij}=Y_{ij}$ 对 $i\ne j$，$X_{ii}=0$。这里恢复 [345](345-large-ranks.md) 的 $v=\mathbb E X_{ij}^2,\ Q(u)=\mathbb E e^{u X_{ij}}$。假设
$$
 L^{-24}\le v\le1,\qquad Q(B)\le2 ,
$$
其中 $B\ge1$。于是 $\widehat v=v+L^2/m\le2v$ 对充分大 $m$ 成立。又 $x^8\le8! e^x$ 对 $x\ge0$ 成立，对角对八阶矩的贡献为 $L^8/m=o(1)$，所以 $N$ 有绝对上界。

取 $d=3$ 或 4，$i_1,\ldots,i_d$ 独立均匀，$Z$ 为各位置之间最大的 $X$。取连接所有 $d$ 个位置的三条无向边，允许重边，无自环。记 $P_3$ 为对应三个 $X$ 的乘积。对任意固定 $A\ge100,\ B\ge300 A$，
$$
 \mathbb E\left[\mathbf1_{\text{下标互异}} P_3 e^{AZ}\right]\le C v^{1+1/8} .\tag{2}
$$

先不带指数权重，允许抽到重复标签，并把 $X$ 换成 $Y$ 作上界。令 $s_i=\mathbb E_j Y_{ij}\le\sqrt{w_i}$。

* 三个位置若有重边，平均为 $\mathbb E_i w_i s_i\le\sqrt{\widehat v b}$。若为三角形，用 $2xy\le x^2+y^2$ 归到重边。
* 四个位置为星形时，平均为 $\mathbb E_i s_i^3\le\sqrt{\widehat v b}$。为路径时，对中间一条边的两端使用 $2s_i s_j\le s_i^2+s_j^2$，同样归到星形。

由 (1) 得 $\mathbb E P_3\le C v^{7/6}$。在 $Z\le\log(1/v)/(32A)$ 时只需再乘 $v^{-1/32}$。在其余互异标签上用 $P_3\le L^3$ 粗估会损失对数因子。直接由 $P_3\le Z^3\le C e^{A Z}$，按 345 式 (2) 的最大边计数，总贡献至多 $C v^{(B-2A)/(32A)}\le C v^6$。因 $7/6-1/32>1+1/8$，得到 (2)。
