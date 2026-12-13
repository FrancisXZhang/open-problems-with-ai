# 105　只有一对相关时，接近水平 1 仍有足够的正余量

2026-12-13。证明草稿。对应 [103](103-symmetric-hermite.md) 第 4 节的二元支撑总贡献。这里精确计算独立外部变量的两个最大成功集质量，避开常数随水平接近 1 而损失的估计。

## 1　结论

$m\ge16,\ 1/2\le\alpha<1,\ t=\alpha/m,\ \delta=1-\alpha,\ s=\min(m,\delta^{-2})$。$m$ 个等权标准高斯统计量中只有一对相关，相关系数为 $\rho$，$|\rho|\le1/10$。则存在绝对常数 $c>0$，
$$
\boxed{\quad \alpha-F_\rho \ge c\,\rho^2\,\delta\,s/m^2 .\quad}\tag{1}
$$
同时给出 [102](102-shared-sums.md) 式 (2) 在等权且不复制时更具体的计算方式。

## 2　两个门槛质量的精确分布

用 $m-2$ 个独立外部 p 值，定义
$$
Q_x=x+\max\{t|S|:p_i\le x+t|S|\ \forall i\in S\},\qquad U=Q_t,\quad W=Q_{2t}.
$$
允许空集。对 $2\le l\le m$，
$$
P(W=lt)=
\binom{m-2}{l-2}(lt)^{l-2}(1-lt)^{m-l}\frac{\delta}{1-lt}.\tag{2}
$$
确实，恰有 $l-2$ 个外部 p 值不超过 $lt$，其余 $m-l$ 个在 $(lt,1]$ 内相对左端按顺序均要大于 $jt$（$j=1,\ldots,m-l$）。由 [104 第 2 节](104-ballot-projection.md) 圆周比例，后一个条件概率为 $1-(m-l)t/(1-lt)$。$l=m$ 时此比率为 1。

给定上述事件，前 $l-2$ 个点在 $[0,lt]$ 内仍分别独立均匀（先固定其标签）。剩余点不能影响 $U$，因为 $U+t\le W$。因此对 $1\le a\le l-1$，
$$
P(U=at\mid W=lt)
=\binom{l-2}{a-1}(a/l)^{a-1}(1-a/l)^{l-1-a}\frac1{l-a}.\tag{3}
$$
这里在 $[0,lt]$ 的内部要求恰有 $a-1$ 个点不超过 $at$，其余 $l-1-a$ 个相对 $at$ 的顺序距离大于各自 $jt$，由相同圆周比例得末因子。所有公式均包括空余点集。

## 3　只需一段可比的质量

取 $L=\max(2,\lfloor s/4\rfloor)$。对 $2\le l\le L$，$l/m\le1/2,\ l\delta^2\le1$。有
$$
P(W=lt)\ge c\,\delta\, l^{-1/2},\qquad
P(l/3\le U/t\le 2l/3\mid W=lt)\ge c\,l^{-1/2}.\tag{4}
$$
第一式，把 (2) 的二项概率换为 $\operatorname{Bin}(m,lt)$ 在 $l$ 处的概率乘
$l(l-1)/[m(m-1)(lt)^2]\ge1/2$。令 $p=l/m$，由 Stirling 上下界，该概率至少为
$$
c\,l^{-1/2}\exp[-m D(p\|\alpha p)],
\qquad D(p\|q)=p\log(p/q)+(1-p)\log((1-p)/(1-q)).
$$
也可先在 $q=p$ 用阶乘上下界，再取概率比。由 $\log x\le x-1$，
$mD(p\|\alpha p)\le m(p-\alpha p)^2/[\alpha p(1-\alpha p)]\le4 l\delta^2$。这证明第一式。第二式，(3) 的二项概率是 $\operatorname{Bin}(l,a/l)$ 在 $a$ 处的概率乘 $l/(l-1)$。在中间三分之一区域用同一阶乘界，单个 $a$ 加上末因子至少有 $c l^{-3/2}$，合计至少 $cl^{-1/2}$。小整数 $l$ 也有至少 $l/6$ 个可取的整数 $a$。

## 4　有向边界的密度差

可翻号令 $0\le\rho\le1/10$，写 $\sigma=\sqrt{1-\rho^2},\ \phi_\sigma(v)=\phi(v/\sigma)/\sigma,\ G(x)=2\bar\Phi(x)$。由 [79 式 (1)](../051-100/79-boundary-shares.md)，外部独立且两个顺序相同，
$$
\alpha-F_\rho=2t\rho\,E\int_0^\infty
 J(x)[\phi_\sigma(z-\rho x)-\phi_\sigma(z+\rho x)]dx,\tag{5}
$$
这里 $u=U,\ w=W,\ z=G^{-1}(w),\ J(x)=\min(1,G(x)/u)-\min(1,G(x)/w)$。被积函数处处非负。

在 (4) 的各档中有 $w\le1/2,\ z\ge1/2$。只取 $w/8\le G(x)\le w/4$，则 $J(x)\ge1/16$，$z\le x\le6z$。后一个界由 $G(6z)/G(z)\le e^{-35z^2/2}<1/8$，将正态尾积分向右平移 $5z$ 即得。此时 $0\le z-\rho x\le(1-\rho)z\le\sigma z$，所以
$$
\phi_\sigma(z-\rho x)-\phi_\sigma(z+\rho x)
=\phi_\sigma(z-\rho x)(1-e^{-2\rho xz/\sigma^2})
\ge c\rho\phi(z).
$$
所取区间长至少 $w/(16\phi(z))$，故 (5) 内的积分至少 $c\rho w$。由 (4) 每个 $l$ 贡献至少 $c t\rho^2 (lt)\delta/l$。加总时 $L-1\ge c s$，又 $t\ge1/(2m)$，即得 (1)。
