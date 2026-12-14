# Two upper-level bounds for Gaussian Simes crossings

14 December 2026 · Proof draft · Independent review pending

[中文证明](567-three-overlap.md) · [Guide](README.md) · [Checks](../../REPRODUCE.md)

Let $Z\sim N_m(0,R)$ with an arbitrary positive semidefinite correlation matrix and let $p_i=G(|Z_i|)$, where $G=2\bar\Phi$, $g=2\phi$, $z_q=G^{-1}(q)$. Write $t=\alpha/m$, $\delta=1-\alpha$ and sort the p-values in increasing order.

1. **Three tests.** For $m=3$ and $0.9\le\alpha<1$,
$$
 F=\Pr(\exists k:\ p_{(k)}\le kt)\le\alpha .
$$
Equality occurs exactly for three independent p-values, three identical p-values, or two identical p-values independent of the third.
2. **The last three ranks.** For $m\ge4$ and $0<\delta\le1/(4096m^4)$,
$$
 \Pr(\exists k\in\{m-2,m-1,m\}:\ p_{(k)}\le kt)\le\alpha .
$$
The second statement has no restriction on signs or rank. It leaves out crossings at earlier ranks when none of the final three crosses. For example, the smallest p-value can be below $t$ while all others exceed $\alpha$.

We use a common elementary fact. In a centered Gaussian system the conditional probability of a symmetric convex set in the remaining coordinates, given one coordinate, is even and nonincreasing in the absolute value of that coordinate. Indeed, the conditional vector is a fixed linear image of independent standard normals plus a linear shift. Multiply the standard normal density by the convex constraint indicator in the independent variables and the shift parameter. Integration preserves log-concavity, and symmetry gives the result. See the one-dimensional integration argument in [Note 54, Section 1](../051-100/54-three-high.md). This works for singular systems. In particular, intersections of central coordinate intervals have probability at least the product of their marginal probabilities, by conditioning successively. A central interval for one coordinate reduces the two-sided tail probability of any Gaussian linear form by the same argument.

## 1. Three tests and an overlap identity

Use the four p-value bins $A=(0,t], B=(t,2t], C=(2t,3t], E=(3t,1]$, with subscripts for coordinates. Their indicators are denoted by the same letters. Set $a=z_\alpha,\ b=z_{2t},\ c=z_t$. For a pair of absolute correlation $r$, put $CE_r=P(C_i E_j)=P(E_i C_j)$ by exchangeability, and likewise for other pairs of bins. Here $P$ integrates indicators and their linear combinations.

For each ordering of the indices set $H_{ijk}=P(E_i(B_j-A_j)(C_k+E_k))$. It is nonnegative by the common fact above, applied to the rectangle of cutoffs $a,b$ given coordinate $j$, and comparison of two equally long p-value intervals. Then
$$
 \begin{aligned}
 \alpha-F&=L+\tfrac12\sum_{i,j,k\ {\rm distinct}} H_{ijk},\\
 L&=\sum_{i<j}CE_{|\rho_{ij}|}+\sum_{i<j}P(E_iE_j A_k)+P(E_1E_2E_3)-\delta .\tag{1}
 \end{aligned}
$$
In the second sum $k$ is the remaining index. Indeed acceptance requires at least one $E_i$. Given $E_i$, the two others must accept at cutoffs $t,2t$. The indicator of this pair event equals
$$
 \tfrac12\big((C_j+E_j)+(C_k+E_k)
       +(B_j-A_j)(C_k+E_k)+(B_k-A_k)(C_j+E_j)\big)
$$
by direct expansion. Inclusion-exclusion over $E_i$ subtracts the indicators $E_i E_j(1-A_k)$ for the three pairs and adds back $E_1E_2E_3$. This proves (1).

Relabel so that $x=|\rho_{12}|\ge y=|\rho_{13}|\ge z=|\rho_{23}|$. For $(i,j)=(1,2),(2,1)$ let $r_i=|\rho_{i3}|$ and $M_{ij}=P(E_i(1-E_j)(B_3+C_3))$. In (1) write the three pair probabilities as $P(E_i C_j), P(E_i C_3), P(E_j C_3)$ and replace $\delta$ by $P(E_i)$. Expansion gives
$$
 L=CE_{r_j}-BE_{r_i}+M_{ij}-(AE_x+BE_x)+P(E_iA_jE_3)+P(E_jA_iE_3).
