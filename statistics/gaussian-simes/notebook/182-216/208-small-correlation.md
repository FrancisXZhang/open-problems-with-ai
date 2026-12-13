# 208　项数可增长且权重不同的弱相关比较

2026-12-13。解析证明草稿，待独立复核。为 [210](210-polynomial-range.md) 处理所有不同项绝对相关都不超过 $1/25$ 的情形。与 [35](../001-050/35-weighted-weak.md) 的有限检验数论证相比，这里只对至多 11 项的子集作二阶求导，再另算其余误差。

## 1　条件及两项余量

记 $G=2\bar\Phi,\ z_x=G^{-1}(x),\ a=z_\alpha,\ t_i=\alpha w_i$，权重和为 1。设
$$
w_i\ge\alpha^\gamma,\qquad 0<\gamma\le 367/1000,\qquad
\mu=\max_{i\ne j}|\rho_{ij}|\le 1/25 .
$$
则对充分小的 $\alpha$ 有 $F\le\alpha$，$\mu>0$ 时严格。允许整个相关矩阵奇异。先给出一个在下一篇也使用的两项计算。取一对权重 $u\ge v$，$t=\alpha u,\ s=\alpha v,\ T=t+s$，$r=|\rho_{ij}|$。令 $P_{ij}$ 是两项单独检验时 $T$ 减去拒绝概率，保留原 $t,s$。以下两式适用于 $r\le 0.38$。
$$
P_{ij}\ge k\,\alpha^2 uv\, r^2 a^2,\qquad
P_{ij}\ge k_\epsilon a^{-1}\alpha^{d(r)}v u^{d(r)-1}
\quad(r\ge\epsilon>0),\qquad d(r)=2/(1+r). \tag{1}
$$

由 [35 第 2 节](../001-050/35-weighted-weak.md) 的两项分解，写
$J(x,y)=P(p_i\le x,p_j\le y)$。则
$$
P_{ij}=t[J(t,T)/t-J(T,T)/T]+s[J(s,T)/s-J(T,T)/T].
$$
置 $b=z_T,\ \sigma=\sqrt{1-r^2}$，$H(x)=P(|N(rx,\sigma^2)|\ge b)$，则第二个括号为
$\int_0^1[H(z_{\ell s})-H(z_{\ell T})]d\ell$，第一个同理。对于 $x\ge0$，
$$
H'(x)=\frac r\sigma\phi((b-rx)/\sigma)(1-e^{-2brx/\sigma^2})\ge0 .
$$
只取第二个括号及 $3/4\le\ell\le1$。两个分位数及其间的 $x$ 在 $[b,1.2a]$ 内，因为 $s\ge\alpha^{1+\gamma}$。由 $R=2\phi/G\le x+1/x$ 及 $T/s\ge2$，区间长度至少为 $k/a$。此时 $r(b^2+x^2)\le bx$，故 $\phi((b-rx)/\sigma)\ge\phi(b)e^{brx/2}$。利用 $e^{y/2}(1-e^{-2y})\ge k y$ 和 $\phi(b)\ge bT/2$ 得第一式。若 $r\ge\epsilon$，直接用 $0<b-rx\le(1-r)b$，有 $H'(x)\ge k_\epsilon e^{-b^2(1-r)/(2(1+r))}\ge k_\epsilon T^{d(r)-1}$。故也有第二式。

## 2　有限阶展开及其支撑

对下标子集 $S$，记 $A_S$ 为只在该子集上用原 $t_i$ 计算的拒绝指示，$A_\varnothing=0$。定义
$$
B_T=\sum_{S\subseteq T}(-1)^{|T|-|S|}A_S .
$$
则 $A_{[n]}=\sum_T B_T$，单点期望是 $t_i$，两点期望为 $-P_{ij}$。当各坐标独立时，任意子集的拒绝概率为 $t(S)$。事实上将第 $i$ 个 p 值强制为零所得最大成功质量 $Q_i$ 只依赖其余项，原份额为 $t_i\mathbf1_{\{p_i\le Q_i\}}/Q_i$，条件期望等于 $t_i$。故独立时 $\mathbb E B_T=0$ 对 $|T|\ge2$ 成立。

若 $B_T\ne0$，必有 $p_i\le\alpha$ 对全部 $i\in T$ 成立，否则该坐标在容斥中消去。再固定 $T$ 内权重最小的 $j$。将 $S$ 和 $S\cup\{j\}$ 配对，必有一组加入 $j$ 才成功。取其中一个包含 $j$ 的成功集 $L$，则至少有一个 $l\in L$ 满足
$$
t(L)-t_j<p_l\le t(L),\qquad t(L)=\sum_{i\in L}t_i .
$$
若 $L=\{j\}$ 直接成立，否则删除 $j$ 后原集合其余成员不可能都达到更严的门槛。于是独立均匀分布下该支撑的概率至多
$$
C_k\alpha^k \min_{j\in T}w_j,\qquad k=|T|. \tag{2}
$$
这里只对 $k\le11$ 使用此式。

