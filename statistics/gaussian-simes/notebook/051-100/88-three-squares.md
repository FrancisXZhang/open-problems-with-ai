# 88　三条方向的余量下界，消去判据中的显著性水平

2026-12-13。推导草稿。在 [86](86-truncated-regression.md) 的高斯半平方变换中保留每个边界的贡献，不再要求各网格的有符号质量非负。本篇给一个通用于所有水平的判据。[89](89-three-quarter.md) 用它处理三条方向的任意权重及绝对相关不超过 $1/4$ 的所有情形。

## 1　对象和结论

三维正定相关矩阵 $R$，其逆为 $P$，$\lambda_i=P_{ii}\ge1$。三项质量 $t_i=\alpha w_i>0$，$0<\alpha<1,\ \sum w_i=1$。记 $G(b)=2\bar\Phi(b)$，$g=2\phi$，$z_u=G^{-1}(u)$，$a(u)=z_u^2/2$，$A=a(\alpha)$。用 [87](87-regression-simes.md) 的强制质量 $Q_i$ 和拒绝份额 $H_i$，令 $D_i=t_i-EH_i$。有 $\sum_iD_i=\alpha-F$。本篇的 $D_i$ 与 86 的对角阵无关。

固定 $i$，令 $j,k$ 为余下两项，写
$$
r=R_{ij},\quad s=R_{ik},\quad c=R_{jk},\quad
\Delta=\det R,\quad p=r^2+s^2-2crs.
$$
此处小写 $p$ 为多项式。记
$$
d_j=p-s^2/\lambda_j=(r-cs)^2/(1-s^2),\qquad
d_k=p-r^2/\lambda_k=(s-cr)^2/(1-r^2). \tag{1}
$$
等式由 $\lambda_j=(1-s^2)/\Delta$ 等直接展开。设 $L>1$ 是三个 $\lambda_i$ 的任一共同上界，$e=L-1$。定义
$$
T_j=(w_i+w_j)^L\frac{(w_i+w_j)^e-w_i^e}{1-w_i^e},\qquad
T_k=(w_i+w_k)^L\frac{(w_i+w_k)^e-w_i^e}{1-w_i^e}.
$$
**余量下界**为
$$
\boxed{D_i\ge M_i B_i,\qquad B_i=p-d_j(1-T_j)-d_k(1-T_k).} \tag{2}
$$
这里 $B_i$ 专指本篇的代数下界，和 31 的接受份额无关。$M_i>0$ 见 (6)，它依赖水平。$B_i$ 只依赖权重比例和相关阵。三个 $B_i$ 都非负时已经足够。后文也会用到一项可能为负时的情形。

## 2　把拒绝份额化为条件概率的导数

设 $X_l=Z_l^2/2$，$G_x=G(\sqrt{2x})$，$C_q(x)=\min(1,G_x/q)$。记
$$
B_{ij}=a(t_i+t_j),\quad U_j=C_{t_i}-C_{t_i+t_j},\quad V=C_{t_i}-C_\alpha,
$$
$k$ 类似。$0\le U_j,U_k\le V$，三者在 $x\le A$ 都为零。设 $\Pr_u$ 表示给定 $X_i=u$。有
$$
\frac{D_i}{t_i}=\int_A^\infty
\left.\partial_u E_u[C_{t_i}(x)-C_{Q_i}(x)]\right|_{u=x}dx . \tag{3}
$$
为核对符号，将 $Q_i$ 的可能质量由小到大列为 $q_l$，包含全部含 $i$ 的集合质量，去重。$E H_i/t_i$ 是各个 $\Pr_u(Q_i=q_l)$ 对 $-C'_{q_l}(x)$ 积分的和，取 $u=x$。分部积分在 0 得边界和 1，在无穷处为零。概率和恒等于 1，故可在导数项中减去任何与 $l$ 无关的函数，移项即得 (3)。在 $x>A$ 各条件概率对 $u$ 的导数绝对值为 $O_R(1/\sqrt u)$，由高斯平移密度求导。又 $C_q(x)\le G_x/t_i$，故积分收敛。

