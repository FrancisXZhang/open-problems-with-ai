# 459　从可保留的权重推出成对指数界

2026-12-14。解析证明草稿，待独立复核。本篇是一条高斯积分不等式，不要求 Simes 猜想成立。它允许每项有自己的门槛。

## 1　命题

令 $Y$ 是有限维标准高斯向量，$a_i$ 为单位向量，$Z_i=\langle a_i,Y\rangle$，$r_{ij}=|\langle a_i,a_j\rangle|$。有限个 $w_i>0$ 合计为 1。任取 $x_i\ge0$，$K\ge1$。设
$$
 0\le d_i(Y)\le f_i(Z_i),\qquad
 \mathbb E f_i(Z_i)\le1,\qquad f_i(z)=0\ \ (|z|<x_i),
 \qquad \sum_i w_i d_i(Y)\le K\quad\text{几乎处处}.
$$
令 $\lambda_i=w_i\mathbb E d_i$。那么
$$
 \boxed{\quad\sum_{i,j}\lambda_i\lambda_j
       \exp(x_i x_j r_{ij}/4)\ \le\
       4K(4/3)^{1/4}<5K .\quad}\tag{1}
$$
求和包含对角。矩阵可以奇异，相关系数可正可负。只需 $f_i$ 可积，$d_i$ 可以看全部样本。证明分两步。先沿一个坐标移动样本，用同一个可积函数控制各次移动。再用反向高斯积分不等式将移动后的积分从下方估计。

## 2　同一个可积上界

将 $d_i(y)$ 和 $d_i(-y)$ 平均，对 $f_i$ 作相同处理。假设及 $\lambda_i$ 不变。以下全部函数 $d_i,f_i$ 均为偶函数。写
$$
 b=1/2,\qquad \sigma=\sqrt{1-b^2},\qquad
 P_b g(y)=\mathbb E g(by+\sigma Y'),
$$
其中 $Y'$ 为独立标准高斯。令 $\phi$ 为标准正态密度，$\phi_\sigma$ 为标准差 $\sigma$ 的中心正态密度。定义
$$
 L_j(y)=\int_{\mathbb R} f_j(z)\phi(z)
         \exp(bz Z_j(y)-b^2z^2/2)\,dz,\qquad
 L=\sum_j w_j L_j .
$$
按正态矩母函数及 Tonelli 定理，$\mathbb E L\le1$。直接展开平方给出
$$
 \frac{\phi_\sigma(z-bq)}{\phi(z)}
 =\sigma^{-1}\exp(bzq-b^2z^2/2)
 \exp\left(-\frac{b^2(q-bz)^2}{2\sigma^2}\right).\tag{2}
$$

固定 $i$。写 $y=V+x a_i$，$V\perp a_i$。为每个 $j$ 选 $\epsilon_{ij}\in\{-1,1\}$，使 $\epsilon_{ij}\langle a_i,a_j\rangle=r_{ij}$。置
$$
 g_i(y)=\sum_j w_j e^{b x_i x_j r_{ij}}d_j(y)
                         \mathbf1_{\{\epsilon_{ij}Z_j(y)>0\}} .
$$
当 $x\ge x_i,\ u<0$ 时，
$$
 P_b g_i(V+u a_i)\le\sigma^{-1} L(V+x a_i).\tag{3}
$$
事实上，每项先用 $f_j$ 取代 $d_j$。在 (2) 中取 $q=Z_j(V+u a_i)$，去掉最后一个指数因子。在积分的半轴上 $\epsilon_{ij}z\ge x_j$ 几乎处处成立，因此
$$
 bz\{Z_j(V+x a_i)-q\}=b(x-u)\epsilon_{ij}z r_{ij}\ge b x_i x_j r_{ij}.
$$
这已吸收 $g_i$ 中的额外因子。最后将半轴积分扩至整条实轴。

## 3　换掉一个坐标

相对于标准高斯测度定义密度函数
$$
 F_i(V+u a_i)=2 w_i\mathbf1_{\{u<0\}}
                  \int_0^\infty \phi(x)d_i(V+x a_i)\,dx .
$$
由 $d_i\le f_i$ 和 $f_i$ 的偶性，$F_i\le w_i$ 几乎处处。由 $d_i$ 的中心对称性，$\mathbb E F_i=\lambda_i/2$。这里对称性只在同时积分 $V$ 和 $x$ 后使用。把 (3) 先对负半正态 $u$，再对 $V$ 和带权的正半轴 $x$ 积分，得到
$$
 \sum_i\mathbb E[F_i P_b g_i]
 \le \sigma^{-1}\mathbb E\left[L\sum_i w_i d_i\mathbf1_{\{Z_i>0\}}\right]
 \le K/\sigma .\tag{4}
$$

[398 第 3 节](../398-405/398-retained-labels.md) 的热方程证明对任意两个非负有界函数适用。取 $b=1/2$，
$$
 \mathbb E[F_i P_b g_i]\ge
        (\mathbb E\sqrt{F_i}\,\mathbb E\sqrt{g_i})^2 .
$$
两者有界，因为系统有限且 $d_j\le K/w_j$。第一项至少为 $\lambda_i/(2\sqrt{w_i})$。对第二项，用 $\sum_j w_j d_j\le K$ 和柯西不等式得
$$
 \sqrt{g_i}\ \ge K^{-1/2}
 \sum_j w_j e^{x_i x_j r_{ij}/4}d_j\mathbf1_{\{\epsilon_{ij}Z_j>0\}} .
$$
再对 $Y$ 取期望，右边变为 $\sum_j\lambda_j e^{x_i x_j r_{ij}/4}/(2\sqrt K)$。因此
$$
 \sum_i\frac{\left(\lambda_i\sum_j\lambda_j e^{x_i x_j r_{ij}/4}\right)^2}
                  {16 w_i K}
 \le K/\sigma .
$$
用 $\sum_i w_i=1$ 再作一次柯西不等式，得到 (1)。

## 4　共同门槛

设 $W_i=-\log(2\bar\Phi(|Z_i|))$，$z(s)=\Phi^{-1}(1-e^{-s}/2)$。若全部 $x_i=z(s)$ 且 $s\to\infty$，由正态尾界 $z(s)^2/s\to2$。因此对任意固定 $0<c<1/2$，当 $s$ 充分大时，
$$
 \sum_{i,j}\lambda_i\lambda_j e^{c s r_{ij}}\le5K .
$$
若另知 $s^2\sum_{i,j}\lambda_i\lambda_j r_{ij}^2\to0$，则对每个这样的 $c$ 有
$$
 \sum_{i,j}\lambda_i\lambda_j(e^{c s r_{ij}}-1)\to0 .
$$
取 $c<c'<1/2$。在 $s r_{ij}>M$ 的部分用 $5K e^{-(c'-c)M}$，在剩下的部分用 $c e^{cM}s r_{ij}$ 和柯西不等式。先取系统极限再令 $M\to\infty$。反过来由 $e^u-1\ge u^2/2$ 即得平方和收敛。这个等价性可用于 [455 式 (1)](../448-458/455-variable-gap.md)，该篇从误报率推出平方和收敛时的相关条件仍然需要。
