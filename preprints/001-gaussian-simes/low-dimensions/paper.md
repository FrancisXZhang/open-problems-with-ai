**English**　|　[中文](paper.zh-CN.md)

STATISTICS　 /　 RESEARCH DRAFT　 /　 REVISION 2

# Two-sided Gaussian Simes tests in dimensions three and four

**Francis Xiatian Zhang**　 ·　 15 December 2026

---

### Abstract

A global test calibrated at 5% can still require a separate argument at 1% or 50%. For three two-sided Gaussian tests we give a computer-assisted argument that the Simes p-value is valid at **every** level, simultaneously over all correlation matrices. The argument permits singular covariance and mixed signs. Equality at any interior level occurs exactly when merging identical p-values leaves independent groups.

The proof uses a different quantity in each of three ranges. At small levels we bound the remainder of a pairwise expansion. In the middle we integrate derivatives of the rejection deficit from a configuration with an independent coordinate. Near one we count acceptance events in narrow central strips and retain their overlaps.

For four tests we obtain all levels when the observations are projections of a single planar Gaussian. The key estimate bounds the loss from rounding the lines by a constant times the square of the mesh spacing. Without the rank restriction we obtain the two end ranges through 5% and from 99.99%. The lower range overlaps earlier public work. We identify this overlap explicitly.

> **Status.** The claims concern the global null. Independent review is pending. Lean verifies specific lemmas, a finite calibration theorem and two interval certificates. The Gaussian theorems still depend on analysis and external programs.

### Contributions

Francis Xiatian Zhang chose the problem and directed this personal experiment in AI-assisted research. OpenAI Codex developed the arguments, wrote the manuscript and code, and ran the checks. No claim of priority is made.

[Source and citation](README.md)　 ·　 [Reproduction](../../../statistics/gaussian-simes/REPRODUCE.md)　 ·　 [Formal verification](../../../statistics/gaussian-simes/formal/README.md)

## 1　What is being calibrated?

Let $Z\sim N_m(0,R)$, where $R$ is positive semidefinite with diagonal one. Write $G(x)=2\Phi(-x)$ for $x\ge0$, $g(x)=2\phi(x)$ and $z(q)=G^{-1}(q)$. Under the global null, $p_i=G(|Z_i|)$ is uniform for each $i$. Order the values increasingly and form

$$
 P_{\rm S}=\min_{1\le k\le m}\frac{m p_{(k)}}{k},\qquad
 F_R(\alpha)=\Pr(P_{\rm S}\le\alpha),\qquad D_R(\alpha)=\alpha-F_R(\alpha).
$$

**Theorem 1.** For three tests and every correlation matrix, $D_R(\alpha)\ge0$ for every $0<\alpha<1$. Thus the whole distribution function of $P_{\rm S}$ lies below or on the diagonal.

**Theorem 2.** For four tests and every correlation matrix, $D_R(\alpha)\ge0$ whenever $0<\alpha\le1/20$ or $9999/10000\le\alpha<1$.

**Theorem 3.** For four tests with $\operatorname{rank}R\le2$, $D_R(\alpha)\ge0$ for every $0<\alpha<1$.

**Equality in all three theorems.** At any one level in the indicated range, $D_R(\alpha)=0$ if and only if $R_{ij}\in\{-1,0,1\}$ for all $i\ne j$. For three tests the possibilities up to signs and permutations are $I_3$, three copies of one variable, and a duplicate pair independent of the third.

### Why one level does not imply the next

For $m=3$ the statistic is $\min(3p_{(1)},3p_{(2)}/2,p_{(3)})$. At $\alpha=0.05$ the second rank can reject when both smallest values exceed $1/60$. Moving $\alpha$ moves three different boundaries. Although $F_R$ increases, $D_R$ need not. A bound at $0.05$ gives only $F_R(0.01)\le0.05$ by monotonicity. Theorem 1 gives $0.01$.

### Proof order

Section 3 supplies the common identities. Sections 4–7 prove Theorem 1. Sections 8–9 prove Theorem 2, using the three-test result at level $3/4$ in the upper range. Sections 10–14 use only the lower range of Theorem 2 to finish Theorem 3. Each technical appendix retains the notation of its supporting calculations.

## 2　What the comparison establishes

Simes [1] established equality under independence. The bivariate Gaussian case is classical [2]. Results under multivariate total positivity [3] cover important dependence structures. Taking absolute values of correlated Gaussians does not generally yield that property [4, §3.1]. The distinction first matters for unrestricted triples.

### Three tests

Xianyang Zhang [4] proves that for each fixed $m$ a positive level cutoff works uniformly in $R$. The general cutoff has no numerical value in that theorem. For $m=3$, Theorem 3.1 and Corollary 3.2 of [4] also cover

$$
 \left[\frac1{20}-2^{-21},\ \frac1{20}+\frac{2^{-20}}6\right].
