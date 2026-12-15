# 882　用复变量保留闭路中相关矩阵的符号

2026-12-15。解析证明草稿，待独立复核。考虑实对称零对角矩阵 $M$，$\|M\|_{\rm op}\le1/4$。下文的矩阵算子范数在复 Euclidean 空间中取。对复变量 $z_1,\ldots,z_m$，置 $Z=\operatorname{diag}(z_i)$。记
$$
 G_M(z)=\det(I-MZ)^{-1/2},\qquad H=Z(I-MZ)^{-1},
$$
在原点选值为 1 的分支。所有函数均在闭单位多圆盘的一邻域内解析。$H$ 对称，$\|H\|_{\rm op}\le4/3$ 在该多圆盘内成立。

## 1　偶次数的生成函数

用 [855 第 2 节](../853-861/855-two-edge-derivatives.md) 的 $c_\nu(M)$。令 $r$ 为非负整数多指标，$|r|=\sum r_i$，$S(r)=\{i:r_i>0\}$。则
$$
 [z^r] G_M(z)=a_r c_{2r}(M),\qquad
 a_r=\prod_i\frac{\sqrt{(2r_i)!}}{2^{r_i}r_i!},\quad 2^{-|r|}\le a_r\le1.
 \tag{1}
$$
取独立标准正态 $X_i$，在 $z_i$ 为小正数时，对 $\exp(\sum_{i<j}M_{ij}\sqrt{z_i z_j}\,X_iX_j)$ 积分。正态二次型公式给出 $G_M$。在每个固定维数内先取足够小的邻域，即使用 $|M_{ij}|$ 也可积，故能逐项积分。由 $\mathbb E X_i^{2s}=(2s)!/(2^s s!)$ 即得 (1)，界用 $1\le\binom{2s}s\le4^s$。因此 $[z^r]G_M$ 是 $M$ 的 $|r|$ 次齐次多项式。

对无序对 $e=\{i,j\}$ 和 $f=\{k,l\}$，用 $\partial_e$ 表示同时改变 $M_{ij}=M_{ji}$ 这一变量。由行列式求导和逆矩阵求导，
$$
 \partial_e G_M=G_M H_{ij},\qquad
 \boxed{\quad
 \partial_f\partial_e G_M=G_M P_{ef},\quad
 P_{ef}=H_{ij}H_{kl}+H_{ik}H_{jl}+H_{il}H_{jk}.
 \quad} \tag{2}
$$
即使 $e=f$ 或仅共用一个端点也适用。事实上，$\partial_f H=H(E_{kl}+E_{lk})H$，其中 $E_{kl}$ 是单项矩阵。每个 $H_{ij}$ 被 $z_i$ 整除，若 $i\ne j$ 还被 $z_j$ 整除。

## 2　带指定位置的系数估计

给定整数 $n\ge3$，$0\le W_i\le1$，$S=\sum_i W_i^2\le12 n$。对任意有限指标族 $a$，给出 $D_a\subseteq\{1,\dots,m\}$，$|D_a|\le4$，非负数 $\lambda_a$，以及在闭单位多圆盘一邻域内解析的函数 $P_a$，使得在单位环面上
$$
 \sum_a|P_a(z)|^2\le U^2 .
$$
则无需对 $M$ 逐项取绝对值就有
$$
 \boxed{\quad
 \sum_a \lambda_a\sum_{|r|=n}
     |[z^r]\big(P_a G_M\big)|\prod_{i\in S(r)\setminus D_a} W_i
 \le 2^{40n} U\left(\sum_a\lambda_a^2\right)^{1/2}.
 \quad} \tag{3}
$$
这里 $W_i$ 对非零次数只乘一次。这个区别在同一位置多次出现时有用。

## 3　依次取出端点都未出现过的边

写
$$
 L=\log G_M=\frac12\sum_{l\ge2}\frac{\operatorname{tr}((MZ)^l)}l
      =\sum_{i\ne j} M_{ij}K_{ji},\qquad
 K=Z\sum_{l\ge2}\frac{(MZ)^{l-1}}{2l}.
