# 79　全水平的有向边界积分，单项份额和单对贡献均可能反向

2026-12-13。独立推导草稿。适用于任意有限检验数及正质量 $t_i$，$0<\alpha=\sum_i t_i<1$。令 $p_i=G(|Z_i|)$，$G=2\bar\Phi,\ g=2\phi,\ z_q=G^{-1}(q)$。联合中心高斯，方差 1。先合并完全重合或反号的方向。反例仅针对两个加强命题，原 Simes 不等式在所给例子中严格成立。

## 1　有向积分

最大成功集内第 $i$ 项的份额为其质量除以最大成功集质量，否则为零，记为 $H_i$。记
$$
D_i=t_i-EH_i,\quad
A_q(x)=\min(1,G(x)/q)\quad(x\ge0).
$$
对有序对 $i,j$，只用其余项定义
$$
Q_h=h+\max\{t(S):p_l\le h+t(S)\text{ 对所有 }l\in S\},
\quad U=Q_{t_i},\quad W=Q_{t_i+t_j}.
$$
允许空集。$U,W$ 各有有限个可能值。令 $\rho=R_{ij}$，$\sigma=\sqrt{1-\rho^2}>0$，$\phi_\sigma(y)=\phi(y/\sigma)/\sigma$。对 $s=\pm1$ 写
$$
L_s(x,u,w)=\phi_\sigma(s z_w-\rho x)\,
P(U=u,W=w\mid Z_i=x,Z_j=s z_w).
$$
取高斯条件分布，包括退化的剩余分布。定义
$$
B_{ij}=\sum_{u,w}\int_0^\infty
[A_u(x)-A_w(x)]\,[L_+(x,u,w)-L_-(x,u,w)]\,dx.
$$
则
$$
\boxed{D_i=t_i\sum_{j\ne i}R_{ij}B_{ij},\qquad
\alpha-F=\sum_i D_i.} \tag{1}
$$
核 $A_u-A_w$ 非负，且只在 $x>z_w$ 非零。每个 $L_s$ 只用一个未固定检验值 $x$，另一个值始终在门槛上。没有对小水平或小相关的假设。

**证明。** 先设正定。将 $p_i$ 强制为零所得最大成功质量记为 $Q$，由全部其他数据 $y$ 决定。恢复原 p 值后，$H_i=t_i\mathbf1_{\{p_i\le Q\}}/Q$。给定 $Z_i=x$ 后 $y$ 的条件密度记作 $f_x(y)$。利用整体反号对称性和 $A_q'(x)=-g(x)\mathbf1_{G(x)<q}/q$（几乎处处），分部积分得到
$$
\frac{EH_i}{t_i}
=\int_0^\infty\int -A'_{Q(y)}(x) f_x(y)\,dy\,dx
=1+\int_0^\infty\int A_{Q(y)}(x)\partial_x f_x(y)\,dy\,dx.
$$
边界用 $A_q(0)=1$ 及 $A_q(x)\le G(x)/t_i$，条件密度是固定高斯密度的平移，位置导数的绝对积分有固定上界。$\partial_x f_x=-\sum_{j\ne i} R_{ij}\partial_{y_j}f_x$。固定除 $j$ 外的其他坐标，$Q$ 在 $|y_j|\ge z_W$ 时为 $W$，否则为 $U$。因此
$$
\int_{\mathbb R} A_{Q(y)}(x)\partial_{y_j} f_x(y)\,dy_j
=(A_U(x)-A_W(x))[f_x(z_W,y_{\rm rest})-f_x(-z_W,y_{\rm rest})] .
$$
积分余下坐标得 (1)。

对于没有完全共线方向的半正定阵，可由含独立噪声的正定阵逼近。给定 $Z_i=x,Z_j=s z_w$ 后，若第 $k$ 项方差为零，则它是两项的线性组合，其关于 $x$ 的系数非零，否则与 $j$ 完全共线。故只有有限个 $x$ 可能落在决定 $U,W$ 的固定网格上。其他有正条件方差的项本身没有原子。因而几乎处处有条件概率收敛，并可用 $C G(x)/t_i$ 作积分包络。得到 (1) 在无完全共线的奇异模型中也成立，且 $B_{ij}$ 在这些模型处连续。

