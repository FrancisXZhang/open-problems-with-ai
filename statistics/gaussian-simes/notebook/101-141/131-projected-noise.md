# 131　允许几个分散的线性约束，条件概率的傅里叶表示

2026-12-13。证明草稿。试将 [129](129-bounded-spectrum.md) 的谱下界放宽到一个固定余维的子空间。下面给出条件积分及其高频余项。全篇常数可以依赖固定的 $0<\ell<1<L$、正整数 $h$ 和 $B\ge1$。不要求相关矩阵可逆。

## 1　假设和分解

对每个充分大的 $m$ 设 $U$ 为 $m\times h$ 实矩阵，第 $i$ 行记为 $r_i^\top$，满足
$$
U^\top U=I_h,\quad\|r_i\|\le B/\sqrt m,\qquad
P=UU^\top,\quad Q=I-P,\qquad
\ell Q\preceq R\preceq L I,\quad R_{ii}=1.\tag{1}
$$
这是矩阵序下的假设。若 $P$ 取为全部小于 $\ell$ 的特征值的谱投影，且符合秩和行的要求，即是一个充分条件。允许该空间上有精确零特征值。

取 $c=\ell/2,\ a=1-c,\ \gamma=\sqrt{c/a}$。令
$$
S=(R-cQ)/a,\qquad s_i^2=S_{ii}=1+\gamma^2\|r_i\|^2,\qquad
X\sim N(0,S),\quad W_i=X_i/s_i,\quad S_0=\operatorname{Cov}(W).
$$
$S,S_0$ 的算子范数均至多 $L/a$。取独立于 $X$ 的标准高斯向量 $N$。则
$$
Z=\sqrt a X+\sqrt c\, QN
$$
的协方差为 $R$。给定 $X$ 后，$Z$ 的分布等于 $\sqrt a X+\sqrt c\,N$ 在 $U^\top N=0$ 下的高斯条件分布。因为 $QN$ 与 $U^\top N$ 独立，该表示在约束处没有版本上的歧义。

以下 $A$ 为 $m$ 个双侧 p 值全部通过 Simes 接受条件，$\delta=1-\alpha$。对 $y\in\mathbb R^h$ 令 $\rho=\|y\|,\ b_i=r_i^\top y$ 及
$$
z_i(y)=X_i+i_{\rm c}\gamma b_i,\qquad i_{\rm c}=\sqrt{-1}.
$$
令 $Q_i^y$ 是如下复测度。把实轴密度 $\phi(n)\exp(i_{\rm c} b_i n+b_i^2/2)$ 通过 $n\mapsto 2\Phi(-|\sqrt a X_i+\sqrt c\, n|)$ 推到 $[0,1]$。其质量为 1，总变差至多 $e^{b_i^2/2}$。其对均匀测度的密度比平方可积，因为取模后原始实轴高斯方差为 $c<2$，取绝对值再作双侧变换不增平方范数。沿用 [115](115-local-projection.md) 的 $a_j$，由正态生成函数
$$
\int a_j(p) Q_i^y(dp)=a^j h_{2j}(z_i(y)).
\tag{2}
$$
这个表达式在实 p 值上积分，复数仅用于乘权和评价多项式。

写 $\Phi_h(dy)$ 为 $h$ 维标准正态测度，$J_X(y)=\int_A\prod_i Q_i^y(dp_i)$。对任意固定 $D>0$，存在固定 $T_D$，令 $b_m=T_D\sqrt{\log m}$，则
$$
P(A\mid X)=\int_{\rho\le b_m} J_X(y)\,\Phi_h(dy)+e_m(X),
\qquad E_X|e_m(X)|\le C_D\delta m^{-D}.\tag{3}
$$
$T_D$ 可任意增大。估计对全部 $0<\alpha<1$ 一致。

## 2　高频衰减

固定 $X$。记 $\Psi_X(y)=e^{-\rho^2/2}J_X(y)$。因 $\sum_i b_i^2=\rho^2$，这是条件于 $X$，用 $A$ 的指示乘在 $U^\top N$ 的分布上所得有限测度的特征函数，这里的事件用 $\sqrt a X+\sqrt c\, N$ 计算。接受要求至少一项 $p_i>\alpha$。按满足此式的最小标签分成至多 $m$ 件。每件中该指定标签的概率至多 $C\delta$。事实上 $\alpha\ge1/2$ 时相应正态变量落在长至多 $C\delta$ 的中心区间，条件密度上界是 $1/\sqrt{2\pi c}$。$\alpha<1/2$ 时放大常数即可。

