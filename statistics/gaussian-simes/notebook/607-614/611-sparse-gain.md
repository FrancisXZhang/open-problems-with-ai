# 611　保留中等相关对带来的正余量

2026-12-14。解析证明草稿，待独立复核。沿用 [610](610-sparse-error.md) 的分块表和 $t=\alpha/m$，$\delta=1-\alpha$，$\tau=k^2t$，$\ell=1+\log(1/\tau)$。假设 $m\ge16$，$2\le k\le\sqrt m$。令
$$
 L=\max(1,\lfloor\min(m,\delta^{-2})/16\rfloor),\qquad w=Lt\le1/16,\qquad
 r_{ij}=|\rho_{ij}| .
$$
置 $G=2\bar\Phi$，$z_q=G^{-1}(q)$，$\xi=\mathbf1_{\{w\ge\sqrt\tau\}}$。

## 1　陈述与直接推论

对绝对常数 $c,C>0$，
$$
 \boxed{\quad
 \frac{\alpha-F_{m,R}(\alpha)}{1-\alpha}
 \ \ge\
 c L t^2\sum_{1\le i<j\le k}
 r_{ij}^2\sqrt{1-r_{ij}^2}\,
 \exp\!\left(\frac{\xi r_{ij}}{1+r_{ij}}z_{5w}^2\right)
 - C\tau^{3/2}\ell^4 .
 \quad} \tag{1}
$$

特别地，令 $k=o(\sqrt m)$，$\delta\sqrt m$ 有界。若沿一列这样的表有 $F\ge\alpha$，则
$$
 \frac1{k^2}\sum_{i<j\le k}r_{ij}^2\sqrt{1-r_{ij}^2}
 \le C'\sqrt\tau\,\ell^4\ \longrightarrow\ 0. \tag{2}
$$
因为 $Lt$ 有正下界，指数项至少为 1。常数 $C'$ 可依赖 $\delta\sqrt m$ 的上界。因此任意固定 $0<\eta<1/2$ 下，若绝对相关落在 $[\eta,1-\eta]$ 的对占前 $k$ 项所有对的比例有正下界，则充分大时**严格**有 $F<\alpha$。这允许负相关和奇异阵。例如固定任意一个含有非零且绝对值小于 1 的相关对的有限高斯表，逐渐加入独立检验，在 $1-\alpha=O(m^{-1/2})$ 下最终严格成立。

更一般地，只要 (1) 中的求和除以 $k^2$ 后再乘 $w$，所得量与 $\sqrt\tau\,\ell^4$ 之比趋于无穷，最终也有严格不等式。

## 2　较小门槛下的二元估计

用 [607 式 (2)](607-two-retained.md) 的二元分布函数与 $D$。若
$$
 2w\le T\le5w,\qquad 1/5\le u/T\le4/5,
$$
则对 $r=|\rho_{ij}|,\ \sigma=\sqrt{1-r^2}$，
$$
 D(u,T)\ge c w^2 r^2\sigma
 \exp\!\left(\frac r{1+r}z_{5w}^2\right). \tag{3}
$$
只需考虑 $0<r<1$。置 $z=z_T\ge z_{5/16}>0$。由风险率界 $x\le g(x)/G(x)\le x+1/x$，$g=2\phi$，可以取绝对小常数 $b,d>0$，对所有 $1-d\sigma\le y\le1$ 使
$$
 z_{Ty}\le z+\frac{b\sigma}{1+z}
 <z+\frac{2b\sigma}{1+z}\le z_{uy}.
$$
先选 $b$ 使从 $z$ 到 $z+2b/(1+z)$ 的风险率积分小于 $\log(5/4)$。再用 $z_{Ty}-z\le-\log(y)/z$ 选 $d$。

按 [607 第 3 节](607-two-retained.md) 的记号，在中间这段 $x$ 上，
$$
 H'_r(x)=\frac r\sigma\phi((z-rx)/\sigma)(1-e^{-2r x z/\sigma^2})
 \ \ge\ \frac{c r^2}{\sigma}\phi(z)\exp\!\left(\frac{r z^2}{1+r}\right).
