# Random masses at the critical scale

[Overview](README.md) · [Next, the minimum](minimum.md)

Proof draft for [615](615-critical-density.md) through [620](620-endpoint-example.md). The general Gaussian inequality is open in these notes.

## 1. A density on a simplex

With positive masses $v_i$ of sum $1-y<1$, reject if some nonempty set $S$ has $p_i\le v(S)=\sum_{j\in S}v_j$ for every $i\in S$. Equivalently the cumulative mass at or below some $s>0$ is at least $s$. Write $F(v)$ for this probability and $B(v)=(1-F(v))/y$. Ordinary Simes uses $v_i=\alpha/m$.

Replicate each of $d$ original tests $k_i$ times and add $n=m-\sum k_i$ independent uniform p-values independent of the originals. Let $t=\alpha/m$ and $\delta=1-\alpha$. By [the random mapping identity](../603-606/603-random-mapping.md), each added label independently points to any label with probability $t$ each or to 0 with probability $\delta$. Assign its mass to the original root it reaches, or to 0 if it reaches 0 or a cycle. The full normalized acceptance is $\mathbb E B(v)$ at the resulting original masses.

For $l_i$ added labels reaching group $i$, let $l_0=n-\sum_{i>0}l_i$, $v_i=(k_i+l_i)t$, $v_0=y=\delta+l_0t$. The probability is
$$
 \frac{n!}{\prod_{i=0}^d l_i!}\prod_{i=0}^d v_i^{l_i}
                    \prod_{i=1}^d\frac{k_i}{k_i+l_i}.
$$
Choose the lists, keep arrows inside each group and require no cycle in each positive group. [Cycle inclusion-exclusion](../603-606/604-rooted-forest.md) gives the last factors. Cycles are allowed in group 0.

Suppose $k_i/\sqrt m\to a_i>0$ and $\delta\sqrt m\to c\ge0$. Set $A=\sum a_i$, $H=A+c$. Define
$$
 g_b(x)=\frac{e^{-b^2/(2x)}}{\sqrt{2\pi x}},\qquad
 f_b(x)=\frac b x g_b(x)\quad(x>0).
$$
The masses converge in law to the density
$$
 K_{a,c}(v)=g_c(y)\prod_i f_{a_i}(v_i)/g_H(1)
$$
on $v_i>0,\ \sum v_i<1$. Indeed, put $q_i=l_i/n$ including 0, $a_0=c$. On interior compact sets $\sqrt m(q_i-v_i)=Hv_i-a_i+o(1)$ uniformly. Taylor expansion gives $n\sum q_i\log(q_i/v_i)=(\sum a_i^2/v_i-H^2)/2+o(1)$. Stirling's formula and the last product in the count then give $t^d(K_{a,c}(v)+o(1))$. The lattice spacing is $t$. For $b>0,r\ge0$, $f_b*g_r=g_{b+r}$, and $f_b*f_r=f_{b+r}$ for $r>0$. One can substitute $\sqrt{(x-u)/u}$ in the first convolution and differentiate in $r$ for the second, as in [615, §2](615-critical-density.md). Thus the interior density integrates to one even at $c=0$, so compact truncation gives weak convergence without boundary mass.

For uniform marginals, $B$ is continuous in the interior by null threshold ties and $B\le d$ since acceptance needs some $p_i>1-y$. Thus the finite ratios converge to $\mathcal B(a,c)=\mathbb E_K B$. For $c>0$ a second density gives
$$
 P_{a,c}=\frac{c}{Hy}K_{a,c}
 =\frac{f_c(y)\prod_i f_{a_i}(v_i)}{f_H(1)},\qquad
 \mathcal B(a,c)=\frac Hc\mathbb E_P(1-F).
$$

## 2. How a finite violation would transfer

For $S\ne\varnothing$, set $p=a(S), q=H-p$, $u=v(S)$. Under $K$ and $P$ convolution gives the two densities in $u$. Relative to the normal measure $\phi(z)\,dz$ for $z=(Hu-p)/\sqrt{u(1-u)}$ the ratios are
$$
 \frac{2p(1-u)}{p(1-u)+qu},\qquad
 \frac{2pq}{H[p(1-u)+qu]} .
$$
Both are at most 2. Hence at $x<p/H$ the lower tail is at most $\exp(-(p-Hx)^2/(2x(1-x)))$, with the corresponding upper tail above $p/H$.

If a finite equal-weight table of size $d$ rejects with probability $\beta+\Delta$ at level $\beta$, $\Delta>0$, choose $\theta=\beta+\Delta/3$, $a_i=H\theta/d$, $c=H(1-\theta)$. Given the data, select just one successful set of size $s$ when one exists, before drawing masses. Under $P$ the chance its mass drops below $s\beta/d$ is at most $\exp(-H^2\Delta^2s/(18\beta d))$. For $H\ge3\sqrt{2\beta d\log(3/\Delta)}/\Delta$ this is at most $\Delta/3$. Thus $\mathcal B\le1-\Delta/(3(1-\theta))$.