$$
Averaging the two orientations yields
$$
 L\ge \tfrac12(CE_y-BE_y+CE_z-BE_z+M_{12}+M_{21})-(AE_x+BE_x). \tag{2}
$$
Here $CE_r\ge BE_r$ by the same conditional comparison. The [bin check](../checks/check_three_high.py) accounts for the change of orientation before taking expectations.

At $x=1$ the first two p-values coincide. The deficit is then $CE_y-AE_y$ by direct enumeration. This is positive for $0<y<1$ by strict monotonicity of a nondegenerate normal central probability under a nonzero shift, and zero for $y=0,1$. Independence also gives equality directly in (1). Hence take $0<x<1$.

## 2. Separated pairs

We have
$$
 a<0.126,\quad 0.430<b<0.525,\quad 0.967<c<1.037,\quad b-a>0.398 .
$$
Check the quantiles at the endpoints. The difference $b-a$ increases with $\alpha$ since its derivative is $1/g(a)-(2/3)/g(b)>0$. The ratio $g/G$ is increasing, as follows by differentiation using $g(v)>vG(v)$ from tail integration.

Suppose every pair satisfies $s=\sqrt{1-r^2}\ge0.175$. For $u=r^2\le0.93$ we have
$$
 CE_r/\delta\ge t+0.129u+0.069u^2 . \tag{3}
$$
On the two absolute intervals $(0,a),(a,b)$ the joint density relative to independence is
$$
 (1-u)^{-1/2}e^{-u(v^2+w^2)/(2(1-u))}\cosh(rvw/(1-u)).
$$
Drop the hyperbolic cosine factor. Under independence conditioned on the intervals, the mean of $(v^2+w^2)/2$ is at most the uniform mean $(b^2+ab+2a^2)/6<0.063$ because $g$ is decreasing. Jensen gives
$$
 CE_r/(\delta t)\ge(1-u)^{-1/2}e^{-0.063u/(1-u)}
                    \ge1+0.43u+0.23u^2.
$$
The derivative of the difference of logarithms in the second comparison has sign $0.007+0.08791u+0.37551u^2-0.575u^3$. Divided by $u^3$ this polynomial is decreasing, so it suffices to check the endpoints. Now use $t\ge0.3$. For $u>0.93$ we have $0.175\le s<0.265$. Condition on the first coordinate of absolute value less than $a$. Bound the second absolute tail below at $a$ and above at $b$ using shifts of magnitude zero and at most $a$, respectively. Thus
$$
 CE_r/\delta\ge G(0.126/s)-\bar\Phi(0.398/s)-\bar\Phi(0.430/s)>0.44.\tag{4}
$$
The last inequality uses 90 intervals of width $0.001$, taking the positive term at the left endpoint and subtracted terms at the right endpoint.

If any pair satisfies (4), $L/\delta\ge0.44+2t-1>0$. Otherwise put $S=x^2+y^2+z^2$. The sum of the three terms in (3) is at least $\alpha+0.129S+0.023S^2$. For $S\ge0.70$, $0.129S\ge0.0903>\delta-\delta^2$. Use $P(E_1E_2E_3)\ge\delta^3$ to conclude.

For $0<S\le0.70$ put
$$
 l(S)=1-S-2(S/3)^{3/2}>0,\qquad w(S)=(1-S/3)/l(S).
$$
By the arithmetic-geometric mean bound on $xyz$, $\det R\ge l(S)$. Given coordinates $i,j$, the remaining variance is $\det R/(1-\rho_{ij}^2)$. The two-sided tail is smallest at zero mean. Using $P(E_iE_j)\ge\delta^2$ and convexity of $v\mapsto G(c\sqrt v)$ yields
$$
 \sum_{i<j} P(E_iE_j A_k)
 \ge\delta^2\sum_{i<j}G\left(c\sqrt{(1-\rho_{ij}^2)/l(S)}\right)
 \ge3\delta^2G(c\sqrt{w(S)}).
$$
Consequently
$$
 L/\delta\ge0.129S+0.023S^2-\delta(\alpha-3G(c\sqrt{w(S)})). \tag{5}
