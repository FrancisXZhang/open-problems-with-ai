# 15　用高斯回归控制小水平下的相对误差

2026-12-13。以下是独立的证明草稿。它处理相关符号、全局依赖与重复投影，结果是**一阶控制**，没有给出所需的精确不等式。采用的关键量是把整个高斯向量沿射线缩到检验边界时的比例。本文不使用 01、04–10 的稀疏性或谱近似，也不依赖 12–14 的共同计分预算。

[Wei，定理 S2.2](https://arxiv.org/pdf/2611.40273v1#page=22) 讨论了还允许存在备择的更一般问题，对全局零假设给出 $(\log(m+1))^2=o(\log(1/\alpha))$ 时的一阶控制。本文只考虑全局零假设和双侧检验。对这一目标，以下推导将增长条件放宽至 $\log(m+1)=o(\log(1/\alpha))$，或在限制协方差秩时完全取消检验数量约束。相关思路与该文 S2.4 中的单坐标回归有关。未断言文献中没有等价结论，待独立复核。

## 1　有限参数结论

设 $Z_i=u_i^\top Y$，$Y\sim N_d(0,I)$，$u_i$ 均为单位向量，可取 $d=\operatorname{rank}\Sigma$。记 $G(x)=2\overline\Phi(x)$，$f(x)=2\phi(x)$，$z_p=G^{-1}(p)$，$a=z_\alpha$，$t=\alpha/m$。令 $S_d(v)=P(\|Y\|\ge v)$。以下只要求 $a\ge1$，以及任意 $0<\eta<1$。

令 $W_i=Y-u_i Z_i$，$L_i$ 为由 $W_i$ 决定的量
$$
L_i=\max_{j:\,|\rho_{ij}|<1}
\frac{|u_j^\top W_i|}{\sqrt{1-\rho_{ij}^2}},\qquad
\rho_{ij}=u_i^\top u_j .
$$
空集最大值取 0。写 $B=m^{-1}\sum_i E L_i^2$，$p=m^{-1}\sum_iP(L_i>\eta a)$。拟证
$$
\boxed{\displaystyle
\frac{F_\Sigma(\alpha)}{\alpha}\ \le\
1+\frac{2B}{(1-\eta^2)a^2}
+\min\left\{(1+\log m)p,\ \frac{S_d(a\sqrt{1+\eta^2})}{\alpha}\right\}.} \tag{1}
$$
其中可直接用
$$
B\le\min\{d-1,2\log m+2\},\qquad p\le \min\{1,mG(\eta a)\}. \tag{2}
$$
同秩一时 $L_i=0$，所以 (1) 给出精确控制。一般情形还可将 (1) 与概率上界 1 及 [12](12-ramps.md) 的上界取小。

## 2　拒绝时怎样分配份额

令 $X_{[k]}$ 为 $|Z_j|$ 从大到小的第 $k$ 项，$b_k=z_{kt}$，并定义
$$
T(Y)=\max_{1\le k\le m} X_{[k]}/b_k .
$$
原拒绝事件为 $T\ge1$。此时选一个取得最大值的 $k$（若有并列可取最大者），令 $b=b_k$，选择最大的 $k$ 项组成 $I$。实际上当 $T>0$ 且 $k<m$ 时第 $k$ 项与第 $k+1$ 项不能相等，因为 $b_{k+1}<b_k$。用 $G(b)=k\alpha/m$ 得到逐点恒等式
$$
\frac{{\bf1}_{\{T\ge1\}}}{\alpha}
=\frac1m \sum_i\frac{{\bf1}_{\{T\ge1,\ i\in I\}}}{G(b)}. \tag{3}
$$
这里选的是使标准化绝对值之比最大的排名，不必等于最大越线排名。对 $i\in I$ 有 $|Z_i|\ge Tb$，所以 $|Z_i|/T\ge b\ge a$。未拒绝时将各份额置零。

## 3　在一个坐标上积分

固定 $i$，先固定正交分量 $W_i$ 和 $Z_i$ 的符号，唯一尚未积分的变量是 $x=|Z_i|\in[0,\infty)$，其密度为 $f$，与上述条件独立。每个绝对值是
$$
|r_j x+v_j|,\qquad r_j=\operatorname{sign}(Z_i)\rho_{ij},\quad v_j=u_j^\top W_i,\quad
|v_j|\le L_i\sqrt{1-r_j^2}.
$$
在本节取 $M=L_i\le\eta a<a$。每个门槛 $b_k$ 均高于所有 $|v_j|$，所以在 $x\ge0$ 上，单项达到任一门槛的集合为空或一个向右的半直线。因此条件拒绝事件为 $[x_0,\infty)$，其中 $x_0>0$ 且有限（第 $i$ 项自身最终可过 $b_1$），$T(x_0)=1$。

$T$ 连续、分段仿射，只有有限多个分段。沿 $x\ge x_0$，在每个开段上选定一个实现 $T$ 的排名 $k$ 及其对应门槛处的坐标 $j$。通过把该坐标取合适的符号，可写
$$
T(x)=(r x+v)/b,\qquad 0<r\le1,\quad |v|\le M\sqrt{1-r^2},\qquad b=b_k.
$$
这里 $r>0$ 由 $b>|v|$ 及 $T\ge1$ 得出。可把全部排序点、变号点及仿射函数交点加入分段。完全相同的仿射段只需选一个代表。定义两个连续函数
$$
y(x)=x/T(x),\qquad H(x)=G(x)/G(y(x)).
$$
则 $0\le y\le x$，在可导处
$$
y'=\frac{v}{b T^2},\qquad
-H'(x)=\frac{f(x)}{G(y)}
\left(1-\frac{\mathcal R(y)}{\mathcal R(x)}\,y'\right),
\qquad \mathcal R=\phi/\overline\Phi . \tag{4}
$$
因 $\mathcal R$ 递增且 $y'\le M/b<1$，故 $-H'\ge0$。另有 $H(x_0)=1$，并且 $T(x)\ge x/b_1$ 保证 $y(x)\le b_1$，从而 $H(x)\to0$。连续性确保切换排名时没有漏计跳跃，于是
$$
\int_{x_0}^\infty -H'(x)\,dx=1. \tag{5}
$$

## 4　由夹角得到二次误差

在 $i\in I$ 的开段上，$y\ge b\ge a$。证明
$$
\frac{f(x)}{G(b)}
\le \frac{1+M^2/a^2}{1-M^2/a^2}\,[-H'(x)]. \tag{6}
$$
如果 $v\le0$，则 (4) 的括号至少为 1，且 $G(y)\le G(b)$，故成立。以下设 $v>0$。由 $b=ry+v/T$，
$$
1-\frac{\mathcal R(y)}{\mathcal R(x)}y'\ge 1-y'
\ge 1-\frac{v}{bT}=\frac{ry}{b}.
$$
令 $h=y^2-b^2\ge0$，$w=M^2/b^2<1$。几何限制 $0\le b-ry\le M\sqrt{1-r^2}$ 是关于 $r$ 的二次不等式，给出
$$
r\ge \frac{by-M\sqrt{h+M^2}}{y^2+M^2}
=\frac{b^2-M^2}{by+M\sqrt{h+M^2}}.
$$
因此
$$
\frac{b}{ry}\le \frac{1+M\sqrt{h+M^2}/(by)}{1-w}
\le \frac{1+w+h/(2b^2)}{1-w}.
$$
最后一步用了 $M\sqrt{h+M^2}\le M^2+h/2$ 和 $y\ge b$。又 $\mathcal R(u)\ge u$，从而 $G(y)/G(b)\le e^{-h/2}$。由 $b\ge1$，
$$
\frac{G(y)}{G(b)}\frac{b}{ry}
\le\frac{(1+w+h/(2b^2))e^{-h/2}}{1-w}
\le\frac{1+w}{1-w}\le\frac{1+M^2/a^2}{1-M^2/a^2}.
$$
结合 (4) 得 (6)。在 $i\notin I$ 的段上，(6) 左边按份额取零，右边仍非负。因此 (5) 给出
$$
\int_{x_0}^\infty\frac{f(x){\bf1}_{\{i\in I\}}}{G(b)}\,dx
\le 1+\frac{2M^2}{(1-\eta^2)a^2}. \tag{7}
$$
这里 $b$、$I$ 可随 $x$ 变化，不能直接把它们移到积分之外。若只用 $y'\le M/a$，会损失一个 $a$ 的量级。二次估计正是利用了当前坐标被选入时 $y$ 至少为 $b$。

## 5　剩余样本的两种界

先按 (3) 对 $L_i\le\eta a$ 的份额用 (7)，丢弃一个非正项后至多为 $1+2B/((1-\eta^2)a^2)$。对剩下的 $L_i>\eta a$，不再要求 $T$ 随 $x$ 单调。只要坐标被选入且拒绝，就有 $b\le x$，$G(b)\ge\max\{t,G(x)\}$。所以每项在任何给定正交分量和符号下，条件积分至多
$$
\int_a^\infty \frac{f(x)}{\max\{t,G(x)\}}\,dx=1+\log(\alpha/t)=1+\log m .
$$
另一种界来自 $L_i\le\|W_i\|$。只要有一个这样的剩余坐标被选入并拒绝，必有 $\|Y\|^2=x^2+\|W_i\|^2>(1+\eta^2)a^2$。逐点所有剩余份额相加不超过 (3) 的左侧，故也能用该半径的尾概率除以 $\alpha$ 控制。这给出了 (1)。

每个标准化的正交投影都是标准正态，故 $P(L_i>b)\le mG(b)\le m e^{-b^2/2}$。把 $P(L_i^2>v)$ 在 $v=2\log m$ 两侧分别用 1 与 $me^{-v/2}$ 积分，即得 $E L_i^2\le2\log m+2$。用 $\|W_i\|^2$ 的均值还可得上界 $d-1$。这证明了 (2)。

## 6　两个一致的一阶结论

记 $\ell=\log(1/\alpha)$。当 $\alpha\downarrow0$ 时，$a^2\sim2\ell$，直接用 $f(a)/(a+1/a)\le G(a)\le f(a)/a$ 即得。

**维数限制。** 若 $\log(m+1)=o(\ell)$，则对任意相关矩阵一致有
$$
F_\Sigma(\alpha)/\alpha\le 1+O(\log(m+1)/\ell).
$$
在 (1) 中取 $\eta=1/2$，则 $(1+\log m)p\le(1+\log m)m\exp(-a^2/8)$ 指数小。用 (2) 的第一种对数上界即可。更精确地，先固定任意 $\eta>0$ 再令它下降到零，得到
$$
\limsup_{\alpha\downarrow0}
\frac{a^2}{2\log m+2}\big(F_\Sigma(\alpha)/\alpha-1\big)\le2.
$$

**秩限制。** 若 $d=o(\ell)$，则不限制有限的 $m$ 多大，对所有这些模型一致有
$$
F_\Sigma(\alpha)/\alpha\le 1+O(d/\ell).
$$
事实上，取任意固定 $0<\eta<1$，令 $\lambda=(1+\eta^2/2)/(2(1+\eta^2))<1/2$。标准高斯平方的矩母函数及 Markov 不等式给出
$$
S_d(a\sqrt{1+\eta^2})\le(1-2\lambda)^{-d/2}\exp[-(1+\eta^2/2)a^2/2].
$$
除以 $\alpha$ 后对数至多 $-\eta^2a^2/4+O_\eta(d+\log a)$。尾项指数小。若 $d\ge2$，同样先固定 $\eta$ 再令它下降到零，则
$$
\limsup_{\alpha\downarrow0}
\frac{a^2}{d-1}\big(F_\Sigma(\alpha)/\alpha-1\big)\le 2 .
$$
$d=1$ 时有等号 $F_\Sigma=\alpha$。两个结果均指任意满足相应增长条件的参数序列。包含秩一的类中，取所有坐标相同就达到 $F_\Sigma=\alpha$，因此在相应的类上最坏情形比值收敛到 1。对于某个特定相关矩阵序列，结论只给上界，未断言该序列的比值趋于 1。

## 7　尚未利用的信息

在第 3 节 $M\le\eta a$ 的条件下，式 (5) 在未选入 $i$ 的开段上同样有正贡献。式 (7) 丢掉了这部分。另一方面，(6) 中 $v>0$ 时的损失在选入且 $y$ 非常接近 $b$ 时最敏感。精确控制需要比较这两种效应的积分，或换一种分配方式。第 5 节的两种处理在对数维数和秩同时很大时都不够。这些问题均未由当前论证解决。

## 8　截断积分的有限维改进

记 $c=\eta a$，$R=\sqrt{a^2+c^2}$，$C(w)=(a^2+w^2)/(a^2-w^2)$，用 $f_j$ 表示 $\chi_j$ 密度。按第 3 节过程，可对任意 $d\ge2$ 得到
$$
\frac{F_\Sigma(\alpha)}\alpha\le
\frac{S_d(R)}{\alpha}+
\int_0^c f_{d-1}(w) C(w)
\left(1-\frac{G(\sqrt{R^2-w^2})}{\alpha}\right)dw . \tag{8}
$$
证明时先把半径大于 $R$ 的所有样本用第一项盖住。对剩下的样本，按第 3 节固定 $W_i$，记 $w=\|W_i\|$。被选中的样本需要 $a\le x\le x_*=\sqrt{R^2-w^2}$，故 $w\le c$，并且可以用 $w$ 代替 $M$。若有样本被选中，取这些 $x$ 在 $[x_0,x_*]$ 中的上确界 $x'$。连续性给出 $y(x')\ge a$，从而 $H(x')\ge G(x_*)/\alpha$。所以 (6) 只积到 $x'$ 时，右侧至多为 $C(w)(1-G(x_*)/\alpha)$。若从未被选中，上界也显然成立。对 $w$ 积分即得 (8)。

[certify_ray.py](../checks/certify_ray.py) 对 (8) 用 8192 个小区间，每格准确包围 $\chi_{d-1}$ 质量，将单调递增的 $C$ 和单调递减的括号用两端分别包围。另有几个只依赖 $m$ 和 $\alpha$ 的 (1) 例子。[区间输出](../results/ray-checks.txt) 记录的是上界公式，不是模拟的误报率。对小秩和非极端水平还可使用 [16](16-angular.md) 的单独几何论证。
