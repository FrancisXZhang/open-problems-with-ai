# 545　三条等角直线的双侧高斯 Simes 不等式及显式余量

2026-12-14。解析证明草稿，待独立复核。任意实权重、全部水平。证明自足，采用 [537](../536-544/537-gradient-image.md) 的小线性扰动思想，末节给出所需短论证。未核定新颖性。

## 1　结论

令 $Y$ 为平面标准高斯，三条无向直线的角度为 $0,\pi/3,2\pi/3$。在各线上任选单位向量 $u_i$，置 $X_i=u_i^\top Y$。记
$$
 G(x)=2\bar\Phi(x),\quad g(x)=2\phi(x),\quad z_t=G^{-1}(t),\quad
 t_i=\alpha w_i,\quad t(S)=\sum_{i\in S}t_i,\quad a=z_\alpha .
$$
$w_i>0$，$\sum_i w_i=1$，$0<\alpha<1$。令 $F$ 是存在非空 $S$ 使所有 $i\in S$ 都满足 $G(|X_i|)\le t(S)$ 的概率。则
$$
 \boxed{\displaystyle
 F\le \alpha-\sqrt3\,\alpha^2\big(1-e^{-4a^2/3}\big)\,w_1w_2w_3<\alpha .} \tag{1}
$$
这包括把三条线分别复制任意正整数次再用原等权 Simes 检验。因为同一组的 p 值相同，若集合使用某组中的一项，补全整组只会放宽门槛。三条代表可选符号使相关阵非对角元均为 $-1/2$，此时 $X_1+X_2+X_3=0$。一般三条直线没有此性质。

## 2　按最小和最大绝对投影分解

固定 $\alpha$，只变化三个质量 $t_i$，其和保持 $\alpha$。设 $\sigma=\sqrt3/2$。若所有绝对投影都至少为 $a$，则一定拒绝，这部分的概率 $C_\alpha$ 与质量分配无关。其余样本按最小绝对投影指标 $i$ 和最大绝对投影指标 $j$ 分为六类，几乎处处没有并列。

固定 $|X_i|=x<a$。调整符号后，另两个绝对投影是 $|\sigma W+x/2|,|\sigma W-x/2|$，其中 $W$ 为独立标准正态。由 $W$ 的符号决定两者谁大，两个次序等可能，且与 $|W|$ 独立。指定 $j$ 为较大者，要使 $i$ 最小，必须且只需 $\sigma |W|\ge 3x/2$，忽略零测端点。此时按从大到小的次序，三个绝对投影是
$$
 \sigma |W|+x/2,\qquad \sigma |W|-x/2,\qquad x .
$$
只需检查前一项和前两项，因为补入绝对值更大的项不会破坏成功。令
$$
 u=z_{t_j},\qquad b=z_{\alpha-t_i},\qquad u>b>a .
$$
这两个前缀分别要求 $\sigma |W|\ge u-x/2$ 和 $\sigma |W|\ge b+x/2$。结合 $|X_i|$ 的密度 $2\phi(x)$ 及次序概率 $1/2$，得到
$$
 F=C_\alpha+\sum_{i\ne j}I_{ij},\quad
 I_{ij}=\int_0^a \phi(x)\,
 G\left(\frac{\max\{3x/2,\ \min(u-x/2,b+x/2)\}}{\sigma}\right)dx . \tag{2}
$$
对固定的 $i,j$，把这一项视为两个变量 $t_i,t_j$ 的函数，第三个质量由总量补齐。

## 3　各项的质量导数

记 $d=u-b,\ h=\min(a,u/2),\ m=\min(a,d)$。若 $d\ge a$，整个区间上的门槛为 $b+x/2$。若 $d<a$，则 $d<h$，因为 $b>a>d$。门槛按区间 $[0,d],[d,h],[h,a]$ 依次为 $b+x/2,u-x/2,3x/2$，最后一段可以为空。相邻公式在移动端点相等，故求一阶导数时端点项相消。

写 $I=I_{ij}$，用下标表示关于质量的导数，$L_z=1/g(z)$。有 $\partial_i b=L_b,\ \partial_j u=-L_u$。用恒等式
$$
 \frac{\phi(x)g((z\pm x/2)/\sigma)}{g(z)}
     =\phi((x\pm z/2)/\sigma)
$$
直接积分得到
$$
 \begin{aligned}
 I_i&=-\left[\Phi((m+b/2)/\sigma)-\Phi(b/(2\sigma))\right],\\
 I_j&=\begin{cases}
 \Phi((h-u/2)/\sigma)-\Phi((u/2-b)/\sigma),&d<a,\\
 0,&d\ge a .
 \end{cases}
 \end{aligned} \tag{3}
