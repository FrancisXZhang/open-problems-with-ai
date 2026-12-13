# 61　一个与维数无关的高斯条件概率比较

2026-12-13。独立证明草稿。这里使用了新的局部论证，不依赖任何较低维的 Simes 猜想。证明待独立检查，未判断是否有已知等价结果。

## 1　结论和在多重检验中的用法

令 $X_1,\ldots,X_n,W$ 为独立标准正态，$n$ 为任意正整数。写
$$
Y=\sum_i r_i X_i+\sigma W,\quad
R^2=\sum_i r_i^2\le10^{-4},\quad \sigma^2=1-R^2.
$$
称可测集合 $D\subseteq\mathbb R^n$ 向下封闭，若 $x\in D$ 且 $|x'_i|\le|x_i|$ 对每个 $i$ 成立，就有 $x'\in D$。

**命题。** 对所有这类 $D$ 及 $|b|\le7/10$，在高斯回归意义下有
$$
P(X\in D\mid Y=b)\ \ge\ P(X\in D). \tag{1}
$$
如果某个 $r_j\ne0$，且对正概率的一组其他坐标，$D$ 在第 $j$ 坐标上的截面概率在 0 与 1 之间，则严格。没有凸性、边界光滑性和最小宽度的要求。

**Simes 推论。** 给 $Y$ 质量 $s$，给各 $X_i$ 正质量 $t_i$。令 $\alpha=s+\sum_i t_i<1$，$G(a)=2\bar\Phi(a)$，$z_s=G^{-1}(s)$。若
$$
s\ge G(7/10),\qquad \sum_i r_i^2\le10^{-4},
$$
则加权双侧 Simes 拒绝概率至多 $\alpha$。有任意非零 $r_i$ 时严格。特别地 $s\ge1/2$ 足够。这里 $s$ 是**显著性水平乘以该方向的权重**，不能仅凭它占检验总数的一半就使用这个结论。允许 $n$ 任意大和其余权重任意不等，模型结构是去掉 $Y$ 后全部独立。

证明推论。给定 $Y=b$，接受关于 $X$ 是向下封闭事件 $D_b$，因为减小任何绝对值只会增大相应 p 值，不能产生新的成功子集。若 $|b|\ge z_s$，单项 $Y$ 必过线，故 $D_b$ 为空。其余 $b$ 满足 (1)，对 $b$ 积分得到接受概率至少为将 $Y$ 换为与 $X$ 独立的标准正态时的接受概率。后者为 $1-\alpha$，可由 [39 式 (1)](../001-050/39-independent.md) 逐个插入独立项得到。严格性取 $|b|<z_\alpha$，再令除了 $j$ 外的原项 p 值都超过 $\alpha$，此时接受恰要求 $p_j>t_j$。最后 $1-G(7/10)\ge\sqrt{2/\pi}(7/10-(7/10)^3/6)>1/2$，用 $e^{-u}\ge1-u$。

## 2　按符号平均的密度

$R=0$ 平凡。固定 $0<R^2\le10^{-4}$ 和 $|b|\le7/10$。定义
$$
H(l)=e^{-l^2/(2\sigma^2)}\cosh(bl/\sigma^2),
\quad v_i=r_i^2 x_i^2,\quad q=\sum_i v_i,\qquad
f(v)=E_\epsilon H\left(\sum_i \epsilon_i\sqrt{v_i}\right),
$$
其中 $\epsilon_i$ 独立等概率取 $\pm1$。给定 $X=x$，$Y$ 在 $b$ 的密度为 $\phi_\sigma(b-\sum_i r_i x_i)$，$\phi_\sigma$ 为中心正态密度。因 $D$ 不依赖各符号，该密度对各符号平均后即为 $\phi_\sigma(b) f(v)$。因此 (1) 等价于
$$
E[\mathbf1_D(X) f(v(X))]\ge P(X\in D)\,E f(v(X)). \tag{2}
$$
函数 $f$ 在全部区域未必逐坐标单调。我们构造一个同均值的逐坐标递减函数 $g$，使左端换成 $g$ 后只会变小。

先记三个初等估计，
$$
\begin{aligned}
&1-q\le f(v)\le 1-\frac{q}{4+3q},\qquad f(v)>0, \tag{3}\\
&|\partial_i f(v)|\le1,\tag{4}\\
&\partial_i f(v)\le-1/8\quad(q\le1/10).\tag{5}
\end{aligned}
$$
偏导均对 $v_i$。在 $v_i=0$ 时取右导数。以下证明这些估计。

由 $\log\cosh u\le u^2/2$ 以及 $1/\sigma^2-b^2/\sigma^4\ge1/2$，
$$
1-l^2\le e^{-l^2/(2\sigma^2)}\le H(l)\le e^{-l^2/4}.
$$
置 $L=\sum_i\epsilon_i\sqrt{v_i}$，则 $EL^2=q,\ EL^4=3q^2-2\sum_i v_i^2\le3q^2$。因此
$$
1-f(v)\ge E\frac{L^2}{4+L^2}\ge
\frac{(EL^2)^2}{4EL^2+EL^4}\ge\frac q{4+3q}
$$
对 $q>0$ 由 Cauchy 不等式成立，$q=0$ 直接代入。

