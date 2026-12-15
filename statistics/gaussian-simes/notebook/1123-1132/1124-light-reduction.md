# 1124　一个组的权重趋零时，怎样划分拒绝事件

2026-12-15。解析证明草稿，待独立复核。本篇与后两篇共同去掉[第 1121 篇](../1116-1122/1121-all-group-levels.md)两组定理在水平紧区间上的组权重下限。下文所有渐近量指沿任意满足设定的序列，不限制组内项数和秩。

## 1　设定

取两个非空组 $A,B$，组权重 $1-w,w$，各组内部正权重归一化后分别记作 $\pi_i,\omega_j$。令 $w\to0$，$0<\alpha_-\le\alpha\le\alpha_+<1$，记
$$
 G=2\bar\Phi,\quad g=2\phi,\quad \beta=\alpha w,\quad t=\alpha-\beta,
 \quad a=G^{-1}(\alpha),\quad c=G^{-1}(t),\quad b=G^{-1}(\beta).
$$
因而 $a,c$ 落在 $(0,\infty)$ 的固定紧区间，$c-a=O(\beta)$，$b\to\infty$。所有变量联合高斯且边际标准正态。拒绝事件 $F$ 为存在非空集合使其每个成员的双侧 p 值不超过 $\alpha$ 乘该集总权重。

两组内部最小绝对相关都趋于 1，单项组按 1 计。各组相对其首项调号，组内最小相关就趋于 1，见 [1114](../1108-1115/1114-all-levels-tight.md)。记调号后的变量为 $Z_i\ (i\in A),\ Y_j\ (j\in B)$。定义
$$
 M=\sum_{i\in A}\pi_i Z_i=\sigma X,\quad \operatorname{Var}(X)=1,\quad
 D_i=Z_i-M,\quad d_i=\operatorname{sd}(D_i),\quad
 D=1-\sigma^2=\sum_i\pi_i d_i^2 .
$$
有 $\max_i d_i\to0,\ \sigma\to1$。本篇另设 $|r_j|=|\operatorname{Corr}(X,Y_j)|\le h<1$，$h$ 固定。对 $B$ 令
$$
 s_{jk}=\sqrt{1-\operatorname{Corr}(Y_j,Y_k)^2},\quad
 W_j=\sum_k\omega_k s_{jk},\quad W=\sum_j\omega_j W_j .
$$
取 $l$ 使 $W_l\le W$。将 $Y_l=r_l X+\tau V$，其中 $\tau=\sqrt{1-r_l^2}$，$X,V$ 独立标准正态。再写
$$
     Y_j=r_j X+q_j V+H_j,\qquad D_i=m_iX+n_iV+K_i .
$$
全部残差与 $(X,V)$ 独立，可以相互相关。因 $\operatorname{sd}(Y_j-Y_l)\le\sqrt2 s_{jl}$，有
$$
 |r_j-r_l|,\ |q_j-\tau|,\ \operatorname{sd}H_j\le\sqrt2 s_{jl},
 \qquad |m_i|,\ |n_i|,\ \operatorname{sd}K_i\le d_i .
$$
特别地，最终 $q_j\ge q_*>0$ 一致成立。常数可依赖 $h,\alpha_-,\alpha_+$。$o(D)$ 等均指绝对值至多为趋零系数乘相应量，允许该量为零。

## 2　目标归约

写 $x=|X|$，$u=a/\sigma,\ v_*=c/\sigma$。令 $S$ 为 [1123](1123-strip-paths.md) 的同号事件，只使用 $B$ 及水平 $\beta$。定义
$$
 L=\sum_{j\in B}\omega_j\mathbf1_{\{|Y_j|\ge a\}},\quad
 U(x)=(G(\sigma x)-t)/\beta,\quad
 T=\sum_{i\in A}\pi_i |D_i|\mathbf1_{\{|D_i|\ge e\}},
$$
其中 $e>0$ 是充分小的固定常数。令
$$
       J=\{u\le x<v_*,\ \beta U(x)\le \beta L+C_0 T\}.
$$
本篇证明存在固定 $C_0$ 使
$$
 \boxed{\quad
 \Pr(F)\le G(v_*)+\Pr(S,x<u)+\Pr(J)
                    +o(D)+O(\beta W e^{-2b^2}) .
        \quad}                                                      \tag{1}
$$
重点是余项中不出现对 $w$ 的负幂。

先记一条尾积分估计。对标准差 $s\to0$ 的中心正态 $R$，任意固定 $C,z_0,L_0>0$，
$$
 \mathbb E\frac{\mathbf1_{\{C|R|\ge z\}}}{G(C|R|)}
                \le o(1) s^2 e^{-L_0z^2}\qquad (z\ge z_0).          \tag{2}
$$
系数可在 $s$ 不超过趋零上界时统一。事实上正标准差时，期望为
$(Cs)^{-1}\int_z^\infty\lambda(y)\exp(-((Cs)^{-2}-1)y^2/2)\,dy$，
其中 $\lambda=g/G$，用 $\lambda(y)\le(1+z_0^{-2})y$ 积分即可。零标准差的项直接为零。固定 $e,C$ 时还有
$\mathbb E[(Cs+|R|)\mathbf1_{\{Cs+|R|\ge e\}}]=o(s^2)$，由高斯尾界即得。

## 3　大组均值靠近门槛

只需考虑 $x<v_*$。取一个成功集，设其中两组各自的组内权重为 $p,m$，门槛为 $z=G^{-1}(tp+\beta m)\ge a$。若 $|M|\ge z-e$，由 [1093 式 (1)](../1093-1097/1093-group-means.md)，
$$
       |M|\ge z-2e(1-p)-4T .
