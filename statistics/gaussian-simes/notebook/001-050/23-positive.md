# 23　同时可定向且正相关有固定下界时，任意检验数的小水平结论

2026-12-13。这是待独立核查的证明草稿。依赖 [20](20-uniform.md) 第 2 节和 [22](22-thinning.md)，不依赖 21 的平移论证、稀疏图或谱条件。未查明是否有等价文献结果。

**命题。** 固定 $0<c<1$。给定有限个单位向量 $u_i$，允许选择各自的符号后使所有内积 $\rho_{ij}=u_i^\top u_j\ge c$。给定任意正质量 $w_i$ 合计 1，$Z_i=u_i^\top Y$，其中 $Y$ 是有限维标准高斯向量。存在仅依赖 $c$ 的 $\alpha_0(c)>0$，使对任意 $0<\alpha\le\alpha_0(c)$，
$$
F=P\{\exists S\ne\varnothing:\ |Z_j|\ge z_{\alpha w(S)}\ \ \forall j\in S\}\le\alpha.
$$
除所有直线重合外，结论严格。这里 $G=2\overline\Phi,\ z_p=G^{-1}(p),\ a=z_\alpha,\ w(S)=\sum_{j\in S}w_j$。取 $w_i=1/m$ 就是原不等式。阈值与 $m$、协方差秩、质量及最高相关接近 1 的程度无关。下文默认变号已完成，均在 $a\to\infty$ 时讨论。常数 $C,k$ 等可逐处变化，只依赖 $c$，固定整数 $N$ 后也可依赖 $N$，会注明何时选定它。

## 1　入选位置与单侧余量

$F_+$ 是只接受全正成功子集的概率，仍用相同的 $z_{\alpha w(S)}$。成功集合的并仍成功，故存在最大成功集合，记其质量为 $Q$，空时为零。正拒绝时分给成员 $i$ 的份额为 $w_i/Q$，其余为零。

固定 $i$，在 $W=Y-Z_i u_i$ 给定时写
$$
x=Z_i,\qquad Z_j(x)=\rho_j x+V_j,\quad
\rho_j=\rho_{ij},\quad V_j=u_j^\top W,\quad \sigma_j^2=1-\rho_j^2 .
$$
$x$ 是独立的标准正态，$W$ 在正交补上是标准高斯，$V_j$ 的方差为 $\sigma_j^2$。所有斜率至少为 $c$。故随着 $x$ 增大，最大成功集合只增不减。令 $X=X(W)$ 为 $i$ 首次入选的值。它存在，$a\le X\le z_{\alpha w_i}$，而且是有限个仿射函数取有限次最小和最大得到的可测函数。令
$$
p=G(X)/\alpha,\quad Q_i(x)=Q(x)\mathbf1_{\{i\text{ 入选}\}},\qquad Q_i(X)\ge p.
$$
沿用 20 第 2 节的份额公式，定义
$$
\delta(W)=1-\int_X^\infty\frac{2\phi(x)}{\alpha Q_i(x)}\,dx,\qquad
D=E\delta(W),\qquad 0\le\delta(W)\le1 .
$$
$X,p,\delta,D$ 都依赖 $i$。恢复下标则
$$
\alpha-2F_+=\alpha\sum_i w_iD_i .
$$
只把分母用 $p$ 代替就使积分为 1。特别地，对任意 $y\ge X$，
$$
\delta(W)\ \ge\ \frac{G(y)}{G(X)}
\left(1-\frac{p}{Q_i(y)}\right). \tag{1}
$$

还需要一个粗下界来处理几乎重合的方向。对充分大的 $a$，
$$
D\ \ge\ e^{-a^2/c^2}\sum_j w_j\sigma_j^2. \tag{2}
$$
事实上 20 第 2 节对单个 $i$ 的推导只需 $\rho_j\ge c>0$。取 $\tau=2,\ \beta=1/2,\ s=\sqrt{1-c^2}$，在 20 式 (2) 中取期望并代入该文第 2.2 节的两个估计，得到
$$
D\ge\frac{G((z_{\alpha/2}+2s)/c)}{\alpha}
\left(\gamma/4-G(2)\right)\sum_j w_j\sigma_j^2/s^2,\qquad \gamma\to1 .
$$
括号最终有正的常数下界。$z_{\alpha/2}\le a+\log(2)/a$，用正态尾界即得 (2)。若全部直线重合则 $F=\alpha$。此后设至少有两条不同直线，故对每个 $i$ 都有 $D>0$。

## 2　一个分布恒等式

