# 97　许多小系数的相关总和，包含无噪声、任意水平

2026-12-13。证明草稿。需要逐行复核 [96](96-sign-fourier.md) 的条件密度界和本篇的误差相加。这里的目标是全水平、可以完全奇异。未对公式作外部独立认证，未断言首次发现。

## 1　命题和例子

令 $m\ge10^6$，$X_1,\ldots,X_{m-1},N$ 为独立标准正态，
$$
Y=\sum_{i=1}^{m-1}r_i X_i+\sigma N,\quad \sigma\ge0,\quad
\sum_i r_i^2+\sigma^2=1,\qquad \max_i|r_i|\le\frac{10^{-6}}{\sqrt{\log m}}. \tag{1}
$$
检验 $X_1,\ldots,X_{m-1},Y$ 这 $m$ 项，均为双侧，等权。则 **每个 $0<\alpha<1$ 都满足 $F\le\alpha$**，有任一非零系数时严格。独立时由逐项份额得等号。

特别地，若 $n\ge10^{14}$，检验 $n$ 个相互独立的标准正态，再加它们的标准化总和 $Y=(X_1+\cdots+X_n)/\sqrt n$，则 $m=n+1$，(1) 成立。因为 $n/\log(n+1)$ 递增且在起点超过 $10^{12}$。$Y$ 完全由其余项决定。这个例子是解析判别，不需要生成 $10^{14}$ 个变量或相应的矩阵。常数很保守，不能直接代入小样本。结论和 [95](95-flat-star.md) 互补，95 在噪声足够时允许更大的系数。

## 2　分出极低水平

$\alpha\le m^{-3}$ 时，直接由 95 第 2 至 3 节的证明。那里只需要 $\max_i |r_i|\le0.001$，没有使用独立噪声下界。以下固定
$$
L=\log m,\quad \delta=1-\alpha,\quad m^{-3}\le\alpha<1,\quad
t=\alpha/m\ge m^{-4},\quad b=z_t\le\sqrt{8L}<3\sqrt L .
$$
这里 $G=2\bar\Phi,\ g=2\phi,\ z_p=G^{-1}(p)$。各 $X_i$ 可变号使 $r_i\ge0$。先取 $\sigma>0$。设 $R_*=\sum r_i^2$。当 $R_*$ 很接近 0 时单独应用 90。

## 3　每个有向边界只依赖同一个一维密度

固定 $i$，写 $r=r_i$。外部是除去 $X_i,Y$ 后的 $m-2$ 个独立坐标。只用外部 p 值，写
$$
Q_s=s+\max\{t|T|:p_k\le s+t|T|\text{ 对全部 }k\in T\},\qquad
U=Q_t,\quad V=Q_{2t}.
$$
允许空集合。$V\ge U+t$。按 $C=\{U=u,V=w\}$ 切开，单元事件至多 $m^2$ 个，各由外部 p 值的 $t,2t,\ldots,mt$ 网格确定。令
$$
W=\sum_{k\ne i}r_k X_k+\sigma N,\qquad
f_C(y)dy=P(W\in dy,C),\qquad z=z_w,\qquad
J(x)=\min(1,G(x)/u)-\min(1,G(x)/w).
$$
由 (1) 有 $\operatorname{Var}(W)=1-r^2\ge0.99$，可用 96。若 $w<\alpha$，则至少一项外部 p 值大于 $\alpha$，可取 $\eta=\delta$。若 $w=\alpha$，取 $\eta=1$，但 $z=z_\alpha$。无论哪种都有
$$
\eta z\le 6\sqrt L\,\delta .\tag{2}
$$
事实上 $z\le b$，且 $z_\alpha\le2\delta$ 当 $z_\alpha\le1$，由 $\int_0^1 g>1/2$ 及 $g$ 递减。若 $z_\alpha>1$ 则 $\delta>1/2$。

用 [79 式 (1)](79-boundary-shares.md)，协方差非零的不同项只可能是某个 $X_i$ 和 $Y$。有
$$
\alpha-F=t\sum_i r_i (B_{iY}+B_{Yi}),\tag{3}
$$
两个方向分别为
$$
\begin{aligned}
B_{iY}&=\sum_C\int_0^\infty J(x)[f_C(z-rx)-f_C(z+rx)]dx,\\
B_{Yi}&=\sum_C\int_0^\infty J(x)\frac{\phi(z)}{\phi(x)}
[f_C(x-rz)-f_C(x+rz)]dx . \tag{4}
\end{aligned}
$$
第一行因给定 $X_i=x$ 后 $Y=rx+W$，$C,W$ 均独立于 $X_i$。第二行用联合密度换序，给定 $Y=x$ 时 $X_i=\pm z$ 带 $C$ 的条件密度为 $\phi(z)f_C(x\mp rz)/\phi(x)$。每个 $C$ 的 $J,z$ 随该单元变化。式 (3) 的分母按整个最大成功集大小，故 $t$ 只乘一次。