$$
具体而言 $p\le1/2$ 时直接成立，否则按 $M$ 的符号对入选和未入选成员分别下界其残差，反号入选项满足 $|D_i|\ge z\ge e$，加权残差和为零即得。取 $e<\inf a$ 且 $2e g(0)\le\inf t$，这里略去有限个序列起点。由 $m\le L$，
$$
         G(\sigma x)\le tp+\beta m+g(0)(2e(1-p)+4T)
                       \le t+\beta L+4g(0)T.
$$
于是可取 $C_0=4g(0)$。若 $x\ge u$，此即 $J$。若 $x<u$，由紧区间上的密度下界有 $0\le u-x\le C T$。将 $D_i$ 投影到 $X$，在 $x<v_*$ 时以 $C d_i+|D_i-m_iX|$ 放大 $|D_i|$，同样替换 $T$ 定义中的指示函数。所得上界独立于 $X$ 且期望为 $o(D)$，由 (2) 后的估计得到。用 $x$ 的有界密度积分，代价为 $o(D)$。

## 4　大组均值远离门槛

现在 $|M|<z-e$。因为 $|M|\le c\le C$，每个入选的 $A$ 成员有 $|D_i|\ge\max(e,z-C)\ge\kappa z$，$\kappa>0$ 可固定。若 $tp\ge G(z)/2$，则
$$
       t\sum_i\pi_i\mathbf1_{\{|D_i|/\kappa\ge a\}}/G(|D_i|/\kappa)
                 \ge1/2 .
$$
由 (2) 及 Markov 不等式，代价 $o(D)$。以下 $G(z)<2\beta$，故 $z\ge b/2$。

先去掉 $S$ 已成立的样本，下一节处理。若 $|V|>C_1 b$，取 $C_1=4/q_*$。在 $x<v_*$ 时，每个满足 $|H_j|\le b$ 的 $B$ 成员沿 $V$ 符号达 $2b$，后者至少为 $G^{-1}(\beta/2)$。故 $S$ 不成立要求超过一半权重有 $|H_j|>b$。用 (2) 或普通正态尾界，$\sum_j\omega_j\operatorname{sd}(H_j)^2\le 2W$，故代价 $O(W e^{-4b^2})=O(\beta W e^{-2b^2})$。

在 $|V|\le C_1 b$ 时有 $|m_i X+n_i V|\le d_i(C+C_1 b)\le\kappa z/2$，于是每个入选的 $A$ 成员满足 $2|K_i|/\kappa\ge z$。同样，入选的 $B$ 成员若沿 $V$ 的符号反向达标，则 $|H_j|\ge z-|r_j X|\ge z/2$。$V=0$ 可任选符号。令
$$
 R=t\sum_i\pi_i\frac{\mathbf1_{\{2|K_i|/\kappa\ge b/2\}}}{G(2|K_i|/\kappa)}
    +\beta\sum_j\omega_j\frac{\mathbf1_{\{2|H_j|\ge b/2\}}}{G(2|H_j|)} .
$$
由 (2)，$\mathbb E R\le o(D)+O(\beta W e^{-2b^2})$。删去所有 $A$ 成员与上述反向 $B$ 成员，删去的质量占原成功集的比例至多为 $R$。当 $R\le1/2$，新门槛至多上升 $4R/b$，因为 $\lambda(y)\ge b/2$ 对 $y\ge z$ 成立，且 $-\log(1-R)\le2R$。

固定 $X$、全部残差和 $V$ 的符号，将 $|V|$ 增加 $4R/(q_* b)$，保留下来的 $B$ 成员都能沿指定符号达到新门槛。存在一个这样的同号集的事件沿 $|V|$ 单调。原来 $S$ 不成立，故原来的 $|V|$ 位于长度至多 $4R/(q_* b)$ 的一个区间内。$R$ 在此条件下固定，用有界密度及 $\Pr(R>1/2)\le2\mathbb E R$ 即得所需代价。整个移动只需同一条正向射线，无需假定双侧事件单调。

## 5　小组单独成功，但大组处于过渡区

还需计入 $S,\ x<v_*$。其中 $x<u$ 的部分已列在 (1)。在 $u\le x<v_*$ 且 $J$ 不成立时，$1-U(x)<1-L$。取 $S$ 的一个成功集，门槛记作 $z'\ge b$，质量为 $G(z')$。对其中任意 $j$ 与任意 $|Y_k|<a$ 的 $k$，由 $x$ 有界，
$$
    |(Y_j-r_j X)-(Y_k-r_k X)|\ge z'-a-2v_*\ge z'/2
$$
最终成立。令左侧两倍为 $B_{jk}$。于是
$$
     1-U(x)<1-L\le
             \beta\sum_{j,k}\omega_j\omega_k
                        \frac{\mathbf1_{\{B_{jk}\ge b\}}}{G(B_{jk})}.
$$
事实上对每个未达 $a$ 的 $k$，仅对该成功集中的 $j$ 求和即至少给出 $\omega_k$。右侧与 $x$ 独立，$B_{jk}$ 为标准差至多 $2\sqrt2s_{jk}$ 的正态绝对值。由 (2)，右侧期望为 $O(\beta W e^{-2b^2})$。在此区间，$|dx/dU|=\beta/(\sigma g(\sigma x))\le C\beta$，故相应概率更至多为 $O(\beta^2 W e^{-2b^2})$。第 3 至 5 节合并得 (1)。
