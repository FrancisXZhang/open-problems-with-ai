# 936　用两个门槛之比保留损失积分中的三角形权重

2026-12-15。解析证明草稿，待独立复核。沿用 [930](../930-935/930-one-edge.md) 的符号，但现在三条相关为 $-r,-s,-b$，允许三者在 $[1/5,1/2]$ 中分别取值。先假设三元阵正定。930 式 (1)、(3) 的分部积分和 $B_{ij}\ge0$ 只要求三条相关为负，仍适用。以下另估计 930 第 2 节中可能有损失的部分。

设 $a=1.95$，$G(x)=2\bar\Phi(x),\ g(x)=2\phi(x),\ \lambda=g/G$。取
$$
         0<u<v_j,v_k<d\le1/20,\quad z=G^{-1}(d)>a,\qquad U=u/d.
$$
本篇 $U$ 是数值比，930 的 $U(w)$ 仅在引用该文时使用。定义三角形函数
$$
  W_U(p)=\min\{p/U,(1-p)/(1-U)\},\qquad 0\le p\le1.
$$
端点取 $W_0(p)=1-p,\ W_1(p)=p$。

## 1　负项

对 $x\ge z$，令 $p=G(x)/d$。由 930 中 $A_l(x)=\min(1,G(x)/l)$ 的定义，
$$
             A_u(x)-A_d(x)=(1-U)W_U(p).
$$
在 930 式 (1) 中的 $|w|\ge z$ 部分，只保留负项，系数用 $A_u-A_d$ 作上界，第三项的积分范围扩大到全实轴。于是
$$
 D_{ij}\ge B_{ij}-(d-u)L_{r,z}(U),
$$
$$
 L_{r,z}(U)=\frac r{\sigma G(z)}
   \int_z^\infty \phi((z+rx)/\sigma)W_U(G(x)/G(z))\,dx,\qquad
                     \sigma^2=1-r^2. \tag{1}
$$
$B_{ij}$ 来自 $|w|<z$。此处整个负项使用同一个 $U$，两条有向边也是如此。

## 2　把两个连续参数移到端点

由 $p=G(x)/G(z)$ 换元，(1) 化为 $\int_0^1 W_U(p) f_{r,z}(p)\,dp$，其中
$$
 f_{r,z}(p)=\frac{r}{2\sigma}
       \exp\left(\frac{x^2}{2}-\frac{(z+rx)^2}{2\sigma^2}\right),\qquad
               x=G^{-1}(pG(z)).
$$
对固定 $p\in(0,1)$，这个密度因子随 $z$、$r$ 分别递减。以下给出细节。

令 $N$ 为标准正态。由 $\operatorname{Var}(N\mid N\ge z)=1+z\lambda(z)-\lambda(z)^2>0$ 以及 $5a^2/16>1$，得 $\lambda(z)<5z/4$。而 $\lambda(x)>x$，故 $x_z=\lambda(z)/\lambda(x)>0$，并且
$$
 \partial_z\log f_{r,z}(p)
       = x x_z-\frac{(z+rx)(1+r x_z)}{\sigma^2}
       < \lambda(z)-z/(1-r)<0 .
$$
对相关参数的导数为
$$
 \partial_r\log f_{r,z}(p)
       =\frac1{r\sigma^2}-\frac{(z+rx)(x+rz)}{\sigma^4}<0 .
$$
事实上 $r(z+rx)(x+rz)/\sigma^2\ge a^2 r(1+r)/(1-r)>1$，最后在 $r=1/5$ 处核验即可。因此
$$
       \boxed{\quad D_{ij}\ge B_{ij}-(d-u)L(U),\qquad L=L_{1/5,a}.\quad} \tag{2}
$$

## 3　只需沿 $U$ 的下端点积分

固定 $z=a,r=1/5$ 后，$f_{r,z}$ 随 $p$ 递减。因为对 $x$ 的对数导数是 $[(1-2r^2)x-rz]/\sigma^2\ge0$。而 $2W_U$ 是概率密度，对应的分布随 $U$ 随机递增。具体地，对 $0<t<1$，分布函数为
$$
          \begin{cases}
          t^2/U & t\le U,\\
          1-(1-t)^2/(1-U) & t\ge U .
          \end{cases}
$$
它随 $U$ 递减，端点按连续性解释。对非负递减的 $f_{r,z}$ 取期望可先截断再取极限。故 $L(U)$ 递减。这样在任意闭区间上只需算左端点的积分。[939](939-cube-checks.md) 将把它同增益一起核验。
