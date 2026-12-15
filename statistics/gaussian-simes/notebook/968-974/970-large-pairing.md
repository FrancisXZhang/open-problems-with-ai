# 970　最大边的两个方向共用一个尾概率比例

2026-12-15。解析证明草稿，待独立复核。使用 [968](968-large-density.md)、[969](969-large-loss.md) 的设置，仍排除 [971](971-large-positive.md) 的第一类全正模型。只在 $E_0$ 上估计正贡献。写 $1/2\le r\le h\le R\le0.995$，$\sigma=\sqrt{1-h^2}$。

## 1　配对

把最大边调成正号，将第三项与两端的相关调成 $s=k,\ b=\pm j$，其中 $h\ge k\ge j\ge0$ 为三条边的绝对值。乘积非正时取 $b=-j$，有弱边的全正模型取 $b=j<hk$。条件均值系数为
$$
       c=\frac{k-hb}{1-h^2}\ge0,\qquad
       e=\frac{b-hk}{1-h^2}\le0,\qquad
       0\le\gamma=c+e=\frac{k+b}{1+h}\le k.
$$
最后一步用 $b\le hk$。给定最大边两端的值，第三项的条件方差 $\tau^2=1-k^2-\sigma^2 e^2$，故 $|e|\le1/\sigma$。

取 $l=z$ 的有向边，使第三项的条件均值为 $c x_z(p)+e z$。取 $l=y$ 时交换两个端点，使条件均值为 $e x_y(p)+c y$。记
$$
             \mu_z=\gamma z+c\delta_z,\qquad
             \mu_y=\gamma y+e\delta_y.
$$
若 $p\le2/3$，则 $x_z(p)\ge y$，所以 $\delta_z\ge y-z$。又 $\delta_z\ge\delta_y$ 且 $c\ge|e|$。于是
$$
 \mu_z\ge\gamma y\ge\mu_y,\qquad
 \mu_z\ge |e|\delta_y\ge-\mu_y .
$$
两个条件方差相同。正态变量落在对称区间外的概率随均值绝对值增加，因此 [969 第 3 节](969-large-loss.md) 中这两个方向的概率满足
$$
                     \boxed{\quad T_z+C_y\ge1.\quad} \tag{1}
$$
这里不需要控制 $\tau$ 的下界。

下文将保留的增益取期望后除以 $t\mathcal B$，称其下界为 $G_*$。记 $\Psi=\Psi_{r,R}$，由 [968 式 (1)、(2)](968-large-density.md)，$E(h)\ge E(r)$ 且 $U(r)>5/4$。用 (1) 及 $\Pr(E_0)\ge0.675$，得到可用的下界
$$
 G_*=0.675 E(r)\int_0^{2/3}
            \min\{\tfrac54 w_y(p),w_z(p)\}\Psi(p)\,dp . \tag{2}
$$
只保留了两个方向各自的一部分，无重复计入。

## 2　当 $1/2\le h\le0.65$

这一段改用两个方向的 $l=y$ 部分，均取 $p\ge1/8$。令
$$
                  g=a-R\sqrt{a^2+2\log12}>0 .
$$
因为 $G(x_y(p))\ge G(z)/12$，有 $z-hx_y(p)\ge g$，可将根号除以 $z$ 后用 $z\ge a$。两个方向的均值分别为 $c x_y+e y$ 和 $e x_y+c y$。前者非负，且
$$
       c x_y+e y=k x_y+e(y-h x_y)\le h x_y.
$$
前者不小于后者，两者之和为 $\gamma(x_y+y)\ge0$。故两者绝对值均不超过 $h x_y$，两种 $C_y$ 均不小于 $1-\bar\Phi(g)-\bar\Phi(a)$。

由 $\int_{1/8}^1 w_y(p)dp=2\log2-1/4$ 及 $\Psi$ 的单调性，可以取
$$
 G_*=2\cdot0.675 E(r)U(r)\Psi(1/8)
        (2\log2-1/4)[1-\bar\Phi(g)-\bar\Phi(a)]. \tag{3}
$$

## 3　当 $h\ge0.98$ 且 $k\le0.65$

这一段只用第 1 节中 $l=y$ 的一个方向。因 $\mu_y$ 是两个非负数之差，
$$
           |\mu_y|\le\max(0.65y,\delta(p)/\sqrt{1-R^2}).
$$
由 $y-z<0.2$，设
$$
 g(p)=\min\left(a-0.65(a+0.2),\ a-\delta(p)/\sqrt{1-R^2}\right),
$$
$$
 H(p)=\begin{cases}
        1-\bar\Phi(g(p))-\bar\Phi(a)&g(p)>0,\\
        0&g(p)\le0 .
       \end{cases}
$$
则 $C_y\ge H(p)$，因为 $z-|\mu_y|\ge g(p)$ 且 $\tau\le1$。可取
$$
           G_*=0.675 E(r)U(r)\int_0^1 w_y(p)H(p)\Psi(p)\,dp . \tag{4}
$$

[972](972-large-checks.md) 对每个区间只选择以上一个下界，然后扣除 [969](969-large-loss.md) 的总损失。