括号中的期望恰为
$$
V(x)\Pr_u(X_j\ge A,X_k\ge A)
+\sum_{j'=j,k} U_{j'}(x)\Pr_u(X_{j'}\ge B_{ij'},X_{\text{另一项}}<A).
$$
事实上强制 $i$ 后，另外两项都达到末门槛时全选，否则只有其中一项还可能与 $i$ 配对。

## 3　引入三个独立副本

令 $f$ 为三个独立的 $N_3(0,R)$ 副本各自逐坐标取半平方后相加所得的三元密度。每一维的边际密度为 $h(x)=2\sqrt{x}e^{-x}/\sqrt\pi$。写 $f_x(y,z)=f(X_i^+=x,X_j^+=y,X_k^+=z)/h(x)$，这里分子表示在对应坐标处的密度值。条件于第 $i$ 个坐标的三个高斯副本值，可在副本指标上作正交变换使这三个值为 $(\sqrt{2x},0,0)$，而其余两坐标在三个副本上的回归残差仍相互独立且各有协方差
$$
S=\begin{pmatrix}1-r^2&c-rs\\c-rs&1-s^2\end{pmatrix}.
$$
因此 $f_x$ 恰为 86 第 3 节中维数为 2 的 $X^+$ 密度。令 $a,b$ 为拉普拉斯变量，$T=\operatorname{diag}(a,b)$。在 86 式 (4) 中，行列式之差除以 $\epsilon$ 恰为 $r^2 a+s^2 b+p\,ab$。故给定 $X_i=x$ 时，原两坐标半平方的条件分布对 $x$ 的导数为
$$
-(r^2\partial_y+s^2\partial_z+p\partial_y\partial_z) f_x(y,z)\,dy\,dz. \tag{4}
$$
这里没有把条件分布本身换为三副本。导数的等式由变换唯一性得到，$f_x$ 在两个零端消失，导数可积由 86 第 4 节的 Gamma 混合得出，取任意足够小的下界噪声方差即可。正参数处的密度和各所需截面积分连续，亦可直接由高斯球坐标积分得到。

把 (4) 分别在第 2 节的各区域积分，得到 (3) 中的被积函数
$$
-p V f_x(A,A) + L_j(x)+L_k(x),
$$
其中
$$
\begin{aligned}
L_j(x)={}&r^2 U_j\int_0^A f_x(B_{ij},z)\,dz +p U_j f_x(B_{ij},A)\\
&+s^2\left[V\int_A^\infty f_x(y,A)\,dy-
 U_j\int_{B_{ij}}^\infty f_x(y,A)\,dy\right]. \tag{5}
\end{aligned}
$$
$L_k$ 交换 $j,k$ 及对应的密度坐标。式 (5) 内每一部分都非负。唯一的负项来自两项同时处于 $A$ 的角点。

## 4　沿一个坐标比较密度

在其他两个坐标固定为正时，$f$ 关于第 $j$ 个半平方 $y$ 的密度是常数乘以
$$
\sqrt y\,e^{-\lambda_j y}\,\Psi_j(\sqrt y),
$$
其中 $\Psi_j$ 为正的非减函数。事实上，把每个坐标的三个高斯副本写成 $\sqrt{2y_l}\,\omega_l$，$\omega_l$ 在二维单位球面上。角积分中的交叉指数为
$-2\sum_{l<m}P_{lm}\sqrt{y_l y_m}\,\omega_l^\top\omega_m$。将 $\omega_j$ 与相反方向配对，涉及它的指数变成双曲余弦，关于 $\sqrt y$ 不减。因此 $f_x(y,A)\ge f_x(A,A)e^{-\lambda_j(y-A)}$ 对 $y\ge A$ 成立。

