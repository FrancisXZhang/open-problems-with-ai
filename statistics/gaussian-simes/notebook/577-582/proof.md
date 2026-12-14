# Four Gaussian tests at levels from 0.9999 up to 1

Computer-assisted proof draft, 14 December 2026. Independent review is pending. See [the Chinese notes](580-four-high.md) for the same result.

**Claim.** Suppose $Z$ is centered jointly Gaussian with four standard normal marginals. Let $p_i=G(|Z_i|)$ with $G=2\bar\Phi$, $g=2\phi$, $z_q=G^{-1}(q)$. Then for $0.9999\le\alpha<1$,
$$
 F=\Pr\{\exists\,1\le k\le4:\ p_{(k)}\le k\alpha/4\}\le\alpha.
$$
After combining identical p-values, equality holds exactly for independence. We allow all signs of the correlations and singular matrices. The argument uses the [three-test draft](../573-576/proof.md) only at level $3/4$.

## 1. Merging directions

Represent the variables as projections of a standard Gaussian in $\mathbb R^d$ onto unit vectors. Directions are unoriented. Combine copies of the same line into a group of weight $w_i$ equal to its fraction of the total. Equivalently, reject if some nonempty $S$ satisfies $p_i\le\alpha w(S)$ for all $i\in S$, where $w(S)=\sum_{i\in S}w_i$. Adding any missing copies preserves success.

Here is a general merging bound. For a set $B$ with each member of weight at least $1/m$, put
$$
 a=z_\alpha,\quad b_*=\max(1,a),\quad L=\max(1,b_*g(b_*)/\alpha),
 \quad R_*=\sqrt{8(d+mL)/3},\quad \beta=\alpha/(m g(a)R_*).
$$
If the angular diameter of $B$ is at most $\beta$, choose a representative in proportion to weight and move the entire group there. The expected rejection probability is at least $F$.

Condition on the direction of the ambient Gaussian. Each $S$ requires a radius at least $r=z_{\alpha q}/c$, where $q=w(S)$ and $c$ is the smallest absolute projection of this direction onto a member of $S$. Take a minimizing set. The conditional rejection probability is $H_d(r)$, the upper tail of $\chi_d$. The result is immediate for infinite $r$ or if the minimizing set contains all or none of $B$. Otherwise put $u=w(B\setminus S)\ge1/m$, $b=z_{\alpha q}$ and $b'=z_{\alpha(q+u)}$. Integration of the quantile derivative and its logarithmic version gives
$$
 b-b'\ge\alpha u/g(a),\qquad \log(b/b')\ge u/L ,
$$
since $tg(t)$ on $[a,\infty)$ is largest at $b_*$. If $r\le R_*$, the representative has absolute projection at least $c-\beta\ge b'/r$. Every choice allows all of $B$ to be added. Otherwise, with probability $p\ge 1/(1+mu)$ the representative already belongs to $S$. With this choice the required radius is at most $rb'/b\le hr$, where $v=u/L$ and $h=1-v/2\ge e^{-v}$. Substituting a scaled variable in the tail integral and using $-\log h\le v$ and $1-h^2\ge3v/4$ yields
$$
 H_d(r)/H_d(hr)\le h^{-d}\exp(-(1-h^2)r^2/2)
 \le\exp((d-3r^2/8)v)\le e^{-mu}\le p.
$$
Thus these choices alone suffice. Integrate over directions.

For $m=d=4$ and the stated range, use the larger cutoff **0.10 radians**. Split at radius 3. Below it use $b-b'>0.30$. Above it use $p\ge1/4$ and $b'/b\le\exp(-0.9999/(4\cdot0.485))<0.61$, since $\max tg(t)<0.485$. With $H_4(r)=(1+r^2/2)\exp(-r^2/2)$ the ratio $H_4(r)/H_4(0.61r)$ is less than $1/4$ at 3 and decreasing, as $-(\log H_4)'(r)/r$ increases.

Induct on the number of distinct lines. A single line gives equality. For two lines and arbitrary masses $t,u>0$ with sum $T<1$, the deficit is $J(t,T)+J(u,T)-J(T,T)$ where $J$ is the bivariate p-value distribution function. For absolute correlation in $(0,1)$, the chance of the second p-value being at most $T$, conditional on the first p-value, is strictly decreasing. Thus $J(t,T)>(t/T)J(T,T)$ and likewise for $u$. Independence gives equality. Adding independent uniform p-values preserves this classification by [the independent-coordinate identity](../001-050/39-independent.md). Indeed, if $D(t)$ is the deficit for arbitrary masses of sum $T$, adding a mass $s$ gives deficit $(1-T-s)D(t)+\sum_j t_j D(t+s e_j)$.