$$
For $S\le1/4$, $(w(S)-1)/S=(2/3+2\sqrt{S/27})/l(S)$ increases and is less than $1.25$. Since $cg(c)\le g(1)<0.485$, the subtracted term is at most $0.30\cdot0.485\cdot1.25S/2<0.129S$. For $1/4\le S\le0.70$, use 45 intervals $[p,q]$ of width $0.01$. The [program](../checks/check_three_high.py) checks
$$
 0.129p+0.023p^2>H(A-3G(1.037\sqrt{w(q)}))
$$
for $(A,H)=(0.93,0.1),(1,0.07)$ bounding $(\alpha,\delta)$ on either side of $0.93$. This suffices by monotonicity of $w$ and nonnegativity of the subtracted quantity in (5).

## 3. A nearly identical pair

Suppose $0<s=\sqrt{1-x^2}<h=0.175$. For any two tests write $X=Z_i,\ Y=\pm Z_j=rX+dU$ after a sign change, with $U$ independent standard normal, $d=\sqrt{1-r^2}\in(0,h]$. Put $\lambda=d/h$. Then
$$
 (AE_r+BE_r)/\delta\le\bar\Phi(0.398/d)+\bar\Phi(0.430/d)<0.019\lambda .\tag{6}
$$
Use the same upper tail bound as in (4). For $k>h$, $\bar\Phi(k/d)/d$ is increasing by the normal tail bound, so the check is at $d=h$. In $E_i$ take the event
$$
 J=\{a-\min(a,0.38d)<|X|<a,\quad 0.4<\operatorname{sgn}(X)U<0.85\}.
$$
Since $(1-r)a/d=da/(1+r)<0.02$, we have $|Y|>a$. The density ratio $g(a)/g(0)>0.99$ gives
$$
 \Pr(J)/\delta\ge0.99\min(1,0.38d/a)(\Phi(0.85)-\Phi(0.4))
 \ge K\lambda,\qquad
 K=0.99\frac{0.38h}{0.126}(\Phi(0.85)-\Phi(0.4))>0.075 .\tag{7}
$$

Fix $(i,j)=(1,2)$ or $(2,1)$. First suppose $r_i\le0.75$. Use $J$ for this pair with $d=s$. Write $\pm Z_3=r_iX+\eta U+\tau W$ with $W$ independent standard normal, $\tau\ge0,\ \eta^2+\tau^2=1-r_i^2$. On $J$ the conditional mean $\mu=r_i X+\eta U$ satisfies $|\mu|<0.967<c$. If $|\mu|\ge a$, the conditional probability of $a\le|Z_3|<c$ is at least $\Phi(0.84)-1/2>0.29$, taking just the interval on the mean's side. The minimum for a mean inside an interval occurs at either endpoint, and $\tau\le1$. For $\tau=0$ check the point directly. If $|\mu|<a$, then $|\eta|<0.126(1+0.75)/0.4<0.552$, so $\tau>0.36$. The same probability is at least $\Phi(0.841)+\Phi(0.967)-1-2\cdot0.126/(0.36\sqrt{2\pi})>0.29$. Thus $M_{ij}\ge0.29 K\delta s/h>0.021\delta s/h$.

Next suppose $r_i>0.75$ and set $d=\sqrt{1-r_i^2}\in[s,0.662)$. If $d\le h$, (7) for the pair $i,3$ bounds $P(E_i(1-E_3))$ below. Subtracting $AE_{r_i}+2BE_{r_i}$ using (6) leaves $CE_{r_i}-BE_{r_i}\ge(K-0.038)\delta d/h$. If $d\ge h$, bound the central probability at $b$ below with shift $a$ and those at $a,c$ above with zero shift. Then
$$
 \frac{CE_{r_i}-BE_{r_i}}{\delta}
 \ge 2(\Phi((b-a)/d)+\Phi((b+a)/d)-\Phi(a/d)-\Phi(c/d))>0.03 .
$$
Use ten level intervals of width $0.01$ and 487 intervals of width $0.001$ in $d$. Take upper endpoints for $a,c$, a lower endpoint for $b$, and for $d$ the upper endpoint in the first two terms, the lower in the last two. The sum of the first two terms decreases in the shift $a$.

In either case $CE_{r_i}-BE_{r_i}+M_{ij}>0.021\delta s/h$. Equation (2) with (6) yields $L>0.002\delta s/h>0$. This completes the three-test argument, including singular cases.

## 4. Arbitrarily many tests, last three ranks

