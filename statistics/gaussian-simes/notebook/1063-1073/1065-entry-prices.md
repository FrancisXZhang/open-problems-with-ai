# 1065　中位数有上界时，直接按每个成员的入选位置计入余量

2026-12-15。解析证明草稿，待独立复核。沿用 [1063](1063-first-level.md)、[1064](1064-entry-spread.md)。固定一行，要求这一行所有相关绝对值均至少为 $0<c<1$。取 $a\ge a_0>0,\ s=a/a_0\ge1$，本篇假定中位数 $b\le sB$，其中 $B\ge a_0$。设
$$
  h_j=\sigma_j/\sigma,\qquad
  W_*=\sum_jw_j h_j,\quad \kappa=\eta^2 B^2/2 .
$$
这里 $h_j$ 是标准差比，$0\le h_j\le1$。

## 1　固定残差的逐项不等式

记 $A$ 为初次正向成功时 $Q(X)$ 对应的最大集合。对 $x\ge X$，只要 $Y_j(x)\ge X$，就可将 $j$ 加到 $A$ 中而保持成功。实际上所有这些成员可同时加入。因此
$$
 \begin{aligned}
  1-p/Q(x)
   &\ge Q(x)-p\\
   &\ge \sum_{j\in A}w_j(1-p/Q(X))+
                \sum_{j\notin A}w_j\mathbf1_{\{Y_j(x)\ge X\}} .
 \end{aligned}
$$
将它对 $x\ge X$ 的密度 $g(x)/G(X)$ 积分，左侧即 $\Delta$。固定 $j$，记 $d_x=(1-r_j)x-V_j=x-Y_j(x)$。当 $d_X>0$ 时，若 $j\in A$ 则 $\alpha Q(X)\ge G(X-d_X)$。若 $j\notin A$，它在 $x=X+d_X/r_j$ 达到 $X$。于是
$$
 \Delta\ge\sum_j w_j f_j(X,V_j),\qquad
 f_j(x,V_j)=
 \begin{cases}
 \displaystyle\min\!\left(1-\frac{G(x)}{G(x-d_x)},
                         \frac{G(x+d_x/r_j)}{G(x)}\right)&d_x>0,\\
 0&d_x\le0 .
 \end{cases} \tag{1}
$$
若 $x-d_x\le0$，第一项也可直接取 1，因为此时不可能初次就正向入选。下文用这个稍强的定义。正态尾函数在负数处也可按 $2\bar\Phi$ 延拓。

## 2　用中位数替代随机位置

取 $\mu>0,\ 0<L\le\lambda(a_0)$。写
$$
 \begin{aligned}
 y(u,q)&=\frac{u+(1-c)q}{c},\\
 T(u)&=\min\bigg\{\mu,\ \frac{\mu u}{1-c},\
            1-e^{-\lambda(a_0)u+u^2/2},\\
 &\hspace{34mm} \inf_{0\le q\le1}
       \left(\mu q+e^{-(\lambda(B)+q)y(u,q)-y(u,q)^2/2}\right)\bigg\}.
 \end{aligned} \tag{2}
$$
对 $r_j<1$，简记 $h=h_j$。只在残差有如下表示时取非零下界，
$$
            V_j=(1-r_j)b-hu/s,\quad 0\le u\le L .
$$
则对所有 $x\ge a$ 有
$$
             f_j(x,V_j)+\mu|x-b|\ \ge\ (h/s)\,T(u). \tag{3}
$$

为证明它，令 $q=s|x-b|$。当 $q\ge1$，仅偏差项就足够。以下设 $q\le1$。因为
$$
    (1-r_j)/h=\sigma\sqrt{(1-r_j)/(1+r_j)}\le1-c ,
$$
有 $(h/s)(u-(1-c)q)\le d_x\le (h/s)(u+(1-c)q)$。当 $u\le(1-c)q$ 时也只需偏差项。以下 $l=u-(1-c)q>0$。

* 对 (1) 中的第一项，若 $x-d_x>0$，从 $x-hl/s$ 到 $x$ 对 $\lambda$ 积分。以 $\lambda(x)\ge\lambda(a_0),\ \lambda'<1$ 得下界 $(h/s)(\lambda(a_0)l-l^2/2)$。函数 $A(z)=1-e^{-\lambda(a_0)z+z^2/2}$ 在 $[0,L]$ 上非负、凹且不减。由 $1-e^{-\theta d}\ge\theta(1-e^{-d})$ 对 $d\ge0,\ 0\le\theta\le1$ 成立，第一项至少为 $(h/s)A(l)$。若 $x-d_x\le0$，按加强的定义同样成立。加入偏差项后可用 $(h/s)(A(l)+\mu q)$。此括号在 $0\le q\le u/(1-c)$ 上为凹函数，两端为 $A(u)$ 和 $\mu u/(1-c)$。
* 对第二项，因 $x\le sB+q/s,\ d_x/r_j\le y(u,q)/s$，且 $\lambda(sB)\le s\lambda(B)$，故 $\lambda(x)\le s(\lambda(B)+q)$。同样积分 $\lambda$ 得第二项至少为式 (2) 最后一栏的指数项。加入偏差项，使用 $h/s\le1$ 即可。

这一逐点比较允许 $X$ 与 $V_j$ 任意相关，不曾将它们作为独立变量。

## 3　对单项边际积分

将 (3) 取 $x=X$。上文的变量 $u$ 在指定区间内的概率密度为
$$
       \frac1{\sigma s}\phi\left(
       \sqrt{\frac{1-r_j}{1+r_j}}\,b-\frac{u}{\sigma s}\right) .
$$
括号中第一项在 $[0,\eta Bs]$。因此密度至少为
$$
   \frac{e^{-\kappa(s^2-1)}}{\sigma s}
             \phi\left(\max\{u/\sigma,\ \eta B-u/\sigma\}\right).
$$
事实上负侧距离至多 $u/\sigma$。若 $\eta Bs-u/(\sigma s)$ 为正，其平方至多为 $(\eta B-u/\sigma)^2+(\eta B)^2(s^2-1)$。且 $\max(u/\sigma,\eta B-u/\sigma)$ 也控制 $|\eta B-u/\sigma|$。

令
$$
        J=\frac1{1+\mu/K}\int_0^L
              T(u)\,\phi(\max(u/\sigma,\eta B-u/\sigma))\,\frac{du}{\sigma}.
$$
对 (1) 与 (3) 的组合按 $w_j$ 求和。对 $r_j=1$ 的项用零，其他项只取上述区间。用 [1064 式 (3)](1064-entry-spread.md) 吸收 $\mu\mathbb E|X-b|\le\mu D/K$，得到
$$
              \boxed{\quad D\ge
               J\,s^{-2}e^{-\kappa(s^2-1)} W_* .\quad} \tag{4}
$$
其中 $K$ 是 1064 的常数。$W_*$ 在模型趋于同一直线时趋于零。相同因子还出现在反向误差的上界中。