对某个固定 $M$，若 $|X_i|\le M$，则给定 $|\sqrt a X_i+\sqrt c N_i|$ 后先平均相位，再对绝对值积分，有
$$
E\left|E[e^{i_{\rm c} b_i N_i}\mid |\sqrt a X_i+\sqrt c N_i|,X]\right|
\le \exp[-c_M\min(b_i^2,1)] .\tag{4}
$$
外层期望也固定 $X$。验证时令 $f_+(u),f_-(u)$ 分别是 $N(\sqrt a X_i,c)$ 在 $u,-u$ 处的密度，$u>0$。被积式乘绝对值密度后为
$$
|f_+(u)e^{i_{\rm c} b_i u/\sqrt c}+f_-(u)e^{-i_{\rm c} b_i u/\sqrt c}|.
$$
它与 $f_++f_-$ 的差额至少 $2f_+f_-\sin^2(b_i u/\sqrt c)/(f_++f_-)$，由平方差得到。$1\le u\le2$ 时系数有正下界。该区间上的正弦平方积分至少是 $c'\min(b_i^2,1)$，由零点附近展开、中间紧区间的正性以及无穷远极限 $1/2$ 得到。

取 $M$ 充分大。除概率至多 $C e^{-c' m}$ 的 $X$ 外，超过 $M$ 的坐标数至多 $m/(4B^2)$。因为 $\sum X_i^2\le (L/a)\|G\|^2$ 可用标准正态 $G$ 构造，取指数矩即得。对任意单位向量 $v$，删除这些坐标及一个指定标签后，$\sum (v^\top r_i)^2\ge1/2$。又
$$
\min(b_i^2,1)\ge (v^\top r_i)^2\min(\rho^2,m/B^2),\qquad v=y/\rho .
$$
先条件于各绝对值，逐坐标平均相位。所检查的事件只依赖绝对值，故取模后可以放宽除指定标签外的限制，再用独立性和 (4)。在坏的 $X$ 上直接用 $Cm\delta$。因此
$$
E_X|\Psi_X(y)|\le Cm\delta\,\big(e^{-c'\min(\rho^2,m)}+e^{-c'm}\big).\tag{5}
$$
在 $b_m<\rho\le m^4$ 上积分，$h$ 固定，取 $T_D$ 足够大后得到 $O_D(\delta m^{-D})$。

当 $\rho>m^4$，对每件去掉指定标签后至少有 $c' m$ 个位置满足 $|b_i|\ge\rho/(2\sqrt m)$。因为所有较小者的投影平方和至多 $1/4$，每个投影平方至多 $B^2/m$。取其中任意固定 $J$ 个。每个被选位置按双侧各门槛把实轴划成至多 $2m+2$ 个区间，单个区间上 $|\int_I \phi(n)e^{i_{\rm c}b_i n}dn|\le4/|b_i|$，由分部积分得。事件是网格单元的并，先按单元取模再放宽限制，指定标签保留原条件，故一致于 $X$，
$$
|\Psi_X(y)|\le C m\delta(Cm^{3/2}/\rho)^J .
$$
径向积分取 $J>h$ 且 $1+4h-5J/2<-D$ 即可。这一步避免了只用符号平均时在极高频没有可积上界的问题。

由绝对可积性，傅里叶反演在零点给出带事件的连续密度。它与按 $N=QN+Uu$ 直接构造的条件概率乘标准正态密度相同。后者在 $u$ 上连续，因为每个 $Q_{ii}=1-\|r_i\|^2>0$，各门槛等号的概率为零，有限并亦如此。两连续密度几乎处处相同，故在零点也相同。除以原点标准正态密度，再用上述尾积分得到 (3)。

## 3　补回有限支撑

令 $\mathsf U$ 表示均匀概率测度。对任意标签子集 $I$，记
$$
d_I(X,y)=\int_A\prod_{i\in I}(Q_i^y-\mathsf U)(dp_i)
 \prod_{i\notin I}\mathsf U(dp_i).
$$
对固定的 $K$，当 $|I|<K$ 时
$$
E_X\int d_I(X,y)\,\Phi_h(dy)=D_I,\tag{6}
$$
其中 $D_I$ 按 [124 式 (1)](124-physical-projection.md) 理解，空集取 $\delta$。这里每个固定大小的主子阵在 $m$ 充分大后都有谱下界 $\ell/2$，理由为 $\|P_{II}\|\le B^2 K/m$。整阵即使奇异，点质量差分的有限恒等式仍成立。

验证 (6) 时展开 $I$ 内的差。每项在条件反演前只保留一部分原坐标，其余用独立均匀点。未用到的正态坐标的相位平均精确等于 $e^{-b_i^2/2}$。同上反演并取 $X$ 的平均即得 (6)。并且
$$
|d_I(X,y)|\le 2^K e^{K B^2\rho^2/(2m)} .
$$
故对任意预先固定的 $D,K$，增大 $T_D$ 使所有 $|I|<K$ 的积分尾部绝对值和至多 $C\delta m^{-D}$。为保留 $\delta$，展开时每项都可再用至少一个坐标大于 $\alpha$ 的并集界，多乘 $Cm\delta$。下文在 $w\to0$ 部分也可直接用 $\delta\ge c/\sqrt m$。式 (6) 只用于固定支撑，未把全支撑复积分的绝对值当成概率。