Take $m\ge4,\ 0<\delta\le1/(4096m^4)$. In the remaining sections reset the notation as follows.
$$
 \beta=(m-1)t,\quad\gamma=(m-2)t,\quad
 E_i=\{p_i>\alpha\},\quad B_i=\{p_i>\beta\},\quad C_i=\{p_i>\gamma\}.
$$
The event $V$ of no crossing at the last three ranks requires at least one $E$, two $B$ and three $C$. On $E_i$ this leaves at least one $B$ and two $C$ among the rest. We have
$$
 P(V\mid E_i)\ge\frac{1}{m-1}\sum_{j\ne i}P(B_j\mid E_i). \tag{8}
$$
Among the other coordinates, zero $B$ gives failure and two or more give success. With exactly one $B_j$ the only failure is that all remaining p-values are at most $\gamma$. For $L$ the other $m-2$ indices, [Note 553, Eq. (1)](../553-558/553-joint-tail.md) gives
$$
 P(E_iB_j,\ p_l\le\gamma\ (l\in L))
 \le (\gamma/\beta)P(E_iB_j,\ p_l\le\beta\ (l\in L)).
$$
The retained fraction is at least $1-\gamma/\beta=1/(m-1)$, proving (8).

For clarity, the comparison used here holds inside any symmetric convex condition of positive probability in the underlying standard Gaussian space. Intersect with a centered ball first. By [Caffarelli contraction, Theorem 1](https://arxiv.org/pdf/1904.06053#page=1) a 1-Lipschitz map transports a standard Gaussian to this normalized restriction. For fixed coordinate signs let $v(u)$ be the restricted probability that all the signed unit projections in $L$ are at least $u$. In the source space the open $h'$-neighborhood of the preimage for $u+h'$ is contained in that for $u$. [Gaussian isoperimetry, Theorem 4](https://www.math.toronto.edu/undergrad/projects-undergrad/Project05.pdf#page=17) gives
$v(u+h')\le\bar\Phi(\bar\Phi^{-1}(v(u))+h')$ when $v(u)>0$. Symmetry gives $v(0)\le1/2$, hence $v(u)\le\bar\Phi(u)$. Increasing normal hazard then gives $v(u+h')/v(u)\le\bar\Phi(u+h')/\bar\Phi(u)$ for $u>0$. Take $u=z_\beta,\ u+h'=z_\gamma$, sum over disjoint signs and let the ball increase to the entire space. Zero probabilities cause no difficulty.

Put
$$
 a=z_\alpha,\quad b=z_\beta,\quad c=z_\gamma,\quad
 h=\frac1{8m^2},\quad d_{ij}=\sqrt{1-\rho_{ij}^2},\quad \epsilon_m=e^{-2m^2}.
$$
Then $a\le2\delta<0.001,\ t\ge0.99/m,\ 1/m\le b<c\le0.7,\ c\ge2/m,\ b-a\ge t$, by $g\le1,\ g(0.001)>1/2,\ \gamma\ge0.49,\ G(0.7)<0.49$. For $v=b,c$, setting $u=\rho_{ij}^2$ gives
$$
 P(|Z_j|<v\mid E_i)\ge(1-G(v))(1+u/8).\tag{9}
$$
For $u\le1/2$ the density and Jensen argument of Section 2 on the central intervals up to $a,v$ bounds the ratio to independence below by
$(1-u)^{-1/2}\exp(-u(a^2+v^2)/(6(1-u)))\ge e^{0.3u}$.
A bivariate central rectangle probability is nondecreasing in absolute correlation $r$. Differentiating the Gaussian density with respect to $r$ gives its mixed spatial derivative, so integrating gives $2(\phi_r(a,v)-\phi_r(a,-v))\ge0$ with $\phi_r$ the joint density. Use continuity at one. Thus the relative increment is at least $0.15$ for $u>1/2$.

For $d=d_{ij}\le2h$,
$$
 P(E_i B_j^c)/\delta\le G((b-a)/d)\le\epsilon_m d/(2h),\tag{10}
$$
interpreted as zero at $d=0$. Use $(b-a)/(2h)\ge3.96m$, $G(v)\le e^{-v^2/2}$ and the tail ratio monotonicity in (6). If $0<d\le h$, the event in (7) still gives
$$
 P(E_i E_j^c)/\delta>0.075 d/h,\tag{11}
$$
since $a<0.38h$ and $(1-r)a/d<0.02$. Also $m\epsilon_m<1/(10^6m^2)$ by checking $m=4$ and differentiating $m^3 e^{-2m^2}$.

Join two indices if $d_{ij}\le h$. If two such edges meet at $i$, let the other ends be $j,k$ with $d=d_{ij}\ge d_{ik}$. We have $d_{jk}\le2d$ since $d_{ij}$ is the operator norm of the difference of the two line projection matrices, by diagonalization on their span. Any of the three in $E$ with both others in $B$ suffices for $V$. At $d=0$ use $E_i$ alone. Otherwise start with $E_i\cup E_j$, apply (10) four times and (11) once, obtaining
$$
 P(V)\ge\delta(1+0.075 d/h-4\epsilon_m d/h)>\delta.
$$

## 5. Disjoint pairs and singletons

The graph now consists of isolated vertices and disjoint edges. Take one representative per group. Write $I$ for their set, $n_i\in\{1,2\}$ for group sizes, and $S=\sum_{i<j,\ i,j\in I}\rho_{ij}^2$. For distinct representatives $d_{ij}>h$. The maximum bivariate density gives
$$
 P(E_i E_j)\le(2a)^2/(2\pi d_{ij})
 \le2\delta^2/d_{ij}\le2\delta^2(1+\rho_{ij}^2/h),
$$
using $\delta\ge2a\phi(a)$ and $1/d=1+(1-d^2)/(d(1+d))$. Inclusion-exclusion through pairs for the events $V\cap E_i$ now gives
$$
 P(V)/\delta\ge\sum_{i\in I}P(V\mid E_i)-\delta m^2(1+16S). \tag{12}
$$

For a singleton use (8) and (9), keeping only increments from other representatives. For a pair let $i'$ be its other member. For any different representative $j$, $E_iB_{i'}C_j$ suffices. Average over $j$ and use (9) and (10). Together these bounds give
$$
 P(V\mid E_i)\ge\frac{n_i}m+\frac{1}{8m^2}\sum_{j\in I\setminus\{i\}}\rho_{ij}^2-\epsilon_m.