$$

A public working paper [5] covers every level for several three-test families, including all admissible equicorrelations. It also gives a common interval near one for arbitrary triples. The three-test supplement in [7] treats all levels through $0.10$ for arbitrary covariance. It also addresses nonzero means.

Theorem 1 combines **unrestricted trivariate dependence and every level** in the same statement. For example, it applies at $\alpha=1/2$ to an arbitrary full-rank triple. Neither the examples in [5] nor a small-level theorem supplies that uniform assertion. We found no matching statement in the sources listed here. This comparison cannot establish priority.

### Four tests

The point $\alpha=0.05$ appears in [6]. The uniform four-test supplement in [7] covers the **entire lower interval** of Theorem 2 and gives the same global-null equality cases. We retain our boundary argument because Theorem 3 uses it. The separate upper interval and the all-level planar argument have different hypotheses. Rank three is still outside Theorem 3.

Under the global null every rejection is false, so the Benjamini–Hochberg false discovery rate equals the probability of any rejection. This justifies the comparison with [7]. We make no assertion about arbitrary alternatives. References [5–7] are working materials. They do not independently validate the present draft.

### A rank-three example beyond the planar theorem

[Note 1230](../../../statistics/gaussian-simes/notebook/1230-1231/1230-second-contrast.md) studies two pairs with correlated contrasts. One example has $R_{12}=R_{34}=-1/3$, $R_{13}=R_{24}=-1/3+0.012$ and $R_{14}=R_{23}=-1/3-0.012$. The rows sum to zero. The three remaining eigenvalues are $4/3$ and $4/3\pm0.024$, as seen by taking the three orthogonal sign contrasts. Thus the rank is three. The note gives an all-level argument for this example under additional structure. Its [separate calculations](../../../statistics/gaussian-simes/notebook/results/second-contrast.txt) are outside the 17 records used by Theorems 1–3.

## 3　The largest successful set

Put $t=\alpha/m$. Call a nonempty set $S$ successful if $p_i\le t|S|$ for all $i\in S$. A crossing at rank $k$ gives such a set by collecting all p-values at most $kt$. Conversely $S$ gives a crossing at its own size. Unions preserve success. Consequently a rejection defines a unique largest successful set. Split one unit of rejection equally among its members.

### Restoring a forced group

The largest set contains all copies of each selected value. Combine equal values into groups of mass $w_j=t$ times the group size. The threshold for a set is now its total mass. Set the value of group $j$ to zero and let $Q_j$ be the resulting largest mass. Restoring its value cannot enlarge that set. The set survives unchanged if $p_j\le Q_j$. Otherwise no successful set contains $j$. The share of group $j$ is therefore

$$
 H_j=\frac{w_j}{Q_j}\mathbf 1_{\{p_j\le Q_j\}},\qquad
 D_R=\sum_j\left(w_j-\mathbb E H_j\right).
$$

With independent groups $p_j$ is uniform and independent of $Q_j$, so $\mathbb E H_j=w_j$. For Gaussian variables, perfect absolute correlation means duplicate p-values. Other pairs have densities and almost surely do not tie. Representatives with zero correlations between groups are independent. This proves sufficiency in the equality statement.

For single tests let $C_i$ denote the forced count. The identity $\Pr(C_i=k,\ p_i\le kt)=kt\Pr(C_i=k)$ for each $i,k$ suffices for equality. Divide by $k\ge1$, sum over $k$, then over $i$. Only the finitely many bins cut by the thresholds enter. This is the conditional theorem proved in [Calibration.lean](../../../statistics/gaussian-simes/formal/Calibration.lean). Arbitrary dependence does not supply that identity.

### The two-group comparison

Let $J$ be the bivariate distribution of the p-values and $T=u+v$ the sum of the two masses. Inclusion and exclusion give deficit $J(u,T)+J(v,T)-J(T,T)$. For $0<|r|<1$ the probability of $|Z_2|\ge z(T)$ given $|Z_1|=x$ strictly increases for $x>0$. Indeed, differentiating the two tails gives a positive multiple of $\phi((z(T)-|r|x)/s)-\phi((z(T)+|r|x)/s)$ with $s=\sqrt{1-r^2}$. Thus $J(u,T)>(u/T)J(T,T)$ and likewise for $v$, proving strictness.

## 4　Three tests at levels through 5%

Permute and change signs so $x=R_{12}\ge y=R_{13}\ge r=|R_{23}|$. Let $t=\alpha/3$, $b=z(2t)$ and $u(x)=b\sqrt{(1-x)/(1+x)}$. Label the bins cut by $t,2t,3t$ as $A,B,C,E$. Two letters denote an ordered pair probability. Subscripts specify absolute correlation. Define

$$
 D=AA-BB,\quad T=AA+AB-BC-CC,\quad
 W=BB+2BC+CC,\quad S=AC+AE+BE .
$$