写 $z(q)=z_{\alpha q}$，$A(q,x)=\{W:Q_i(x)\ge q\}$，$L(t)=P(X\le t)$。有
$$
D=\int_0^1\frac{dq}{q^2}\int_0^q
[P(A(q,z(u)))-L(z(q))]\,du . \tag{3}
$$
因为 $A(q,z(q))=\{X\le z(q)\}$，且 $u\le q$ 时 $A(q,z(u))$ 包含前者，故被积函数非负。固定 $W$，若 $q\le p$，两指示量之差为零。若 $q>p$，只在 $u\le p$ 有可能非零。交换积分后得到
$$
\int_0^p du\int_p^{Q_i(z(u))}\frac{dq}{q^2}
=\int_0^p(1/p-1/Q_i(z(u)))du=\delta(W).
$$
由此证明 (3)。

沿用 [22 第 3 节](22-thinning.md) 中的高斯等周不等式。记 $t=z(q)\ge a\ge1$。把 $x$ 增加 $1/t$ 可以抵消 $W$ 范数小于 $c/t$ 的任意扰动，因为全部斜率至少为 $c$ 而每个 $V_j$ 至多 1-Lipschitz。因此 $A(q,t+1/t)$ 包含 $\{X\le t\}$ 的 $c/t$ 邻域。又 $G(t+1/t)/G(t)$ 有绝对正下界，由 (3) 保留 $0<u\le G(t+1/t)/\alpha$，再用 $|dq|/q=\mathcal R(t)dt\ge t\,dt$，得到
$$
D\ge k\int_a^\infty t \big[\Phi(\Phi^{-1}(L(t))+c/t)-L(t)\big]\,dt. \tag{4}
$$
所有端点概率按连续极限解释。这里 $\mathcal R=\phi/\overline\Phi$。

设 $l(t)=\min(L(t),1-L(t))$，可进一步写成
$$
D\ge k_c\int_a^\infty l(t)\min\{t,\sqrt{\log(1/l(t))}\}\,dt .
\tag{5}
$$
为验证，令 $v=|\Phi^{-1}(L(t))|$，故 $l(t)=\overline\Phi(v)$。由正态尾下界 $\overline\Phi(v)\ge\phi(v+1)$ 知 $\sqrt{\log(1/l(t))}\le C(1+v)$。若 $L(t)\ge1/2$，括号差值为 $l(t)-\overline\Phi(v+c/t)$。用 $\mathcal R(v)\ge k(1+v)$ 和 $1-e^{-x}\ge (1-e^{-1})\min(1,x)$ 即得。若 $L(t)<1/2$，差值为 $\int_0^{c/t}\phi(-v+s)ds\ge e^{-1/2}(c/t)\phi(v)$，同样足够。$l=0$ 时被积项按零计。

取任意中位数 $b$，$b\ge a$。分两侧积分给出
$$
E|X-b|\le C_c D. \tag{6}
$$
还有一个较强的后果。对任意固定 $\nu>0$，若 $D\le e^{-\nu b^2}$，则
$$
P(|X-b|>b^{-1/2})\le C_{c,\nu}D/\sqrt b. \tag{7}
$$
例如在 $t-b\in[1/(2\sqrt b),1/\sqrt b]$ 上由 (6) 得 $l(t)\le 2C_c\sqrt b\,D$。所以在 $b$ 充分大时 (5) 中的最小值至少为 $k_\nu b$。又 $l(t)\ge P(X>b+1/\sqrt b)$，积分给出右尾结论。左尾同理，若 $b-1/\sqrt b<a$ 则左尾为空。允许中位数处有原子。

## 3　把混合事件分给正成员

$E$ 是双侧拒绝而全正与全负皆不拒绝的事件。$E_+$ 是其中存在一个成功集合 $S$，其正成员质量 $q_+$ 不小于负成员质量 $q_->0$ 的部分。按任意固定顺序选定一个这样的 $S$。令 $q=q_++q_-$，$z=z(q)$。由对称性 $P(E)\le 2P(E_+)$。

在 $E_+$ 把单位质量按 $w_i/q_+$ 分给 $S$ 的正成员。固定 $i,W$ 后定义
$$
C_i(W)=\frac2\alpha\int_{\{x:\ E_+,\ i\text{ 是所选正成员}\}}\frac{\phi(x)}{q_+}\,dx .
$$
因此 $2P(E_+)=\alpha\sum_iw_i E C_i(W)$。余下的目标是证明
$$
E C_i(W)=o(D_i)\quad (a\to\infty) \tag{8}
$$
关于所有允许的模型和 $i$ 一致。仍略去 $i$ 下标。

