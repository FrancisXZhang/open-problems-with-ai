# 305　把条件正态尾概率延长成凸函数，并精确归一化

2026-12-13。解析证明草稿。这里先证明一个一维比较，随后 [306](306-smoothed-maximal.md) 用它控制任意多个共同因素上的条件平均过线人数。[309](309-dense-rows.md) 中的结论还要处理实际过线人数的波动。

## 1　参数及目标

写 $\phi$ 为标准正态密度，$\phi_0=\phi(0)$，$G(s)=2\bar\Phi(s)$，$R(s)=2\phi(s)/G(s)$。下面 $s\ge a>0,\ h\ge h_0>1$。取 $0<b\le1/\sqrt2$，$\sigma=\sqrt{1-b^2}$。用相互独立的标准正态 $X,E$ 定义
$$
 F_s(x)=\frac{\Pr\{|b x+\sigma E|\ge s\}}{G(s)},\qquad
 f_s=F_s(0)=G(s/\sigma)/G(s).
$$
于是 $\mathbb E F_s(X)=1$。用以下两组参数之一。

* 具体范围取 $a=1,\ h_0=4,\ b=1/\sqrt2,\ \kappa=2/5,\ \epsilon=1/10$。
* 任意 $a>0,\ h_0>1$ 时，可取 $\kappa=\min(1/4,(h_0-1)/8),\ \epsilon=\kappa/2$，以及 $0<b^2\le\min(1/2,\kappa a/2,a^3/16)$。

我们要构造偶凸函数 $U_s\ge0$，均值 1。随 $s$ 增大，概率密度 $U_s(x)\phi(x)$ 在每个中心区间的质量不增。同时要用同一仿射式从 $F_s$ 的过线推出 $U_s$ 的过线。后一个要求是修正均值时保留的条件。

## 2　沿切线延长

对每个单侧尾概率，在自变量越过拐点后沿切线延长。具体令
$$
 L(v)=
 \begin{cases}
 \Phi(v),&v\le0,\\
 1/2+\phi_0 v,&v>0,
 \end{cases}
\quad
 C_s(x)=\frac{L((bx-s)/\sigma)+L((-bx-s)/\sigma)}{G(s)},\qquad
 D_s=\mathbb E C_s(X)-1 .
$$
$L$ 的导数不减，故 $C_s$ 偶凸，且 $C_s\ge F_s$。置
$$
 l_s=\frac{h-1}{h-1-\kappa f_s},\qquad
 U_s(x)=1+l_s(C_s(x)-1-D_s). \tag{1}
$$
显然 $l_s\ge1$ 且 $\mathbb E U_s(X)=1$。关键是对所有 $s\ge a$ 核对
$$
 0\le D_s\le(\kappa-\epsilon) f_s,\qquad
 -D'_s\le 0.7 A_s,\qquad
 A_s=-f'_s>0 . \tag{2}
$$
第二项只给出一侧界，不要求 $D_s$ 递减。

设 $u=s/b$。给定 $|X|\ge u$，超出量 $V=|X|-u$ 满足
$\Pr(V>v)\le e^{-uv}$，因为 $R(x)\ge x$。于是 $\mathbb E V\le1/u$，$\mathbb E V^2\le2/u^2$。记 $d(y)=\int_0^{y_+}(\phi_0-\phi(z))\,dz$，则
$$
 D_sG(s)=\mathbb E d((b|X|-s)/\sigma).
$$
用 $d(y)\le\phi_0 y_+$，$d'(y)\le\phi_0 y_+^2/2$，以及 $G(s/b)\le G(s/\sigma)$，有
$$
 D_s\le\frac{\phi_0 b^2}{\sigma s} f_s,\qquad
 -D'_s\le\frac{\phi_0 b^4}{\sigma^3 s^2}f_s . \tag{3}
$$
求导时 $1/G(s)$ 导数的贡献对第二个上界有利。对紧的 $s$ 区间，函数和一阶导数均受可积的常数乘 $1+|X|$ 控制。

Mills 不等式给出 $s<R(s)<s+1/s$，从而 $0<R'(s)=R(s)(R(s)-s)<R(s)/s$。故 $R(s)/s$ 递减，因而
$$
 (1/\sigma-1)R(s) f_s
 \le A_s=f_s\{R(s/\sigma)/\sigma-R(s)\}
 \le (1/\sigma^2-1)R(s)f_s\le R(s).