The first two quantities are the deficits for masses $(t,t)$ and $(t,2t)$. Write $I$ for the rejection indicator, $N_A,N_B$ for the bin counts, and put

$$
 K=I-N_A+\binom{N_A}{2}-\binom{N_B}{2}.
$$

Its positive part is one precisely on $AAA,CCC,BCC$ and permutations. The last two labels alone bound $\mathbb E K$ by $AA_r+CC_r+2BC_r$. Alternatively replace the first pair by two copies of one member, chosen uniformly. The original indicator exceeds the mean after replacement only on unordered pairs $AC,AE,BE$, by at most one half. Hence

$$
 F_R-3t\le W_r-D_x-D_y,\qquad
 F_R-3t\le S_x-\tfrac12(T_y+T_r).
$$

Two further comparisons use pair tables whose sum dominates $3I$ on all 64 triples. Appendix A1 verifies the following overlapping cover. Each row includes its endpoints.

| Region | Bound used |
| --- | --- |
| $x\le0.30$ | A conditional correlation bound of $3/7$ gives nonnegative shares of the deficit at every level. |
| $u(x)\le0.13$ | A radial comparison merges the closest pair since $b\tan(\arccos x)<0.27$. |
| $0.13\le u(x)\le0.8$ | Six two-dimensional tails suffice for the four comparisons. |
| $u(x)\ge0.8,\ x\ge0.75$ | Normalize the folded density before comparing very small probabilities. |
| $0.30\le x\le0.75$ | Conditional regression bounds the positive part of $K$ directly. |

The last three estimates are strict. The other two give exactly the equality configurations of §1. The cover includes the limit $b^{-2}=0$ to control arbitrarily small levels.

## 5　From correlations to a bounded angular domain

Fix $1/20\le\alpha\le9/10$. In this section and the next, $A,B,C$ denote angles. Put $A=\arccos x,\ B=\arccos y,\ C=\arccos R_{23}$. The two largest absolute correlations share an endpoint, so the ordering in §4 is always possible. The determinant condition places $R_{23}$ between $\cos(A+B)$ and $\cos(B-A)$. The exact domain is

$$
 0\le A\le B\le\pi/2,\qquad B\le C\le\min(\pi-B,A+B).
$$

### The almost coincident case

Realize $Z$ by projecting one standard Gaussian in three dimensions onto unit vectors. Conditional on direction the radius has the $\chi_3$ law. The event for a set of $j$ members demands a radius at least $z(jt)\sec s$, where $s$ is the largest unoriented angle to the selected lines. Define

$$
 H(v)=G(v)+v g(v),\qquad K_j(s)=H(z(jt)\sec s).
$$

Use zero for an empty set or a distance bound at least $\pi/2$. The union of radius tails has probability equal to their maximum. If $A\le0.2$, replace the nearest pair by two copies chosen as in §4. A maximizing set containing both or neither still works. Otherwise let $k=0$ or $1$ count the other members. The two replacement choices allow adding a copy, or choosing between dropping the pair and including both. The sufficient comparison is

$$
 2K_{k+1}(s)\le K_{k+2}(s)+\max\{K_k(s),K_{k+2}(s+0.2)\}.
$$

The second derivative of $H(z(q)\sec s)$ in $q$ has the sign of $z(q)^2\tan^2s-2$. Convexity proves the comparison wherever $z((k+2)t)^2\tan^2s\ge2$. Elsewhere Appendix A2 uses monotone endpoint bounds on subdivided rectangles. Averaging gives $D_R\ge(T_y+T_r)/2$. At $y=0$ use the independent-coordinate formula in §6. At $x=1$ the deficit is $T_y$.

The weak-dependence case $x\le0.30$ is already covered. Since $\pi/16<0.2$ and $\cos(13\pi/32)<0.30$, only the closed strip $\pi/16\le A\le13\pi/32$ remains.

## 6　A lower bound throughout the middle range

Let $D(A,B,C)=D_R(\alpha)$ and $L$ denote the bin of the unconditioned coordinate, numbered from 0 to 3. For the acceptance indicator $f$ take the mixed difference

$$
 M_{ij}(w)=f(i,j,w)-f(i-1,j,w)-f(i,j-1,w)+f(i-1,j-1,w).
$$

For a positive definite matrix the density derivative in $R_{23}$ equals the mixed spatial derivative in $Z_2,Z_3$. Twice integrating by parts leaves the jumps at $\pm\ell_i$ with $\ell_i=z(it)$. Pairing opposite signs and using $dR_{23}/dC=-\sin C$ gives

$$
 \begin{aligned}
 E_{ij}^{\epsilon}(C)&=\exp\!\left(-\frac{\ell_i^2-2\epsilon\ell_i\ell_j\cos C+\ell_j^2}{2\sin^2 C}\right),\\
 g_C=\pi\,\partial_C D&=-\sum_{i,j=1}^3\sum_{\epsilon=\pm1}\epsilon E_{ij}^{\epsilon}(C)
 \mathbb E[M_{ij}(L)\mid Z_2=\ell_i,Z_3=\epsilon\ell_j].
 \end{aligned}
