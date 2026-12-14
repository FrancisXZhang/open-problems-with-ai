# Three two-sided Gaussian Simes tests at every level up to 5%

14 December 2026 · Computer-assisted proof draft · Independent review pending

[中文证明](561-three-low.md) · [Reproduction](../../REPRODUCE.md) · [Guide](README.md)

**Claim.** Let $Z\sim N_3(0,R)$ for an arbitrary positive semidefinite correlation matrix, and set $p_i=2\bar\Phi(|Z_i|)$. For $0<\alpha\le1/20$,
$$
 F=\Pr\{\exists k\in\{1,2,3\}:p_{(k)}\le k\alpha/3\}\le\alpha.
$$
Equality holds exactly for independent p-values, three copies of a single p-value, or two copies independent of the third. In terms of $R$ these are, up to coordinate signs and permutations, $I_3$, the all-ones matrix and the direct sum of a two-by-two all-ones matrix with $I_1$.

[Zhang, Theorem 3.1 and Corollary 3.2](https://arxiv.org/pdf/2611.02513v1#page=7) treat $1/20$ and an explicit neighborhood of that point. Theorem 2.1 treats sufficiently small levels at each fixed dimension. We give a separate argument for the full interval down to zero in dimension three. This draft makes no priority claim. The general conjecture remains open here.

## 1. Four comparisons

Write $t=\alpha/3$, $G=2\bar\Phi$, $g=2\phi$, $z_s=G^{-1}(s)$ and
$$
 a=z_{3t},\qquad b=z_{2t},\qquad c=z_t,\qquad
 h=b^{-2},\qquad u(r)=b\sqrt{\frac{1-r}{1+r}}.
$$
Relabel and change signs so that $R_{12}=x,\ R_{13}=y,\ R_{23}=\zeta$ with $1\ge x\ge y\ge z=|\zeta|$. At $\alpha=1/20$, direct interval bounds give $a>1.95,\ c>2.39,\ h<0.222$. The same bounds hold at smaller levels by monotonicity.

Use four p-value bins $A=(0,t], B=(t,2t], C=(2t,3t], E=(3t,1]$. A word such as $BC$ denotes an ordered pair probability, with a subscript giving the absolute correlation when needed. Each pair is exchangeable. Put $J_{ij}=\Pr(p_1\le it,p_2\le jt)$ for the chosen pair and set
$$
 \begin{aligned}
 D&=AA-BB=2J_{12}-J_{22},& W&=BB+2BC+CC,\\
 T&=AA+AB-BC-CC=J_{13}+J_{23}-J_{33},&
 S&=AC+AE+BE .
 \end{aligned}
$$
Here $D$ is the deficit from $2t$ when either p-value is at most $t$ or both are at most $2t$. Likewise $T$ is the deficit from $3t$ when one p-value has cutoff $t$, the other $2t$, and both can qualify at $3t$. Both deficits are nonnegative and strictly positive for $0<r<1$. Indeed the conditional probability of crossing a fixed absolute Gaussian threshold increases with the other absolute coordinate by the two normal tails formula. Thus $J_{ij}\ge(i/j)J_{jj}$ for $i<j$, strictly in the interior. Independence and duplication give zero deficits.

$W_r$ is nondecreasing. At correlation $s>0$ generate each coordinate with loading $\sqrt{s}$ on a common standard normal and independent residuals. If $f$ is the conditional probability of $B\cup C$ given that factor, then $W_s=Ef^2$. Mix the factor with independent standard noise retaining coefficient $\sqrt{r/s}$ for $0\le r\le s$. The second moment of the conditional average of $f$ given this mixture is $W_r$, at most $W_s$ by Jensen.

For a pair let $U_j$ be the expected entry of matrix $M_j$ minus $3t$, in bin order $A,B,C,E$, where
$$
 M_1=\begin{pmatrix}1&1&1&2\\1&3&1&0\\1&1&1&0\\2&0&0&0\end{pmatrix},
 \qquad
 M_2=\begin{pmatrix}1&1&1&2\\1&1&1&1\\1&1&1&0\\2&1&0&0\end{pmatrix}.
$$
Then
$$
 F-3t\le W_z-D_x-D_y, \tag{2}
$$

$$
 F-3t\le S_x-(T_y+T_z)/2, \tag{3}
$$

$$
 3(F-3t)\le U_{j,x}+U_{j,y}+U_{j,z}\qquad(j=1,2). \tag{4}
$$
Indeed, for the rejection indicator $I$ and counts $N_A,N_B$, define $K$ by
$$
 I=N_A-\binom{N_A}{2}+\binom{N_B}{2}+K,\qquad
 F-3t=EK-D_x-D_y-D_z. \tag{5}
$$
$K$ is positive only for $AAA,CCC,BCC$ and their permutations, where it is 1. Keeping only the restrictions on coordinates 2 and 3 bounds $EK$ by $AA_z+CC_z+2BC_z=W_z+D_z$. For (3) replace the first two tests by two copies of the first or two copies of the second and average the indicators. The original can exceed this average only by $1/2$ and only for unordered bins $AC,AE,BE$ of the first two. The two replacements have deficits $T_y,T_z$. For (4) the three entries of each matrix sum to at least $3I$ pointwise. The [local check](../checks/check_three_audit.py) verifies all these comparisons on the 64 bin triples.

## 2. Weak dependence

We include the equal-weight specialization of [Note 88](../051-100/88-three-squares.md). Suppose $x\le0.30$. Then $R$ is positive definite by diagonal dominance and $\lambda_i=(R^{-1})_{ii}\le(1-2(0.3)^2/0.7)^{-1}=35/26< L=7/5$ by a Schur complement. Put $e=L-1$.

For each $i$ force $p_i=0$ and let $Q$ be $t$ times the largest qualifying rank. Restoring $p_i$, the test is selected exactly when $p_i\le Q$, and then the rank remains $Q/t$. This follows by considering the largest subset whose members all pass at its size times $t$. Thus $I$ is the sum over $i$ of $H_i=t\mathbf1_{\{p_i\le Q\}}/Q$. Write $X_i=Z_i^2/2$, $A_0=a^2/2,\ B_0=b^2/2$, $C_q(v)=\min(1,G(\sqrt{2v})/q)$, $U=C_t-C_{2t}$, $V=C_t-C_{3t}$. Here $0\le U\le V$. In this section $E_v$ denotes conditioning on $X_i=v$. Integration by parts gives
$$
 \frac{t-EH_i}{t}=\int_{A_0}^\infty
 \left.\partial_v E_v[C_t(w)-C_Q(w)]\right|_{v=w}\,dw .
$$
Indeed $EH_i/t$ integrates $-C'_q(w)$ against $\Pr_w(Q=q)$ and sums over $q$. The boundary term at zero is 1. The conditional probability derivatives are $O_R(v^{-1/2})$ by differentiating a translated normal density. For the two other indices $j,k$ the expectation inside equals $V(w)$ times the probability of $X_j,X_k\ge A_0$, plus $U(w)$ times the sum of probabilities of $X_j\ge B_0,X_k<A_0$ and its swap.

Write $r=R_{ij},s=R_{ik},d=R_{jk}$, $p=r^2+s^2-2drs$, $l=(r,s)^\top$ and
$$
 S_0=\begin{pmatrix}1-r^2&d-rs\\d-rs&1-s^2\end{pmatrix}.
$$
Let $f$ be the joint density of the sum of three independent copies of the vector of half-squares. Its marginal is $h_3(v)=2\sqrt v e^{-v}/\sqrt\pi$. Write $f_v(y,z')=f(v,y,z')/h_3(v)$ in order $i,j,k$. In the three copies rotate the first vector to $(\sqrt{2v},0,0)$, leaving the residual covariance $S_0$ in each copy. Then the derivative in $v$ of the **original** conditional pair density is
$$
 -(r^2\partial_y+s^2\partial_{z'}+p\partial_y\partial_{z'})f_v .
$$
To see this, for $T_0=\operatorname{diag}(a',b')$ the conditional Laplace transform is
$\det(I_2+S_0T_0)^{-1/2}\exp(-v l^\top T_0(I_2+S_0T_0)^{-1}l)$ by completing the square. The transform of $f_v$ has the determinant power $-3/2$ with the same exponential. Differentiating the first transform gives the second times $-(r^2a'+s^2b'+pa'b')$. Uniqueness gives the identity. In spherical coordinates $f_v$ has factors $\sqrt{y z'}$ times a smooth angular integral in the two radii with Gaussian decay. It vanishes on the axes, and each first or mixed derivative shown is integrable, with at most inverse square root singularities in each variable. This justifies the integrations by parts.

Integrating over the three regions above gives the integrand at $w=v$
$$
 -pV f_v(A_0,A_0)+L_j+L_k,
$$
where $L_k$ interchanges $j,k$, their coordinates and $r,s$, and
$$
 \begin{aligned}
 L_j={}&r^2U\int_0^{A_0} f_v(B_0,z')dz'+pU f_v(B_0,A_0)\\
 &+s^2\left(V\int_{A_0}^\infty f_v(y,A_0)dy
               -U\int_{B_0}^\infty f_v(y,A_0)dy\right).
 \end{aligned}
$$
For fixed other coordinates the density $f$ in coordinate $j$ is $\sqrt y e^{-\lambda_j y}$ times a positive nondecreasing function of $\sqrt y$. Pair opposite directions of the $j$th sphere in the Gaussian density to replace its cross terms by a hyperbolic cosine. Hence $f_v(y,A_0)\ge f_v(A_0,A_0)e^{-\lambda_j(y-A_0)}$ for $y\ge A_0$. Discard the first term of $L_j$ and split the last integrals at $B_0$. With $d_j=p-s^2/\lambda_j=(r-ds)^2/(1-s^2)$ this yields
$$
 L_j\ge f_v(A_0,A_0)
 \left(\frac{s^2}{\lambda_j}V+d_j U e^{-\lambda_j(B_0-A_0)}\right).
$$
Similarly $d_k=p-r^2/\lambda_k$. The elementary tail bounds $w\le g(w)/G(w)\le w+1/w$ for $w>0$ follow by integration by parts. Thus $B_0-A_0\le\log(3/2)$.

Put $W(v)=f_v(A_0,A_0)$ and $\tau=\log(\alpha/G(\sqrt{2v}))$. Then
$$
 \frac{dv}{d\tau}=m(\sqrt{2v}),\qquad
 m(w)=\frac{wG(w)}{g(w)}=\int_0^\infty e^{-s-s^2/(2w^2)}ds
$$
is nondecreasing and at most one. The same sphere argument in coordinate $i$ shows $e^{(\lambda_i-1)v}W(v)$ is nondecreasing. Consequently $W(v)(dv/d\tau)e^{e\tau}$ is nondecreasing, as is $U/V$ by the explicit cutoffs. Take their nonnegative covariance under the measure proportional to $V e^{-e\tau}d\tau$. All integrals converge by the exponential decay of $V$ in $\tau$ and the bound $W(v)=O_R(\exp(C_R\sqrt v))$. This gives
$$
 \frac{\int_{A_0}^\infty U W\,dv}{\int_{A_0}^\infty V W\,dv}
 \ge\frac{\int_0^\infty U e^{-e\tau}d\tau}{\int_0^\infty V e^{-e\tau}d\tau}
 =\frac{(2/3)^e-(1/3)^e}{1-(1/3)^e},
$$
by integrating the two pieces of each minimum. Thus $t-EH_i$ is at least $t\int_{A_0}^\infty VW\,dv>0$ times
$$
 p-(1-T_*)(d_j+d_k),\qquad
 T_*=(2/3)^L\frac{(2/3)^e-(1/3)^e}{1-(1/3)^e}>0.328 .
$$
To bound the sum, $\sqrt{\det R}\,S_0^{-1/2}l$ has squared norm $p$ and squared projections $d_j,d_k$ onto the normalized columns of $S_0^{-1/2}$, by direct inversion. The absolute inner product of the two unit vectors is $\theta=|d-rs|/\sqrt{(1-r^2)(1-s^2)}\le3/7$. Their Gram matrix has largest eigenvalue $1+\theta$. Hence $d_j+d_k\le(1+\theta)p$, giving a strictly positive deficit whenever $p>0$. A nonzero edge gives such an index. At independence each share has expectation $t$ by conditioning on the other two p-values.

## 3. A nearly coincident pair

Suppose $u(x)\le0.13$ and $\beta=\arccos x$. Then $b\tan\beta=2u(x)/(1-hu(x)^2)<p_0=0.27$. Represent the tests by three unit projections of a standard Gaussian in dimension three, allowing a lower-dimensional span. Conditional on its direction, the success probability of a subset of relative size $q$ and maximum unoriented angle $s$ from that direction is
$$
 K(q,s)=\Pr\{\chi_3\ge d_q\sec s\},\qquad d_q=z_{\alpha q}.
$$
Set this to zero at $q=0$ or $s\ge\pi/2$. All events are lower bounds on the same radius, so the rejection probability is their maximum.

Replace the closest pair by two copies of either member, chosen with equal probabilities. A maximizing subset using both or neither retains at least its probability under either replacement. If it uses exactly one member, let $v=0$ or $1/3$ be the fraction outside the pair in that subset, $w=2/3,\ Q=v+w$, and $f(q)=K(q,s)$. The original probability is $f(v+w/2)$. The two new probabilities are at least $f(Q)$ and $\max\{f(v),K(Q,s+\beta)\}$, respectively, by the triangle inequality on unoriented lines.

For $s<\pi/2$,
$$
 f'(q)=\alpha d_q^2\sec^3s\,e^{-d_q^2\tan^2s/2}
$$
and $f''$ has the sign of $d_q^2\tan^2s-2$. The minimum of the secant $(f(Q)-f(q))/(Q-q)$ on $[v,Q]$ is at an endpoint. The sign of its derivative is that of $f(Q)-f(q)-(Q-q)f'(q)$, which vanishes at $Q$ and has derivative $-(Q-q)f''(q)$, changing at most from negative to positive. Thus the secant cannot first decrease and then increase. Taking endpoint limits gives
$$
 2f(v+w/2)\le f(Q)+\max\{f(v),f(Q)-wf'(Q)\}.
$$
Write $d=d_Q\in[a,b]$. If $\tan s\ge\sqrt2/d$, convexity suffices using $f(v)$ and $f(Q)$. Otherwise $s+\beta<\pi/2$ and the angle addition formula gives
$$
 \frac{\sec(s+\beta)}{\sec s}-1
 \le\frac{p_0^2/2+\sqrt2 p_0}{d^2-\sqrt2 p_0}.
$$
Use the decreasing $\chi_3$ density above $d$ and the normal tail bound to obtain
$$
 \frac{K(Q,s)-K(Q,s+\beta)}{f'(Q)}
 \le Qd\frac{g(d)}{G(d)}
 \left(\frac{\sec(s+\beta)}{\sec s}-1\right)
 \le\frac{(1+1/1.95^2)(p_0^2/2+\sqrt2p_0)}{1-\sqrt2p_0/1.95^2}
 <0.60<w .
$$
Averaging over directions gives $F\le3t-(T_y+T_z)/2$. At $x=1$ the exact deficit is $T_y$, zero just at $y=0,1$. For $0<x<1$ and $y>0$ we have $T_y>0$. If $y=z=0$ then the third test is independent. Summing the four bins of this test gives $\alpha-F=(1-\alpha)D_x+2tT_x>0$ for $0<x<1$, also a case of [Note 39](../001-050/39-independent.md).

## 4. Pair probabilities when $0.13\le u(x)\le0.8$

For $k\in(0,3]$ put
$$
 \Delta_k=\frac{b^2-z_{kt}^2}{2}=\int_2^k m(z_{vt})\,\frac{dv}{v},
 \qquad v_k=z_{kt}/b=\sqrt{1-2h\Delta_k}.
$$
The identity follows by differentiating the quantile. As $h$ increases, $m(b)$ decreases, and $\Delta_k$ increases for $k<2$ and decreases for $k>2$. At $h=0$ use the limits $1,\log(k/2)$ by dominated convergence.

For $k\le l$ let $e_{kl}=k-J_{kl}/t$. For a standard normal pair of correlation $\cos\beta$ write $J^+(\beta)=2\Pr(X\ge z_{kt},Y\ge z_{lt})$. The bivariate density satisfies $\partial_\rho\varphi_\rho=\partial_X\partial_Y\varphi_\rho$ by differentiation. On compact subintervals of $(-1,1)$ a Gaussian times a polynomial dominates the derivatives. Integrate over the upper quadrant beyond the thresholds to get
$$
 \frac{d J^+}{d\beta}=-\frac1\pi\exp\left(
 -\frac{(z_{kt}+z_{lt})^2}{8\cos^2(\beta/2)}
 -\frac{(z_{kt}-z_{lt})^2}{8\sin^2(\beta/2)}\right).
$$
$J_{kl}=J^+(\beta)+J^+(\pi-\beta)$ equals $kt$ at zero by continuity. It is nonincreasing up to $\pi/2$ by comparing the two derivative magnitudes. Substitute $s=b\tan(\beta/2)$ and factor out $\exp(-(z_{kt}^2+z_{lt}^2)/4)$ to obtain
$$
 e_{kl}(u)=C_0\int_0^u
 \frac{e^{-A_1s^2-B_1/s^2}-e^{-A_1/(hs)^2-h^2B_1s^2}}{1+hs^2}\,ds,\tag{6}
$$
where
$$
 A_1=(v_k+v_l)^2/8,\quad B_1=(\Delta_l-\Delta_k)^2/(2(v_k+v_l)^2),\quad
 C_0=\frac{4e^{(\Delta_k+\Delta_l)/2}}{\sqrt{2\pi}\,m(b)}.
$$
The second exponential is zero at $h=0$. Omit $B_1/s^2$ if $B_1=0$. The identities for the comparisons are
$$
 \begin{aligned}
 D/t&=e_{22}-2e_{12},&W/t&=2-e_{11}-e_{33}+2e_{13},\\
 T/t&=e_{33}-e_{13}-e_{23},&S/t&=e_{12}+e_{23}-e_{13},\\
 U_1/t&=2-e_{33}-2e_{11}-2e_{22}+4e_{12}+4e_{13},&
 U_2/t&=-e_{33}+2e_{13}+2e_{23}.
 \end{aligned}
$$

The [inner check](../checks/check_three_inner.py) uses 222 closed intervals of width $0.001$ in $h$. Enclose $m,\Delta_k$ using both endpoints. Bound (6) on entire integration panels of width $0.001$ and multiply by panel width. At right endpoint $v$ the second exponential lies between zero and $\exp(-A_1/(h_{\max}v)^2)$. Use $[0,\exp(-B_1/v^2)]$ for the first exponential on the initial panel if $B_1>0$. Round cumulative bounds out to multiples of $10^{-6}$. Monotonicity of $e_{kl}$ now bounds each of 635 bins of width $0.002$ from $0.130$ to $1.400<b$.

For $u(z)\ge1.4$ the maximum $W_z$ is bounded by the value at 1.4. This is strictly smaller than the minimum bound for $D_x$ throughout this region, so (2) suffices. Otherwise the three bin indices are nondecreasing, the first in the first 335 bins. The program bounds each rectangular block by the minimum lower bounds for $D,T$ and maximum upper bounds for $W,S,U_1,U_2$ along each axis. It trims endpoints incompatible with ordering and bisects the longest side unless one of (2)–(4) is strictly negative on the entire block. Counting triples by their middle index in each accepted block recovers $\binom{637}{3}-\binom{302}{3}$ in each level interval, the total number of ordered triples with repetitions and the stated first-index constraint. The [record](../results/three-inner-checks.txt) has no unresolved blocks.

## 5. Normalized density bounds

For $0\le r<1$ use
$$
 \lambda_r=r/(1+r),\qquad N_r=e^{\lambda_r b^2}/(2\sqrt{1-r^2}),\qquad Q_r(v)=e^{-\lambda_r\Delta_v}.
$$
For positive correlation, the same-sign contribution to the density of the p-values at $vt,wt$, divided by $N_r$, is exactly
$$
 Q_r(v)Q_r(w)\exp\left(-\frac{r(l-m')^2}{2(1-r^2)}\right),
 \qquad l=z_{vt},\quad m'=z_{wt}.
$$
Divide the Gaussian density by $g(l)g(m')$ and sum both same-sign quadrants. Opposite signs contribute this expression times $e^{-2rlm'/(1-r^2)}$. Negative correlation swaps the two cases. Integrating in $v,w$ introduces $t^2$.

Use a box $\ell\le r\le R_*$, $h_0\le h\le h_1$ with $h_1>0$. Write $\lambda_-=\lambda_\ell,\lambda_+=\lambda_{R_*}$. On $[1,3]$, $Q_r$ is convex by convexity and positivity of the absolute normal quantile and composition with squaring and exponentiation. Two trapezoids on each interval and monotonicity of $\Delta$ yield
$$
 \begin{aligned}
 \int_1^2 Q_r(v)dv&\le p=(e^{-\lambda_+\Delta_1(h_0)}+2e^{-\lambda_+\Delta_{1.5}(h_0)}+1)/4,\\
 \int_2^3 Q_r(v)dv&\le q=(1+2e^{-\lambda_-\Delta_{2.5}(h_1)}+e^{-\lambda_-\Delta_3(h_1)})/4 .
 \end{aligned}
$$
If both absolute coordinates exceed $a$ or both exceed $b$, the smaller sign contribution relative to the larger is at most, respectively,
$$
 \eta_a=\exp\left(-\frac{2\ell(1-2h_1\Delta_3(h_0))}{h_1(1-\ell^2)}\right),
 \quad \eta_b=\exp\left(-\frac{2\ell}{h_1(1-\ell^2)}\right).
$$

For the larger contribution $AA^+$ integrate the negative derivative of $J^+$ with equal cutoffs $c$ from $\arccos r$ to $\pi$. With $V=c\tan(\beta/2)$, $u_c=c\sqrt{(1-r)/(1+r)}$, this is $2ce^{-c^2/2}/\pi$ times $\int_{u_c}^\infty e^{-V^2/2}/(c^2+V^2)\,dV$. Substitute $s=(V^2-u_c^2)/2$ and use $t=g(c)m(c)/c$ to get
$$
 \frac{AA^+}{N_rt^2}
 =\frac{(1+r)^2e^{-2\lambda_r\Delta_1}}{m(c)^2}
 \int_0^\infty\frac{e^{-s}\,ds}{\sqrt{1+2s/u_c^2}\,(1+(1+r)s/c^2)} .\tag{7}
$$
Take $G_*\ge h(1+r)/(1-r)$ and $H=1-2h_0\Delta_1(h_1)\le c^2/b^2$. Bound the prefactor below with $\ell,\Delta_1(h_1),m(c(h_0))$ in place of $r,\Delta_1,m(c)$, taking $m=1$ at zero. Use $1/u_c^2\le G_*/H$ and $(1+r)/c^2\le h_1(1+R_*)/H$. Drop the integral beyond 10. The reciprocal of the denominator is convex as the product of two positive decreasing convex functions. On 50 equal panels use its value at the mean with respect to $e^{-s}ds$ times that measure's mass, a lower bound by Jensen. Call the resulting lower bound on (7) $L_0$. Hence
$$
 \frac{D_r}{N_rt^2}\ge d=\max\{0,L_0-(1+\eta_b)p^2\},\qquad
 \frac{W_r}{N_rt^2}\le w=(1+\eta_a)(p+q)^2. \tag{8}
$$
For $r'\le r,\ r'\le R'<1,\ r\ge\ell$, monotonicity gives
$$
 \frac{N_{r'}}{N_r}\le\mathcal R(R',\ell;h_1)
 =\min\left\{1,\sqrt{\frac{1-\ell^2}{1-R'^2}}\exp((\lambda_{R'}-\lambda_\ell)/h_1)\right\}.
$$
If the endpoints overlap the minimum equals 1. Otherwise the exponential is largest at $h_1$.

### Case $x\ge0.75,\ u(x)\ge0.8$

The [outer check](../checks/check_three_outer.py) covers $0.75\le r<1$ and $0<h(1+r)/(1-r)\le25/16$ with widths $0.005,1/64$, respectively. Recover $h$ by multiplication by $(1-r)/(1+r)$ using outward endpoints rounded out to units of $10^{-5}$ and intersect with $[0,0.222]$. The boundary $r=1$ is used only in bounds. All 5,000 boxes satisfy $d>2.15,\ w-d<2.10$. This covers $x$, and $y$ when $y\ge0.75$ since $u(y)\ge u(x)$. For $y<0.75$ use widths $0.005$ in $y$ and $0.006$ in $h$, taking $G_*=h_1(1+R_*)/(1-R_*)$. All 5,550 boxes give $\mathcal R(R_*,0.75;h_1)(w-d)<2.10$. A negative $w-d$ already suffices. Thus $D_x>2.15 N_xt^2$ and $W_y-D_y<2.10 N_xt^2$. Since $W_z\le W_y$, (2) gives the strict inequality.

## 6. Case $0.30\le x\le0.75$

Use (8) on each edge with the same choice of $G_*$ as for $y<0.75$. With subscripts $-,+$ indicating lower and upper endpoints set
$$
 B_*=\frac{d_x}{\mathcal R(z_+,x_-;h_1)}
     +\frac{d_y}{\mathcal R(z_+,y_-;h_1)}
 \le \frac{D_x+D_y}{N_z t^2}.
$$
If $B_*>w_z$ use (2). If $\zeta<0$ and $x_-^2+y_-^2+z_-^2+2x_-y_-z_->1$, the determinant is negative throughout the box. Otherwise we bound $EK/(N_zt^2)$ in (5) directly.

Given $Z_2,Z_3$, $Z_1$ is normal, possibly degenerate, with
$$
 \begin{aligned}
 P&=(x+y)/(1+\zeta),\qquad H=(x-y)/(1-\zeta),\\
 \mu&=P(Z_2+Z_3)/2+H(Z_2-Z_3)/2,\\
 \sigma^2&=1-(x+y)^2/(2(1+\zeta))-(x-y)^2/(2(1-\zeta)).
 \end{aligned}
$$
These follow by projection on the sum and difference. Both individual coefficients are nonnegative since $y\ge x\zeta$. Bound $P,H$ above by $\widehat P,\widehat H$ using $x_++y_+,1+\zeta_-$ and $x_+-y_-,1-\zeta_+$, respectively, with signed endpoints. Obtain a lower bound $\sigma_-$ by the same substitutions and take zero when positivity cannot be certified. For $d\ge d_0>0,\ |\mu|/d\le v,\ \bar\Phi(d_0)\le\delta$ the conditional probability of $|Z_1|\ge d$ is bounded by
$$
 L(v;d_0,\delta)=
 \begin{cases}
 1,& v\ge1,\\
 \min\{1,\bar\Phi(d_0(1-v))+\delta\},& v<1.
 \end{cases}
$$
This uses $\sigma\le1$ on the two tails and includes $\sigma=0$ by inspection.

Separate equal and opposite signs of coordinates 2 and 3, denoted $+,-$. First omit the smaller sign multiplier. For $AAA$, $\Delta_v\ge\log(v/2)$ when $0<v\le1$. Thus $Q_z(v)\le(2/v)^{\lambda_{z_+}}$ and the product bound integrates to $A_*=(1+z_+)^2\,2^{2\lambda_{z_+}}$ over the unit square. The part with at least one of these two absolute coordinates above $M=z_{t/25}$ costs at most $A_*\eta$ where $\eta=2(1/25)^{1/(1+z_+)}$ by integration over the two strips. Since $M^2-c^2\le2\log25$ and $c>2.39$, $M/c<1.47$. In $[c,M]$ the respective bounds for $|\mu|/c$ are
$$
 u_+=1.47\widehat P,\qquad u_-=0.235\widehat P+1.235\widehat H .
$$
Use the nonnegative coefficients for equal signs and bound the sum and difference separately for opposite signs.

For $CC$ on the last two coordinates, the first must fall in $B\cup C$ to contribute positively, and for $BC,CB$ the first must fall in $C$. These correspond to absolute intervals $[a,c]$ and $[a,b]$, enlarging endpoints if needed. We have $c-a<0.44,\ b-a<0.17,\ c/a<1.23$. Indeed $g/G$ is increasing by differentiation and $g(w)/G(w)\ge w$, so the largest widths for these fixed tail ratios occur at $1/20$. Thus the corresponding bounds for $|\mu|/a$ when the last two absolutes lie in $[a,c]$ are
$$
 v_+=1.23\widehat P,\qquad v_-=0.115\widehat P+1.115\widehat H .
$$
Put $L_1=L(v_\pm;1.95,0.026)$. For $\sigma_->0$ the folded conditional density on $[a,c]$ is bounded by $(\phi(0)+\phi(1.95))/\sigma_-$ since one side is at least $a$ away from the mean. Hence take
$$
 C_1=\min\{L_1,0.204/\sigma_-\},\qquad C_2=\min\{L_1,0.079/\sigma_-\}
$$
for the two intervals, using $L_1$ for both if $\sigma_-=0$.

With $p,q,\eta_a$ for the edge of magnitude $z$ in Section 5, take $(j_+,j_-)=(1,\eta_a)$ for nonnegative $\zeta$ and $(\eta_a,1)$ otherwise. Keeping just the positive part in (5) gives
$$
 \frac{EK}{N_zt^2}\le
 \sum_{\pm}j_\pm\left(A_*\min\{1,L(u_\pm;2.39,0.009)+\eta\}
                       +C_1q^2+2C_2pq\right).
$$
Evaluate $C_1,C_2$ separately for each sign class.

The [outer check](../checks/check_three_outer.py) divides $[0,0.222]$ into 19 intervals of width $0.012$ with the last shortened. Use width $0.015$ for each ordered absolute correlation and both choices of sign. The comparison $B_*>w_z$ applies to both signs at once. Of 781,280 signed boxes, 699,346 pass that comparison, 79,847 have the last display strictly below $B_*+d_z$, and 2,087 are excluded by determinant. The [record](../results/three-outer-checks.txt) leaves zero unresolved. This proves the strict bound in this region.

## 7. Scope of the computation

Sections 2–6 cover the full parameter range with overlap. Section 2 is positive definite, Section 3 uses a three-dimensional representation even at lower rank, Sections 4 and 5 use only nondegenerate pairs, and Section 6 allows zero conditional variance. The equality cases therefore follow directly. Repeating each of the three tests equally often preserves the event by checking the last rank in each block. Unequal multiplicities and unrestricted higher dimensions require further arguments.

The interval checks use python-flint 0.9.0 with Arb at 100 bits and assertions enabled. The [local audit](../checks/check_three_audit.py) checks constants at 120 bits, the bin inequalities and affine identities by integer arithmetic, and independently evaluates
$$
 e_{kl}=\frac1t\int_{z_{kt}}^\infty g(v)\Pr\{|N(rv,1-r^2)|<z_{lt}\}\,dv
$$
at three levels $0.05,0.001,10^{-10}$ and five values $u=0.18,0.45,0.79,1.12,1.40$. Acb integrates up to 12 with the remainder in $[0,G(12)/t]$. All 90 enclosures fit inside the corresponding angular bounds, and six parameter points also agree with the two density bounds. See the [log](../results/three-audit-checks.txt). These extra integrals are spot checks. The full-interval argument relies on (6)–(8), the covering programs, the numerical libraries and the analytic reductions. A complete proof-assistant verification and independent expert review are outstanding.