$$
结合 (3)，
$$
 \frac{-D'_s}{A_s}\le
 \frac{\phi_0 b^2(1+\sigma)}{\sigma^2s^3}. \tag{4}
$$
具体范围中，(3) 首项系数至多 $\phi_0/\sqrt2<0.3$，(4) 至多 $\phi_0(1+1/\sqrt2)<0.7$。一般范围中，首项系数至多 $b^2/a\le\kappa/2$，(4) 至多 $2b^2/a^3\le1/8$。得到 (2)。

## 3　中心值及导数的符号

因为 $C_s(0)=f_s$，有
$$
 U_s(0)=l_s\left(f_s-D_s-\frac{\kappa f_s}{h-1}\right)>0 .
$$
这里 $\kappa-\epsilon+\kappa/(h_0-1)<1$。偶凸性给出全域非负。记
$$
 k_s=-l'_s/l_s=\frac{\kappa A_s}{h-1-\kappa f_s}\le A_s/5<R(s).
$$
具体范围的系数至多 $2/13$，一般范围至多 $1/7$。由于 $0\le1+D_s-f_s\le1$，
$$
 \partial_s U_s(0)=l_s[-A_s-D'_s+k_s(1+D_s-f_s)]<0 . \tag{5}
$$

下面对 $x>0$ 研究 $\partial_s U_s(x)$ 作为 $x$ 的函数。其 $x$ 导数的符号等于 $\partial_s\log(\partial_x C_s(x))-k_s$ 的符号，因为
$$
 \partial_x C_s(x)=\frac{b}{\sigma G(s)}
 \left[\phi((s-bx)_+/\sigma)-\phi((s+bx)/\sigma)\right]>0.
$$
当 $0< bx\le s$，
$$
 \partial_s\log(\partial_x C_s(x))
 =R(s)-s/\sigma^2+\frac{bx}{\sigma^2}\coth(sbx/\sigma^2).
$$
此式随 $x$ 递增，因为 $z\coth z$ 在正半轴递增，可由 $\sinh(2z)>2z$ 看出。当 $bx\ge s$，
$$
 \partial_s\log(\partial_x C_s(x))
 =R(s)+\frac{s+bx}{\sigma^2}
 \frac{\phi((s+bx)/\sigma)}{\phi_0-\phi((s+bx)/\sigma)}>R(s).
$$
两式在 $bx=s$ 处相同。于是 $\partial_s U_s(x)$ 在 $x>0$ 上至多先减后增，由 (5) 从负值开始。又 $\mathbb E \partial_s U_s(X)=0$，所以它只从负到正变号一次。因此对每个 $z\ge0$，
$$
 \frac{d}{ds}\int_{-z}^z U_s(x)\phi(x)\,dx\le0 . \tag{6}
$$
若 $z$ 在变号点之前，直接积分非正部分，若在其后，改用总积分为零。由层集积分，(6) 对任一有界非负、偶且在正半轴不增的乘子也成立。

## 4　过线余量

用 $\mathcal A$ 表示任意对自变量 $x$ 取平均的概率算子，可以是条件期望和有限加权平均的复合。由 (1)、(2) 得
$$
 \mathcal A F_s\ge h-\epsilon f_s/2
 \quad\Longrightarrow\quad
 \mathcal A U_s\ge h+l_s(\kappa f_s-D_s-\epsilon f_s/2)
 \ge h+\epsilon f_s/2. \tag{7}
$$
各项必须使用相同的 $b,h,s$。下一篇用额外的独立正态把不同长度的载荷改写为同一 $b$ 的平均。

## 5　等方差时的另一种核验

$b=\sigma=1/\sqrt2$ 时，置 $q=\sqrt2s$。有精确公式
$$
 D_sG(s)=\phi_0(2\phi(q)-qG(q))-\tfrac14 G(s)^2. \tag{8}
$$
确实 $\mathbb E(|X|-q)_+=2\phi(q)-qG(q)$，而被减项为
$$
 I(q)=\int_0^\infty\phi(u)G(q+u)\,du .
$$
求导并配方得 $I'(q)=-2\int_0^\infty\phi(u)\phi(q+u)\,du=-e^{-q^2/4}G(q/\sqrt2)/(2\sqrt\pi)$，与 $G(q/\sqrt2)^2/4$ 的导数相同，二者在无穷处趋零。由 (8) 得
$$
 D'_s=-\sqrt2\,\phi_0 f_s+\phi(s)+R(s)D_s.
$$
[区间检查](../checks/audit_tangent.py)在 $1\le s\le6$ 的 81 个点用 (8) 核对 (2)、(3) 及若干局部导数符号。取 $h=4,20,100$，每条曲线按 $x/q\in[0,3]$ 取 97 点。取样仅供交叉检查，[输出](../results/tangent-checks.txt)不代替上面关于全部 $x,s$ 的分析。
