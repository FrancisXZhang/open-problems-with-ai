# 341　完整排名的密度变化量与截断尾部

2026-12-13。解析草稿，待独立复核。[229 第 1 节](../229-growing-order.md) 处理小水平下的容斥项时也减去了常数密度。本篇对 [138](../101-141/138-low-rank-cutoff.md) 的展开使用 [340](340-flat-density.md) 的恒等式，保留支撑以外的独立均匀坐标。这样可以按首次过线的排名求和，在固定水平也保留一个对数因子。

## 1　估计

固定 $0<a<1$ 和 $C_0\ge1$。设 $0<\alpha\le a$，$t=\alpha/m$，$L=\log(1/t)$。写 $f$ 为等权双侧高斯 Simes 接受指示，$f_J$ 只要求前 $J$ 个排名不过线。用 138 的 $D_I$，即对 $I$ 中各坐标使用 $\delta_{p_i}-U$，其余坐标独立均匀，再对原 p 值取期望。置
$$
 X_{ij}=L|\rho_{ij}|\ (i\ne j),\quad X_{ii}=0,\quad b=\max X_{ij},
 \qquad M_I=\sum_{i<j\in I} X_{ij},\quad k=|I|.
$$
这里 $M_I$ 只取两端均在 $I$ 的无序对。取 $2\le k\le C_0 L$，$b\le1/(32 C_0)$，$L$ 充分大。存在仅依赖 $a,C_0$ 的 $C>0,c>0$ 使
$$
 |D_I(f)|\le\frac{(C kt)^k}{L}\left(\frac{M_I}k\right)^k e^{4M_I},
 \qquad
 |D_I(f-f_J)|\le e^{-cJ}(C kt)^k\left(\frac{M_I}k\right)^k e^{4M_I}.
 \tag{1}
$$
对 $k=2$，若从 $D_I(f)$ 中减去关于唯一相关系数的二次项，第一式中 $(M_I/k)^k$ 可换成 $(M_I/k)^4$，允许增大 $C$。

## 2　只按子阵内的总和选择复圆

若 $M_I=0$ 则 $D_I$ 为零。以下令 $\lambda=1/(32C_0)$，
$$
 R=\max(1,\lambda k/M_I).
$$
用 $z\in\mathbb C,\ |z|\le R$ 同时乘 $I$ 内全部非对角相关。对任意非空 $A\subseteq I$，记原相关子阵为 $I_A+E$，$I_A$ 为单位阵。令 $D$ 的各项为 $|z E_{ij}|$，行和为 $d_i$。则
$$
 \max d_i\le (b+\lambda)k/L\le1/16,\qquad
 \sum_i d_i\le2R M_I/L .
$$
当 $R>1$ 时第一条只需用每行原始绝对和至多 $M_I/L$。因而相对独立高斯的复密度
$$
 P_z(y)=\det(I_A+zE)^{-1/2}\exp(y^\top B_z y/2),\qquad
 B_z=I_A-(I_A+zE)^{-1}
$$
对 $z$ 在含闭圆盘的邻域解析，平方根从 1 延拓。逆阵的级数逐项取模给出
$$
 |y^\top B_z y|\le\sum_{n\ge1}|y|^\top D^n |y|
 \le\frac{1}{1-\max d_i}\sum_i d_i y_i^2 .
$$
这里 $|y|$ 逐项取绝对值，第二步用对称性、$2|y_i y_j|\le y_i^2+y_j^2$ 及 $D^n$ 第 $i$ 行和至多 $d_i(\max d_j)^{n-1}$。

## 3　从一个共同角点量起

固定首次过线排名 $l$，在 $[0,lt]^I$ 上令 $p_i=lt e^{-u_i},\ u_i\ge0,\ U_*=\sum_{i\in I}u_i$。独立均匀测度在这个立方体内归一化后，$u_i$ 是独立单位指数变量。取任一符号选择 $y_i=\pm G^{-1}(p_i)$，$G=2\bar\Phi$，并取同号的 $y_i^*=\pm G^{-1}(t)$。所有排名都使用同一个 $t$。沿两点连线上的任意 $w$，
$$
 |w_i|^2\le2(L+u_i),\qquad
 |P_z(w)|\le C^k e^{4M_I+U_*/8}.
$$
第二式用 $\sum_i d_i L\le2R M_I\le2(M_I+\lambda k)$、行和上界及行列式因子至多 $(1-1/16)^{-k/2}$。

由 $2\phi(x)/G(x)\ge x$ 积分，$||y_i|^2-|y_i^*|^2|\le2|\log(p_i/t)|$。又 $G^{-1}(t)\ge\sqrt L$ 对充分大 $L$ 成立。因此
$$
 \|y-y^*\|\le2(U_*+k\log l)/\sqrt L,\qquad
 \|\nabla P_z(w)\|\le |P_z(w)|\frac{Ck}L\sqrt{kL+U_*}.
$$
最后一步用 $\|B_z\|_{\rm op}\le\max d_i/(1-\max d_i)$ 和第 2 节的 $k/L$ 界。沿线段积分、对各符号取平均、对 $A\subseteq I$ 交替求和，得到 340 中的密度差
$$
 |c_{I,z}^*(p)-c_{I,z}^*(t,\ldots,t)|
 \le \frac{C^k}{L}\,l\,e^{4M_I+U_*/2} .\tag{2}
$$
这里用 $1+\log l\le2l$，多项式因子 $Ck\sqrt{k+U_*}(k+U_*)$ 可由 $C^k e^{3U_*/8}$ 控制。不取差时，$|c_{I,z}^*(p)|\le C^k e^{4M_I+U_*/8}$。

## 4　按排名积分与解析消去

340 的 $D_l(p)$ 满足 $|D_l(p)|\le C_a^k e^{-2c l}$，取 $c>0$ 充分小。对完整接受事件，用 340 式 (1) 的 $J=m$，减去 $c_{I,z}^*(t,\ldots,t)$；对 $f-f_J$ 直接只加 $l>J$，不减常数。这些公式对原点附近的实参数成立，右侧积分给出其解析延拓。由 (2)、$\mathbb E e^{U_*/2}=2^k$ 及
$$
 \sum_{l\ge1}l^{k+1}e^{-cl}\le(C_a k)^k
$$
可知圆上两者分别至多 $L^{-1}(C_a kt)^k e^{4M_I}$ 和 $e^{-cJ}(C_a kt)^k e^{4M_I}$。上式例如可先取 $l^{k+1}e^{-cl/2}$ 的最大值，再求几何和。

在零点附近给每条相关边单独设置参数。若某个顶点度数为零，则该顶点独立，关于其余参数的这类系数在 $D_I$ 中均为零。逐个翻号的不变性又要求每个顶点的总次数为偶数。因此非零单项式总边次数至少为 $k$。在 $|z|\le R$ 上对除以 $z^k$ 的函数用最大模原理，取回 $z=1$ 得到因子 $R^{-k}\le (M_I/(\lambda k))^k$。这证明 (1)。对 $k=2$，减去二次项后至少四阶，且圆上界至多加倍，因为二次系数可用同一圆上的 Cauchy 估计。
