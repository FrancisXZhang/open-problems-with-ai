# 1012　删项差极限的正积分公式

2026-12-15。解析证明草稿，待独立复核。对 [1010 式 (6)](1010-deletion-limit.md) 的极限系数，本篇证明
$$
 \boxed{\qquad
   \mathcal G(\lambda)=\int_0^1
       \frac{u^2(u-s)(1-u)}
            {(1-\lambda u)^2(1+s)(u-s^2)^2}\,ds>0,\qquad
   u=u(s)=\frac{1-s^2}{-2\log s},\quad 0\le\lambda<1 .
   \qquad} \tag{1}
$$
事实上，$u=\int_0^1 s^{2v}\,dv$，由严格 Jensen 不等式 $s<u<1$ 对 $0<s<1$ 成立。该正性不依赖数值积分。

## 1　先合并三个贡献

沿用 [1011](1011-deletion-transform.md) 的 $H(y), c$，在 $\xi=\lambda,\ \eta=0$ 计算。令 $s=e^{-y/2},\ x=(1-s)/H(y)$，则
$$
      c=1-\lambda,\quad
      \mathcal D c=0,\quad
      \mathcal D H(y)=-\tfrac12(1-s)^2,\quad
      x=\frac{u}{(1+s)(1-\lambda u)} .
$$
写 $A(i,j)=A_{ij}+A_{ji}$。在 $A(1/2,1)-A(1,1)/2$ 中，1011 式 (3) 的常数项互相抵消。积分中 $1/H$ 的系数为 $(s-s^2)/2$，$-c/H^2$ 的系数为
$$
   \tfrac12 s(1-s^2)+s^2(1-s)-s^2(1-s^2)
                     =\tfrac12s(1-s)^2(1+2s).
$$
剩余的 $\lambda\mathcal D A(1,1)/2$ 贡献为
$$
   \int_0^\infty \lambda s^2
      \left(-\frac1{H^2}+\frac{2c(1-s^2)}{H^3}\right)
                                         \mathcal D H\,dy .
$$
三项相加，使用 $dy=-2\,ds/s$，得到
$$
 \mathcal G(\lambda)=\int_0^1
  \left[x-\{1+2s-\lambda(1+3s)\}x^2
          -2\lambda(1-\lambda)s(1+s)x^3\right]ds . \tag{2}
$$
(2) 的被积函数可变号，不能直接逐点断言结论。

## 2　展开并分部积分

在 $0\le\lambda\le b<1$ 时，$0<u\le1$，展开 $(1-\lambda u)^{-j}$，$j=1,2,3$，均绝对一致收敛。对整数 $p\ge1$，(2) 中 $\lambda^{p-1}$ 的系数为
$$
        p\int_0^1\frac{u^p}{(1+s)^2}
                      \left[1+ps-(1+(p+1)s)u\right]ds . \tag{3}
$$
直接按 $x,x^2,x^3$ 的贡献收集即可。例如除去 $u^p/(1+s)^2$ 后，不含额外 $u$ 的部分为
$$
        (1+s)+(p-1)(1+3s)+(p-1)(p-2)s=p(1+ps),
$$
额外含 $u$ 的部分为 $-p(1+2s)u-p(p-1)su$。

将方括号写成 $1-(1+s)u+ps(1-u)$。直接求导，
$$
      s u'=\frac{2u(u-s^2)}{1-s^2},\qquad
      \frac{p u^p s(1-u)}{(1+s)^2}=(u^p)'W(s),\qquad
      W(s)=\frac{s^2(1-u)(1-s)}{2(1+s)(u-s^2)} .
$$
$W$ 在两端都趋零。因 $u>s$，有 $u-s^2>s(1-s)$，故 $0<W<s(1-u)/(2(1+s))$。在紧子区间上分部积分，再取两端极限。所剩的恒等式为
$$
 \frac{1-(1+s)u}{(1+s)^2}-W'(s)
                 =\frac{u(u-s)(1-u)}{(1+s)(u-s^2)^2}. \tag{4}
$$
可将 $W'$ 中的 $u'$ 换成上式，清分母后即为多项式恒等式。右侧严格为正。它在两端可积，例如由 $0<u-s<u-s^2$，上界为 $u(1-u)/((1+s)(u-s^2))$。在零端 $s^2/u\le s$，在 1 端 $1-u<1-s$ 且 $u-s^2>s(1-s)$，故该上界有界。

因此 (3) 等于 $p$ 乘 (4) 右侧与 $u^p$ 的乘积积分。由非负项求和及
$$
                \sum_{p\ge1}p\lambda^{p-1}u^p
                                =\frac{u}{(1-\lambda u)^2}
$$
得到 (1)。

## 3　一个与水平无关的下界

(1) 随 $\lambda$ 严格递增，最小值在 0 处。由 [1010](1010-deletion-limit.md) 的级数，参数为零时 $U=i,\ V=j$，故
$$
 \mathcal G(0)
 =\frac94\log3-\frac72\log2
 =\frac14\log(3^9/2^{14})>0 .
$$
这个正下界允许显著性水平任意趋于零。第 1010 篇控制有限系统的误差仍要求水平不超过一个预定的 $b<1$。