$$
因对角为零，没有一次项。单位环面上 $\|K\|_{\rm op}\le1$，且 $K_{ji}$ 被 $z_i z_j$ 整除。对集合 $D$，令
$$
 L_D=\sum_{i\ne j:\,i\in D\ \text{或}\ j\in D}M_{ij} K_{ji}.
$$
按 $i\in D$ 与 $i\notin D,j\in D$ 分开，用行或列的 Cauchy–Schwarz 得 $|L_D|\le2 |D|$，仍在单位环面上。

为取总次数 $n$，展开 $G_M=\sum_{p\ge0} L^p/p!$ 只需 $p\le n/2$。在每个乘积中按顺序处理因子，从 $D=D_a$ 开始。每次用恒等式
$$
 L=L_D+\sum_{i,j\notin D,\ i\ne j} M_{ij}K_{ji}.
$$
取第一项时不改 $D$，整项保持未展开。取第二项时记录有序边 $(i,j)$ 并把两个端点加入 $D$。于是记录的 $q$ 条边端点两两不同，都在 $D_a$ 以外。这里不限制 $K$ 内部路径经过的标号。各步只是对给定先前记录的精确恒等式。

固定 $p$ 和 $q$ 处记录位置，记有序边为 $(i_t,j_t)$，$1\le t\le q$。每个未记录步的当前集合记为 $D^{(v)}$，终集为 $D'$。移出 $\prod_t M_{i_tj_t}$ 后，余下函数为
$$
 T_{a,\mathbf i,\mathbf j}(z)=P_a(z)\prod_t K_{j_t i_t}(z)
                    \prod_{v\ {\rm 未记录}} L_{D^{(v)}}(z).
$$
它的非零系数支撑必含全部记录端点，故 (3) 左侧的权重恰拆为
$$
 \prod_t W_{i_t}W_{j_t}\ \prod_{i\in S(r)\setminus D'}W_i .
$$

## 4　先固定每条有序边的首端点

固定 $\mathbf i$，对允许的 $a,\mathbf j,r$ 用一次 Cauchy–Schwarz。第一部分取 $|[z^r]T_{a,\mathbf i,\mathbf j}|$。由单位环面上的 Parseval 和 $2|D^{(v)}|\le2(4+n)\le6n$，该部分的平方和至多
$$
 (6n)^{2(p-q)}
 \sup_z\sum_a |P_a(z)|^2 \prod_t\sum_j |K_{j i_t}(z)|^2
 \le (6n)^{2(p-q)} U^2 .
$$
此处只在取出未记录步的统一上界之后才放宽 $\mathbf j$ 的限制。各列平方和至多为 1。

第二部分取 $\lambda_a\prod_t |M_{i_tj_t}| W_{i_t}W_{j_t}$ 和剩余支撑权重。固定 $a,\mathbf i,\mathbf j$，有
$$
 \sum_{|r|=n}\prod_{i\in S(r)\setminus D'} W_i^2
 \le 2^n 2^{|D'|}\prod_{i\notin D'}(1+W_i^2)
 \le 2^{2n+4}e^S .
$$
事实上先给各次数乘 $2^{-r_i}$，再将次数限制放宽，每个位置的所有正次权重之和为 1。故第二部分的平方根至多
$$
 2^{n+2}e^{S/2}\|\lambda\|_2
     \prod_t W_{i_t}\left(\sum_j M_{i_t j}^2 W_j^2\right)^{1/2}.
$$
对所有首端点求和时，每条记录边的代价至多
$$
 \sum_i W_i\left(\sum_j M_{ij}^2 W_j^2\right)^{1/2}
 \le S\|M\|_{\rm op}\le3n .
$$
此处用到的是 $M$ 每一列的平方和界。

对 $p$ 个位置的记录方式及 $p$ 求和，所得上界为
$$
 2^{n+2}e^{S/2} U\|\lambda\|_2
 \sum_{p=0}^{\lfloor n/2\rfloor}\frac1{p!}
        \sum_{q=0}^p\binom pq (6n)^{p-q}(3n)^q
 \le 2^{n+2} e^{15n} U\|\lambda\|_2
 \le 2^{40n}U\|\lambda\|_2 .
$$
这证明了 (3)。把每条闭路一开始就换成绝对边权，会失去 $K$ 的列平方和估计。