$$
Hence
$$
 P(V)/\delta\ge 1+\frac S{4m^2}-m\epsilon_m-\frac{1+16S}{4096m^2}.
$$
For $S\ge1/400$ the last bound exceeds one.

Suppose $S<1/400$ with at least three representatives. Their covariance differs from identity in Frobenius norm by less than $\sqrt{1/200}$. Given $Z_i=v$, $|v|<a$, the remaining representatives are Gaussian of mean $\mu=vr$ and covariance $I_0+H$, where $I_0$ is identity and $r$ is their column of correlations with the selected coordinate. Subtracting $rr^\top$ in the covariance gives $\|\mu\|\le0.001/20$ and $\|H\|_F<\sqrt{1/200}+1/400<0.074$.

If there is a paired representative $i$, take distinct representatives $j,k$ outside its group. Conditional on $Z_i=v$, $Z_j$ has variance between $1-1/400$ and one, so its density exceeds $0.25$ on $[-c,c]$. Also given $Z_j$, the conditional standard deviation of $Z_k$ is at least $0.9$ since $I_0+H\succeq0.92 I_0$ bounds the variance of every regression residual below. At any mean the chance of $|Z_k|\ge c$ is at least $G(0.7/0.9)>0.4$. Thus $P(C_j C_k^c\mid E_i)\ge 2c\cdot0.25\cdot0.4\ge0.4/m$. Use $C_k$ or the disjoint $C_j C_k^c$ in the paired bound. This gives $P(V\mid E_i)\ge2/m+0.4/m-\epsilon_m$ for this group. Use $n_l/m-\epsilon_m$ for the others and conclude from (12).

If all groups are singletons, the probability of any event of the remaining coordinates given $Z_i=v$ differs from independence by less than $0.03$. Indeed, along $N(l\mu,I_0+lH)$, $0\le l\le1$, put $P_l=(I_0+lH)^{-1}$. In standard normal coordinates $W$ at each $l$ the log density derivative is
$$
 \mu^\top P_l^{1/2} W+
 \tfrac12(W^\top P_l^{1/2}HP_l^{1/2}W-\operatorname{tr}(P_l H)).
