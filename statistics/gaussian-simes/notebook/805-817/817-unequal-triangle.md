# 817　相关略有不等时，按最大集分别取正号的路线会失败

2026-12-15。解析证明草稿，待独立复核。以下反例仅针对 [805](805-equal-block.md) 的逐分组正号。它甚至没有说明一整条有向边的贡献为负。三项等权的完整不等式另见 [573](../573-576/573-three-levels.md)。

## 1　构造

对任意 $\varepsilon>0$，可以构造三个两两负相关的标准正态，使所有相关绝对值小于 $\varepsilon$，最大值与最小值之比小于 $1+\varepsilon$，但在所有充分小的显著性水平下，等权检验的有向项 $R_{12}B_{12}$ 中，第三项被选入较大门槛最大集的那部分严格为负。负号在对两个自由坐标积分后仍然成立。

取固定 $0<\delta<\min(1/2,\varepsilon/2)$ 和稍后指定的充分小 $\lambda>0$。写
$$
 b=\lambda(1,1,1+\delta)^\top,\quad
 D=1+\|b\|^2,\qquad s_i^2=1-b_i^2/D .
$$
令 $Y$ 为协方差 $I-bb^\top/D=(I+bb^\top)^{-1}$ 的中心高斯，$Z_i=Y_i/s_i$。则三条相关为 $R_{ij}=-b_i b_j/(D s_i s_j)$，条件由 $\lambda\downarrow0$ 时的极限保证。置
$$
 a=b_1s_1=b_2s_2,\quad c=b_3s_3,\quad
 \beta=\frac{a+c}{2a}.
$$
因为 $c/a\to 1+\delta$，可固定 $\lambda$ 使 $a<c<2a$，并使
$$
 s_1^2(\beta^2-1)>(2a-c)^2. \tag{1}
$$
事实上左侧趋于 $(1+\delta/2)^2-1>0$，右侧趋于零。联合密度正比于
$\prod_i\phi(s_i Z_i)\exp[-(aZ_1+aZ_2+cZ_3)^2/2]$。

## 2　第三项入选时的积分

令 $z=G^{-1}(\alpha)$，$x=Z_1>z$，$t=|Z_3|$。按 [790](../788-797/790-weighted-boundary.md) 及 [800 第 2 节](../798-804/800-negative-triangles.md)，第三项被选入较大门槛最大集时恰有 $t\ge z$，$W=\alpha$。较小门槛 $U$ 为 $\alpha/3$ 或 $2\alpha/3$。忽略正的常数和只依赖 $z$ 的正因子，该分组对有向项的贡献为
$$
 \int_z^\infty\!\!\int_z^\infty
 J(x;t)\,\frac{\phi(s_1x)}{\phi(x)}\phi(s_3t)\,K(x,z,t)\,dt\,dx ,
$$
其中 $J(x;t)=\min(1,G(x)/U)-G(x)/\alpha$，令 $g(v)=e^{-v^2/2}$，则
$$
 K(x,z,t)=g(ax-az-ct)+g(ax-az+ct)
          -g(ax+az-ct)-g(ax+az+ct).
$$
已将负相关的负号计入。若 $z<x\le\beta z$，则前两项的和至多为
$$
 2g(ax-az-ct)
 =2e^{-2az(ct-ax)}g(ax+az-ct)
 \le2e^{-a(c-a)z^2}g(ax+az-ct).
$$
所以在所有充分大的 $z$ 下，这一整段有 $K\le-\tfrac12 g(ax+az-ct)$。

## 3　积分后符号仍为负

取矩形
$$
 z+\tfrac1{10z}\le x\le z+\tfrac1{5z},\qquad z\le t\le z+1/z .
$$
它最终位于上述负号区域内。由 $z\le\phi(v)/\bar\Phi(v)\le2z$ 在 $z\le v\le z+1/(5z)$ 上对大 $z$ 成立，
$$
 2/3< e^{-2/5}\le G(x)/\alpha\le e^{-1/10}.
$$
故 $J(x;t)\ge1-e^{-1/10}$。在此矩形上 $ax+az-ct=(2a-c)z+O(1/z)$。于是负部积分至少为
$$
 C_1 z^{-2}
 \exp\left(\tfrac12[1-s_1^2-s_3^2-(2a-c)^2]z^2\right),
$$
其中 $C_1>0$ 与 $z$ 无关。

正部只能在 $x>\beta z$。在这里 $K\le2$，且
$$
 J(x;t)\le 3G(x)/\alpha\le 3e^{-(x^2-z^2)/2}
$$
由高斯风险率下界。对两个高斯尾部分别积分，正部至多为
$$
 C_2 z^{-2}\exp\left(\tfrac12[1-s_1^2\beta^2-s_3^2]z^2\right).
$$
由 (1)，正负两者之比趋于零。故该分组的积分严格为负。

未入选分组 $W=2\alpha/3$ 的贡献以及其他有向边尚未合计。这个构造说明，若想去掉 [815](815-explicit-fraction.md) 的组内等相关要求，不能直接把每个最大集分组的正号沿用到任意接近等相关的矩阵上。