$$

Each expectation now involves a single normal variable. With the third coordinate independent, the 16 possibilities for the first two labels give $D(A,\pi/2,\pi/2)=I(A)=(1-\alpha)D_x+2tT_x$. Integrate first along the diagonal of the last two angles, then vary only the last angle. Symmetry gives

$$
 \pi D(A,B,C)=\pi I(A)-2\int_B^{\pi/2}g_C(A,s,s)\,ds
                   +\int_B^C g_C(A,B,s)\,ds.
$$

Take $h=\pi/16384$. On each square of side $wh$ in $(A,B)$, integrate at its upper corner over all admissible $C$. From each corner lower bound subtract $w((U_A)_++(U_B)_+)/16384$, with $U_j$ enclosing $\pi\partial_jD$ from above along the return path. This controls whole squares. Appendix A2 gives the path and the rounding rules. The [integer calculation](../../../statistics/gaussian-simes/notebook/results/three-angle-checks.txt) returns the following lower bounds in units of $2^{-38}$.

| $A/h$ | Level intervals | Final squares | Lower bound |
| --- | ---: | ---: | ---: |
| 1024–4096 | 145 | 209995 | 109260 |
| 4096–5632 | 265 | 160521 | 17907 |
| 5632–6656 | 836 | 227795 | 11303 |

Thus $D\ge11303/2^{38}$ on this strip only. All threshold boundaries have probability zero by the marginal laws, so continuity extends the estimates to singular endpoints.

## 7　Counting acceptance near one

Let $0.9\le\alpha<1$ and $\delta=1-\alpha$. Return to the bin notation of §4. Acceptance requires at least one $E_i$, that is, $|Z_i|<z(\alpha)$. Use letters also for the indicators. For distinct indices put

$$
 H_{ijk}=\mathbb E[E_i(B_j-A_j)(C_k+E_k)] .
$$

Given $Z_j=v$, the other two coordinates are a Gaussian residual plus a translation linear in $v$. The conditional probability of the central box for $E_i(C_k+E_k)$ is even and log-concave [8]. It decreases with $|v|$ in the weak sense. This remains true on a singular support by working in the independent residual coordinates. Integrating over the equal-length p-value bins $B_j,A_j$ shows $H_{ijk}\ge0$.

The 64 label triples give the exact identity below. The first sum is ordered, and $k$ in the pair sum is the remaining index.

$$
 \begin{aligned}
 D_R&=\tfrac12\sum_{i,j,k\ {\rm distinct}}H_{ijk}+L,\\
 L&=\sum_{i<j}\left(CE_{|R_{ij}|}+\Pr(E_iE_jA_k)\right)
        +\Pr(E_1E_2E_3)-\delta .
 \end{aligned}
$$

### Why the overlap terms matter

For independent coordinates the three terms $CE$ sum to $\alpha\delta$, leaving a deficit $\delta^2$. The remaining terms contribute $3t\delta^2+\delta^3=\delta^2$ exactly. Dropping them would fail even at independence.

Put $s=\sqrt{1-x^2}$. For $s\ge0.175$ and $x>0$, Appendix A3 compares the folded density on each central rectangle with its independent value. A conditional lower bound for the two-strip terms then gives $L>0$. For $0<s<0.175$, the probability that just one of the closest pair falls in its central strip is essential. Retaining this event gives

$$
 L>0.002\,\delta s/0.175 .
$$

When $x=1$ use the two-group argument of §3. At $x=0$ there is independence. Together with §§4–6 this proves Theorem 1, including equality.

## 8　Four tests without a rank restriction

Let $0<\alpha\le0.05$, $t=\alpha/4$, $\ell_k=z(kt)$, $b=\ell_2>2.23$ and $h=\max_{i\ne j}|R_{ij}|$. We include this proof because the planar result uses a uniform lower interval. The same range is stated in [7]. The proof here uses the archived boundary estimates B1–B4 below.

For positive definite $R$ and an ordered pair $(i,j)$, change signs so $r=R_{ij}\ge0$. Force $i$ and omit $j$ to obtain count $U$. Force both to obtain $W$. When only $i$ remains forced, restoring $j$ gives count $W$ if $p_j\le Wt$, otherwise $U$. Put $\sigma=\sqrt{1-r^2}$ and $A_q(x)=\min(1,G(x)/(qt))$. For each $k$ define

$$
 M_\pm=\mathbb E[(A_U(x)-A_k(x))\mathbf1_{\{W=k\}}\mid Z_i=x,Z_j=\pm\ell_k],
 \qquad f_\pm=\phi((\ell_k\mp rx)/\sigma)/\sigma .