对积分中的某个 $x$，有 $z\le x<X$，后一个不等式来自没有全正拒绝。把 $x$ 增加 $(z(q_+)-z)/c$ 后正成员就可单独成功。由 $\mathcal R(t)\ge t$ 及 $-\log(1-v)\le 2v$ 对 $0\le v\le1/2$ 成立，令 $A=2/c$，则
$$
0<X-x\le\frac{A}{z}\frac{q_-}{q},\qquad
Q_i(X+A/z)\ge q/2. \tag{9}
$$
此外每个负成员都有 $V_j\le-(1+c)z$。把积分按
$$
n\le X(X-z)<n+1,\qquad n=0,1,\ldots
$$
分组。$X$ 在给定 $W$ 后固定，$z$ 可以随 $x$ 变。记第 $n$ 组的积分贡献为 $C_n$，令 $v_n$ 为该组出现的 $q_-/q$ 上确界，空组均记零。则
$$
C_n\le C_c(n+2)e^{-n/3}v_n \tag{10}
$$
对充分大的 $a$ 一致成立。事实上
$$
\frac Xz=1+\frac{X(X-z)}{Xz}\le1+(n+1)/a^2,\qquad
\frac p q=\frac{G(X)}{G(z)}\le e^{-n/2}.
$$
由 (9)，组中所有 $x$ 均落在以 $X$ 为右端点、长度不超过 $A(1+(n+1)/a^2)v_n/X$ 的区间内。又
$$
\frac{2\phi(x)}{\alpha q_+}\le
4X\frac p q\,e^{AX/z}
$$
因 $q_+\ge q/2$，$\mathcal R(X)\le X+1/X$，$\phi(x)/\phi(X)\le e^{X(X-x)}$。代入并取 $a^2\ge6A$ 即得 (10)。

当 $n\ge4$ 且该组非空，由 (1) 和 (9)，
$$
\delta(W)\ge(1-2e^{-n/2})\frac{G(X+A/z)}{G(X)}
\ge k_c \exp[-A(n+1)/a^2].
$$
末步用 $\mathcal R(t)\le t+1/t$ 从 $X$ 积分至 $X+A/z$，指数的损失至多 $AX/z+A^2/(2z^2)+A/(zX)$。这里即使非空组只含零测集，也可使用其中一个见证。于是对任意固定整数 $N\ge4$，
$$
\sum_{n\ge N}C_n\le \epsilon_N\delta(W),\qquad
\epsilon_N=C_c\sum_{n\ge N}(n+2)e^{-n/6}\ \longrightarrow\ 0. \tag{11}
$$
$\epsilon_N$ 不依赖 $a$，只需 $a$ 大于固定起点。以下固定 $N$。因 $n<N$ 时 $z\ge X-N/X$ 且 $q\ge p$，由 (10) 有
$$
\sum_{n<N} C_n\le C_c\,M(W),\qquad
M(W)=\min\left(1,\frac1p\sum_jw_j
\mathbf1_{\{-V_j\ge(1+c)(X-N/X)\}}\right). \tag{12}
$$
只需证明 $E M=o(D)$，其中小量可依赖 $N$。

## 4　两个容易处理的范围

对 $T\ge a$，即使 $X$ 与 $V_j$ 高度相关，也有
$$
E\left[\frac1p\mathbf1_{\{X\ge T,\ -V_j\ge (1+c)(X-N/X)\}}\right]
\le C_c \sigma_j\exp(-\kappa T^2/\sigma_j^2),\qquad
g=1+c/2,\quad \kappa=(g^2-1)/2>0 . \tag{13}
$$
当 $\sigma_j=0$ 时约定右端为零。否则令 $v=-V_j/\sigma_j$ 为标准正态。取 $a$ 充分大使 $(1+c)(X-N/X)\ge gX$。在指示事件内 $v\ge gT/\sigma_j$，且 $X\le\sigma_j v/g$。由 $1/p\le1/G(X)\le C X e^{X^2/2}$，只需积分
$$
C\sigma_j\int_{gT/\sigma_j}^\infty v\exp[-(1-g^{-2})v^2/2]\,dv .
$$
这给出 (13)。

**接近重合的项。** 取固定 $0<\sigma_0<1$ 使 $\kappa/(2\sigma_0^2)>1/c^2$。式 (12) 中 $\sigma_j<\sigma_0$ 的项即使不截到 1，期望也为 $o(D)$。由 (13) 取 $T=a$，留出一半指数吸收 $1/\sigma_j$，每项至多 $C_c\sigma_j^2 e^{-\kappa a^2/(2\sigma_0^2)}$ 再乘 $w_j$，故由 (2) 成立。以下只保留 $\sigma_j\ge\sigma_0$ 的项，记相应的截断量为 $M_0$。

**单侧余量尚大的情形。** 取 $\nu=\kappa/8$。若 $D\ge e^{-\nu b^2}$，在 $X<b/2$ 时用 (6) 和 $M\le1$，在 $X\ge b/2$ 时用 (13) 及 $\sum_j w_j=1$（若 $b/2<a$ 则取 $T=a$）。于是
$$
E M\le 2C_c D/b+C_c e^{-\kappa b^2/4}=o(D).
$$
以下设 $D<e^{-\nu b^2}$，可以使用 (7)。

