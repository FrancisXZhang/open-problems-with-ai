# 938　门槛比可以任意小的增益下界

2026-12-15。计算机辅助证明草稿，待独立复核。沿用 [936](936-triangular-loss.md)、[937](937-regression-shift.md) 以及 [930 式 (3)](../930-935/930-one-edge.md) 的 $B_{ij}$。令
$$
  U=u/d,\qquad V=v_j/d,\qquad q=u/v_j=U/V,\qquad \beta=9/50.
$$
将证明
$$
 \boxed{\quad
       B_{ij}\ge(v_j-u)M(U),\qquad
       M(U)=\min(0.106\,U^{-\beta},\,0.33).
 \quad} \tag{1}
$$
约定 $M(0)=0.33$。这里 $0<U<V<1$，$M$ 只用两个方向共有的 $U$。

## 1　固定一个 $h$

在 930 式 (3) 中令 $p=G(x)/v_j$。由 $A_u-A_{v_j}=\min(1,p/q)-p$，有
$$
 \frac{B_{ij}}{v_j-u}
  =\int_0^1\frac{\min(1,p/q)-p}{1-q}
             \frac{r(f_- C_--f_+ C_+)}{G(y)\lambda(x)}
                    \frac{dp}p . \tag{2}
$$
这里 $x=G^{-1}(pG(y))$，$f_\pm=\phi((y\pm rx)/\sigma)/\sigma$，$C_\pm$ 为 930 的条件概率。被积函数非负，因为 $C_-\ge C_+$ 且 $f_-\ge f_+$。

考虑 $1/250\le h<1$，$p\ge h$。由 937 第 2 节，$x\le X(y)\le 2y$，最后一步用 $2\log250<3a^2$。因 $r\le1/2$，有 $rx\le y$。于是
$$
 f_-\ge\phi(ty)/\sigma,\qquad
 f_+/f_-\le e^{-2r a^2/(1-r^2)},\qquad \lambda(x)\le D(y).
$$
这里 $t=(1-r)/\sigma$，且 $x+1/x$ 在 $x>1$ 递增。若 937 中的 $m<a$，用该文式 (2)、(3) 及 $G(a)\ge d$，得到
$$
 \frac{r(f_- C_--f_+ C_+)}{G(y)\lambda(x)}
                  \ge V^{-\beta} E(h),
$$
$$
 E(h)=\frac{r}{\sigma}\left(1-e^{-2ra^2/(1-r^2)}\right)
   \frac{\phi(ta)}{G(a)D(a)}
   \left[1-\bar\Phi((a-m)/\tau)-\bar\Phi(a/\tau)\right]. \tag{3}
$$
没有要求 $v_j$ 与 $d$ 可比。

## 2　把多个 $h$ 组成阶梯函数

取递减列 $h_1>\cdots>h_N$，若 $E(h_j)\ge c_j$，且 $c_1>\cdots>c_N>c_{N+1}=0$，则 (2) 第二个因子至少为
$$
           V^{-\beta}\sum_{j=1}^N(c_j-c_{j+1})\mathbf1_{\{p\ge h_j\}}.
$$
这里仅需在列出的各个 $h$ 验证 (3)。在两个相邻端点之间只用已经成立的下界。

置
$$
 I(q,h)=\int_h^1\frac{\min(1,p/q)-p}{1-q}\frac{dp}p
    =\begin{cases}
       (-\log h-1+h)/(1-q),& q\le h,\\
       -\log q/(1-q)-h/q,& q\ge h .
     \end{cases}
$$
在 $q=1$ 处用极限 $1-h$。因此
$$
 \frac{B_{ij}}{v_j-u}\ge V^{-\beta}S(q),\qquad
               S(q)=\sum_{j=1}^N(c_j-c_{j+1})I(q,h_j).
$$
[939 第 1 节](939-cube-checks.md) 核验两张表，对 $1/5\le r\le1/4$ 和 $1/4\le r\le1/2$ 分别给出
$$
 S(q)\ge 0.33 \quad(0\le q\le1/250),\qquad
 S(q)\ge 0.106\,q^{-\beta} \quad(1/250\le q\le1).
$$
第一段用 $V^{-\beta}\ge1$，第二段用 $qV=U$，即得 (1)。
