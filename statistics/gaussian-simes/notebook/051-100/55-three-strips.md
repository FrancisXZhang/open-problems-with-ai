# 55　最大质量趋近 1 时的窄带比较

2026-12-13。续 [54](54-three-high.md) 的反证序列。写 $t_1=T,\ t_2=x\ge t_3=y,\ V=x+y\to0,\ T=\alpha-V$。有 $r_j=\rho_{1j}$，$d_j=(1-r_j^2)^{-1/2}$，$j=2,3$。由 54 第 2 节，两个 $d_j$ 一致有界。记 $b=z_V\to\infty$。对 $E_1$ 以及它外面的窄带分别计算。下文 $\{j,k\}=\{2,3\}$。

## 1　条件于最大项未过末门槛

令 $A_{23}$ 为后两项按质量 $x,y$ 接受，定义
$$
K=P(A_{23}\mid E_1)-(1-V),\qquad
J_j(u)=P(p_j\le u\mid E_1),\quad
M_j(u)=P(p_j\le u,\ p_k>V\mid E_1).
$$
有精确恒等式
$$
K=\sum_{j=2,3} t_j[1-J_j(V)/V]
 +\sum_{j=2,3} \left[\frac{t_j}V M_j(V)-M_j(t_j)\right]. \tag{1}
$$
确实拒绝事件由两项都不超过 $V$ 和两类 $p_j\le t_j,p_k>V$ 不交组成。$J_j(V)-M_j(V)$ 均是两项都不超过 $V$ 的条件概率，所以 (1) 成立。

所有括号非负。由 54 第 1 节的中心区间事实，
$$
H_j(u)=\delta^{-1}P(E_1,\ p_k>V\mid Z_j=z_u)
$$
随 $u$ 不减，且 $M_j(v)=\int_0^v H_j(u)\,du$。$J_j$ 也有同样的单调密度且 $J_j(1)=1$。更定量地，
$$
K\ \ge\ c\sum_{j=2,3} t_j\min(r_j^2 b^2,1). \tag{2}
$$
给定 $|Z_1|=l<a$，第 $j$ 项的 p 值在 $u\le V$ 上密度为
$$
d_j\exp\{-d_j^2 r_j^2(z_u^2+l^2)/2\}
\cosh(d_j^2 r_j z_u l)\ \le\ \exp(-c r_j^2 b^2).
$$
利用 $\log\cosh t\le t^2/2$，$\log d_j=O(r_j^2)$，$d_j$ 有界，$a\to0$，$b\to\infty$。取平均即可。

## 2　剩下两条窄带

令 $v=\alpha-p_1$，$I(l,h)=\{l<v<h\}$。定义
$$
\begin{aligned}
U_j&=P(I(0,t_j), E_j),\\
C_j&=P(I(0,t_j), E_j,\ p_k\le t_k),\\
G_j&=P(I(t_j,V), E_j,\ \alpha-t_j<p_k\le\alpha),\\
N(l,h)&=P(I(l,h),E_2 E_3).
\end{aligned}
$$
则
$$
P(A)=\delta(1-V+K)
+\sum_{j=2,3}(U_j-C_j+G_j)+N(x,V)+N(y,V)-N(0,V).
\tag{3}
$$
在 $E_1$ 上是否接受由 $A_{23}$ 决定。其余接受须有 $0<v<V$ 和 $E_2$ 或 $E_3$。在 $E_j$ 上，若 $v<t_j$，则 $p_1>T+t_k$，只要求 $p_k>t_k$。若 $v>t_j$，则 $p_1<T+t_k$，需要 $p_k>T+t_k=\alpha-t_j$。两事件之交为 $I(0,V)E_2 E_3$，容斥即得。零测边界从略。

在两项 $Z_1,Z_j$ 都靠近零的范围，双侧 p 值联合密度由第 1 节的公式给出，等于 $d_j[1+O(r_j^2(\delta+V)^2)]$。特别地
$$
U_j\ge \delta t_j,\qquad U_j/(\delta t_j)=d_j+o(1). \tag{4}
$$
这里 $d_j-1\ge r_j^2/2$，第一式对充分靠后的序列成立。

另有 $C_j\le C\delta xy$。实际上，给定这些 $Z_1,Z_j$，把 $Z_k$ 向两者张成的平面投影，投影长度记作 $\lambda\in[0,1]$。回归均值 $\mu$ 满足 $|\mu|\le C\lambda(\delta+V)$，因为平面内的高斯向量范数为 $O(\delta+V)$。残差标准差 $\sqrt{1-\lambda^2}$。对 $z=z_{t_k}\to\infty$，
$$
P(|\mu+\sqrt{1-\lambda^2}W|\ge z)\le G(z)=t_k. \tag{5}
$$
若 $\lambda\le1/2$，该条件正态绝对值在 $l\ge z$ 的密度与 $g(l)$ 之比为
$$
(1-\lambda^2)^{-1/2}
\exp\{-(\lambda^2 l^2+\mu^2)/(2(1-\lambda^2))\}
\cosh(\mu l/(1-\lambda^2))\le 1.
$$
仍用 $\log\cosh t\le t^2/2$。若 $\lambda>1/2$，则 $(z-|\mu|)/\sqrt{1-\lambda^2}\ge z$，方差为零时直接判断。因而 $C_j\le t_k U_j$。