## 2　一个检验获得的份额可以严格超过名义额度

固定任意 $0<\alpha<1$，三个等权检验，$t=\alpha/3$，令 $X,Y$ 独立标准正态，
$$
Z_1=X,\qquad Z_2=\epsilon X+\sqrt{1-\epsilon^2}Y,\qquad
Z_3=-\epsilon X+\sqrt{1-\epsilon^2}Y ,
$$
$\epsilon\downarrow0$。写 $a=z_{3t},\ b=z_{2t},\ c=z_t$。则
$$
D_1=-\epsilon\,g(a)\big(g(c)-g(a)/3\big)+o(\epsilon)<0. \tag{2}
$$
严格性由风险率 $g/G$ 递增以及 $G(c)=G(a)/3$。而全局余量为
$$
\alpha-F=\epsilon\left\{g(a)[g(a)-g(c)]+g(b)[g(0)-g(a)]\right\}
+o(\epsilon)>0. \tag{3}
$$

直接验证。若 $|\epsilon X|<\min(a,(b-a)/2,(c-b)/2)$，则最大成功集不可能只包含 $Z_2,Z_3$ 中的一个。因为二者绝对值差至多 $2|\epsilon X|$，加入缺失项只需下降一个排名的门槛。例外事件概率为 $O(e^{-c_\alpha/\epsilon^2})$。在这同一条件下，两项同时越过 $z$（$z=a$ 或 $b$）恰要求 $\sqrt{1-\epsilon^2}|Y|\ge z+\epsilon|X|$。记条件概率
$$
P_z(X)=G\big((z+\epsilon|X|)/\sqrt{1-\epsilon^2}\big)
=G(z)-\epsilon g(z)|X|+O_{L^1}(\epsilon^2).
$$
余项由 $G',G''$ 有界及 $E X^2<\infty$ 得到。于是忽略上述指数小误差，
$$
EH_1=t+E\left[\left(\tfrac13\mathbf1_{\{|X|\ge a\}}-\mathbf1_{\{|X|\ge c\}}\right)P_a(X)\right],
$$
$$
F=t+E[\mathbf1_{\{a\le|X|<c\}}P_a(X)+\mathbf1_{\{|X|<a\}}P_b(X)] .
$$
用 $E[|X|\mathbf1_{\{|X|\ge z\}}]=g(z)$ 得到 (2)、(3)。

## 3　即使按无序对合计，仍有负项

记 $D_{ij}^{\rm bd}=R_{ij}(t_i B_{ij}+t_j B_{ji})$。由 (1) 有 $\sum_{i<j}D_{ij}^{\rm bd}=\alpha-F$。它与 68 中只保留一对相关的概率差不同。这里使用原模型的条件分布。

在第 2 节的例子中，对换 $2,3$ 同时将 $Z_1$ 反号，不改变联合分布。故 $tR_{12}B_{12}=tR_{13}B_{13}=D_1/2$。再看 $B_{21}$。给定 $Z_2=x,\ Z_1=s z_w$，则 $Z_3=x-2\epsilon s z_w$。对几乎所有固定 $x$，当 $\epsilon\downarrow0$ 时两个符号下 $p_3$ 相对网格的判定完全相同，且条件正态密度之差趋零。由 $C G(x)/t$ 作包络，得 $B_{21}\to0$。所以
$$
D_{12}^{\rm bd}
=-\tfrac12\epsilon\,g(a)[g(c)-g(a)/3]+o(\epsilon)<0 .
$$
同理 $D_{13}^{\rm bd}<0$。固定充分小的 $\epsilon>0$，再向单位阵作充分小的正定扰动，(2)、(3) 和这两个严格符号都因连续性保留。因此反例不依赖秩缺陷，也不局限于高水平或低水平。

## 4　未解决的另一种合计

把 (1) 按处在门槛上的下标 $j$ 求和，得到
$$
C_j=\sum_{i\ne j}t_i R_{ij}B_{ij},\qquad \sum_j C_j=\alpha-F.
$$
第 2 节的负数对应于相同的第一个下标 $i$。它没有直接判定 $C_j$ 的符号。即便能找到 $C_j<0$，仍需继续研究全部贡献的和。这里没有将任何逐项非负性作为猜想成立的必要条件。
