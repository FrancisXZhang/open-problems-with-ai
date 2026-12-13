# 108　只看最前和最后一段排名，接受投影随次数至多次指数增长

2026-12-13。证明草稿。目标是在 [104](104-ballot-projection.md) 的全圆上界中把 $C^d$ 降为次指数。这里不保留 $s/m$，也不需要支撑大小至少三。以下 $C$ 可逐式改变。

## 1　带有利漂移的两个计数过程

取独立泊松变量 $N_j$，考虑从正整数 $x$ 开始的过程
$$
X_j=x+\sum_{i=1}^j Y_i,\qquad
Y_i=1-N_i\ (E N_i=1-b_i,\ 0\le b_i\le1)
\quad\text{或}\quad
Y_i=N_i-1\ (E N_i=1+b_i,\ b_i\ge0).
$$
每个过程只选一种方向。令 $p_j=P(X_l>0,\ 1\le l\le j),\ p_0=1$。则
$$
p_n\le\frac{C x}{\sqrt{n+1}}
\exp\left(C\sum_{j=1}^n b_j/\sqrt j\right).\tag{1}
$$

令 $\tau$ 为首次非正的时间。第二种过程越界时恰为 0。第一种过程越界时，给定前值 $h\ge1$，已知 $N_j\ge h+1$，期望多出的数至多 1。因为均值至多 1 的泊松变量在 $r\ge2$ 处往后每一步的概率比至多 $1/3$，故 $P(N_j\ge r+l\mid N_j\ge r)\le3^{-l}$。于是
$$
E[X_n\mathbf1_{\tau>n}]\le x+1+\sum_{j\le n} b_j p_{j-1}=:H_n.
$$
这是把每个增量在尚未停止时计入期望，再扣除停止时的非正值。

先证 $p_n\le C H_n/\sqrt{n+1}$。写 $l=\lfloor n/2\rfloor$。若后 $n-l$ 步的泊松总均值小于 $n/4$，只可能是第一种情况，且 $\sum_{l<j\le n}b_j\ge n/4$，故 $H_n\ge np_n/4$。否则末段和的每个原子概率至多 $C_0/\sqrt n$，由泊松众数处的阶乘界可得，包括小均值时把常数放大。给定前 $l$ 步且尚未停止，丢掉末段的路径限制，落在 $(0,\eta\sqrt n]$ 的概率至多 $C_0\eta$，因为取值为整数。因此
$$
p_n\le C_0\eta\,p_l+H_n/(\eta\sqrt n).
$$
取 $C_0\eta<1/4$，用 $H_l\le H_n$ 与 $(n+1)/(l+1)\le2$ 归纳即得所需估计。再代回 $H_j=H_{j-1}+b_j p_{j-1}$，逐次相乘，$H_0=x+1\le2x$，得 (1)。这同时处理了末端有很大有利漂移或末段方差极小的情况。

## 2　单变量扰动对端点的代价

继续使用 [103](103-symmetric-hermite.md) 和 104 的归一化，$a_j(p)=h_{2j}(\Phi^{-1}(1-p/2))$，$a_0=1$。对 $j\ge1$，
$$
\int_0^1 |a_j(p)|p^{-1/2}\,dp\le C\sqrt j,\qquad
\sup_{p\ge1/2}|a_j(p)|\le C j^{1/4}.\tag{2}
$$
第一式在 $p\ge e^{-Lj}$ 用 $\|a_j\|_2=1$ 及 Cauchy 不等式，得到 $\sqrt{Lj}$。在其余部分用 104 的 $C_1^j p^{-1/20}$，取固定 $L$ 足够大。第二式直接用 $h_n$ 的生成函数，在半径 $\sqrt n$ 的复圆上，
$$
\Re(xz-z^2/2)=x\sqrt n\cos\theta-n\cos^2\theta+n/2
\le n/2+x^2/4 .
$$
再由 $\sqrt{n!}n^{-n/2} e^{n/2}\le C n^{1/4}$ 和 $p\ge1/2$ 时 $x$ 有界即得。

令 $k_0=m-k$，在 Cauchy 系数圆 $|z_j|=\sqrt{k_j/m}$ 上，取 $z_0$ 实非负（对全体同时旋转不影响模）。写
$$
F(p)=\sum_{j\ge0} z_j a_j(p),\qquad f(p)=|F(p)|,\qquad
H=1+d^{3/4}.
$$
有 $\|f\|_2=1,\ \int_0^1 f\le1$，且
$$
\begin{split}
\|f-1\|_2&\le\sqrt{2k/m},\\
\sqrt m\int_0^1 |f(p)-1|\,p^{-1/2}dp
 +\sqrt m\sup_{p\ge1/2}|f(p)-1|&\le C H .\tag{3}