在 (5) 中丢弃第一项，把方括号分成 $[A,B_{ij})$ 和 $[B_{ij},\infty)$，系数分别为 $V,V-U_j$。对两段及第二项都应用刚才的下界，得到
$$
L_j(x)\ge f_x(A,A)
\left[\frac{s^2}{\lambda_j}V+
d_j U_j e^{-\lambda_j(B_{ij}-A)}\right].
$$
由 $g(b)/G(b)\ge b$ 得 $B_{ij}-A\le-\log(w_i+w_j)$。故指数因子至少为 $(w_i+w_j)^L$。

## 5　剩余积分之比

定义
$$
W_i(x)=f_x(A,A),\qquad W_*=f(A,A,A)/h(A),\qquad
M_i=t_i\int_A^\infty V(x) W_i(x)\,dx. \tag{6}
$$
$W_i(A)=W_*$ 与 $i$ 无关。在第 4 节用第 $i$ 个坐标代替 $j$ 并除以 $h(x)$，得到 $e^{(\lambda_i-1)x}W_i(x)$ 不减。设 $y=\log(\alpha/G_x)$，则
$$
\frac{dx}{dy}=m(\sqrt{2x}),\qquad m(b)=bG(b)/g(b)
=\int_0^\infty e^{-u-u^2/(2b^2)}\,du .
$$
故 $dx/dy$ 不减且至多 1。因而 $W_i(x(y))(dx/dy)e^{ey}$ 不减。另一方面，$U_j/V$ 在 $x>A$ 上不减。直接按 $G_x$ 的三个区间检查，在 $G_x\ge t_i+t_j$ 为零，中间是 $(1-G_x/(t_i+t_j))/(1-G_x/\alpha)$，在 $G_x\le t_i$ 为常数。

以 $V(x(y))e^{-ey}dy$ 归一化为概率测度，对上述两个不减函数应用非负协方差不等式（取两个独立副本后将差相乘）。分母有限，因为 $V$ 在无穷处指数下降，$W_i$ 的增长至多为 $O_R(e^{C_R\sqrt{x}})$。因此
$$
\frac{\int_A^\infty U_j W_i\,dx}{\int_A^\infty V W_i\,dx}
\ge\frac{\int_0^\infty U_j(x(y))e^{-ey}\,dy}{\int_0^\infty V(x(y))e^{-ey}\,dy}
=\frac{(w_i+w_j)^e-w_i^e}{1-w_i^e}.
$$
最后用 $\int_0^\infty\min(1,e^{-y}/q)e^{-ey}dy=1/e-q^e/[e(e+1)]$，$0<q\le1$。代回 (3)、(5)，用 $s^2/\lambda_j+r^2/\lambda_k-p=p-d_j-d_k$ 即得 (2)。

## 6　单项足够的判别

记
$$
\theta=\frac{|c-rs|}{\sqrt{(1-r^2)(1-s^2)}}.
$$
若
$$
\boxed{T_j T_k\ge\theta^2(1-T_j)(1-T_k),} \tag{7}
$$
则 $B_i\ge0$。若严格且 $p>0$，则 $B_i>0$。

证明如下。写 $a=(r,s)^\top$。有 $p=\Delta a^\top S^{-1}a$ 和 $d_j=\Delta ((S^{-1}a)_j)^2/(S^{-1})_{jj}$，$d_k$ 同理。故 $d_j,d_k$ 是向量 $\sqrt\Delta S^{-1/2}a$ 在两个单位向量 $v_l=S^{-1/2}e_l/\sqrt{(S^{-1})_{ll}}$ 上的投影长度平方。两个单位向量内积的绝对值为 $\theta$。矩阵 $I-(1-T_j)v_jv_j^\top-(1-T_k)v_kv_k^\top$ 的迹是 $T_j+T_k>0$，行列式恰为 (7) 左减右。由其半正定性即得结论。