## 3　从三项到十一项

设 $3\le k\le11$，$E=R_T-I$，$Q_b=I+bE$，$0\le b\le1$，此节的 $b$ 是插值参数。特征值在 $[1-(k-1)/25,1+(k-1)/25]$。故对 $Q_b$ 的正态密度 $\phi_{Q_b}$，有
$$
|\partial_b^2\phi_{Q_b}(y)|
\le C_k \left(\sum_{i<j\in T}\rho_{ij}^2\right)(1+\|y\|^4)\phi_{Q_b}(y).
$$
这是将对数密度导数 $(-\operatorname{tr}(Q_b^{-1}E)+y^\top Q_b^{-1}E Q_b^{-1}y)/2$ 再求导并加上其平方所得。独立点的一阶导数在 $B_T$ 上的积分为零，由 $y_i y_j$ 的奇性得到。

写 $\theta_k=1/(1+(k-1)/25)-1/1000$。对任意集合 $D$，有
$$
\int_D(1+\|y\|^4)\phi_{Q_b}(y)dy\le C_k \gamma_k(D)^{\theta_k},
$$
其中 $\gamma_k$ 为标准高斯。把密度相比 $\gamma_k$ 的比值连同多项式用 $1/(1-\theta_k)$ 次矩估计即可，因 $\theta_k<1/\lambda_{\max}(Q_b)$ 且差有固定正下界。由 (2) 及 $|B_T|\le2^k$，
$$
|\mathbb E B_T|\le C_k\sum_{i<j\in T}\rho_{ij}^2
\big(\alpha^k\min_{j\in T}w_j\big)^{\theta_k}.
$$
对每一对 $i,j$，其所在的 $k$ 元子集至多 $n^{k-2}$ 个，且
$(\min_{l\in T}w_l)^{\theta_k}/(w_iw_j)\le\alpha^{-\gamma(2-\theta_k)}$。因此将本阶总和与 (1) 第一式之和比较，额外因子的幂次为
$$
k\theta_k-2-\gamma(k-\theta_k)>0 . \tag{3}
$$
取 $\gamma=367/1000$ 逐个代入即可验证。这给出三至十一阶绝对期望之和为 $o(\sum P_{ij})$，且不要求 $\mu$ 有正下界。

## 4　余下各项

写 $H=A_{[n]}-\sum_{|T|\le11} B_T$，$N=\#\{i:p_i\le\alpha\}$。$N<12$ 时由第 2 节的支撑有 $H=0$，$N\ge12$ 时用 $|B_T|\le2^{|T|}$ 并只计 $T$ 含在这 $N$ 个坐标内的情形，得到
$$
|H|\le C\binom{N}{12}.
$$
任意指定十二项同时满足 $p_i\le\alpha$ 的事件，必有一种符号选择使带符号和至少为 $12a$，方差至多 $12(1+11\mu)$。故
$$
\mathbb E|H|\le \alpha^{12/(1+11\mu)-12\gamma-o(1)}. \tag{4}
$$

若 $\mu=0$ 用独立等号即可。若有 $\mu>0$ 的反例序列，取子列使 $\mu$ 收敛。

- 极限为正时，(4) 中的指数下限至少为 $12/(1+11/25)-12\gamma$，严格大于 $2+2\gamma$，而 (1) 第一式至少有一项为 $k a^2\mu^2\alpha^{2+2\gamma}$。
- 极限为零且 $\mu\ge\alpha^2$ 时，(4) 指数趋于 $12-12\gamma>6+2\gamma$，用同一项比较。
- 剩下 $0<\mu<\alpha^2$。此时 $n\mu=o(1)$，整个插值矩阵 $Q_b=I+b(R-I)$ 的特征值最终均在 $[1/2,2]$。独立时 $\mathbb E H=0$，一阶导数也为零。用第 3 节的对数密度求导公式，$\|R-I\|_{\rm op}\le n\mu$ 给出
$$
|\partial_b^2\phi_{Q_b}(y)|
\le K n^2\mu^2(n+\|y\|^2)^2\phi_{Q_b}(y).
$$
在每个十二项同时达标的事件上用 Hölder 不等式及 $\|(n+\|Y\|^2)^2\|_{100}\le C n^2$。后者由各项有相同标准边际及三角不等式得到。用 (4) 的同一带符号和估计，得
$$
|\partial_b^2\mathbb E_b H|\le C n^{16}\mu^2 \alpha^{12\cdot0.99-o(1)}
=o(\mu^2\alpha^{2+2\gamma}).
$$
最后用 $12\cdot0.99-16\gamma>2+2\gamma$。关于 $b$ 的估计一致，积分两次即得所需。

于是 $F=\alpha-\sum_{i<j}P_{ij}+o(\sum P_{ij})$，对 $\mu>0$ 排除 $F\ge\alpha$。在前两个尾估计和三至十一阶计算中都无需给整个矩阵加正定性假设。
