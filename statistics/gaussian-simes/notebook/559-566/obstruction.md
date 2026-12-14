# What the coordinate comparisons miss

[Notes 559](559-box-obstruction.md) and [560](560-slab-rigidity.md) · Separate from the [three-test proof](proof.md) · Draft for review

Take any positive masses $t_1\le\cdots\le t_n$ with $n\ge3$ and sum $\alpha<1$. A set of tests succeeds if all its p-values are at most the sum of its masses. We construct a law with standard Gaussian marginals whose rejection probability $F$ exceeds $\alpha$. The joint law is **non-Gaussian**.

## Construction

For $0<b<1$ write $c=1-b$, $f(u)=\mathbf1_{\{u>b\}}-c$ and $H(x)=\int_x^1 f(u)\,du=\min(cx,b(1-x))$. Use density
$$
 1+\varepsilon\prod_i f(p_i),\qquad 0<\varepsilon\le1/3
$$
on the unit cube. Give each absolute normal quantile $z_{p_i}=\Phi^{-1}(1-p_i/2)$ an independent fair sign to form $X_i$. Integrating out any one coordinate removes the perturbation. Every proper subvector therefore has independent standard normal coordinates, and the full density relative to independence lies in $[2/3,4/3]$.

Let $C$ impose $p_i>c_i$ with $0\le c_i<1$. Let $P(q)$ be the probability of $C$ and $p_i\le q$ for all $i$ in a nonempty set $L$. Then $P(q)/q$ is nondecreasing. For a singleton $i$, condition on $p_i=x$. The conditional probability of $C$ is
$$
 \mathbf1_{\{x>c_i\}}\left(\prod_{j\ne i}(1-c_j)+\varepsilon f(x)\prod_{j\ne i}H(c_j)\right),
$$
nondecreasing in $x$, so its average up to $q$ is nondecreasing. For $k=|L|\ge2$ the corresponding volume $V$ is the product of $(q-c_i)_+$ inside $L$ and $1-c_i$ outside it. Then $P\le(1+\varepsilon)V$ and $P-(1-\varepsilon)V$ is nondecreasing by nesting. Both are absolutely continuous. Since $qV'\ge kV$ almost everywhere, $qP'-P\ge(k(1-\varepsilon)-(1+\varepsilon))V\ge0$.

## Excess rejection

For a set $S$ write $t(S)=\sum_{i\in S}t_i$. Let $J(S)$ be the integral of $\prod_{i\in S} f(p_i)$ over no success within $S$, keeping the masses fixed. Put $J(\varnothing)=1$. At least one coordinate must exceed $t(S)$ for no success, and every such coordinate is unusable in any subset. Inclusion-exclusion gives
$$
 J(S)=\sum_{\varnothing\ne B\subseteq S}(-1)^{|B|-1}H(t(S))^{|B|}J(S\setminus B).
$$
For integrand 1 the corresponding recursion with $H(x)=1-x$ gives $1-t(S)$ by substitution. Thus $F=\alpha-\varepsilon J(\{1,\ldots,n\})$.

When $s=|S|\ge2$ and every proper subset has mass at most $b$, induction gives
$$
 J(S)=(-1)^s H(t(S))^{s-1}(t(S)-b)_+ .
$$
Indeed all remainders of size two or more vanish by induction. Singleton and empty remainders give $(-1)^sH(t(S))^{s-1}(ct(S)-H(t(S)))$.

For odd $n$ take $b=\alpha-t_1$ and $h=H(\alpha)$. The excess is $\varepsilon t_1h^{n-1}>0$. For even $n$ take $d=t_1+t_2$, $b=\alpha-d$ and $h=H(\alpha)$. The same recursion retains also the remainders of size $n-1$, yielding
$$
 F-\alpha=\varepsilon h\left(\sum_i(d-t_i)_+H(\alpha-t_i)^{n-2}-d h^{n-2}\right)>0 .
$$
The first two coefficients sum to $d$ and both corresponding values $H(\alpha-t_i)=b(1-\alpha+t_i)$ exceed $h$. See [exact examples](../results/box-obstruction-checks.txt).

## A rotated slab detects the difference

For any centrally symmetric law with standard normal marginals, let $Y=X_{-i}$ and $0<r<q\le1$. Denote conditional expectations given $p_i\le r$ or $p_i\le q$ by $E_r,E_q$. Write $M=E_r YY^\top-E_q YY^\top$ and $D_v(s)=\Pr_q(|v^\top Y|<s)-\Pr_r(|v^\top Y|<s)$. Tail integration gives
$$
 v^\top Mv=\int_0^\infty 2sD_v(s)\,ds.
$$
If all slab comparisons $D_v\ge0$ hold, $M$ is positive semidefinite. Any zero quadratic form forces $D_v=0$ everywhere by left continuity. Integrating the cosine derivative with $|\sin s|\le s$ and using symmetry also bounds the difference of conditional characteristic functions by $v^\top Mv/2$. Thus pairwise independence forces $M=0$ under the slab comparisons, and then all the conditional laws agree by uniqueness. Taking $q=1$ gives independence of $p_i$ and $Y$.

For a jointly Gaussian vector the slab comparisons follow by regression. If $a=\operatorname{Cov}(Y,X_i)$, then $Y=aX_i+W$ with independent residual $W$. A centered interval under an absolute normal shift loses probability as the magnitude of the shift grows, also for zero variance. Integration by parts gives $M=(z_r g(z_r)/r-z_q g(z_q)/q)aa^\top$ with $g=2\phi$.

In the construction take $r=b,\ q=1$, $d=n-1$ and $v$ with all $d$ entries equal to $1/\sqrt d$. We have $M=0$ by independent signs and pairwise independence. Under the conditioning at $b$ the density of $Y$ relative to independence is $1-\varepsilon c\prod_{j\ne i}f(p_j)$. All moments of $v^\top Y$ through degree $2d-1$ agree with independence because every contributing coordinate must occur a positive even number of times. At degree $2d$ the difference is
$$
 -\varepsilon c\frac{(2d)!}{2^d d^d}(-z_b g(z_b))^d\ne0
$$
using $E[N^2 f(2\bar\Phi(|N|))]=-z_b g(z_b)$ for standard normal $N$. This contradicts $D_v=0$ on this one direction. In fact $D_v$ must change sign at least $d-1$ times. It is continuous and orthogonal to $1,s^2,\ldots,s^{2(d-2)}$ under $2s\,ds$ by the matching moments. Fewer changes would allow a polynomial in $s^2$ of degree at most $d-2$ with one root at each change and overall sign chosen to make the product nonnegative and positive on some open interval. That would contradict orthogonality.

The example rules out a deduction from the coordinate-box comparisons and independent proper subsystems alone. The additional joint Gaussian structure remains available in the Simes problem.