$$
The terms are centered and orthogonal, and the quadratic part has variance $\operatorname{tr}(P_l H P_l H)/2$ by diagonalization. The integral of the absolute density derivative divided by two is bounded by
$\frac12\sqrt{\|\mu\|^2/0.92+\|H\|_F^2/(2\cdot0.92^2)}<0.03$
by Cauchy–Schwarz. This bounds any event derivative since the density derivative integrates to zero. The spectral bounds justify differentiation under the integral. Integrate over $l$ and average over the central values $v$.

For independent remaining coordinates the probability of at least one $B$ and two $C$ is
$$
 1-\beta^{m-1}-(m-1)(1-\beta)\gamma^{m-2}
 \ge1-27/64-1.01/4>0.32.
$$
Indeed $(m-1)(1-\beta)<1.01$, and $(1-j/m)^{m-j}$ decreases with $m$ at fixed $j=1,2$ by logarithmic differentiation. Thus each $P(V\mid E_i)>0.29$. Apply (12) with $m\ge4$.

## 6. The two remaining pairs

Two representatives force $m=4$ and two pairs, say $\{1,2\},\{3,4\}$ represented by 1 and 3. Here $|\rho_{13}|<1/20$ since $S<1/400$. Relabel the pairs so $d=d_{12}\ge d_{34}$, $d\le h=1/128$. In the merged system $(Z_1,Z_1,Z_3,Z_3)$ write $V_0$ for no crossing at the final three ranks. Its two relevant cutoffs are $2t,4t$. Therefore $P(V_0)\ge\delta$ by the bivariate inequality. To see this, at common cutoff $4t$ the deficit is twice the joint probability of p-values below $2t,4t$ minus the probability both are below $4t$. It is nonnegative by monotonicity of the conditional two-sided tail. We are done if $d=0$.

When within-pair p-value differences do not exceed $t$, the largest crossing must include complete pairs, since otherwise an omitted partner would pass at the next rank. Thus $V_0\setminus V$ requires a within-pair difference exceeding $t$ and also $E_1$ or $E_3$. The p-value function is 1-Lipschitz. After sign adjustment, the within-pair Gaussian differences have standard deviations at most $\sqrt2 d$. A central interval decreases their two-sided tails. Hence
$$
 P(V_0\setminus V)\le4\delta\,G(t/(\sqrt2d))
 \le4\delta G(0.24/(\sqrt2h))\,d/h.
$$

After sign changes put $X=Z_2,\ Y=Z_1=r X+dU$ with independent standard normals $X,U$. Take
$$
 J=\{a-\min(a,0.25d)<|X|<a,\quad 0.30<\operatorname{sgn}(X)U<0.50\}.
$$
Then $a<|Y|<b$ since $(1-r)a/d<0.02$, $a<0.001$ and $b\ge1/4$. As $a<0.25h$, $P(J)\ge0.99\delta(d/h)(\Phi(0.50)-\Phi(0.30))>0.06\delta d/h$. On $J$, the additional condition $a\le|Z_3|<c$ guarantees $V$ and makes the merged system cross at the last rank.

Write $Z_3=qX+eU+\tau W$ with $W$ independent standard normal, $\tau\ge0$. Then $|q|\le|\rho_{13}|+\sqrt2d<0.07$. For $X,U$ in $J$ the conditional mean $\mu$ satisfies $|\mu|<0.501<c$ since $c=z_{\alpha/2}>0.67$. For $|\mu|\ge a$, the required conditional probability is at least $\Phi(0.669)-1/2>0.2$, including $\tau=0$. Otherwise $|e|<1.07a/0.30<0.004$ and $\tau>0.99$. The lower bound $2\Phi(0.669)-1-2a/(0.99\sqrt{2\pi})$ also exceeds $0.2$. Thus
$$
 P(V\setminus V_0)>0.012\delta d/h>P(V_0\setminus V),
$$
as needed.

## Verification scope

The [three-test check](../checks/check_three_high.py) verifies bin identities and the listed bounds in Sections 1–3. The [last-rank check](../checks/check_last_three.py) verifies constants, count vectors up to 40 tests and all 625 bin assignments in Section 6. The arithmetic uses exact integers, rational numbers and Arb at 110 bits via python-flint 0.9.0. See the [first](../results/three-high-level-checks.txt) and [second](../results/last-three-checks.txt) logs. The general rank count is an argument for all $m$ in Section 4. The finite test is a cross-check. These drafts still need independent review of the analytic steps, code and dependencies.