More generally send $H$ to infinity at $\theta=\beta$. Under $K$ the weights tend to the original ones, and bounded continuity of $B$ applies. Conversely each $\mathcal B$ for a finite Gaussian table is a limit of legal ordinary ratios. Their infimum is therefore the original infimum $b_*$ over all finite Gaussian tables and levels.

## 3. A bridge representation

Let $X_t=W_t-tW_1+Ht$ for scalar standard Brownian motion $W$, $M_t=\max_{s\le t}X_s$ and $\tau_b$ the first hit of $b$. Reflection gives the Brownian first-hit density $f_b$. Successive first-hit increments over fixed height intervals are independent for Brownian motion. This follows by rounding each stopping time up on dyadic grids and using continuity and independent increments. Up to any $u<1$ the bridge has density $g_{|H-W_u|}(1-u)/g_H(1)$ relative to Brownian motion. Integrating out the increments after the hit of $A$ gives exactly $K_{a,c}$ for the increments in time over successive heights $a_i$. First restrict to $\tau_A\le u$ and let $u$ increase to 1. Normalization shows $\tau_A<1$ almost surely, including $A=H$. Reflection and absolute continuity before 1 give immediate strict overshoot at each fixed height.

Use an independent bridge. Order the positive tests by p-value and take the successive heights in that order. Conditional on the p-values the law restored to the original ordering is still $K_{a,c}$. With $\nu=A^{-1}\sum a_i\delta_{p_i}$ the prefix condition gives
$$
 E=\{M_t>A\nu([0,t])\ \text{for every }0<t\le1\},\qquad
 \mathcal B(a,c)=\Psi(A,c;\nu):=\mathbb E\frac{\mathbf1_E}{1-\tau_A}.
$$
This uses the running maximum. Define $\Psi$ by the same expression for an independent random probability measure $\nu$ of uniform mean. The event is determined by the path up to hitting $A$ since the maximum immediately exceeds it. With $E_0,\tau$ evaluated on the bridge to $A$, changing the endpoint at the stopping time gives
$$
 e^{-Ac}\Psi(A,c;\nu)=\mathbb E\left[\frac{\mathbf1_{E_0}}{1-\tau}
                        e^{-c^2\tau/(2(1-\tau))}\right].
$$
As $c\downarrow0$ this converges monotonically to the value at 0, possibly infinite. For $c>0$ the unmasked mean of $1/(1-\tau_A)$ is $H/c$ by convolution.

## 4. Growing blocks

Let $k/\sqrt m\to A>0$, $(1-\alpha_m)\sqrt m\to c\ge0$. The first $k$ tests have uniform marginals and a random empirical measure converging in law to $\nu$. The rest are independent uniform tests independent of the block. Write $U_m(s)$ for total assigned mass at p-values at most $s$ and $Y_m=1-U_m(1)$. The finite ratio is the mean of $1/Y_m$ on the event $U_m(s)<s$ for every $0<s\le1$, counting zero outside it.

On fixed grids $U_m(s)$ converges jointly in law to $\tau_{A\nu([0,s])}$. Indeed, merge roots by grid cells, condition on their counts and use §1. Cells with $o(\sqrt m)$ roots have vanishing expected mass by the [single-root tail bound](../607-614/609-basin-sizes.md). Merge them into the unused root when computing the other cells. The limiting kernel is continuous in the heights by immediate overshoot and continuity before first hitting. Compactness of the cell proportions then gives the same limit for random counts.

Truncate the reciprocal at $L$. On $[h,1]$ compare cumulative mass at each grid point with that point for necessity and with the preceding point for sufficiency. In the limit the two comparisons agree as the mesh shrinks. Indeed, the minimum of $M_t-A\nu([0,t])$ is attained by lower semicontinuity and has no atom at zero. To see the latter, condition on $\nu$ and on the remainder after removing $z\min(t,1-t)$ from the bridge, where $z=2(W_{1/2}-W_1/2)$ is independent standard normal. Almost surely the maximum on each $[0,t]$ for $t\ge h$ is attained at a time in $(0,1)$ since the bridge reaches positive values before $h$ and exceeds $H$ before 1. Increasing $z$ strictly raises every such maximum and their difference has a positive minimum on $[h,1]$. At most one eligible $z$ can give zero minimum.