$$
这两个导数在 $d=a$ 和 $u=2a$ 两侧连续。在开质量三角形内它们局部 Lipschitz，因为各分段表达式光滑，且也可把第二行写成相应分布函数差的正部。两条切换曲线在开域内都是二维零测集，前一条对固定 $t_i$ 至多一个 $t_j$，后一条固定 $t_j$。

## 4　二阶导数相加

取不在上述曲线上的点。置
$$
 B_0=\phi(b/(2\sigma)),\quad
 B_1=\phi((u/2-b)/\sigma),\quad B_2=\phi((u-b/2)/\sigma).
$$
当 $d<a$ 时，由 (3)
$$
 \begin{aligned}
 I_{ii}&=\frac{L_b}{2\sigma}(B_0+B_2),\\
 I_{jj}&=\frac{L_u}{2\sigma}\left(B_1+\mathbf1_{\{u>2a\}}\phi((a-u/2)/\sigma)\right),\\
 I_{ij}^{\rm mix}&=\partial_i\partial_j I=\frac{L_b}{\sigma}B_1=\frac{L_u}{\sigma}B_2 .
 \end{aligned}
$$
最后的等式用 $((u-b/2)^2-(u/2-b)^2)/\sigma^2=u^2-b^2$。于是
$$
 I_{ii}+I_{jj}-I_{ij}^{\rm mix}
 \ \ge\ \frac1{2\sigma}\left(L_b B_0+\frac{(L_u-L_b)^2}{L_u}B_1\right).
$$
若 $d>a$，只有 $I_{ii}$ 非零，等于
$$
 \frac{L_b B_0}{2\sigma}\left(1-\exp\left(-\frac{a^2+ab}{2\sigma^2}\right)\right).
$$
由于 $L_b B_0=\frac12 e^{b^2/3}>\frac12$ 和 $b>a$，两种情形共同给出
$$
 I_{ii}+I_{jj}-I_{ij}^{\rm mix}>\frac{1-e^{-4a^2/3}}{4\sigma}. \tag{4}
$$

## 5　从质量三角形的内部推到边界

定义 $\mathcal L$ 为三个方向 $e_1-e_2,e_2-e_3,e_3-e_1$ 的二阶方向导数之和，**不**将方向除以 $\sqrt2$。对每个 $I$，三个方向在 $(t_i,t_j)$ 上依次等价于 $(1,-1),(0,1),(1,0)$，可换序或反号。故 $\mathcal L I=2(I_{ii}+I_{jj}-I_{ij}^{\rm mix})$。由六个有序对及 (4)，
$$
 \mathcal L F>\frac{3}{\sigma}(1-e^{-4a^2/3}),\qquad
 \mathcal L(t_1t_2t_3)=-2\alpha .
$$
因此在普通点
$$
 H=F+\frac{\sqrt3}{\alpha}(1-e^{-4a^2/3})t_1t_2t_3
 \quad\text{满足}\quad \mathcal L H>0 . \tag{5}
$$

闭三角形上的 $F$ 连续，因为只有恰好命中某个极限门槛才可能破坏逐点连续，而每个边际 p 值连续。边界上删去零质量，只剩至多两项。对两项 $s,t$，$s+t=\alpha$，记 $J(s,t)=\Pr(p_1\le s,p_2\le t)$，则
$$
 \alpha-F=J(s,\alpha)+J(\alpha,t)-J(\alpha,\alpha)\ge0 .
$$
事实上给定第一项绝对投影 $y$，第二项超过固定正门槛的条件概率随 $y$ 不减，由正态双尾求导即得。故 $J(s,\alpha)\ge s J(\alpha,\alpha)/\alpha$，第二项同理。单项等号。因此边界上 $H\le\alpha$。

若某内部点有 $H>\alpha$，在二维质量坐标中减去任意充分小的线性函数后，仍有内部最大点。由 (3)，$\nabla H$ 局部 Lipschitz，所有切换曲线在该映射下的像仍是零测集。这可在紧含于内部的小块上用 Lipschitz 常数控制覆盖直径再取可数并得到。选取像外的充分小斜率，扰动后最大点由一阶条件必在普通点。那里三个方向的二阶导数都应非正，与 (5) 矛盾。因此 $H\le\alpha$。代入 $t_i=\alpha w_i$ 即得 (1)。
