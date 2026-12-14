# Three equally weighted two-sided Gaussian tests at every level

Computer-assisted proof draft, 14 December 2026. Independent review is pending.

## Statement and dependencies

Let $Z\sim N_3(0,R)$ for any positive semidefinite correlation matrix, including singular matrices. Put $p_i=2\Phi(-|Z_i|)$ and write the order statistics in increasing order. We obtain
$$
 F_R(\alpha)=\Pr\{\exists k\in\{1,2,3\}:\ p_{(k)}\le k\alpha/3\}\le\alpha
 \quad (0<\alpha<1).
$$
Equality holds precisely for independent p-values, three copies of one p-value, or two copies independent of the third. These correspond, up to signs and permutations, to $I_3$, the all-ones matrix, and a two-by-two all-ones block independent of a singleton. Repeating each coordinate equally many times preserves the event because only the last rank of each group matters. Unequal replication changes the thresholds. The conjecture for arbitrary numbers of tests remains open here.

Use the [lower-level argument](../559-566/proof.md) for $0<\alpha\le0.05$ and the [upper-level argument](../567-572/proof.md) for $0.90\le\alpha<1$. Both include the equality classification. This file supplies the intervening closed range $[0.05,0.90]$. Its main calculation integrates one angular derivative at a time, starting with an independent third observation. A separate comparison covers a pair of almost identical observations.