令 $Z$ 为标准正态。用 $E\cos(uZ)=e^{-u^2/2}$ 得
$$
H(l)=e^{b^2/(2\sigma^2)} E[\cos(bZ/\sigma)\cos(lZ/\sigma)] .
$$
所以 $|H''|\le e^{b^2/(2\sigma^2)}/\sigma^2\le2$，
$|H^{(4)}|\le3e^{b^2/(2\sigma^2)}/\sigma^4\le5$。这里可用 $e^{1/4}\le4/3$。又 $H''(0)\le-1/2$ 且 $H'''(0)=0$，故 $H''(l)\le-1/2+(5/2)l^2$。将第 $i$ 个符号单独平均，微分后用均匀变量 $U$ 在 $[-1,1]$ 积分，得到
$$
\partial_i f(v)=\tfrac12 E\left[H''\left(
\sum_{j\ne i}\epsilon_j\sqrt{v_j}+U\sqrt{v_i}\right)\right].
$$
括号内自变量的二阶矩不超过 $q$，故得 (4)、(5)。

## 3　先抬高远处的函数值

定义
$$
h(q)=1-\frac1{64}-\frac{q}{64(1+q)},\qquad
M(v)=\max(f(v),h(q)),\qquad E_0(v)=(h(q)-f(v))_+.
$$
于是 $M=f+E_0$。若 $q\le1/64$，则 $E_0=0$，由 (3) 的下界得到。若 $q\ge1/10$，则 $M=h(q)$。确实
$$
\frac q{4+3q}\ge\frac{1+2q}{64(1+q)}
\quad\Longleftrightarrow\quad 58q^2+53q-4\ge0,
$$
它在 $q\ge1/10$ 上成立。由 (5) 和 $h'(q)$ 的表达式，在每条坐标线上 $M$ 和 $E_0$ 局部绝对连续，并且几乎处处
$$
\partial_i M(v)\le-\frac1{64(1+q)^2},\qquad
|\partial_i E_0(v)|\le2,\qquad 0\le E_0(v)\le1 .\tag{6}
$$

## 4　把增加的量沿各坐标移回内侧

取 $w_i=r_i^2/R^2$，所以 $\sum_i w_i=1$。设 $A$ 是对角线为 $e^{-w_i/2}$ 的对角阵。取
$$
v_i^+=e^{w_i}v_i,\qquad
K(v)=\exp\left(\frac12-\frac1{2R^2}
\sum_i \frac{e^{w_i}-1}{w_i}v_i\right),\qquad
g(v)=M(v)-K(v)E_0(v^+).
$$
$w_i=0$ 时分式按 1 解释，实际 $v_i=0$。设 $d\gamma$ 是 $n$ 维标准高斯概率。通过变量代换 $x=A y$，
$$
\int_D K(v(x)) E_0(v(x)^+)\,d\gamma(x)
=\int \mathbf1_D(A y) E_0(v(y))\,d\gamma(y).
$$
这里 $|\det A^{-1}|=e^{1/2}$，这正是让 $\sum w_i=1$ 的原因。取全空间得 $Eg=Ef$。一般的 $D$ 向下封闭，$\mathbf1_D(Ay)\ge\mathbf1_D(y)$，故
$$
E[\mathbf1_D g]\le E[\mathbf1_D f]. \tag{7}
$$

证明减掉这一项后 $g$ 仍严格逐坐标递减。$1\le(e^{w_i}-1)/w_i\le2$，$e^{w_i}<3$。若 $q<1/192$，则 $\sum_i v_i^+<1/64$，减项恒零。否则 (6) 给出
$$
|\partial_i(K(v) E_0(v^+))|
\le 2e^{-q/(2R^2)}(1/R^2+6)
<\frac1{64(1+q)^2}. \tag{8}
$$
最后一步令 $z=1/R^2\ge10000$。函数 $(1+q)^2(z+6)e^{-qz/2}$ 对 $q\ge1/192$、$z\ge10000$ 均按各自变量严格递减，这由对数求导即得。在左下角 $qz/2=10000/384>26$，用 $e^{26}>2^{26}$ 足够。由 (6)、(8)，沿任一坐标积分即得 $g$ 严格递减。

## 5　结束比较

因 $|X_i|$ 相互独立，而 $g(v(X))$ 和 $\mathbf1_D(X)$ 都逐绝对值不增，二者协方差非负。一维情形取两个独立副本，将两个函数的差相乘再取期望即得，多维可逐个变量条件化并归纳。若第 1 节的严格性条件成立，则先给定 $j$ 之外的变量，正概率的一组条件下该一维协方差严格为正，因为 $r_j\ne0$ 且 $g$ 严格递减。条件均值之间的协方差依然非负。最后由 (7) 及 $Eg=Ef$ 得到 (2)。

**适用范围。** (1) 只比较给定 $Y=b$ 时和不作条件化时，且要求 $|b|$ 足够小。没有得到两个任意 $b$ 值间的单调性，也不允许给其余独立项另加任意相关。本结论不能直接处理总水平 5% 的检验。