On $(u/2,u]$ a finite crossing requires $\sum_{p_i\le u}\min(u,V_i)\ge u/2$, with $V_i$ the assigned masses. By [609, (6)](../607-614/609-basin-sizes.md), uniformity and independence from the mapping, its probability is at most $C k\sqrt{tu}$. For the bridge a failure requires $M_{u/2}\le A\nu([0,u])$. Reflection gives probability at most $CA\sqrt u$. Summing over dyadic $u$ below $h$ permits $h\downarrow0$ at fixed truncation. Removing the truncation gives
$$
 \liminf_m (1-F_m)/(1-\alpha_m)\ge\Psi(A,c;\nu).
$$
For $c>0$ this is an equality with a limit. The unmasked means $\mathbb E(1/Y_m)=(1-\alpha_m+kt)/(1-\alpha_m)$ from [604](../603-606/604-rooted-forest.md) converge to $H/c$, so the truncated tails vanish in the iterated limit.

## 5. What can happen at zero

A sufficient condition for equality also at zero is
$$
 \frac1{k(k-1)}\sum_{i\ne j}\Pr(p_i>1-r,p_j>1-s)\le C r s^\gamma,
 \qquad 0<r\le s\le1/2,\quad 1/2<\gamma\le1 .
$$
For Gaussian tests a bounded average of $(1-\rho_{ij}^2)^{-\gamma/2}$ suffices by conditional normal densities. Here is the tail argument from [619](619-endpoint-control.md). Conditional on $Y_m=y=1-lt\le1/16$, the $l$ labels reaching the block form a uniform rooted forest. For one or two specified roots and lists of combined size $a\le l/2$ the likelihood ratio relative to unrestricted internal maps is $((k-j)/(l-a))/(k/l)\le2$, where $j$ is the number of lists. The conditional marginal and pair bounds for $\min(u,V_i)$ are thus $C\sqrt{tu}$ and $Ct\sqrt{uv}$, using sequential list revelation. For larger lists use exchangeability. At most one list exceeds $l/2$ and at most four exceed $l/4$. Average over one index and use the marginal bound for the other, with $k\sqrt t\to A$.

Acceptance forces the truncated mass above $1-u$ to be at least $u/2$ for both $u=2y$ and $u=\sqrt{\max(y,t)}$. Multiply the two estimates. For $r=2y,s=\sqrt{\max(y,t)}$, the diagonal contributes at most $C k\sqrt t\,r/\sqrt s$ to the conditional acceptance probability and the other terms at most $Ck^2 t\sqrt r\,s^{\gamma-1/2}$. When $y<t$, bound the first truncated mass deterministically by $r$ in each pair to improve the second estimate to $C k^2\sqrt t\, r s^{\gamma-1/2}$. After division by $y$ the result is at most $C\max(y,t)^{-1/2+\epsilon}$ for $\epsilon=(\gamma-1/2)/2$. The mass at $y=1-\alpha_m+jt$ is at most $C/\sqrt{m(j+1)}$ by §1 and the maximal binomial point probability. Summation over $y\le\eta$ gives $C(\eta+1/m)^\epsilon$.

[620](620-endpoint-example.md) shows why an unconditional equality would fail. Take $k=\lfloor A\sqrt m\rfloor$, $\delta=m^{-4}$ and $Z_j=X\cos(j\theta)+Y\sin(j\theta)$ for independent standard normals $X,Y$, $0\le j<k$. Let $k\theta=o(t)$ and $\theta/\delta\to\lambda\in[0,\infty]$. All these sequences give a single uniform random atom and $\Psi(A,0;\nu)=1$. Put $R=\sqrt{X^2+Y^2}$ and $g=\sqrt{2/\pi}$. The actual limit is
$$
 1+\frac{A^2}{\pi}\mathbb E\min\left(\lambda,\frac{2}{gR}\right).
$$
Indeed, if any outside label misses the block, $y\ge t$ and the conditional acceptance differs from $y$ by at most $2k\theta/\pi$ by angular translation of two endpoints. All labels reach the block with probability $(k/m)\alpha^{m-k}\sim k/m$. Then $y=\delta$ and acceptance requires some $p_j>\alpha$. This suffices if the range is below $t$. The range is at most $k\theta R$ and, given that one projection is in its central strip, its perpendicular coordinate remains standard normal. Hence the exceptional probability is $o(k\delta)$ by summing over the strips. For $z=G^{-1}(\alpha)$ the single arc length is $b=2\arcsin(\min(1,z/R))$. The union length is $b+(k-1)\min(\theta,b)$ except on $R<2z$ of probability $O(z^2)$. Use $z/\delta\to1/g$ and domination by $C/R$ after division of $b$ by $\delta$. This gives the formula, which ranges from 1 to $1+A^2$. Independent noise of standard deviation $m^{-14}$ with variance renormalization preserves it by a union bound at the $m$ thresholds. These examples are conservative.
