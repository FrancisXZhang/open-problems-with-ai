# The paired-density estimate

Appendix B uses a lower bound that stays quadratic as a correlation tends to zero. Here is the part of [Calculation 962](../../../statistics/gaussian-simes/notebook/961-967/962-paired-density.md) used in 1046 and 1059. Write $G=2\bar\Phi$, $\lambda=2\phi/G$, $a=1.95$, $0<r\le1/2$, $\sigma=\sqrt{1-r^2}$ and

$$
 f_\pm=\frac{\phi((l\mp rx)/\sigma)}{\sigma},\qquad
 w_0=\frac{rl^2}{\sigma^2},\qquad
 L(r,l)=\frac{e^{-rw_0}}{\sigma^3}\frac{\sinh w_0}{w_0}.
$$

For $x\ge l\ge a$ with $G(x)\ge G(l)/8$ we claim

$$
 \frac{r(f_+-f_-)}{G(l)\lambda(x)}
 \ge r^2l^2 L(r,l)\ge r^2l^2 .
$$

## Reduction to the endpoint

For $w>0$,

$$
 w\coth w-1\ge\frac{w^2}{3+w^2/5}.
$$

Indeed the coefficient of $w^{2n+1}/(2n+1)!$ in $(15+w^2)(w\cosh w-\sinh w)-5w^2\sinh w$ is $8n(n-1)(n-2)\ge0$.

Set $w=rxl/\sigma^2$ and $q=rx/l$. Differentiation gives

$$
 x\partial_x\log((f_+-f_-)/x)=w\coth w-1-wq .
$$

As $\lambda(s)\ge s$, we have $x^2\le l^2+2\log 8$, $q\le\sqrt{1+2\log(8)/a^2}/2<0.724$ and $r^2>0.477q^2$. We check $\coth w-1/w\ge q$ in three ranges.

* If $w\le2$, the preceding series bound gives $w/3.8$ as a lower bound, whereas $q=w\sigma^2/l^2\le w/a^2$.
* If $w\ge2$ and $q\le1/2$, use $1-1/w\ge1/2$.
* In the remaining range, $q(1-q)l^2-\sigma^2\ge a^2q(1-q)+0.477q^2-1>0$. The concave quadratic is positive at $1/2$ and $0.724$. Thus $w(1-q)\ge1$, which suffices.

This proves monotonicity of $(f_+-f_-)/x$. Also $x/\lambda(x)$ increases by the integral in §9. At $x=l$ the expression in the claim equals $r^2 l^2 L(r,l)$. Only the first two cases are needed for the extension in 1046.

## The factor is at least one

At fixed $r$ the derivative of $\log L$ with respect to $w_0$ is $\coth w_0-1/w_0-r$, increasing because $\sinh w_0>w_0$. Start at $l^2=b=15/4<a^2$. By the series bound the derivative there is nonnegative if

$$
 b\ge3\sigma^2+\frac{r^2b^2}{5\sigma^2}.
$$

Since $\sigma^2\ge3/4$ the right side is at most $3+(3/4)r^2\le51/16$. Integrating the series bound after division by $w$ gives $\log(\sinh w/w)\ge(5/2)\log(1+w^2/15)$. With $s=r^2/(1-r^2)\in(0,1/3]$, at the starting point

$$
 \log L\ge H(s)=\tfrac32\log(1+s)-\tfrac{15}{4}s+
 \tfrac52\log(1+\tfrac{15}{16}s(1+s)).
$$

Here $H(0)=0$ and

$$
 4(1+s)(16+15s+15s^2)H'(s)=6+75s-60s^2-225s^3>0
$$

since $60s+225s^2\le45$. This completes the comparison.

## Links to the original calculations

The main proofs above use only parts of several longer arguments. The following links locate the underlying calculations by their permanent numbers.

* [39](../../../statistics/gaussian-simes/notebook/001-050/39-independent.md) treats deletion of an independent direction. [54](../../../statistics/gaussian-simes/notebook/051-100/54-three-high.md) gives a direct proof of the log-concavity step used in A3.
* [79](../../../statistics/gaussian-simes/notebook/051-100/79-boundary-shares.md) and [790](../../../statistics/gaussian-simes/notebook/788-797/790-weighted-boundary.md) give the share and weighted boundary formulas used in B. [968](../../../statistics/gaussian-simes/notebook/968-974/968-large-density.md) treats larger correlations.
* [86](../../../statistics/gaussian-simes/notebook/051-100/86-truncated-regression.md), [87](../../../statistics/gaussian-simes/notebook/051-100/87-regression-simes.md) and [88](../../../statistics/gaussian-simes/notebook/051-100/88-three-squares.md) develop regression and weak dependence comparisons. Appendix A1 includes the three-test argument in the equal-weight case.