$$

Differentiate the translated conditional density in the forced-share integral and integrate by parts. Only jumps at $\pm\ell_k$ remain. Pairing them yields

$$
 D_R=t\sum_{i\ne j}\sum_{k=2}^4 r\int_{\ell_k}^\infty
 [(f_+-f_-)M_+ + f_-(M_+-M_-)]\,dx .
$$

The first term is nonnegative. In the second, $W=k$ and $U<k-1$ require an extra p-value in $((k-1)t,kt]$. Bounding the cost on this smaller set leads to four cases.

**B1.** If $h\le1/2$, Notes 1046–1048 give $D_R/(t^2 b^2)\ge0.04\sum_{i\ne j}R_{ij}^2$ for $h\le0.1$, and a lower bound $0.0004$ above $0.1$.

**B2.** If three absolute correlations on a triangle are at least $0.6$, Notes 1049–1057 merge a sufficiently tight triple. Otherwise they bound its three rows, accounting for the fourth test on the appropriate side of each boundary.

**B3.** Otherwise, each remaining vertex has at least one absolute correlation at most $0.6$ with a maximal edge’s endpoints. If $b\sqrt{1-h^2}\ge0.16$, both orientations together give $D_R\ge0.03t^2$ after all six losses [Notes 1051, 1053, 1058].

**B4.** In the remaining case $h>0.95$ and $b\sqrt{1-h^2}/h<0.17$. Merge the pair [Note 1057]. The resulting multiplicities $2,1,1$ are covered separately in Note 1059. Notes 1060–1061 collect the singular limits and equality cases.

## 9　A fixed three-test problem inside four tests

Fix $0.9999\le\alpha<1$. A coordinate in the central strip $E_i=\{|Z_i|<z(\alpha)\}$ cannot belong to any successful set. What are the remaining thresholds after conditioning on that strip? A useful inequality, valid for all $0<\alpha,q<1$, is

$$
 z(\alpha q)^2\ge z(\alpha)^2+z(q)^2 .
$$

Indeed $h(y)=-\log G(\sqrt y)$ is increasing, concave and vanishes at zero. Its derivative at $x^2$ is $g(x)/(2xG(x))$, decreasing because

$$
 xG(x)/g(x)=\int_0^\infty \exp(-s-s^2/(2x^2))\,ds .
$$

Apply subadditivity of $h$ to the right side of the first display. Now combine duplicates. Write $w_i$ for the fraction of all copies in group $i$. For $j\ne i$ set

$$
 s_{ij}=\sqrt{1-R_{ij}^2},\qquad V_j=(Z_j-R_{ij}Z_i)/s_{ij}.
$$

The residuals are independent of $Z_i$. By Cauchy–Schwarz, $|Z_j|^2\le Z_i^2+V_j^2$. On $E_i$, any successful set of relative size $q$ therefore requires $|V_j|\ge z(q)$ for its members. The $n=4(1-w_i)$ remaining copies face a Simes test at level $n/4$, independent of $\alpha$. For three copies this is exactly $3/4$. Theorem 1 and §3 show that conditional acceptance is at least $w_i$.

Put $\delta=1-\alpha$. Each intersection $E_i\cap E_j$ costs at most $\delta^2/s_{ij}$ since a shifted normal gives maximal central mass at zero shift and $g$ decreases. Appendix C merges directions within $0.10$ radians and treats maximum absolute correlation $x\le0.10$ by a regression bound. Otherwise, with $s=\sqrt{1-x^2}$, each endpoint of a strongest edge has extra conditional acceptance at least $h_*$, where

$$
 2h_*>6\cdot10^{-4}/s .
$$

This pays for all six possible overlaps. The strictness argument under merging is given in Appendix C. This completes Theorem 2.

## 10　Four directions, one random radius

We turn to Theorem 3. A matrix of rank at most two is the Gram matrix of unit vectors in a plane. Represent $Z$ by projections of a standard bivariate Gaussian. The direction modulo $\pi$ is uniform and independent of the radius, whose survival function is $\exp(-r^2/2)$. Combine coincident lines into $n$ directions $x_i$ with multiplicities $d_i$ summing to four.

Write $z_k=z(k\alpha/4)$. The four ranks correspond to the following periodic profiles and their envelope.

$$
 \begin{aligned}
 g_k(u)&=\exp\!\left(-z_k^2\sec^2u/2\right),\\
 f(\theta;x)&=\max_{\emptyset\ne S\subseteq[n]}\min_{i\in S}
                   g_{\sum_{j\in S}d_j}(\theta-x_i),\\
 F(x)&=\pi^{-1}\int_0^\pi f(\theta;x)\,d\theta .
 \end{aligned}
$$

Define the profile to be zero at a perpendicular. It extends smoothly there for $\alpha<1$. Equivalently, sort the four acute distances, retaining copies. For fixed rank $k$ the $k$ nearest copies minimize the greatest distance. Evaluate $g_k$ at the $k$th distance and take the best rank.

