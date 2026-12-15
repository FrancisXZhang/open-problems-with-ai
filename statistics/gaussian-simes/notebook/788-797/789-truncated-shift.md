# 789　只用平移量的单坐标尾界保证正号

2026-12-15。解析证明草稿，待独立复核。用 $\bar\Phi$ 表示标准正态上尾，$\phi_\tau(x)=\phi(x/\tau)/\tau$。$X_z$ 表示标准正态在给定其值不小于 $z$ 后的分布，$z\ge0$。用 $\preceq$ 表示逐阈值上尾概率不等式。

## 1　命题

给定 $q,h>0$，$0\le z\le\max(q,h)$，$\tau>0$。设 $V=\sum_i c_i B_i$ 为有限和，$V$ 关于零对称。只要求各 $|B_i|\preceq X_z$，不要求独立。记
$$
 A=\sum_i|c_i|,\qquad a=A/\tau,\qquad
 u=\max(q,h)/\tau,\quad v=\min(q,h)/\tau.
$$
若
$$
 \boxed{\qquad A\le1/2,\qquad a\le1/\sqrt3,\qquad} \tag{1}
$$
则有绝对常数 $c>0$ 使
$$
 \boxed{\quad
 \mathbb E[\phi_\tau(q-h-V)-\phi_\tau(q+h-V)]
 \ge c e^{-u^2/2}\,[\phi_\tau(q-h)-\phi_\tau(q+h)]>0 .
 \quad} \tag{2}
$$
这是两个指定参数的比较。随 $q,h$ 改变时，允许平移量的分布也改变，只要相应的尾界仍成立。

## 2　凸函数比较

$A=0$ 时结论直接成立。下设 $A>0$。置 $Y=|V|/\tau$，则对非负、不减、凸的 $f$，
$$
 \mathbb E f(Y)\le\mathbb E f(a X_z).
$$
由三角不等式，先将 $Y$ 放大到 $\sum_i (|c_i|/A)a|B_i|$，再用 Jensen 不等式和单坐标尾界。特别地，令 $\lambda(z)=\phi(z)/\bar\Phi(z)$。有
$$
 \mathbb E Y\le a\lambda(z),\qquad
 \mathbb E Y^2\le a^2(1+z\lambda(z)),\qquad
 \lambda(z)<(z+\sqrt{z^2+4})/2 . \tag{3}
$$
这些是截断正态的一阶、二阶矩及正方差的推论。并有 $1+z\lambda(z)\le2+z^2$，对 $z>0$ 用 $\sqrt{z^2+4}\le z+2/z$，零点直接代入。

由于 $V$ 对称，(2) 左端除以方括号就是 [788](788-shifted-kernel.md) 中的 $\mathbb E[D(Y)/D(0)]$。交换 $q,h$ 时 $q-h$ 变号，对称平均不变。以下只需控制这个期望。

## 3　两段估计

若 $u\le1$，由 $az\le Au$ 和 (1)、(3)，
$$
 \mathbb E Y^2\le 2a^2+A^2u^2\le 2/3+1/4=11/12 .
$$
用 788 式 (1)，期望至少为 $e^{-1/2}/12$。

若 $u\ge1$，写 $U=u/a$，则 $U^2\ge3u^2$，$z/U\le A\le1/2$，特别有
$$
 U^2-z^2\ge\tfrac34 U^2\ge2u^2,\qquad
 M:=\lambda(z)/U\le \tfrac14+\sqrt{19/48}<8/9 .
$$
第二式用 (3)，将 $z/U$ 和 $1/U^2$ 分别放宽到 $1/2$ 和 $1/3$。利用凸函数比较，配合 Mills 下界
$\bar\Phi(U)\ge U\phi(U)/(1+U^2)$，得到
$$
 \begin{aligned}
 \mathbb E (Y/u-1)_+&\le \mathbb E (X_z/U-1)_+\\
 &=\frac{\phi(U)-U\bar\Phi(U)}{U\bar\Phi(z)}\\
 &\le \frac{M}{1+U^2}\exp(-(U^2-z^2)/2)
 \le \tfrac14 M e^{-u^2} .
 \end{aligned}
$$
同时 $\mathbb E(1-Y/u)_+\ge1-M$。现在用 788 式 (2)，得到
$$
 \mathbb E[D(Y)/D(0)]
 \ge e^{-u^2/2}(1-M-M/8).
$$
故 (2) 可取 $c=\min(e^{-1/2}/12,1-\tfrac98(\tfrac14+\sqrt{19/48}))>0$。以上只用了尾部的一、二阶矩以及一个超出量的期望界，无需平移量的密度存在。
