# 583　中心投影中的等号强迫哪些方向正交

2026-12-14。解析证明草稿，待独立复核。接 [578](../577-582/578-central-projection.md) 和 [579](../577-582/579-fixed-levels.md)。以下几何结论不假设低维 Simes 不等式，也无需低维等号分类。

## 1　两个可以逐点比较的函数

固定 $g\ge2$ 条不同的无向直线，用单位向量 $u_1,\ldots,u_g$ 表示，张成 $\mathbb R^d$。权重 $w_j>0$ 的和为 1。写 $\rho_{ij}=u_i^\top u_j$，$s_{ij}=\sqrt{1-\rho_{ij}^2}$，$G(t)=2\bar\Phi(t)$，$z_q=G^{-1}(q)$。删去第 $i$ 组，记
$$
 V_i=u_i^\perp,\qquad v_{ij}=(u_j-\rho_{ij}u_i)/s_{ij}\quad(j\ne i).
$$
对于 $y\in V_i$ 定义
$$
 \begin{aligned}
 H_i(y)&=\max_S\frac{\min_{j\in S}|\langle v_{ij},y\rangle|}{z_{w(S)}},\\
 L_i(y)&=\max_S\frac{\min_{j\in S}|\langle u_j,y\rangle|}{z_{w(S)}} ,
 \end{aligned}\tag{1}
$$
其中 $S$ 遍历不含 $i$ 的非空子集，$w(S)=\sum_{j\in S}w_j$。所有门槛都严格为正，即使有残差在同一条直线上也保留全部标签。$H_i$ 用标准化残差，$L_i$ 用给定 $Z_i=0$ 时的实际投影。两者连续、一次正齐次，且 $H_i\ge L_i$。若 $y\ne0$ 则 $L_i(y)>0$，因为原方向张成全空间。

令 $Y_i$ 是 $V_i$ 中的标准高斯，定义
$$
 P_i=\Pr\{H_i(Y_i)\ge1\},\qquad
 J_i=\Pr\{H_i(Y_i)\ge1>L_i(Y_i)\}.
$$
有
$$
 J_i=0\quad\Longleftrightarrow\quad H_i=L_i\ \text{在整个 }V_i\text{ 上成立}. \tag{2}
$$
若某处严格，沿该射线缩放得到 $H_i>1>L_i$，由连续性有正测度开球，故 $J_i>0$。

固定表时，这些量直接给出
$$
 \lim_{\alpha\uparrow1}\frac{\alpha-F(\alpha)}{1-\alpha}
 =\sum_i\big(1-w_i-P_i+J_i\big). \tag{3}
$$
事实上，在 $|Z_i|<z_\alpha$ 上该组必不能入选，其他投影可耦合为 $u_j^\top Y_i+\rho_{ij}Z_i$。随着 $\alpha\uparrow1$，条件拒绝概率趋于 $P_i-J_i$。退化相关无妨，因为对 $j\ne i$ 单个极限投影的方差 $s_{ij}^2>0$，有限个门槛全无原子。按 [578](../577-582/578-central-projection.md) 的容斥，两个中心事件的交集概率为 $O((1-\alpha)^2/s_{ij})$。接受要求至少命中一个中心事件。相加再用 $\sum_iw_i=1$ 得 (3)。同理，若方向和权重同时收敛到上述表，组数不变，极限方向两两不同，权重均有正极限，则 (3) 右边按极限表取值，等式仍成立。可把全部向量和标准高斯放到同一个固定维空间，用正交投影得到 $Y_i$，允许极限秩下降。

## 2　取等号时，任一最优集合都有一个正交方向达到最小值

假设 $J_i=0$。取任意 $0\ne y\in V_i$，设 $S$ 在 $L_i(y)$ 中取到最大，记
$$
 c=\min_{l\in S}|\langle u_l,y\rangle|>0 .
$$
则必有以下两条结论。

1. 存在 $k\in S$ 使 $\rho_{ik}=0$ 且 $|\langle u_k,y\rangle|=c$。
2. 未入选的每个 $l\ne i$ 都满足 $|\langle v_{il},y\rangle|<c$。

因为标准化使每个绝对投影除以 $s_{il}\le1$。若第一条失败，标准化后原集合最小值严格变大。若第二条失败，可在标准化后加入该项而不减小最小值，分母严格下降。两者均与 (2) 矛盾。