$$
因为最后括号至少为 $cr$，而 $(z-rx)/\sigma$ 落在 $[-2b,\sqrt{(1-r)/(1+r)}\,z]$ 内。对 $x$ 先积长度 $b\sigma/(1+z)$，对 $y$ 再积长度 $d\sigma$，乘回 $u$。用 $\phi(z)/(1+z)\ge cT$ 及 $z\ge z_{5w}$，得 (3)。

## 3　让选中的一对主导随机质量

用 [609](609-basin-sizes.md) 的随机映射。对前 $k$ 项的每一对 $i,j$，令
$$
 b_{ij}=r_{ij}^2\sqrt{1-r_{ij}^2}\exp\!\left(\frac{\xi r_{ij}}{1+r_{ij}}z_{5w}^2\right),
 \qquad v_{ij}=w^2\max(1,b_{ij}).
$$
因为 $r/(1+r)\le1/2$ 且 $G(z)\le e^{-z^2/2}$ 对 $z\ge0$ 成立，有 $b_{ij}\le1/(5w)$，所以 $v_{ij}\le w/5$。记
$$
 E_{ij}=\{L\le N_i,N_j<2L\},\quad
 S=\sum_{l\ne i,j}tN_l,\qquad A_{ij}=E_{ij}\cap\{S\le v_{ij}\}.
$$
所有 $A_{ij}$ 互不相交，因为其余每项质量都小于 $w$。在 $A_{ij}$ 上，$T=\sum_l tN_l$ 与 $u=tN_i+S$ 满足第 2 节条件，特别是 $T-u=tN_j\ge w$。由 [607 式 (2)](607-two-retained.md) 和 (3)，在 $A_{ij}$ 上有
$$
 B-1\ge c w^2 b_{ij}
 -3\sum_{l\ne i,j} tN_l(1+\log(v_{ij}/(tN_l))). \tag{4}
$$

在 $E_{ij}$ 上给定这两组的名单。由 [609 式 (6)](609-basin-sizes.md)，(4) 中求和乘以 $\mathbf1_{\{S\le v_{ij}\}}$ 的条件期望至多 $C\sqrt{\tau v_{ij}}$。若 $S>v_{ij}$，则 $\sum_{l\ne i,j}\min(v_{ij},tN_l)\ge v_{ij}$，故其条件概率至多 $C\sqrt{\tau/v_{ij}}$。利用 $w^2 b_{ij}\le v_{ij}$，得
$$
 \mathbb E[(B-1)\mathbf1_{A_{ij}}\mid\text{两组名单}]
 \ge c w^2 b_{ij}-C\sqrt{\tau v_{ij}}\quad\text{在 }E_{ij}\text{ 上}. \tag{5}
$$

若 $b_{ij}\le1$，误差项为 $C w\sqrt\tau$。若 $b_{ij}>1$，必有 $\xi=1$，即 $w\ge\sqrt\tau$。此时
$$
 C\sqrt{\tau v_{ij}}=C\sqrt\tau\, w\sqrt{b_{ij}}
 \le (c/2)w^2 b_{ij}+C'\tau
 \le (c/2)w^2 b_{ij}+C' w\sqrt\tau .
$$
这一步解释了为何在 $w<\sqrt\tau$ 时不保留完整的指数增益。

由 [609 式 (5)](609-basin-sizes.md)，$\Pr(E_{ij})$ 在 $c/L$ 与 $C/L$ 之间。对互不相交的 $A_{ij}$ 求和，正项的系数为常数乘 $w^2/L=L t^2$，误差至多 $C k^2 w\sqrt\tau/L=C\tau^{3/2}$。在这些事件之外，只减去 [610 式 (2)](610-sparse-error.md) 控制的负部。由 [603 式 (2)](../603-606/603-random-mapping.md) 得 (1)。

这个判据仍允许相关系数集中在 0、1、$-1$ 附近的表逃过判别。一般猜想也尚未解决。
