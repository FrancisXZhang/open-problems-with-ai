# 56　小质量方向相互强相关时的窄带与尾部

2026-12-13。接 [55](55-three-strips.md)，完成 [54](54-three-high.md) 的候选证明。仍有 $x\ge y>0,\ V=x+y\to0,\ b=z_V\to\infty,\ r_j=\rho_{1j}\to0$。可变号使 $r=\rho_{23}\ge c_0>0$。写 $\sigma=\sqrt{1-r^2}>0$，允许 $\sigma$ 以任意速度趋向零。

## 1　保持条件分布的移动

将 55 中 (6) 改进为
$$
L\le C\delta xy r_3^2 . \tag{1}
$$
要点是先固定 $p_1$，在移动第一项时同时微调第三项。由对称性给定 $Z_1=z_{\alpha-v}$，第三项落在 $E_3$ 内的概率记为 $m(v)$。55 第 1 节的双侧密度公式给出
$$
m(v)=\int_{\alpha}^1
d_3 e^{-d_3^2 r_3^2(z_{\alpha-v}^2+z_u^2)/2}
\cosh(d_3^2 r_3 z_{\alpha-v}z_u)\,du,\qquad
|m'(v)|\le C\delta r_3^2 .
$$
确实两个分位数都趋零，对 $v$ 求导，指数项产生 $O(r_3^2)$，双曲余弦的导数也有 $O(r_3^2)$，因 $\sinh l=O(l)$ 在零附近成立。

给定上述 $Z_1$ 及 $E_3$，$Z_3$ 是均值参数为 $r_3 z_{\alpha-v}$、方差参数 $1-r_3^2$ 的正态截在 $[-a,a]$。把 $v$ 移至 $v+y$ 时用同一均匀分位数生成截断变量。则
$$
|Z_3(v+y)-Z_3(v)|\le |r_3|[z_{\alpha-v-y}-z_{\alpha-v}].
$$
事实上均值参数增加 $h>0$ 时，新旧密度比递增，故分位数不下降。再将新变量平移 $-h$，所得分布是原正态在左右端点都左移 $h$ 后的截断，分位数不超过原来的分位数。后一句也可用未截断分布函数在两端点处的值作线性插值得到。

现在令 $Z_2=\beta Z_1+\gamma Z_3+\tau W$，$W$ 是独立标准正态，系数按回归决定。$\beta=(r_2-rr_3)/(1-r_3^2)=o(1)$，$\gamma=(r-r_2r_3)/(1-r_3^2)=O(1)$。两处用同一个 $W$，则
$$
|Z_2(v+y)-Z_2(v)|\le (|\beta|+|\gamma r_3|)[z_{\alpha-v-y}-z_{\alpha-v}]=o(y)
$$
对 $0<v<x$ 一致。故 $|Z_2(v)|<a$ 自动保证 $|Z_2(v+y)|<z_{\alpha-y}$。这不需要 $\tau>0$。按 $L$ 的定义，损失至多为 $\int_0^x |m(v+y)-m(v)|\,dv$，得到 (1)。

## 2　小余量强制两条相关比夹角更小

先证
$$
C_2+C_3=o(\delta xy\sigma^2). \tag{2}
$$
在 $C_j$ 的前两个条件 $I(0,t_j),E_j$ 下，固定 $Z_1,Z_j$。此时 $Z_k$ 的条件均值为 $O(\delta+V)$，因为这两个回归变量接近正交且绝对值为 $O(\delta+V)$。条件标准差不超过 $\sigma$，因为只对 $Z_j$ 回归就有这个标准差。故 $p_k\le t_k$ 的条件概率至多 $G((z_{t_k}-C(\delta+V))/\sigma)$。若方差为零则概率为零。因 $\sigma\le\sqrt{1-c_0^2}<1$ 且 $z_{t_k}\ge b$，有
$$
G((z_{t_k}-C(\delta+V))/\sigma)
\le t_k \exp(-c z_{t_k}^2/\sigma^2)=o(t_k\sigma^2).
$$
这里积分 $g(l)/G(l)\ge l$ 比较两个尾部。乘 $U_j=O(\delta t_j)$ 得到 (2)。

若 $P(A)\le\delta$，将 55 式 (3) 最后涉及重叠的部分合为 $G_2-L$，用 $U_j\ge\delta t_j$，有
$$
\delta K+G_2\le C_2+C_3+L .
$$
由 55 式 (2)，$xy r_3^2=o(K)$ 在 $r_3\ne0$ 时成立，当 $r_3=0$ 时该项为零。因此 (1)、(2) 迫使
$$
K=o(xy\sigma^2),\qquad G_2=o(\delta xy\sigma^2),\qquad
r_2^2 b^2=o(y\sigma^2),\quad r_3^2 b^2=o(x\sigma^2). \tag{3}
$$
后两式由 $x\min(r_2^2 b^2,1)+y\min(r_3^2 b^2,1)\le C K$ 得到。特别是 $r_2,r_3=o(\sigma)$。

## 3　直接下界未用掉的窄带

由 (3)，给定 $Z_1,Z_2$ 后，$Z_3$ 的均值、方差为
$$
\mu=r Z_2+\frac{r_3-r r_2}{1-r_2^2}(Z_1-r_2Z_2),\qquad
s^2=\sigma^2-\frac{(r_3-r r_2)^2}{1-r_2^2}=(1+o(1))\sigma^2 .
$$
我们要下界 $G_2=P(I(x,V),E_2,\alpha-x<p_3\le\alpha)$。令
$$
x<v<V,\qquad a-\tfrac12\min(a,\sigma)< Z_2<a .
$$
第一段长度为 $y$。给定 $v$ 和 $Z_1$ 的任一符号，第二段的条件概率至少为 $c\min(\delta,\sigma)$，因为 $r_2\to0$，两个坐标都在零附近。此时 $|\mu-a|\le C\sigma$，用到 $1-r\le\sigma^2$。只取
$$
a< Z_3 < a+\tfrac12\min(x,\sigma).
$$
因 $z_{\alpha-x}-a\ge x$，这符合 $G_2$ 的要求。该区间上的条件密度至少为 $c/\sigma$，故
$$
G_2\ge c y\min(\delta,\sigma)\min(1,x/\sigma)
\ge c\delta xy\sigma.
$$
这与 (3) 矛盾，包括 $\sigma$ 有正极限的情形。

至此 54 的反证序列各分支都得到矛盾。证明依赖 54 的分组和二元事实，55 的窄带容斥与重叠移动，以及本篇的截断分位数比较。没有使用 44 或小水平论证。下一步应独立检查所有事件分解、$\delta$ 与两个质量任意不等速时的误差，以及 54 第 2 节合并时的正差下界。