For context, [Zhang's preprint](https://arxiv.org/abs/2611.02513) includes a result at and near $0.05$ for three tests. A [public working paper](https://github.com/Yolanda101/gaussian-simes-research) lists several trivariate families at every level and a common upper interval for all trivariate matrices. Our calculation uses neither of their certificates. We make no priority claim.

## 1. Coordinates and two-test identities

Permute coordinates and change signs so that
$$
 R_{12}=x\ge R_{13}=y\ge |R_{23}|.
$$
The two largest absolute correlations have a common endpoint. Label it 1 and adjust signs at the other endpoints. Set $A=\arccos x$, $B=\arccos y$, $C=\arccos R_{23}$. The exact constraints are
$$
 0\le A\le B\le\pi/2,\qquad B\le C\le\min(\pi-B,A+B).
$$
Indeed, at fixed $A,B$ positive semidefiniteness places $R_{23}$ between $\cos(A+B)$ and $\cos(B-A)$.

Write $G=2\bar\Phi$, $g=2\phi$, $t=\alpha/3$ and $z_i=G^{-1}(it)$ for $i=1,2,3$. For a pair with absolute correlation $r$, write $J_{ij}=\Pr(p_1\le it,p_2\le jt)$. Define
$$
 D_r=2J_{12}-J_{22},\qquad T_r=J_{13}+J_{23}-J_{33}.
$$
These are the nominal probabilities minus rejection probabilities for two tests with masses $(t,t)$ and $(t,2t)$. At masses $(ut,vt)$ reject if the first p-value is at most $ut$, the second at most $vt$, or both are at most $(u+v)t$. Expanding this union gives the formulas. For $i<j$ the probability of $p_2\le jt$ conditional on $p_1$ is nonincreasing in $p_1$, by the folded normal tail formula. Hence $J_{ij}\ge(i/j)J_{jj}$, strictly if $0<r<1$. Both deficits are positive in the latter case and vanish for $r=0,1$.

Write $D(A,B,C)=\alpha-F_R(\alpha)$. When the third observation is independent,
$$
 I(A):=D(A,\pi/2,\pi/2)=(1-\alpha)D_x+2tT_x.
$$
Indeed, given the first pair, the conditional rejection probability is $t+(1-3t)R_{11}+t(R_{12}+R_{21})$, where $R_{uv}$ in this identity denotes the two-test rejection indicator at masses $(ut,vt)$. This follows by sorting the first two p-values into the four intervals cut out by $t,2t,3t$ and integrating the independent p-value. The [Python audit](../checks/check_three_angles.py) verifies the affine identity for all 16 pairs of labels.

For $x\le0.30$ the weak-correlation argument in the [lower-level proof](../559-566/proof.md) applies at every level. The inverse diagonal bound $35/26<7/5$ and the conditional correlation bound $3/7$ used there depend only on $R$. This gives strictness except at independence.

## 2. Smallest angle at most 0.2 radians

Represent the variables as projections of a standard three-dimensional normal onto three unit vectors. Conditional on the direction, the radius has law $\chi_3$. If a subset of size $j$ has largest unoriented angle $s$ to that direction, the probability that all its p-values are at most $jt$ is
$$
 K_j(s)=H(z_j\sec s),\qquad H(v)=G(v)+vg(v).
$$
Here $H$ is the $\chi_3$ survival function. Use zero for the empty set or $s\ge\pi/2$. The rejection event takes the union over subsets. Each subset requires a lower bound on the same radius, so the conditional probability is the largest of the $K_j$.

Replace the first pair by two copies of its first or second member, with equal probabilities. If a maximizing subset contains both or neither, either replacement preserves its lower bound. Otherwise the subset contains $k=0$ or $1$ other members. Retaining the selected member allows its copy to be included. Retaining the other allows either dropping both or including both with an increase of at most $A$ in the largest angle. Thus for $A\le1/5$ it suffices to verify
$$
 2K_{k+1}(s)\le K_{k+2}(s)+\max\{K_k(s), K_{k+2}(s+1/5)\}. \tag{1}
$$

With $d=G^{-1}(q)$ the derivative of $H(d\sec s)$ in $q$ is $d^2\sec^3s\exp(-d^2\tan^2s/2)$. The second derivative has the sign of $d^2\tan^2s-2$. If $z_{k+2}^2\tan^2s\ge2$, midpoint convexity on $[kt,(k+2)t]$ gives (1), extending continuously at zero.

The [merge check](../checks/check_three_merge.py) starts at $[0.05,0.90]\times[0,1.5708]$ in $(\alpha,s)$. It tests convexity at the upper level and lower angle. Otherwise it bounds the left side of (1) at the upper level and lower angle and the right side at the lower level and upper angle. These are valid bounds by monotonicity. If inconclusive it bisects the longer scaled side, using scales 200000 and 100000 respectively. All 190 and 1163 terminal rectangles for $k=0,1$ pass. See the [log](../results/three-merge-checks.txt).

Averaging gives $D\ge(T_y+T_{|R_{23}|})/2$. This is strict for $0<y<1$. If $y=0$ and $0<x<1$, the independent-third identity gives strictness. If $x=1$ the exact deficit is $T_y$. This establishes all equality cases. Since $\pi/16<1/5$ and $\cos(13\pi/32)<0.30$, it remains to prove strictness on the closed strip $\pi/16\le A\le13\pi/32$.

## 3. Angular derivatives

For now assume positive definiteness. Consider the edge $X,Y$ of correlation $r=\cos C$. Write $W$ for the remaining variable, with correlations $u=\cos A,v=\cos B$ to $X,Y$. Give each p-value a label $0,1,2,3$ according as it falls in $(0,t],(t,2t],(2t,3t],(3t,1]$. Denote the acceptance indicator by $f$. Acceptance requires the three sorted labels to be at least $1,2,3$ respectively. Let
$$
 M_{ij}(w)=f(i,j,w)-f(i-1,j,w)-f(i,j-1,w)+f(i-1,j-1,w).
$$
Evaluating these differences yields the following symmetric table, with the last label $w$ indexing the columns.

| $ij$ | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| 11 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 1 |
| 13 | 0 | 0 | 1 | 0 |
| 22 | 0 | 0 | 0 | $-1$ |
| 23 | 0 | 1 | 0 | 0 |
| 33 | 0 | $-1$ | $-1$ | 0 |

For $\ell=z_i,m=z_j,\epsilon=\pm1$, put
$$
 E_{ij}^{\epsilon}(C)=\exp\left(
 -\frac{(\ell+\epsilon m)^2}{8\cos^2(C/2)}
 -\frac{(\ell-\epsilon m)^2}{8\sin^2(C/2)}
 \right).
$$
Given $X=\ell,Y=\epsilon m$ the law of $W$ is normal with
$$
 \begin{aligned}
 \mu&=P(\ell+\epsilon m)+Q(\ell-\epsilon m),\\
 P&=\frac{u+v}{2(1+r)},\qquad Q=\frac{u-v}{2(1-r)},\qquad
 \sigma=\frac{\sqrt{\det R}}{\sin C}.
 \end{aligned} \tag{2}
$$
Let $L(W)$ denote its label. The derivative is
$$
 g_C:=\pi\partial_C D
 =-\sum_{i,j=1}^3\sum_{\epsilon=\pm1}
 \epsilon E_{ij}^{\epsilon}(C)
 E\big[M_{ij}(L(W))\mid X=z_i,Y=\epsilon z_j\big]. \tag{3}
$$

Indeed, $D$ is the acceptance probability minus $1-\alpha$. For the density $\varphi_R$ we have $\partial_r\varphi_R=\partial_X\partial_Y\varphi_R$. Dividing both sides by the density gives $(R^{-1}Z)_X(R^{-1}Z)_Y-(R^{-1})_{XY}$ in both cases, varying both symmetric entries in $r$. A polynomial times a Gaussian dominates the derivatives locally in the positive definite cone. Integrating twice by parts against the step function gives the jumps at $X=s z_i,Y=h z_j$ with coefficient $shM_{ij}$, for $s,h=\pm1$. In fact, crossing a positive boundary to the right decreases the label, and crossing the negative boundary increases it. Integrate out the remaining coordinate conditionally, combine simultaneous sign reversals and multiply by $-\pi\sin C$. This gives (3).

The conditional masses require only
$$
 \Pr(|W|<w)=\Phi((w-\mu)/\sigma)+\Phi((w+\mu)/\sigma)-1
$$
and differences of these probabilities. For $i<j$ the code includes both threshold orders. Exchanging the thresholds changes the sign of the $Q$ term for $\epsilon=1$ and of the $P$ term for $\epsilon=-1$. The conditional probabilities are even in $\mu$, so reversing the $Q$ term works in both cases.

## 4. An integral from independence

Write $e_{ij}=E_{ij}^+-E_{ij}^-$. In two dimensions the same integration by parts gives $\pi\,dJ_{ij}/dA=-e_{ij}(A)$. As $I(\pi/2)=0$, the independent starting value satisfies
$$
 \pi I(A)=\int_A^{\pi/2}
 \{(1-\alpha)(2e_{12}-e_{22})+2t(e_{13}+e_{23}-e_{33})\}\,d\theta, \tag{4}
$$
with each term evaluated at $\theta$.

Fix $0<A_1\le B_1\le\pi/2$. On the diagonal $(A_1,\theta,\theta)$ the last two partial derivatives coincide by symmetry. Therefore
$$
 \begin{aligned}
 \pi D(A_1,B_1,C)={}&\pi I(A_1)
 -2\int_{B_1}^{\pi/2}g_C(A_1,\theta,\theta)\,d\theta\\
 &+\int_{B_1}^{C}g_C(A_1,B_1,\theta)\,d\theta . \tag{5}
 \end{aligned}
$$
On the diagonal $v=r$, so (2) reduces to
$$
 P=\frac12-\frac{1-u}{2(1+r)},\qquad
 Q=\frac12-\frac{1-u}{2(1-r)},\qquad
 \sigma^2=(1-u)\left(2-\frac{1-u}{1-r^2}\right).
$$

## 5. Covering the angle domain

Set $N=8192$ and $h=\pi/(2N)$. Take
$$
 A\in[ah,(a+w)h],\qquad B\in[bh,(b+w)h],\qquad
 1024\le a\le b,\quad b+w\le N,\quad 0<w\le256.
$$
Only the part with $A\le B$ matters. Use the upper corner $A_1=(a+w)h,B_1=(b+w)h$. Every admissible third angle lies in
$$
 J=[bh,\min\{A_1+B_1,\pi-bh\}],
$$
which contains $B_1$.

**Feasibility.** For $H=(A+B+C)/2$, the identity
$$
 \det R=(\cos(A-B)-\cos C)(\cos C-\cos(A+B))
 =4\sin H\sin(H-A)\sin(H-B)\sin(H-C)
$$
shows that strict triangle inequalities and total angle below $2\pi$ suffice for positive definiteness with angles in $(0,\pi)$. The entire diagonal segment in (5) satisfies these strict conditions. At the upper corner $B_1-A_1=(b-a)h<bh\le C$ and $C\le A_1+B_1$. Only the endpoint $C=A_1+B_1$ can be singular. To compare an actual point with the upper corner, first increase $B$ to $B_1$, then $A$ to $A_1$. Along the way $C\le A+B$ persists and $0\le B-A\le(b+w-a)h<bh\le C$. The angle sum stays below $2\pi$. The path can leave the sorted domain. Its first nonzero movement from a singular point enters the positive definite domain.

The Gaussian probabilities are continuous on the closed domain. Covariance convergence gives weak convergence and every boundary is contained in finitely many marginal level sets of probability zero. The integrands in (3) are bounded. Integrating up to a singular endpoint thus follows by taking limits from the interior. We never need a derivative at the singular matrix.

**Lower sums.** Equations (4) and the diagonal integral in (5) use step $4h$. For the last integral in (5), walk from $B_1$ towards either end of $J$ in segments $J_0$ of width at most $wh$, each subdivided into steps. If a step starts with lower bound $d$ for the slack, has length $lh$, and $g_C$ lies in $[L,U]$ throughout the step, set $v=L$ to the right and $v=-U$ to the left. The endpoint lower bound is $d+lv/(2N)$. The minimum of this bound and $d$ applies throughout that step by the same calculation for a partial step. Taking the minimum over the steps gives a bound $d_0$ on the segment.

Let $U_B$ bound $\pi\partial_B D$ from above on the rectangle with $C\in J_0$ and $U_A$ bound $\pi\partial_A D$ with $B=B_1$. The two displacements described above give
$$
 D(A,B,C)\ge d_0-\frac{w}{2N}\big((U_B)_++(U_A)_+\big). \tag{6}
$$
Only increases in the slack during the move to the corner cost anything in (6). The code uses the same derivative formula (3) after permuting the edges.

**Level intervals.** On each closed interval $[\lambda,\eta]$, check that the lower bound in (6) at $\eta$ exceeds $\eta-\lambda$. The rejection event increases with the level. Thus for all $\alpha\in[\lambda,\eta]$,
$$
 \alpha-F_R(\alpha)\ge\lambda-F_R(\eta)=(\eta-F_R(\eta))-(\eta-\lambda).
$$
There is no monotonicity assumption on the slack.

Start with squares of side 256 in angle indices. When the test is inconclusive, decrease the integration step in $C$ or split the square into four. On a diagonal square retain only children meeting the sorted region in positive area. Their closed boundaries cover the diagonal. Every child gets its own upper corner. A failed coarse test contributes no bound. The minimum square side is 32, the smallest prescribed integration step is 4, and any unresolved case terminates the program with an error. For each level interval on an angle band $[l,r]$ the program also checks twice the area against $(N-l)^2-(N-r)^2$, counting a diagonal square as $w^2$ and another square as $2w^2$. Coverage of the boundary follows from the closed subdivisions.

## 6. Integer enclosures and results

The [table generator](../checks/check_three_angles.py) uses python-flint 0.9.0 at 100 bits, verifying $y\le S f(x)\le y+1$ for every exported function value, with $S=2^{24}$ and integer $y$. The [C++17 verifier](../checks/audit_three_angles.cpp) works in signed 64-bit integers. It forms real intervals with denominator $S$ and accumulates slack with denominator $2NS$. Products round outwards. The square root starts with a hardware estimate and corrects it by integer comparisons to the exact floor. The verifier uses six threads with read-only tables and disjoint result slots.

Cosines on the half-step grid give all trigonometric enclosures by symmetry and monotonicity. In the sine product for the determinant the three triangle differences can be intersected with the nonnegative half-line because only feasible points matter. Tables of $e^{-x^2/2}$ and $\Phi(x)$ use spacing $2^{-14}$ on $[0,8]$, with monotone bounds from adjacent nodes. Beyond 8 the bounds are $[0,1/S]$ and $[1-1/S,1]$, respectively. For a lower bound on $\Phi(x/\sigma)$ take the lower endpoint of $x$ and the upper endpoint of $\sigma$ if that numerator is nonnegative. Otherwise take the lower endpoint of $\sigma$, using probability zero as a lower bound if this scale is zero. Symmetry gives the upper bound.

Levels have denominator $10^8$. For a level step of numerator $q$ the subtracted integer is $1+\lfloor 2NSq/10^8\rfloor$. The code checks consecutive endpoints across each band and checks $q\le 2\cdot10^6$, hence $2NSq<2^{60}$. On all three angle ranges $\sin C>0.19$ and $1\pm\cos C>0.019$ even after table rounding, and likewise for the other angles. Thus the coefficients in (2) have absolute value below 54. Thresholds are below 3. Each raw product for a mean term is smaller in magnitude than $324S^2$. Products for all probability and derivative intervals stay below $1024S^2$, the index numerators for the normal table below $1024 S\cdot 2^{14}$, and the integrated bounds and corrections below $1024 NS$. These fit into signed 64-bit integers.

The [recorded run](../results/three-angle-checks.txt) gives the following lower bounds after deducting the entire width of the level interval.

| $A$ indices | Level intervals | Terminal squares | Remaining lower bound in units of $1/(2NS)$ |
| --- | ---: | ---: | ---: |
| 1024 to 4096 | 145 | 209995 | 109260 |
| 4096 to 5632 | 265 | 160521 | 17907 |
| 5632 to 6656 | 836 | 227795 | 11303 |

Thus $\alpha-F_R(\alpha)\ge11303/274877906944$ on the closed strip of Section 2 for $0.05\le\alpha\le0.90$. There is no such positive uniform bound near the equality cases. Sections 1 and 2 cover all remaining angles, which finishes the middle interval.

For a separate implementation check, Python constructs the mixed differences from the 64 acceptance indicators and evaluates the derivative by summing over all four sign pairs and all ordered thresholds. It uses unrotated regression coefficients and the determinant polynomial. The enclosures at 11 angle triples and eight levels lie within the integer bounds, with additional comparisons on the diagonal and independent paths. This is a spot check. The proof uses the full interval calculation above. A second run with tables generated at 154 bits, GCC undefined-behavior checks and standard library assertions gave the same results.

See the [reproduction instructions](../../REPRODUCE.md). The argument depends on the analytic reductions, the implementations and the numerical library. Independent mathematical review and end-to-end proof-assistant verification are outstanding.