## 4　两个方向都能统一扣除误差

考虑 $0\le x\le20\sqrt L$。由于 $r\le10^{-6}/\sqrt L$，(4) 中两个方括号均形如
$$
f_C(q-h)-f_C(q+h)=\int_{|q-h|}^{q+h}-f_C'(y)\,dy,\qquad q,h\ge0,
$$
且上端点不超过 $25\sqrt L$。第一行取 $(q,h)=(z,rx)$，第二行取 $(x,rz)$。由 96 式 (1)，得到非负主项
$$
0.04 P(C)\int_{|q-h|}^{q+h} y e^{-y^2}\,dy \tag{5}
$$
以及绝对误差上界 $2\eta m^{-150}\min(q,h)$。第一行用 $\min(q,h)\le z$，第二行也用 $\min(q,h)\le z$。各行的积分权重满足
$$
0\le J(x)\le1,\qquad
J(x)\frac{\phi(z)}{\phi(x)}\le\frac{\phi(0)G(x)}{t\phi(x)}\le1/t\le m^4.
$$
最后用 $G(x)/\phi(x)$ 递减。由 (2)，在至多 $m^2$ 个事件上积分，两行合计的短区间误差不超过 $480 L m^{-144}\delta$。

当 $x>20\sqrt L$，第一行用 96 式 (2)，方括号的绝对值至多 $2z\eta m^4$，且 $J(x)\le G(x)/t\le m^4 e^{-x^2/2}$。第二行的 $x-rz\ge15\sqrt L+(x-20\sqrt L)$，故由 96 式 (3)，方括号的绝对值至多
$2z\eta m^{-80}e^{-(x-20\sqrt L)}$。结合 (2) 与权重上界，按所有事件积分，所得长区间误差至多
$$
12\sqrt L\,\delta\,(m^{10}e^{-200L}+m^{-74}).
$$
故每个 $i$ 的两行总和至少为短区间中任意保留的主项减去 $\delta m^{-70}$。

## 5　一个有统一正概率下界的事件

取 $C_0=\{V=2t\}$，这时 $U=t$。外部 $m-2$ 项按大小排列，$C_0$ 就是每个 $p_{(k)}>(k+2)t$。它要求外部各项大于 $2t$，在此条件下分别减去 $2t$ 再除以 $1-2t$，得到独立均匀分布。用独立 Simes 等式，
$$
P(C_0)=(1-2t)^{m-2}\left(1-\frac{(m-2)t}{1-2t}\right)
=\delta(1-2t)^{m-3}\ge e^{-2}\delta .
$$
下界来自 $\log(1-u)\ge-u/(1-u)$ 及 $t\le1/m$。

只在 (4) 第一行保留 $C_0$ 的 (5)，取 $t/2\le G(x)\le t$。此区间长度至少 $t/2$，因为 $g\le1$。其中 $1\le x\le\sqrt{2\log(2/t)}\le 3\sqrt L$，$1\le z=z_{2t}\le3\sqrt L$，$J(x)=G(x)/(2t)\ge1/4$。又 $q+h=z+rx\le4\sqrt L$。故
$$
\int_{|q-h|}^{q+h} y e^{-y^2}\,dy\ge m^{-16}\cdot 2rzx\ge 2r m^{-16}.
$$
结合第 4 节，得到
$$
B_{iY}+B_{Yi}\ge0.001\,\delta\,r_i\,m^{-20}-\delta m^{-70}. \tag{6}
$$
这里 $0.04 e^{-2}/4>0.001$。保留了 $t\ge m^{-4}$，本界未优化。

## 6　总余量与无噪声极限

若 $R_*\ge m^{-20}$，由 (3)、(6) 得
$$
\alpha-F\ge t\delta\left[0.001\,R_*\,m^{-20}-m^{-69}\right]>0. \tag{7}
$$
若 $R_*<m^{-20}$，则 $\|R-I\|_{\rm op}=\sqrt{R_*}<m^{-10}\le1/[4\log(512m)]$，由 [90](90-explicit-all-levels.md) 即得，独立时等号。此步骤避免在全部相关趋零时用固定的绝对误差作相对比较。

若 $\sigma=0$，把 $r_i$ 同时乘 $\sqrt{1-\epsilon^2}$ 并取噪声系数 $\epsilon>0$。仍满足最大系数限制，$R_*=1-\epsilon^2$。令 $\epsilon\downarrow0$，连续边际在有限个固定门槛处无原子，故拒绝概率连续。由 (7) 仍有严格正的下界。小水平部分的容斥也直接包括零噪声。命题证毕。

**未覆盖的情形。** 本篇要求删去一个变量后其余相互独立，且最大系数很小。不包括任意线性组合，更没有允许多项互相相关且没有这种结构的模型。证明中只有低频段使用固定符号和的有限积分，网格事件的高频部分依赖每个坐标仍有连续高斯绝对值。
