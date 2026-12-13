# 212　将弱相关范围扩大到 0.08，单独处理第四个小 p 值

2026-12-13。解析证明草稿，未独立核查。沿用 [208](208-small-correlation.md)、[209](209-triple-charge.md) 的符号。这里同时放宽权重下界和允许的最大绝对相关。取
$$
0<\gamma<2/5,\qquad w_i\ge\alpha^\gamma,\qquad
\mu=\max_{i\ne j}r_{ij}\le 2/25.
$$
则充分小的 $\alpha$ 下 $F\le\alpha$，$\mu>0$ 时严格。这一结论不需要最少项假设。

## 1　两项余量及非常弱的相关

208 式 (1) 仍适用于 $r\le 2/5$。确实 $z_{3\alpha^{1+\gamma}/4}\le1.2a$ 对充分大的 $a$ 成立，因为 $1+\gamma<1.4<1.2^2$。且 $(2/5)(1+1.2^2)<1$ 保证其中的导数比较。记 $D=\sum_{i<j}P_{ij}$，以下只看 $\mu>0$。

若 $\mu\le1/100$，直接在 208 第 3、4 节将 $1/25$ 换为 $1/100$，取 $\theta_k=1/(1+(k-1)/100)-1/1000$。所需全部严格比较为
$$
\begin{gathered}
k\theta_k-2-\tfrac25(k-\theta_k)>0\qquad(3\le k\le11),\\
12/(1+11/100)-12\cdot\tfrac25>2+2\cdot\tfrac25,\qquad
12-12\cdot\tfrac25>6+2\cdot\tfrac25,\qquad
12\cdot0.99-16\cdot\tfrac25>2+2\cdot\tfrac25.
\end{gathered}
$$
均由有理数计算得到。

以下只处理 $1/100<\mu\le2/25$，此时 $D\ge k a^2\alpha^{2+2\gamma}$。分解为
$$
F=\alpha-D+\sum_{|T|=3}\mathbb E B_T+\mathbb E H_4,\qquad
H_4=A_{[n]}-\sum_{|T|\le3}B_T .
$$

## 2　先将三项的带符号期望算清楚

取 $T$ 内三个权重 $L\ge M\ge S$。208 式 (2) 的独立支撑概率可改进为 $K\alpha^3 L^2 S$，因为一个 p 值落在宽至多 $\alpha S$ 的某个区间，另外两个必须不超过 $\alpha(L+M+S)\le3\alpha L$。取 $\theta=1/(1+4/25)-1/1000$。如 208 第 3 节，
$$
|\mathbb E B_T|\le K\alpha^{3\theta}\sum_{\{i,j\}\subset T}\rho_{ij}^2 L^{2\theta} S^\theta.
$$
固定一对权重 $u\ge v$。因 $S\le v$，且对第三项求和时 $\sum L^{2\theta}\le n u^{2\theta}+1$，与该对的余量比较时的权重因子至多
$$
\frac{v^\theta(n u^{2\theta}+1)}{uv}\le2\alpha^{-\gamma(2-\theta)}.
$$
由 $3\theta-2-(2/5)(2-\theta)>0$，得 $\sum_{|T|=3}|\mathbb E B_T|=o(D)$。

## 3　还需要一个不同的坐标

记 $N_0=\#\{i:p_i\le\alpha\}$。当 $N_0\le3$ 时，所有四阶及以上系数均为零，所以 $H_4=0$。当 $N_0\ge4$ 时，
$$
H_4\le H_+ +\sum_{|T|=3}|B_T|,
$$
其中 $H$ 是 209 式 (2) 使用的两阶余项。对 $H_+$ 使用 209 第 1、2 节的逐样本三元组上界。每个参与的三元组都在 $p_i\le\alpha$ 内。该篇用 $4\alpha L$ 放宽上界时仍可先保留 $p_i\le\alpha$ 的限制。$B_T\ne0$ 时同样成立。因此每一项都可再乘上
$\sum_{l\notin T}\mathbf1_{\{p_l\le\alpha\}}$，仍为上界。随后可以放宽这三个原坐标的限制，用四项联合密度积分。

给每个有序四元组按相关最强的一对归类，记该相关绝对值为 $r$，取 $\nu=1/(1+3r)$。以下可对部分组统一用更小的 $\nu$。四项相关子阵的特征值在 $[1-3r,1+3r]$ 内，如 209 式 (3) 有密度上界 $K\prod x_j^{\nu-1}$。写 $L$ 为前三项的最大权重，$S$ 为其中最小权重。第四项只用 $p_l\le\alpha$。逐项得到下列上界，略去常数和固定次幂的 $1+\log(1/\alpha)$。
$$
\begin{array}{ll}
\text{三个单项成功}&\alpha^{4\nu}(w_iw_jw_k)^\nu,\\
\text{无大权重的成功集合}&\alpha^{4\nu}Q^{3\nu-3} w_iw_jw_k,\quad Q\ge\alpha^\gamma,\\
\text{含大权重的成功集合}&\alpha^{4\nu}L^{3\nu-1}w_k,\quad L=w_i,\\
|B_T|\text{ 的支撑}&\alpha^{4\nu}L^{2\nu}S^\nu .
\end{array} \tag{1}
$$
前三行是 209 式 (4) 至 (6) 的同一积分，多出 $\alpha^\nu$。最后一行用第 2 节的窄区间，再用 $\int_I x^{\nu-1}\,dx\le |I|^\nu/\nu$。窄区间对应的坐标可以与最小权重坐标不同。

## 4　四元组求和

因为 $3\nu-1\ge1,\ 2\nu\ge1$，上表前三行的权重因子分别至多为
$$
\alpha^{-3\gamma(1-\nu)}w_iw_jw_k,\quad
\alpha^{-3\gamma(1-\nu)}w_iw_jw_k,\quad w_iw_k .
$$
最后一行至多为 $\alpha^{-\gamma(1-\nu)} L S$，取实现最大与最小的两个不同位置。故只需对四个位置中两个或三个不同位置的权重乘积求和。

若 $r<1/100$，统一用 $\nu=100/103$。对所有四元组求和，带 $s=2,3$ 个权重的乘积至多 $n^{4-s}$，因为每个带权位置的权重和为 1。于是总贡献至多 $\alpha^{4\nu-\gamma(3-\nu)-o(1)}$。这里 $1+3(1-\nu)\le3-\nu$。由 $4\nu-(2/5)(3-\nu)>2+2(2/5)$，总量为 $o(D)$。

若 $r\ge1/100$，统一用 $\nu=25/31$。固定相关最强的一对，权重 $u,v$。将权重乘积除以 $uv$ 后再对其余两个位置求和，可用的统一上界为 $\alpha^{-\gamma(4-s)}$。理由是每个无权位置若在固定对中，贡献至多 $1/\min_i w_i\le\alpha^{-\gamma}$，否则求和至多 $n$。带权位置在固定对中抵消，其他位置权重和至多 1。位置排列只增加常数因子。因此该对的误差至多为 $uv\alpha^{4\nu-\gamma(3-\nu)-o(1)}$。由于 $4\nu-(2/5)(3-\nu)>2$，由 $P_{ij}\ge k a^2 uv\alpha^2/10^4$ 可知求和后仍为 $o(D)$。

这样得到 $\mathbb E H_4\le o(D)$，结合第 2 节即得 $F<\alpha$。第四项只用于控制三阶展开后的剩余部分，未在三阶的带符号期望中取绝对值后再求期望。
