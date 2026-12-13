# 207　最少项反例中一对检验的权重与相关必须满足的关系

2026-12-13。证明草稿，未独立核查。与 [208](208-small-correlation.md)、[209](209-triple-charge.md)、[210](210-polynomial-range.md) 合读。这里先把重复方向和接近重合的方向排除，再把每一对相关限制在由其两项权重决定的范围里。

## 1　参数与结论

固定 $0<\gamma<2/5$。假设存在 $\alpha\downarrow0$ 的一列严格反例，均满足
$$
w_i\ge\alpha^\gamma,\qquad \sum_i w_i=1 .
$$
在每个水平取满足权重条件的严格反例中项数 $n$ 最小的一个。维数和权重皆可变。写
$$
a=G^{-1}(\alpha),\quad b(t)=G^{-1}(\alpha t),\quad
r_{ij}=|\rho_{ij}|,\quad \sigma_{ij}=\sqrt{1-r_{ij}^2},\quad
\lambda(r)=(1-r)/(1+r).
$$
$G=2\bar\Phi,\ g=2\phi,\ R=g/G$。由 $z\le R(z)\le z+1/z$，
$$
n\le\alpha^{-\gamma},\quad
\log(1/\alpha)=a^2/2+O(\log a),\quad
a\le b(w_i)\le(\sqrt{1+\gamma}+o(1))a<1.2a .
$$
下文 $K,k$ 分别表示可改变的正上界常数与正下界常数。设一对不同项的权重为 $u\ge v$，写 $u=\alpha^p,\ v=\alpha^q$，所以 $0\le p\le q\le\gamma$。要证在全部这些对上一致成立
$$
\boxed{\quad q+(1+p)\lambda(r_{ij})\ge1-o(1),
\qquad r_{ij}\le\gamma+o(1).\quad} \tag{1}
$$
第二个结论由第一个和 $p,q\le\gamma$ 即得。这里没有预先假定两项权重相近。

## 2　先得到分离程度的下界

完全重合或反号的方向可以合并，并保持权重下界。秩 1 时只有一个不同的双侧 p 值，不能严格违反。因此可设秩 $d\ge2$，各方向均不同。对任意一对，令 $w$ 为两项权重之和，$D=\sqrt{d-1}$。若夹角不超过
$$
\beta=\min\left\{
\frac{w}{100(D+1)b(w)},\
\frac{a}{100d(D+1)}
\right\}, \tag{2}
$$
则可以按两项的相对权重随机保留其中一个作代表，合并后拒绝概率的平均至少为原值。这里将 [36 第 2 节](../001-050/36-polynomial.md) 中约束角度的两个条件分开使用。

为核对 (2)，固定高斯样本的单位方向，$K(t,s)=P(\chi_d\ge b(t)\sec s)$，约定 $K(0,s)=K(t,\pi/2)=0$。给定方向后，任意子集的成功条件均为同一半径的下界，条件拒绝概率等于这些 $K$ 的最大值。设取得最大值的集合只选了两项之一，该项占二者总重的比例为 $p_0$，集合其余质量为 $u_0$，$W=u_0+w$，$s$ 为所选各直线与当前方向无向夹角的最大值。原值为 $K(u_0+p_0w,s)$。若最大集合包含二者或都不包含，合并直接保留原下界。