### Induction on distinct lines

Theorem 2 covers $\alpha\le0.05$. Section 3 covers $n\le2$. For $n=3,4$, we first reduce nearby directions to fewer lines (§11). If all lines are separated, §12 gives a curvature bound for the angular integral. This converts a mesh calculation into a bound on a continuum of configurations (§13). Near one an acceptance estimate avoids the increasing cost of the mesh (§14).

Successive sections use two distinct kinds of rounding. Discretizing the lines changes the configuration itself. Discretizing $\theta$ only approximates the integral at a fixed configuration. Both losses must be included before testing any numerical inequality.

## 11　A merge that respects multiplicity

Suppose two lines are at most $\beta$ apart. Move the copies on both lines onto one of them, choosing the survivor in proportion to its multiplicity. A maximizing set containing both or neither preserves the original conditional lower bound under either choice. If it contains only one, let $a$ count the included copies, $b$ the excluded copies and $v$ the other selected copies. Let $u$ be the greatest selected distance and $K=v+a+b$.

If the included line survives, add all copies. Otherwise drop the pair or use the enlarged set with greatest distance at most $u+\beta$. Thus it suffices to check

$$
 (a+b)g_{v+a}(u)\le a g_K(u)+b\max\{g_v(u),g_K(u+\beta)\}.
$$

Here $g_0=0$ and the last option has lower bound zero when $u+\beta\ge\pi/2$. The possible ordered pairs are $(1,1),(1,2),(2,1)$, with $0\le v\le4-a-b$. This gives seven triples. Adjacent bands share their endpoints.

| $\alpha$ | $[.05,.10]$ | $[.10,.25]$ | $[.25,.50]$ | $[.50,.98]$ | $[.98,1)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\beta$ in radians | 0.20 | 0.22 | 0.26 | 0.28 | 0.26 |

### Enclosing a whole rectangle

For $j<K$ the gap $z_j^2-z_K^2$ decreases in $\alpha$ since the derivative of $z_j^2$ in $\log\alpha$ is $-2z_j G(z_j)/g(z_j)$ and §9 gives monotonicity. Divide by $g_K(u)>0$ for $u<\pi/2$. Over $[p,q]\times[l,r]$ in level and angle, bound the normalized left side above at $(q,l)$. Bound either available right option below at $(p,r)$. For the shifted profile use that $\sec^2(u+\beta)-\sec^2u$ increases before the perpendicular.

The [endpoint program](../../../statistics/gaussian-simes/notebook/checks/check_flat_ends.py) starts from angles $[0,1.5708]$, bisects unresolved boxes and checks all leaves with 136-bit Arb arithmetic. At $q=1$ use the limit. For three lines, the third cannot be perpendicular to both distinct choices. Four lines reduce to three distinct lines, which cannot all be orthogonal in a plane. Thus induction gives strictness for at least one choice and hence for the original configuration.

## 12　The cost of moving an angular switch

For fixed $\alpha$ define $M_k=\max|g_k'|$. With $X=z_k^2\sec^2u$ one maximizes $X\sqrt{X/z_k^2-1}\exp(-X/2)$. Logarithmic differentiation gives the unique interior maximizer

$$
 X_k=\tfrac12\left(3+z_k^2+\sqrt{(3+z_k^2)^2-8z_k^2}\right).
$$

Lowering $z_k$ enlarges the domain and increases the expression at fixed $X$. Hence $M_1\le\cdots\le M_4$. Each side of the profile has a single extremum of the derivative, giving $\int_0^\pi(-g_k'')_+=2M_k$.

**Angular lemma.** Along any segment $x+tv$ on which no two lines coincide, put $w=\max_i v_i-\min_i v_i$. The following function is convex.

$$
 t\longmapsto F(x+tv)+\frac{n^2M_3w^2}{2\pi}\,t^2 .
$$

**Proof.** With $e_i=(\cos x_i,\sin x_i)$, equality at positive height between two lines requires $(e_i/z_k\pm e_j/z_l)\cdot(\cos\theta,\sin\theta)=0$. The vector in parentheses is nonzero, so each crossing is transverse. Different ranks on one line cannot tie at positive height. Except at finitely many angles a single smooth expression is active. Uniform Lipschitz bounds and dominated convergence give a continuous first derivative of the angular average.

Let $a,b$ be the left and right angular slopes at an ordinary switch, with line velocities $v_i,v_j$. Its speed is $(a v_i-bv_j)/(a-b)$. On differentiating the integral, the first boundary terms cancel. Differentiate again and integrate the smooth second derivatives up to their endpoints. Adding the motion of the switch gives the following term in $\pi F''$.

$$
 a v_i^2-bv_j^2+\frac{(a v_i-b v_j)^2}{b-a}
 =\frac{ab}{b-a}(v_i-v_j)^2 .