\end{split}
$$
第一式用 $\|F-1\|_2^2=2(1-z_0)\le2k/m$。第二式由 $\sqrt m(1-z_0)\le\sqrt k$ 和 (2)，且 $\sum_{j\ge1}\sqrt{jk_j}\le\sqrt{d\,\#\{j\ge1:k_j>0\}}\le 2^{1/4}d^{3/4}$。

## 3　泊松化并分开两端

设 $1/2\le\alpha<1,\ \delta=1-\alpha,\ t=\alpha/m$。$A$ 为所有 $p_{(j)}>jt$ 的接受事件。我们证明
$$
\int_A\prod_{i=1}^m f(p_i)\,dp_i\le \delta e^{C H}.\tag{4}
$$
在 $m\le128d$ 时，接受要求至少一个点大于 $\alpha$。并集界结合 (3) 和 $\int f\le1$，左边至多 $m\delta(1+CH/\sqrt m)$。若 $\delta\ge 1/16$ 直接用 1。下设 $m>128d,\ \delta<1/16$。

在 $[0,1]$ 上放强度 $m f(p)\,dp$ 的泊松点过程，写总数为 $T$。给定 $T=m$ 时按 $f/\int f$ 独立取点，故
$$
\int_A\prod_i f(p_i)\,dp_i=\frac{m!e^{m\int f}}{m^m}P(T=m,\ A)\le C\sqrt m\,P(T=m,\ A).
$$
定义 $n_L=\lfloor\min(m/8,\delta^{-2})\rfloor,\ n_R=\lfloor m/8\rfloor$。左边只检查排名 $j=1,\ldots,n_L$，即前 $j$ 段 $(0,t],\ldots,((j-1)t,jt]$ 合计点数小于 $j$。右边先取 $(\alpha,1]$ 的点数 $X_0$，再向左依次取 $n_R$ 段、每段长度 $t$。要求 $X_0$ 加前 $j$ 段的点数严格大于 $j$，$0\le j\le n_R$。在 $T=m$ 时，右侧正是排名 $m-j$ 的接受条件。

两边所用区间不交，分别包含于 $[0,1/8]$ 和 $[1/2,1]$。未检查的中间区间长度至少 $1/2$，按 (3) 其泊松均值至少 $m/4$。给定两端配置后，总数恰好等于 $m$ 的概率至多 $C/\sqrt m$。由独立增量，只需将左、右两段各自通过的概率相乘再乘绝对常数。整个论证对非负的 $f$ 适用，未将复系数当作概率。

**左端。** 用 $1-N_j$ 的过程，先给起始值 1 放宽条件，再把每段均值 $\lambda_j=m\int_{(j-1)t}^{jt} f(p)dp$ 降至 $\min(1,\lambda_j)$，只会提高通过概率。此时
$$
\sum_{j\le n_L} b_j/\sqrt j
\le 2\delta\sqrt{n_L}
 +m\sum_{j\le n_L} j^{-1/2}\int_{(j-1)t}^{jt}|f(p)-1|dp
\le 2+C H
$$
因为 $jt\ge p,\ m\sqrt t\le\sqrt m$。故左侧由 (1) 至多 $e^{CH}\max(\delta,m^{-1/2})$。

**右端。** 若 $\delta\ge m^{-1/2}$，右侧直接用 1。否则固定 $X_0=x>0$，用 $N_j-1$ 过程，把每段均值升至 $\max(1,\lambda_j)$。这时 $b_j\le CH/\sqrt m$，因为所用区间在 $[1/2,1]$，由 (3) 得到。用 (1) 再平均，$x=0$ 时失败，且 $E X_0\le m\delta(1+CH/\sqrt m)$，故右侧至多 $e^{CH}\sqrt m\,\delta$。两侧相乘得 (4)，特别是 $\delta$ 可以任意小。

## 4　取回对称系数

对 $\int_A\prod_i F(p_i)\,dp_i$ 取各 $z_j$ 的系数。由 (4) 和 [107 第 2 节](107-spectrum-audit.md) 的阶乘因子界，得到
$$
\boxed{\quad |E_I[\mathbf1_A P_{\boldsymbol k}]|
\le \delta\exp(C d^{3/4}).\quad}\tag{5}
$$
使用了 $\sqrt d\log(2+d)\le C d^{3/4}$。这是对每个非空分拆的上界，不依赖 $m,\alpha$。

由 107 式 (2)、分拆计数和 (5)，对任意固定 $0<\epsilon_*<1$，当 $\epsilon=\|R-I\|_{\rm op}\le\epsilon_*$ 时，103 式 (3) 中所有 $d>D\ge2$ 的项绝对值和至多
$$
C_{\epsilon_*}\,\delta\frac{S_2}{m}\,\epsilon^{D-1}\exp(C'_{\epsilon_*}(D+1)^{3/4}).
$$
这里把 $d=D+1+l$，用 $(D+1+l)^{3/4}\le (D+1)^{3/4}+l^{3/4}$ 后求几何衰减的级数。因而在水平任意接近 1 时可以按次数统一截断，仍有 $|\alpha-F_R|\le C_{\epsilon_*}\delta S_2/m$。**这个绝对值上界没有确定符号。** 106 对小的绝对谱半径仍给出更强的单侧结论。