## 5　小余量时的窄带

设 $h=b^{-1/2}$，$\mathcal T=\{|X-b|\le h\}$，$p_*=G(b)/\alpha$。在 $\mathcal T$ 上，风险率上界给出
$$
e^{-C\sqrt b}\le p/p_*\le e^{C\sqrt b}. \tag{14}
$$
对 $\sigma_j\ge\sigma_0$，取
$$
t_j=(1-\rho_j)b-4h,\qquad a_j=w_j/p_* .
$$
因 $1-\rho_j\ge\sigma_0^2/2$，充分大时 $t_j\ge \xi b$，可取 $\xi=\sigma_0^2/4$。记
$$
B(W)=\min\left(1,\sum_{\sigma_j\ge\sigma_0}a_j
\mathbf1_{\{t_j\le V_j<t_j+1/b\}}\right).
$$
在 $\mathcal T$ 上，若 $j$ 在此带内，则
$$
X-5h\le Z_j(X)< X-2h .
$$
这直接由 $Z_j(X)-X=V_j-(1-\rho_j)X$ 得出，利用 $1/b\le h$。于是以下两种情形都给出
$$
B(W)\le C e^{C_c\sqrt b}\delta(W). \tag{15}
$$

* 若 $Q_i(X)\ge 2p$，则 $\delta(W)\ge1/2$，由 (1) 直接得到。
* 若 $Q_i(X)<2p$，最大成功集合的门槛 $z(Q_i(X))$ 大于 $X-2h$。事实上 $G(X-2h)/G(X)\ge\exp(2h(X-2h))>2$。因此带中成员尚未入选。把 $x$ 增加至 $y=X+5h/c$，这些成员的值都至少为 $X$，原成功成员仍然成功，二者的并满足新集合的门槛。记带内总质量为 $m_B$，则 $Q_i(y)\ge p+m_B$。由 (1)、
$$
1-\frac{p}{p+m_B}\ge\tfrac12\min(1,m_B/p),\qquad
G(y)/G(X)\ge e^{-C_c\sqrt b}
$$
及 (14) 得 (15)。

配合 (7)，得到
$$
E B(W)\le C e^{C_c\sqrt b}D\le b^{-2}
$$
在充分大的 $b$ 时成立。因 $V_j$ 的线性函数范数至多 1，[22 的引理](22-thinning.md) 给出某个 $\lambda>0$ 使
$$
E\min\left(1,\sum_{\sigma_j\ge\sigma_0}a_j
\mathbf1_{\{V_j\ge t_j+c b\}}\right)
\le C b e^{-\lambda b^2} E B(W). \tag{16}
$$
这里使用固定的 $\zeta=c$。在 $\mathcal T$ 上，$X-N/X\ge b-h-N/(b-h)$，故对充分大的 $b$，
$$
(1+c)(X-N/X)\ge t_j+c b
$$
因 $1-\rho_j\le1-c$。由 (14)，$M_0$ 在 $\mathcal T$ 上至多为 (16) 左端期望内的随机量将 $V$ 换成 $-V$ 后再乘 $e^{C\sqrt b}$。取期望时可丢掉 $\mathcal T$ 的指示量，随后利用 $-V$ 与 $V$ 同分布。这里无须假设 $X$ 在反射下不变。故
$$
E M_0\le P(\mathcal T^c)+C b \exp(-\lambda b^2+C_c\sqrt b)\,D=o(D)
$$
由 (7) 成立。第 4 节已经控制余下坐标，所以 $E M=o(D)$。

## 6　合并与量词

取定 $N$，由 (11) 和 (12)，$\limsup_{a\to\infty}\sup E C_i(W)/D_i\le\epsilon_N$，上确界取遍 $i$ 与所有至少有两条不同直线的允许模型。上述各个小量都可在 $b\ge a$ 上一致取界，只有 $c,N$ 是固定参数。再令 $N\to\infty$，得到 (8)。故
$$
P(E)\le 2P(E_+)=\alpha\sum_i w_i E C_i(W)
=o\left(\alpha\sum_i w_iD_i\right)=o(\alpha-2F_+).
$$
由 $F\le 2F_++P(E)$ 即得命题。所有论证只涉及有限个指标，允许数量随水平任意增长。结论尚未给出实用的 $\alpha_0(c)$ 数值。

本证明仍需统一定向后的正下界。第 2 节的高斯邻域包含、第 3 节的纵向移动，以及第 5 节将窄带成员推入成功集合，都用到正斜率。逐个坐标另选定向会使所讨论的成功集合不同，因而不能直接对每个坐标分别变号再把单侧份额加总。该障碍仍留在一般问题中。
