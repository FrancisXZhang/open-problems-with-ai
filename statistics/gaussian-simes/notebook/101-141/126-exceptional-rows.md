# 126　少量极端观测单列，余下坐标同时控制所有对称系数

2026-12-13。证明草稿。沿用 [119](119-conditional-spectrum.md) 的 $a,X,S$，$a=1-\ell/2$，$Z=\sqrt a X+\sqrt{1-a}\,N$，$\|S\|_{\rm op}\le D=L/a$。取固定 $a<q<b<1$，定义
$$
V_i=(q^j h_{2j}(X_i))_{j\ge1},\qquad
W_i^2=\sum_{j\ge1} b^{2j}h_{2j}(X_i)^2 .
$$
下面给出 119 第 2 至 3 节估计的概率版本。要点是保留极少数被剔出的行，后文仍对它们的真实条件分布作积分。

## 1　异常行数有幂次尾界

存在固定 $\epsilon,c>0$，令 $u_m=m^{1/2-\epsilon}$，
$$
E=\{i: W_i>u_m\},\qquad h=|E|,\qquad I=[m]\setminus E,\quad n=m-h .
$$
对所有充分大的 $m$，
$$
E_X m^{c h}\le C,\qquad P(h>J)\le C m^{-c(J+1)}\quad(J\ge0\text{ 整数}).\tag{1}
$$
事实上由 [121 式 (6)](121-sparse-conditioning.md) 在二阶与四阶间插值，有某个 $p>2$ 使 $\|W_i\|_p\le C$。取 $\epsilon>0$ 充分小使 $(1/2-\epsilon)p>1$，且 $(1/2-\epsilon)(p-1)>1/2$。所以 $P(W_i>u_m)\le C m^{-1-\lambda}$，某个 $\lambda>0$。用 [91 第 2 节](../051-100/91-count-explicit.md) 的高斯乘积界得
$$
E_X m^{ch}\le\left[1+(m^{Dc}-1) P(W_1>u_m)\right]^{m/D}\le C
$$
只须取 $Dc<\lambda$。这里 $E$ 表示集合，期望另写下标以示区别。

## 2　截断后的均值和二阶矩

写
$$
T=m^{-1/2}\left\|\sum_{i\in I} V_i\right\|,\qquad
M=m^{-1}\sum_{i\in I} V_i V_i^\top .
$$
存在 $C,c'>0$ 使
$$
\begin{aligned}
P(T>u)&\le C\exp[-c'\min(u^2,m^\epsilon u)]\qquad(u\ge1),\\
P(\|M\|_{\rm op}>q^2+(1-q^2)/4)&\le C e^{-c'm^{2\epsilon}} .\tag{2}
\end{aligned}
$$
验证所需的标量浓缩界。若所有 $f(X_i)$ 具有均值零、方差至多 $v$、绝对值至多 $B$，独立性不需要。用高斯乘积界及标量指数展开，在 $|s|DB\le1/2$ 时
$$
E e^{s\sum f(X_i)}\le(E e^{sD f(X_1)})^{m/D}
 \le\exp(C mD s^2 v).
$$
后式由 $e^x\le1+x+C x^2$ 得到。选 $s$ 的绝对值为 $x/(2C mDv)$ 和 $1/(2DB)$ 中较小者，得两侧尾界
$$
P(|\sum f(X_i)|>x)\le2e^{-c_D\min(x^2/(mv),x/B)}.
$$

对第 $j$ 个位置，先用 $b^j h_{2j}(X_i)\mathbf1_{\{W_i\le u_m\}}$ 再减均值。方差至多 1、绝对值至多 $2u_m$。丢弃的均值在乘 $\sqrt m$ 后由 $C\sqrt m\,u_m^{1-p}=o(1)$ 一致控制。取各坐标的偏差门槛 $(j+1)u\sqrt m$，按 $j$ 求和概率，再乘回 $(q/b)^j$ 合成向量范数，得到 (2) 第一行，常数可放大。

对二阶矩先考虑 $b^{j+l}h_{2j}(X_i)h_{2l}(X_i)\mathbf1_{\{W_i\le u_m\}}$，减均值前绝对值至多 $u_m^2$，二阶矩至多 $u_m^2 E W_i^2$。取和的偏差门槛 $c_0(j+l+1)m$，对全部 $j,l$ 求和的尾概率至多 $C e^{-c'm/u_m^2}$。乘回 $(q/b)^{j+l}$ 后取 $c_0$ 足够小，偏差阵的绝对元素总和至多 $(1-q^2)/4$。而未中心化的 $M$ 的期望在半正定序下至多 $\operatorname{diag}(q^{2j})$，因为每行删去的是半正定的外积。此即第二行。

## 3　给定非异常部分的系数

取固定 $\gamma>0$ 充分小，使 $(q^2+(1-q^2)/4)/(1-\gamma)<1$，另令 $\gamma\le1/4$。称以下为基础事件
$$
\mathcal C=\{h\le\gamma m,\quad\|M\|_{\rm op}\le q^2+(1-q^2)/4\}.
$$
由 (1)、(2)，其补集概率比任意固定负幂 $m^{-J}$ 更小。在 $\mathcal C$ 上，对每个分拆的对称多项式用 $I$ 的 $n$ 个标签和相应的 $\sqrt{N_{\boldsymbol k,n}}$ 归一化，记为 $P_{\boldsymbol k,n}(X_I)$。有
$$
q^d |P_{\boldsymbol k,n}(X_I)|
\le\exp\{C\sqrt d\log(2+d)+C\min(T^2,\sqrt k\,T)\}.\tag{3}
$$
确实，对应 119 第 3 节的乘积，取 $|z_j|=\sqrt{k_j/n}$，$k_0=n-k$，令 $z=(z_j)_{j\ge1}$。由 $\|m M/n\|\le1-c$，
$$
n^{-1}\sum_{i\in I}|z_0+z^\top V_i|^2
\le1-c\|z\|^2+C T\|z\|/\sqrt n .
$$
对乘积取几何平均后，既可完成平方得到 $e^{C T^2}$，又可直接用 $\|z\|=\sqrt{k/n}$ 得 $e^{C\sqrt k T}$。按 107 的阶乘估计取系数即得 (3)。第一种适合大量位置，第二种在 $k$ 固定时给出任意固定阶矩的一致上界，因为 (2) 第一行对每个固定 $H$ 都蕴含 $E e^{HT}\le C_H$ 对充分大 $m$ 成立。