$$

At equal rank two distinct winning sets would have a strictly better union. Hence this switch is a minimum inside one set with $a>0>b$, giving a nonnegative contribution. For different ranks with no triple tie, two smooth competing sets switch by a maximum. A loss requires $a<0<b$ and costs at most $\min(|a|,b)w^2\le M_3w^2$. Each such point is a local minimum. Maxima occur only at line centers or pair bisectors, at most $n+2\binom n2=n^2$ locations. There are no constant arcs. The minima have the same count.

## 13　A bound between mesh points

**Completion of the lemma.** A triple tie uses three distinct lines. The determinant of two comparison vectors from §12 must vanish. For fixed first two lines there are finitely many possible third lines, so each analytic condition has empty interior. Perturb the starting point to avoid all these finitely many conditions there. Each determinant then has only finitely many zeros on the compact segment. Away from these times §12 gives $\pi F''\ge-n^2 M_3w^2$. Continuity of the first derivative extends convexity across the exceptional times. Pass to the limit in the convexity inequalities for the perturbed segments.

### Rounding the configuration

Set $H=\pi/N$. Lift the angles in circular order. With a single uniform variable $U_0$ on $[0,1)$ let $X_i=H\lfloor x_i/H+U_0\rfloor$. Then $\mathbb E X_i=x_i$ and the range of the displacements is at most $H$. Each gap, including the last, retains at least $d=\lfloor\beta/H\rfloor\ge1$ mesh units. Apply the tangent bound of the lemma at the original point and average. The linear term cancels, so

$$
 F(x)\le\max_X F(X)+\frac{n^2\pi M_3}{2N^2}.
$$

### Rounding the integral

Let $L=4N$ and $h=\pi/L$. For rounded lines all distance ties occur at mesh endpoints because the bisectors are on the half-step grid. On each open cell $f$ is a maximum of fixed smooth profiles, with only upward jumps of its first derivative. Integration by parts gives the integral minus the trapezoid on $[c,c+h]$ as

$$
 -\tfrac12\int_{[c,c+h]}(\theta-c)(c+h-\theta)\,df'(\theta).
$$

Upward jumps reduce the error. Bound the kernel by $h^2/8$ and sum the negative smooth curvatures over all $n$ lines and all four ranks. Section 12 then yields a combined upper error for the two approximations,

$$
 E(n,N)=\frac{n^2\pi M_3}{2N^2}+\frac{n\pi\sum_{k=1}^4 M_k}{4L^2}.
$$

## 14　Closing the two planar ranges

### From $0.05$ to $0.99$

Put $U=10^9$. At level $b/U$ use [128-bit Arb enclosures](../../../statistics/gaussian-simes/notebook/checks/check_flat_mesh.py) to round $U g_k(j\pi/L)$ upward. Set the perpendicular exactly to zero. The [integer enumerator](../../../statistics/gaussian-simes/notebook/checks/flat_mesh.cpp) maximizes the sum $S$ of the pointwise envelopes over the $L$ angles. Dividing by $L$ gives the periodic trapezoid in scaled units.

With three lines place the duplicate at zero. Reflect so the first gap is at most the last. With four lines retain the lexicographically smallest cyclic gap list under rotations and reflections. Its first entry is smallest and its last is at least its second. All gaps are at least $d$. The orbit sizes must sum to $\binom{N-nd+n-1}{n-1}$. Python separately sorts distances at the maximizing configuration to verify the reported sum.

For every row $[a/U,b/U]$ the integer check gives

$$
 \lceil S/L\rceil+\lceil U E(n,N)\rceil\le a-65453 .
$$

Monotonicity transfers the right-endpoint bound to the entire interval when separation holds. Otherwise use §11. The [tables](../../../statistics/gaussian-simes/formal/Grid.lean) have 102 and 59 rows. The [log](../../../statistics/gaussian-simes/notebook/results/flat-mesh.txt) counts 686,749 configuration-level evaluations across 24 bands. The displayed margin concerns separated configurations only.

### From $0.99$ to one

Let $D$ be the smallest gap. After §11, $.20\le D\le\pi/n$. Now $z(\alpha)<.013$. In §9 all residuals agree up to sign with one independent normal. At a nearest endpoint of relative weight $w$, a successful set either omits another copy or includes its neighbor with residual coefficient $\sin D$. Its mass is at most $3/4-w$ in the first case. Thus conditional acceptance exceeds the baseline by at least

$$
 B(D)=\min_{w\in\{1/4,1/2\}}\left[1-G\left(\min\left\{z(3/4-w),
 \frac{z(1-w)-.013}{\sin D}\right\}\right)-w\right] .
$$