由第一条可知
$$
 \boxed{\quad J_i=0\quad\Longrightarrow\quad
 \operatorname{span}\{u_k:\rho_{ik}=0\}=V_i .\quad} \tag{4}
$$
否则在 $V_i$ 中取垂直于左边空间的非零 $y$ 即得矛盾。因此，只要有一个端点的正交方向不能张满其正交补，就能得到正的 $J_i$。例如满秩表中只要有一条非零相关边，该边两端都满足 $J_i>0$。

## 3　从任一非零相关边产生新的正交关系

仍设 $J_i=0$。取 $j$ 使 $0<|\rho_{ij}|<1$，用 $y=v_{ij}$。因 $|\langle v_{ij},y\rangle|=1$ 而 $c\le1$，第二条迫使 $j\in S$。故 $c\le|\langle u_j,y\rangle|=s_{ij}$。第一条给出 $k$，一定不同于 $i,j$，且
$$
 \rho_{ik}=0,\qquad |\rho_{jk}|=c\,s_{ij}>0.
$$
又比较标准化后的单项 $\{j\}$，得
$$
 \frac{c}{z_{w(S)}}=L_i(y)=H_i(y)\ge\frac1{z_{w_j}} .
$$
所以若 $x=\max_{h\ne l}|\rho_{hl}|$，有
$$
 \boxed{\quad
 w(S)\ge G(cz_{w_j}),\qquad
 0<c\le\min(s_{ij},x/s_{ij}),\qquad
 |\rho_{jk}|\le1-\rho_{ij}^2 .
 \quad} \tag{5}
$$
此外对 $l\in S$，
$$
 |\rho_{jl}-\rho_{ij}\rho_{il}|\ge c\,s_{ij}=|\rho_{jk}|. \tag{6}
$$
这是直接代入角度得到的逐项约束。即使最优集合或最小投影有多个实现者，(4) 至 (6) 仍成立。

取 $|\rho_{ij}|=x>0$ 时，$s=\sqrt{1-x^2}$，则
$$
 \min(s,x/s)\le \kappa=\sqrt{(\sqrt5-1)/2}<0.787 .
$$
的确，两项分别随 $x$ 严格递减和严格递增，交点满足 $s^4+s^2=1$。若两个端点都有 $J=0$，(5) 对两种次序分别有效。

## 4　四个方向的例子

取两个独立的标准正态变量 $X,Y$，令
$$
 (Z_1,Z_2,Z_3,Z_4)=\left(X,Y,\frac{X+Y}{\sqrt2},\frac{X-Y}{\sqrt2}\right).
$$
四条直线的夹角每隔 $45^\circ$，非零相关边构成一个四边形。给定 $X=0$，其余三项绝对值依次为 $|Y|,|Y|/\sqrt2,|Y|/\sqrt2$。将每一项除以自己的条件标准差后，三项绝对值都等于 $|Y|$。由旋转对称性，选任一项固定为零都有相同结论。

令 $b=z_{3/4}$。标准化后，只要 $|Y|\ge b$ 就拒绝，所以 $P_i=3/4$。标准化前，三个可能的门槛中最小的是
$$
 \min(z_{1/4},\sqrt2\,z_{1/2},\sqrt2\,b)=\sqrt2\,b .
$$
这是因为 $z_q$ 递减，且由 [578](../577-582/578-central-projection.md) 的式 (1) 有 $z_{1/4}>z_{9/16}\ge\sqrt2\,b$。因此决定恰在 $b\le |Y|<\sqrt2\,b$ 时改变。于是
$$
 J_i=\frac34-G(\sqrt2\,b)\approx 0.09773951,\qquad
 \lim_{\alpha\uparrow1}\frac{\alpha-F(\alpha)}{1-\alpha}=4J_i\approx0.39095805 .
$$
约 $9.77\%$ 表示固定一项为零后，两种处理作出不同决定的条件概率。原检验的拒绝概率是式 (3) 中的 $F(\alpha)$。

用 python-flint 0.9.0 可直接复算。

~~~python
from flint import arb, ctx
ctx.prec = 156
b = arb(2).sqrt() * (arb(3) / 4).erfcinv()
J = arb(3) / 4 - b.erfc()
assert arb('0.09773951') < J < arb('0.09773952')
print(J, 4 * J)
~~~