令 $f(t)=K(t,s)$，只需考虑 $s<\pi/2$。有
$$
f'(t)=\alpha f_d(b(t)\sec s)\sec s/g(b(t)),\quad
\operatorname{sign} f''(t)=\operatorname{sign}(b(t)^2\tan^2 s-d+1),
$$
其中 $f_d$ 为 $\chi_d$ 密度。$f''$ 至多从正转负一次，故割线斜率 $(f(W)-f(t))/(W-t)$ 在 $[u_0,W]$ 的最小值取于端点，右端用极限。确实导数符号由 $f(W)-f(t)-(W-t)f'(t)$ 决定，后者导数为 $-(W-t)f''(t)$，右端值为零。因此
$$
f(u_0+p_0w)\le p_0 f(W)+(1-p_0)\max\{f(u_0), f(W)-wf'(W)\}.
$$
若 $s\ge\arctan(D/b(W))$，整个区间上凸，直接用两端连线。否则写 $b=b(W)$，有 $\tan s\le D/b$。由 $b\beta\le1/100$ 和 $\beta D/b\le1/100$，得 $s+\beta<\pi/2,\ \tan(s+\beta)\le2(D+1)/b$。于是
$$
l=\log(\sec(s+\beta)/\sec s)\le2(D+1)\beta/b,\quad
dl\le1/10,\qquad 16(D+1)b\beta\le w .
$$
从 $y=b\sec s$ 积分到 $y e^l$，$f_d(t)/f_d(y)\le e^{(d-1)l}$。因此
$$
\frac{K(W,s)-K(W,s+\beta)}{f'(W)}
\le e^{(d-1)l}(e^l-1)b W R(b)
\le16(D+1)b\beta\le w .
$$
若保留原集合内的代表，至少有 $f(W)$。若保留另一名，至少可在 $f(u_0)$ 和 $K(W,s+\beta)$ 中取大。平均并积分得到所述合并结论。

最少项假设排除这种合并。用 $d\le n\le\alpha^{-\gamma}$、$b(w)\le1.2a$ 及 $w\ge2\alpha^\gamma$，从 (2) 得到
$$
\sigma_{ij}\ge k\,a^{-1}\alpha^{3\gamma/2}. \tag{3}
$$

## 3　局部规则和单个伙伴的贡献

固定 $i$，使用 [176](../142-181/176-band.md) 的记号，取 $c=(2a)^{-2}$，局部规则只使用 $r_j=r_{ij}\ge c$ 的正向达标项。给定残差后，此处改用 $X$ 表示局部规则首次选中 $i$ 的位置，$b$ 表示其中位数，$P_0=G(b)/\alpha$。使用 $Q(X),\Delta,D_i=\mathbb E\Delta,C_i$ 如该篇。因 $X\le b(w_i)<2a$，可由 176 式 (4)、(5) 在 $U=2a$ 处估计，也可用 [205 式 (1)](205-common-end.md)，得到 $\mathbb E C_i\le K\alpha a^4$。由严格违反及 176 式 (1)、(2)，
$$
\sum_i w_i D_i\le K\alpha a^4,\qquad
D_i\le K\alpha^{1-\gamma}a^4,\qquad
\mathbb E|X-b|\le K D_i/c . \tag{4}
$$

令 $j\ne i,\ r_j\ge c,\ \sigma=\sigma_{ij}$。将证明
$$
D_i\ge k a^{-K}\exp[-\lambda(r_j)b^2/2]\min\{\sigma,w_j/P_0\}. \tag{5}
$$
取 $h=c\sigma/(100b)$，考虑 $V_j$ 在 $[(1-r_j)b-4h,(1-r_j)b-3h)$ 内的事件。标准化后的区间宽为 $c/(100b)$，故概率至少为 $k(c/b)e^{-\lambda(r_j)b^2/2}$。若其中至少一半概率满足 $|X-b|>h$，则直接用 (4) 的中位数界，所得下界含一个 $\sigma$ 因子。

否则至少一半概率上有 $|X-b|\le h$，于是 $P_X=G(X)/\alpha\le2P_0$，且
$X-5h\le Y_j(X)<X-2h$。若 $j$ 在局部成功集合中，则 $Q(X)\ge G(X-2h)/\alpha$，由 176 式 (1) 得 $\Delta\ge k b h$。若不在其中，将位置提高到 $y=X+1/(20b)$，有 $Y_j(y)\ge X$，原有成员仍然成功，故 $Q(y)\ge P_X+w_j$。因 $G(y)/G(X)\ge k$，同一公式给出 $\Delta\ge k\min(1,w_j/P_0)$。综合即得 (5)。先在带内区分中位数偏离和实际节省两种情况，避免再乘一次 $\sigma$。

若 $\sigma\le1/a$，则 $r_j\ge c$ 且 $\lambda(r_j)b^2\le 2$。同时 $P_0\le1$，由 (3)、(5) 可得 $D_i\ge k a^{-K}\alpha^{3\gamma/2}$，与 (4) 矛盾，因为 $3\gamma/2<1-\gamma$。因此以下所有不同项均有 $\sigma_{ij}>1/a$。

## 4　中位数对应的质量至多为自身质量的两倍

由 (4) 知 $|X-b|\le a^{-4}$ 且 $\Delta\le1/10$ 的事件概率一致趋于 1。其上
$$
0.9P_0\le P_X\le Q(X)\le P_X/(1-\Delta)\le1.3P_0.
$$
于是所有局部成功成员 $j\ne i$ 都满足
$$
Y_j(X)\ge G^{-1}(\alpha Q(X))\ge b-1/a,\qquad
V_j\ge(1-r_j)b-2/a .
$$
第一条用 $R(t)\ge a$ 对 $a\le t\le b$ 积分。若 $P_0>2w_i$，这类伙伴在事件上的质量至少为 $0.4P_0$。另一方面，对每个 $j$，
$$
P(V_j\ge(1-r_j)b-2/a)\le K e^{-\lambda(r_j)b^2/2}.
$$
确实标准化后门槛是 $v-h'$，$v=b\sqrt{\lambda(r_j)},\ h'=2/(a\sigma_{ij})$，故 $vh'\le 2b/a$，并且 $(v-h')_+^2\ge v^2-2vh'$。由期望及 176 式 (3) 得
$$
k P_0\le \sum_{j\ne i:r_j\ge c} w_j e^{-\lambda(r_j)b^2/2}
\le K a^K D_i .
$$
最后一步用 $\sigma_{ij}>1/a$。但 $P_0\ge w_i\ge\alpha^\gamma$ 与 (4) 矛盾，因为 $\gamma<1/2$。于是每一行都有 $w_i\le P_0\le2w_i$。

## 5　代回单个伙伴的下界

取权重 $u$ 较大的那一项为 $i$，其伙伴权重为 $v$。若 $r\ge c$，则 $e^{-\lambda(r)b^2/2}\ge(\alpha u)^{\lambda(r)}$，由 $G(b)\ge\alpha u$ 可知。又 $\min\{\sigma,v/P_0\}\ge v/(2au)$。因此
$$
k a^{-K}v(\alpha u)^{\lambda(r)}
\le w_i D_i\le K\alpha a^4.
$$
取对数得到 (1)，误差为 $O(\log a/\log(1/\alpha))$。若 $r<c$，则 $\lambda(r)\ge1-2c$，同样满足 (1)。这里没有假定不同下标的中位数或局部规则同时在同一样本上成功。