Use cuts $(.20,.45,.70,.90,1.048)$ for three lines or $(.20,.45,.70,.786)$ for four. Each cell $[l,r]$ satisfies $2B(r)\sin l/\binom n2>.013$ by the [endpoint check](../../../statistics/gaussian-simes/notebook/results/flat-ends.txt). Hence $2\delta B(D)>\binom n2\delta^2/\sin D$, paying for all overlaps. This proves Theorem 3.

## 15　What a reproduction can establish

There are three distinct checks. First, one must justify the reductions to finitely many inequalities, including the singular limits. Second, one must check the enclosures and the coverage of the continuous domains. Third, the published source must reproduce the recorded outputs. The last check alone does not imply the first two.

### Where to start

| Result | Mathematical inputs | Distinct numerical records |
| --- | --- | ---: |
| Theorem 1 | A1 low, A2 middle, A3 high | 6 |
| Theorem 2, lower range | B, boundary comparisons in Notes 1046–1061 | 8 |
| Theorem 2, upper range | C, plus two checks already counted under A2 | 1 |
| Theorem 3 | §§10–14 and the lower range of Theorem 2 | 2 |

Run the following from the statistical project directory. The [guide](../../../statistics/gaussian-simes/REPRODUCE.md) gives versions and compiler requirements. The comparison uses 17 distinct records without Monte Carlo sampling.

~~~sh
python3 -B replay.py --paper
~~~

### Formal verification

The [Lean project](../../../statistics/gaussian-simes/formal/README.md) records axiom dependencies for 19 declarations. Among them are the bin identities, the finite calibration result, the algebra of an angular switch, and the two planar interval lists. Five additional polynomial implications are checked by Z3.

For a planar row the kernel checks $S+L(e+65453)\le La$ with $e=\lceil U E(n,N)\rceil$ supplied as data. It verifies that each row belongs to an allowed merge band. The transfer theorem takes monotonicity and the right-endpoint inequality $LU F(b/U)\le S+Le$ as inputs when the lines are separated. The analytic curvature estimate, Gaussian integrals, Arb calculations and enumeration remain outside that formal proof.

**Remaining scope.** These theorems leave unrestricted four-test dependence at intermediate levels unresolved here. An all-level result for three tests does not provide an induction for arbitrary $m$. Even in §9 the projected inequality by itself misses the cost of overlaps.

## 16　Sources and proof guide

1. R. J. Simes (1986). [An improved Bonferroni procedure for multiple tests of significance](https://doi.org/10.1093/biomet/73.3.751). *Biometrika* 73, 751–754.
2. E. Samuel-Cahn (1996). [Is the Simes improved Bonferroni procedure conservative?](https://doi.org/10.1093/biomet/83.4.928). *Biometrika* 83, 928–933.
3. S. K. Sarkar (1998). [Some probability inequalities for ordered MTP₂ random variables](https://doi.org/10.1214/aos/1028144846). *Annals of Statistics* 26, 494–504.
4. Xianyang Zhang (2026). [Exact Simes inequalities for two-sided Gaussian tests](https://arxiv.org/pdf/2611.02513v1#page=7). Preprint, arXiv:2611.02513v1. Theorems 2.1, 3.1 and Corollary 3.2. Compare the share expansions in Appendices A and C.
5. Yolanda101 (2026). [Two-sided Gaussian Simes conjecture](https://github.com/Yolanda101/gaussian-simes-research). Public working paper, version 2, 2 December. See §§4, 6–10.
6. Yu-Jusang (2026). [Four two-sided Gaussian Simes tests at level 0.05](https://github.com/Yu-Jusang/simes-four-gaussian). Public manuscript and numerical certificates.
7. Zhehan Tan, Di Wu, Xizhi Yang and Jialuo Zhang, project contributors (2026). [Gaussian BH Research, v1.4.0](https://github.com/mrzhsz3210/gaussian-bh-research/releases/tag/v1.4.0), 14 December. [Three tests through 10%](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/three.md) and [four through 5%](https://github.com/mrzhsz3210/gaussian-bh-research/blob/v1.4.0/certificates/dawn/twoside/uniform.md). AI-assisted working proofs awaiting review.
8. A. Prékopa (1973). [On logarithmic concave measures and functions](https://acta.bibl.u-szeged.hu/14411/). *Acta Scientiarum Mathematicarum* 34, 335–343.

### Reading the technical arguments

**A1–A3.** The three level ranges are presented in order. In A2 pay particular attention to feasibility of the path to the corner. The correction for the entire rectangle is crucial to the sign.

**B.** The large-correlation argument uses a three-member merge before invoking the weighted $2,1,1$ result. This order is needed to avoid circular reasoning. The detailed source notes retain numbers 1046–1061.

**C.** The projection comparison gives a baseline. The extra positive quantities that survive subtraction of intersections are the essential part of this appendix.

The numbered calculations are supporting records. Their dates reflect when they were written. For scope and attribution use §§1–2 of this revision. [Companion materials](README.md) include the dependencies and commands.