## 3　将重叠条带移开 $y$

写
$$
L=N(0,x)-P(I(y,V),E_3,\ p_2>\alpha-y).
$$
则 (3) 最后五个涉及 $G,N$ 的项合起来是 $G_2-L$。令
$$
\beta=\frac{r_2-\rho_{23}r_3}{1-r_3^2},\qquad
f(t)=(1-1/t)_+\ (t>0),\qquad f(0)=0 .
$$
这里 $\beta$ 是把 $Z_2$ 对 $(Z_1,Z_3)$ 回归时 $Z_1$ 的系数。单位向量在 $Z_1$ 去掉 $Z_3$ 分量后所得方向上的投影至多 1，故 $|\beta|\le d_3$。证明
$$
L\le\delta y\,[d_3 f(|\beta|)+o(1)]\le\delta y\,[d_3-1+o(1)]. \tag{6}
$$

条件于 $E_3$ 中的 $Z_3=l$，再固定 $Z_2$ 对 $(Z_1,Z_3)$ 的独立回归残差。可在同时取反配对后只积 $Z_1>0$，乘以 2。给定 $l$ 时 $v$ 的这个积分密度为
$$
h_l(v)=d_3\phi(d_3(z_{\alpha-v}-r_3l))/\phi(z_{\alpha-v}).
$$
在 $0<v<V$ 上，$h_l(v)=d_3+o(1)$，$|h_l'(v)|\le C(\delta+V)$。将 $0<v<x$ 移至 $v+y$，仅因密度改变的总损失至多 $C\delta xy(\delta+V)=o(\delta y)$。

固定残差后 $Z_2(v)=\beta z_{\alpha-v}+c_l$，这里 $c_l$ 也依赖残差。对于原来 $|Z_2(v)|<a$ 的点，只有移动后 $|Z_2(v+y)|\ge z_{\alpha-y}$ 才产生损失。若 $\beta=0$ 不会发生。否则变号令 $\beta>0$，只会越过正端点。写 $g_0=g(0)$，则
$$
z_{\alpha-v-y}-z_{\alpha-v}\le (y/g_0)[1+O((\delta+V)^2)],
\qquad z_{\alpha-y}-a\ge y/g_0.
$$
故产生损失的 $Z_2(v)$ 被限制在以 $a$ 为右端点、长度至多
$(y/g_0)(\beta[1+C(\delta+V)^2]-1)_+$ 的区间。又 $Z_2'(v)\ge\beta/g_0$，所以这样的 $v$ 总长度至多 $y[f(\beta)+O((\delta+V)^2)]$。先积密度，再积 $l$ 与残差，即得 (6)。整个过程允许回归残差恒为零。

### 3.1　至少一个 $r_j$ 有非零极限

若 $r_2$ 极限非零，则 $U_2-\delta x\ge c\delta x$。由 (6)，$U_3-\delta y-L\ge-o(\delta y)$。用 (1)、(3)、(5) 以及 $G_2\ge0$ 得 $P(A)>\delta$。若 $r_2\to0$ 而 $r_3$ 极限非零，令 $e=\lim d_3>1$。极限阵半正定给出 $\lim|\rho_{23}|\le1/e$，故
$$
\lim|\beta|\le e\lim|r_3|<e .
$$
于是 $e f(\lim|\beta|)<e-1$，而 $U_2\ge\delta x$。现在 $U_3-\delta y-L\ge c\delta y$，仍严格压过 $O(\delta xy)$，矛盾。

## 4　若 $r_2,r_3,\rho_{23}$ 都趋零

写 $R$ 为相关矩阵，$m=\max_{i<j}|\rho_{ij}|>0$。三个统计量都在绝对值 $O(\delta+V)$ 内时，双侧 p 值的联合密度 $c_R$ 满足
$$
c_R\ge1+c m^2,\qquad
|\partial_{p_1} c_R|\le C m^2 . \tag{7}
$$
证明。$c_R$ 为对八个符号平均后的正态密度比。在统一紧区间内它及对 $p_1$ 的一阶导数可对相关作三阶 Taylor 展开，余项均为 $O(m^3)$，因为 $z_p$ 在 1 附近光滑。符号平均消去一次与二次交叉项，余下的二次项为
$$
\tfrac12\sum_{i<j}\rho_{ij}^2(1-z_{p_i}^2)(1-z_{p_j}^2),
$$
由二元正态密度展开直接得到。这就给出 (7)。

由 (7)，$G_2+G_3\ge2\delta xy(1+cm^2)$。又
$$
N(x,V)+N(y,V)-N(0,V)=N(y,V)-N(0,x)\ge -C\delta^2 xy m^2.
$$
将长度 $x$ 的第一坐标区间移开 $y$ 即得。由 (5) 和 $U_j\ge\delta t_j$，
$$
U_j-C_j\ge(1-t_k)U_j\ge\delta t_j(1-t_k).
$$
代入 (3)，结合 $K\ge0$ 得 $P(A)>\delta$。

仅余 $r_2,r_3\to0$ 且 $|\rho_{23}|$ 有正极限的情况。下接 [56](56-three-tails.md)。