When merging two distinct close directions, strictness for either choice implies strictness before merging. If both merged systems give equality, all other directions are orthogonal to each other and to both endpoints. The preceding two-line argument with independent additions gives strictness. We may henceforth assume three or four distinct lines with pairwise angles greater than $0.10$.

## 2. Projection at a central observation

Write $\delta=1-\alpha$, $E_i=\{|Z_i|<a\}$, $\rho_{ij}=E[Z_iZ_j]$, $s_{ij}=\sqrt{1-\rho_{ij}^2}$. We have
$$
 z_{\alpha q}^2\ge a^2+z_q^2 \quad(0<q<1).
$$
In fact $f(v)=-\log G(\sqrt v)$ is concave with $f(0)=0$, since $1/(2f'(t^2))=tG(t)/g(t)=\int_0^\infty\exp(-u-u^2/(2t^2))\,du$ increases. Use subadditivity of $f$.

Condition on $Z_i$ in $E_i$ and form $W_j=(Z_j-\rho_{ij}Z_i)/s_{ij}$ for every remaining copy. These residuals have standard normal marginals and are jointly independent of $Z_i$. No successful set can include group $i$. Since $|Z_j|^2\le Z_i^2+W_j^2$, crossing $\alpha k/4$ requires the corresponding residual to cross $k/4$. Thus on $E_i$ original rejection implies the residual rejection event $B_i$ for $n=4(1-w_i)$ tests at level $n/4$, with copies expanded. Write $A$ for acceptance and
$$
 D_i=n/4-\Pr(B_i),\qquad \eta_i=\Pr(B_i\cap A\mid E_i).
$$
Then $\Pr(A\mid E_i)=w_i+D_i+\eta_i$. The first two inclusion-exclusion terms for the events $A\cap E_i$ give
$$
 \frac{\alpha-F}{1-\alpha}\ge\sum_i(D_i+\eta_i)
 -\delta\sum_{i<j}1/s_{ij}. \tag{1}
$$
Indeed $\Pr(E_j\mid E_i)\le 1-G(a/s_{ij})\le\delta/s_{ij}$ by centering the conditional normal and using decreasing density. The two- and three-test results give $D_i\ge0$ for every $i$.

**Conditional implication in any dimension.** The same argument with $4$ replaced by $m$ only needs the lower-dimensional statements at $n/m$. For clarity, suppose all of these statements, including the equality classification, hold for $1\le n<m$. Then for fixed $m\ge3$ the full $m$-test result holds uniformly close enough to 1. For $\alpha\ge0.8$ the merging bound gives separation $\beta_m=1/(m\sqrt{16m/3})$ in dimension $m$. Small maximum absolute correlation $x\le\kappa$ is handled by [the spectral criterion](../051-100/87-regression-simes.md), using spectral bounds $\ell=1-(m-1)\kappa$, $h=1+(m-1)\kappa$ and $h/\ell-1<G(v)/(vg(v))$ for $v=z_{1.6/m}/\sqrt\ell$. This holds for sufficiently small $\kappa>0$.

Otherwise take endpoints $i,j$ of a largest edge and $\lambda=(1+\sqrt{1-\kappa^2})/2<1$. Once $a\le z_{1-1/m}(1-\sqrt{1-\kappa^2}/\lambda)$, projection still works if one copy of $W_j$ is multiplied by $\lambda$, since $s_{ij}z_q/\lambda+|\rho_{ij}|a\le z_q$ for all $q=k/m\le1-1/m$. This modified rejection probability has maximum strictly below $n/m$. It is continuous on the compact set of correlation matrices because all marginal distributions are atomless. It decreases weakly under scaling. At an original equality point the groups are independent. For a group of size $k$ containing the chosen copy, put the group p-value just below $k/m$ but above $(k-1)/m$, so the scaled p-value exceeds $k/m$. Put all other groups above $n/m$. This gives positive probability of losing rejection. Taking the smallest gap over finitely many $n$ gives a uniform positive lower bound on $D_i+\eta_i$ for each endpoint. The overlap term is at most $\delta\binom m2/\sin\beta_m$. This proves the conditional implication. The four-test calculation below makes the gap explicit. It does not supply the four-test input at $4/5$ needed for five tests.

## 3. Quantitative targets for four tests

Set $b=z_{3/4}, c=z_{1/2}, d=z_{1/4}$, so here $d$ denotes a quantile. We have $a<0.00013$. Let $x$ be the largest absolute correlation between distinct lines and $s=\sqrt{1-x^2}>0.099$. When $x\le0.10$, the spectral criterion above applies with bounds $0.7,1.3$ and $v=z_{0.9999/2}/\sqrt{0.7}$. Otherwise take one endpoint $i$ of a largest edge and designate one copy $j$ from the other. For each endpoint it suffices to get $D_i+\eta_i\ge h$ where $2h>6\cdot10^{-4}/s$ by (1).

If $s<0.25$, a successful set using copy $j$ on $E_i$ requires $|Z_j|\ge b$. Omitting that copy gives at most $(n-1)/4$ by projection and the result for at most two tests. Hence $D_i+\eta_i\ge1/4-G((b-0.00013)/0.25)>0.04$, enough. Now assume $s\ge0.25$.

| $x$ | $K$ | $U$ | $V$ | $h$ | Lower bound for $s$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $(0.10,0.20]$ | 0.25 | 1.156 | 0.6777 | 0.00032 | 0.979 |
| $(0.20,0.40]$ | 0.30 | 1.172 | 0.688 | 0.00040 | 0.916 |
| $(0.40,1)$ | 0.30 | 1.240 | 0.731 | 0.00125 | 0.25 |

Each row meets the target for $2h$. For row endpoints $l,r$, we have $\sqrt{1-l^2}\,U+0.00013r<d<U$ and $\sqrt{1-l^2}\,V+0.00013r<c<V$. Thus on $E_i$, $|W_j|<U$ prevents copy $j$ from passing rank one, and $|W_j|<V$ prevents it from passing rank two. For every other copy, projection can only increase the ranks it passes.

## 4. Residual deficits

For a pair at absolute correlation $r$, write $J_{kl}=J(k/4,l/4)$ and
$$
 D_r=2J_{12}-J_{22},\qquad T_r=J_{13}+J_{23}-J_{33}.
$$
These are the deficits for two tests and for three with one copy duplicated. Both exceed $0.0025$ on $0.20\le r\le\sqrt{0.9999}$. To check this, put $\theta=\arccos r$, $d_k=z_{k/4}$ and
$$
 L(u,v)=\exp\left(-\frac{(u+v)^2}{8\cos^2(\theta/2)}
                    -\frac{(u-v)^2}{8\sin^2(\theta/2)}\right),\quad
 M_{kl}=L(d_k,d_l)-L(d_k,-d_l).
$$
The bivariate normal density satisfies $\partial_r f=\partial_{12}f$ by differentiation. Integrating over the four tail quadrants yields $\pi\,dJ_{kl}/d\theta=-M_{kl}$. Both deficits vanish at angle zero. The [interval program](../checks/check_four_high.py) integrates $(M_{22}-2M_{12})/\pi$ and $(M_{33}-M_{23}-M_{13})/\pi$ in steps of $10^{-4}$ from zero to $1.37$. It uses separate endpoint bounds for squared sine and cosine, taking a zero numerator as exact, and zero as a lower bound for a vanishing exponential. The hull of successive cumulative bounds covers each step, since the derivative enclosure applies to every prefix. The lower bounds hold from $0.01$ onward, covering the required range.

For three residuals write $x',y'$ for the largest and second largest absolute correlations, $A'=\arccos x'$.

* When $x'>0.30$ and $A'\ge0.20$, the three angular bands in the [middle interval proof](../573-576/proof.md) cover $A'$. Their respective level intervals containing $0.75$ are $[0.74666379,0.75810400]$, $[0.74789783,0.75409392]$, $[0.74813000,0.75008569]$. On each interval $[l,r]$ the certified bound gives $F(r)<l$. Monotonicity gives $D_i>0.75-l\ge0.00187$.
* When $A'<0.20$ and $0.20\le y'\le\sqrt{0.9999}$, the three-test merging argument at $3/4$ gives $D_i\ge T_{y'}/2>0.00125$, since the other pair deficit is nonnegative.

## 5. Events that lose rejection

Below we use $D_i\ge0$ and bound $\eta_i$ from below. All conditions on residuals are independent of the value of $Z_i$ in the central interval.

If residual absolute correlations are at most $K$, take $d\le |W_j|<U$, of probability at least $(U-d)g(U)$. With two further copies require one absolute value below $c$ and the other below $b$, in either order. Then the residuals reject at rank one while the original tests miss every rank. The deleted group prevents the last crossing. Conditional on $W_j$, the two means are bounded in absolute value by $KU$, the covariance has smallest eigenvalue at least $1-K-2K^2$ by the rank-one regression formula, and determinant at most one. The union of the two rectangles is centrally symmetric and has area $P=8bc-4b^2$ and mean squared radius $M=(8bc(b^2+c^2)-8b^4)/(3P)$. Jensen's inequality for the exponential in the density, applied to a uniform point of the region, gives conditional probability at least
$$
 \frac{P}{2\pi}\exp\left(-\frac{M+2(KU)^2}{2(1-K-2K^2)}\right).
$$
With just one further copy require absolute value below $b$. The corresponding bound is
$$
 L_1=\frac{2b}{\sqrt{2\pi}}\exp\left(-\frac{b^2/3+(KU)^2}{2(1-K^2)}\right).
$$
Either product with $(U-d)g(U)$ exceeds $h$.

If two residuals coincide up to sign and have absolute correlation at most $K$ with the third, use the one-dimensional bound for the duplicate pair when $j$ is outside it. When $j$ lies in the pair, take $c\le|W_j|<V$ and the third absolute value below $b$. The residuals reject at rank two. The original $j$ misses rank two, its partner misses rank one since $V<d$, and the third misses rank three. This event has probability at least $(V-c)g(V)L_1>h$ since $V<U$.

## 6. Remaining nearly coincident residuals

Residuals from distinct original lines have absolute correlation at most $(x+x^2)/(1-x^2)=x/(1-x)$. For the first row this is at most $1/4$. For the second it is at most $2/3$, so the preceding weak case or the pair or triple deficit applies. In the last row two residuals remain to be treated only for correlation above $\sqrt{0.9999}$ in absolute value. Three remain only for $A'<0.20$ and either $y'<0.20$ or $y'>\sqrt{0.9999}$.

Suppose first that $y'<0.20$. If $j$ is outside the closest pair, take $d\le|W_j|<U$ and write one member as $W_k=rW_j+\sqrt{1-r^2}N$ with $|r|<0.20$ and $N$ an independent standard normal. Require $|N|<0.069$. Then $|W_k|<\mu=0.317<b$. The last residual conditional on $W_j,N$ has absolute mean at most $\mu$ since its two regression coefficients are bounded by $0.20$ and 1. Its conditional standard deviation is at most $\sin A'<0.20$ by regression on $W_k$ alone. Requiring absolute value below $c$ gives
$$
 \eta_i\ge(U-d)g(U)(1-G(0.069))(1-G((c-\mu)/0.20))>h.
$$

If $j$ belongs to the pair, orient its partner as $W_k=\cos A'\,W_j+\sin A'\,N$ and write the third residual as $rW_j+H$ with $|r|<0.20$. The centered Gaussian pair $(N,H)$ is independent of $W_j$, with $N$ standard and $\operatorname{Var}H\le1$. At $A'=0$ use an auxiliary independent $N$. Take
$$
 c\le W_j<V,\qquad 0.068<N<2.08,\qquad |H|<0.172,
$$
and the reflected event. Since $c\tan(0.10)<0.068$, we have $c\le W_k<V+0.20\cdot2.08<d$, and $0.20V+0.172<b$. Thus the residuals alone reject at rank two. For two centered Gaussian variables the joint probability of central intervals is at least the product, by conditioning on the first absolute value and using monotonicity. Take half by symmetry and subtract the inner slice. This gives
$$
 \eta_i\ge(V-c)g(V)\left[(\Phi(2.08)-1/2)(1-G(0.172))-(\Phi(0.068)-1/2)\right]>h .
$$
For only two residuals with absolute correlation above $\sqrt{0.9999}$ use this same event without $H$, giving $(V-c)g(V)(\Phi(2.08)-\Phi(0.068))>h$.

Finally if $y'>\sqrt{0.9999}$, two angles have sine below $0.01$ and the third has sine below $0.02$ by the triangle inequality. Take $0.328\le |W_j|<0.346$. Then $|Z_j|\le\sqrt{0.84}\cdot0.346+0.00013<b$. Require the other two standardized innovations given $W_j$ to have absolute values below $0.45$, omitting deterministic ones. Their conditional probability is at least $(1-G(0.45))^2$ by the central interval comparison. Both residual absolute values are between $0.328\sqrt{0.9996}-0.009>b$ and $0.346+0.009<c$. The residuals alone reject at rank three. Hence $\eta_i\ge0.018g(0.346)(1-G(0.45))^2>h$.

This exhausts the cases for both endpoints and proves the claim by (1). The [replay command](../../REPRODUCE.md) includes both the previous angular verification and the new interval comparisons. It also checks 162 label transitions for the three types of events that lose rejection. These calculations depend on the mathematical reductions and have yet to receive independent review.
