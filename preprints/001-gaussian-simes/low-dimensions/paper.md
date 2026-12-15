STATISTICS　 /　 COMPUTER-ASSISTED PROOF DRAFT　 /　 15 DECEMBER 2026

# Two-sided Gaussian Simes tests in dimensions three and four

**Open Problems with AI**　 ·　 Mathematics, code and text by OpenAI Codex

---

### Abstract

The Simes test rejects a global null if at least $k$ of its $m$ marginal p-values are at most $k\alpha/m$ for some $k$. Even with Gaussian observations, two-sided testing complicates the dependence between these events. We give computer-assisted arguments for three tests at every level and for four tests at levels up to $0.05$ or at least $0.9999$. Both results allow arbitrary correlation matrices. For four tests of rank at most two we cover every level. In these ranges equality holds precisely when distinct groups of identical p-values are independent.

The three-test argument combines comparisons on four bins, angular derivatives and a central-strip expansion. For four tests at low levels we separate positive boundary contributions from the losses at moving thresholds. In the planar problem a bound on the second variation of the angular average gives a quadratic discretization error, even across changes in the maximizing subset.

> **Status.** These are partial results for the global-null problem. The analytic arguments and numerical certificates await independent review. Lean checks selected lemmas, a calibrated finite-law equality and interval coverage. The Gaussian theorems have no end-to-end formal proof here.

### 中文摘要

在全部原假设成立时，分别对三个或四个标准正态边际做双侧检验。本文给出三项任意相关、全部显著性水平的计算机辅助证明草稿。四项任意相关时覆盖 $0<\alpha\le 0.05$ 和 $0.9999\le\alpha<1$。四项的相关矩阵秩至多为二时覆盖全部水平。上述范围均允许奇异矩阵，等号恰在合并相同 p 值后各组独立时成立。

正文给出证明主线和完整的平面情形论证。附录 A 至 D 保留中文技术证明、常数来源和核验程序链接。Lean 只覆盖列明的引理与区间衔接。一般项数、任意相关的猜想仍未在本项目解决。

[Source and verification guide](README.md)　 ·　 [Lean files](../../../statistics/gaussian-simes/formal/)　 ·　 [Research notes](../../../statistics/gaussian-simes/notebook/)

## 1　Statement and scope

Let $R$ be a positive semidefinite correlation matrix, $Z\sim N_m(0,R)$, $G(x)=2\Phi(-x)$ for $x\ge0$, $g=-G'=2\phi$ and $z(q)=G^{-1}(q)$. Under the global null the marginal p-values $p_i=G(|Z_i|)$ are uniform, even if $R$ is singular. Put $t=\alpha/m$ and write

$$
 F_R(\alpha)=\Pr\{\exists k\in\{1,\ldots,m\}:p_{(k)}\le kt\},\qquad
 D_R(\alpha)=\alpha-F_R(\alpha).
$$

**Theorem 1 (three tests).** For $m=3$, every $R$ and every $0<\alpha<1$, we obtain $D_R(\alpha)\ge0$.

**Theorem 2 (four tests).** For $m=4$ and every $R$, we obtain $D_R(\alpha)\ge0$ on $(0,1/20]\cup[9999/10000,1)$.

**Theorem 3 (four tests in a plane).** For $m=4$ and $\operatorname{rank}R\le2$, we obtain $D_R(\alpha)\ge0$ on $(0,1)$.

**Equality.** In each theorem, at any single level in its stated range, equality holds if and only if every off-diagonal entry of $R$ is in $\{-1,0,1\}$. Replacing each observation by the same positive number of copies preserves the event, because only the last rank of a tied block needs to be checked.

### Relation to previous work

Simes [1] identified the independent equality. Positive dependence results such as [2] do not by themselves cover arbitrary absolute Gaussian vectors. Zhang [3, Theorems 2.1 and 3.1, Corollary 3.2] proves validity at sufficiently small levels for each fixed dimension, uniformly in the covariance, and treats three tests at $0.05$ and in an explicit neighborhood. The present arguments seek specified intervals, including the full range for three tests. The share decomposition below is closely related to [3, Appendices A and C]. We make no priority claim.

### What the proof uses

Sections 2–4 and Appendix A prove Theorem 1. Sections 5–6 and Appendices B–C give Theorem 2. Sections 7–11 use its low-level part to prove Theorem 3. Appendix D collects auxiliary derivations used at several points. Numbers in brackets beginning with N refer to the numbered notes in the appendices. Each numerical range is part of the corresponding proposition. The general assertion for four unrestricted tests at intermediate levels does not follow from Theorem 3.

## 2　A single event and three representations

**Successful sets.** A nonempty set $S$ succeeds if $p_i\le t|S|$ for every $i\in S$. If a rank crosses its threshold, take all coordinates at or below that threshold. Conversely a successful set gives a crossing at its cardinality. Successful sets are closed under union, so the largest one, when present, is unique. Its members receive shares $1/|S|$, whose sum is the rejection indicator. The largest set includes all copies of every selected value.

**Forcing one group.** Merge coincident values and give group $j$ mass $w_j$ equal to the number of copies times $t$. Success now uses the sum of the selected masses as threshold. Set $p_j$ to zero and let $Q_j$ be the largest successful mass. Returning to the original value cannot enlarge this set, and preserves it if $p_j\le Q_j$. If $p_j>Q_j$, no successful set contains $j$. Its share is therefore

$$
 H_j=\frac{w_j}{Q_j}\mathbf 1_{\{p_j\le Q_j\}},\qquad
 D_R(\alpha)=\sum_j(w_j-\mathbb E H_j).
$$

For independent groups, $Q_j$ is independent of $p_j$, so $\mathbb EH_j=w_j$. This proves sufficiency in the equality statement. Perfect absolute correlation gives identical p-values. Every other pair has a density, hence no tie almost surely. Representatives are jointly Gaussian, so zero between-group correlations imply independence.

**Finite calibration.** For single tests let $C_i=Q_i/t$ be the forced count. Only the bins cut by $t,\dots,mt$ matter, so their joint distribution is a finite law. In fact equality follows from $\Pr(p_i\le kt,C_i=k)=kt\Pr(C_i=k)$ for every $i,k$. Divide by $k\ge1$ and sum over the count to get expected share $t$, then sum over $i$. This special implication is formalized in [Calibration.lean](../../../statistics/gaussian-simes/formal/Calibration.lean).

**Two groups.** With masses $u,v$, total $T=u+v$ and joint distribution function $J$, the deficit is $J(u,T)+J(v,T)-J(T,T)$. If $0<|r|<1$, the conditional probability that $|Z_2|\ge z(T)$ given $|Z_1|=x$ strictly increases in $x>0$, by differentiating the shifted normal tails. Consequently $J(u,T)>(u/T)J(T,T)$, and likewise for $v$. This proves strictness. Orthogonal or coincident directions give equality.

**Radial representation.** Write $Z_i=\langle u_i,Y\rangle$ for unit vectors $u_i$ and a standard Gaussian $Y$ in a space of dimension at least the rank. Regard each $u_i$ as a line. Conditional on the direction of $Y$, the event for a set of mass $q$ is a tail of the common radius beginning at $z(q)\sec s$, where $s$ is the largest acute angle to any selected line. Thus we take a maximum of tail probabilities. This observation also justifies merging nearby lines by comparing conditional probabilities before averaging over directions.

## 3　Three tests at small levels

For this section $t=\alpha/3$. Permute and change coordinate signs so that $R_{12}=x\ge R_{13}=y\ge |R_{23}|=r$. Write $b=z(2t)$ and $u(x)=b\sqrt{(1-x)/(1+x)}$. Use bins $A,B,C,E$ cut at $t,2t,3t$, in that order. Two letters denote ordered pair probabilities, with an absolute correlation subscript when needed. Put

$$
 D=AA-BB,\quad W=BB+2BC+CC,\quad
 S=AC+AE+BE,\quad T=AA+AB-BC-CC .
$$

Here $D$ and $T$ are two-group deficits for masses $(t,t)$ and $(t,2t)$. For the bin counts $N_A,N_B$ and the rejection indicator $I$, define

$$
 K=I-N_A+\binom{N_A}{2}-\binom{N_B}{2}.
$$

The positive part of $K$ equals one on $AAA,CCC,BCC$ and their permutations and zero elsewhere. Looking only at the last two labels bounds $\mathbb EK$ by $AA_r+CC_r+2BC_r$. Substitution gives the first inequality below. Replacing the first pair by two copies of either member and averaging costs at most one half on the unordered pairs $AC,AE,BE$, giving the second.

$$
 F_R-3t\le W_r-D_x-D_y,\qquad
 F_R-3t\le S_x-(T_y+T_r)/2 .
$$

Two more bounds sum pairwise table entries that dominate $3I$ on the 64 triples [N561]. The pointwise facts hold without a density. The estimates that turn these bounds into strict deficits for $\alpha\le1/20$ are as follows.

| Region | Estimate and location |
| --- | --- |
| $x\le0.30$ | The precision diagonals are at most $35/26$, the partial correlations at most $3/7$ in magnitude. The coefficient in N562 exceeds $0.328>0.30$, sufficient by N88 at every level. |
| $u(x)\le0.13$ | $b\tan(\arccos x)<0.27$. A radial secant inequality permits a random merge [N562]. |
| $0.13\le u(x)\le0.8$ | Six pair probabilities by angular integration, with the four bounds above and in N561 [N563]. |
| $u(x)\ge0.8,\ x\ge0.75$ | Normalize the folded bivariate density before subtracting small probabilities [N564]. |
| $0.30\le x\le0.75$ | Bound the positive part of $K$ by conditional regression [N565]. |

The last three estimates are strict. In the merge case N562 treats an independent third coordinate separately. The first two branches give exactly the equality configurations of §2. N566 details the interval checks, including the limit $b^{-2}=0$.

## 4　The rest of the three-test proof

### 4.1　Middle levels, $1/20\le\alpha\le9/10$

Use angles $A=\arccos x,\ B=\arccos y,\ C=\arccos R_{23}$. The Gram determinant condition and the ordering give precisely

$$
 0\le A\le B\le\pi/2,\qquad B\le C\le\min(\pi-B,A+B).
$$

N562 handles $x\le0.30$. For $A\le0.20$, N573 bounds twice the conditional tail of a set containing one member of the first pair by the sum of the two merged-model envelopes. Convexity on the large-radius part and a two-variable enclosure on the remainder prove the comparison. The two-group result and the independent-coordinate identity in N574 give strictness except in the equality cases.

It remains to cover $\pi/16\le A\le13\pi/32$. Let $f$ be the acceptance indicator on the four bins numbered $0$ to $3$. For fixed third label $w$, take the mixed difference $M_{ij}(w)=f(i,j,w)-f(i-1,j,w)-f(i,j-1,w)+f(i-1,j-1,w)$. Differentiating the normal density in the correlation of $X,Y$ gives its mixed spatial derivative. Integrating by parts twice gives, with $\ell_i=z(it)$ and $L$ the remaining label,

$$
 \pi\,\partial_C D_R=-\sum_{i,j=1}^3\sum_{\epsilon=\pm1}
 \epsilon\,e^{-\frac{\ell_i^2-2\epsilon\ell_i\ell_j\cos C+\ell_j^2}{2\sin^2 C}}
 \mathbb E[M_{ij}(L)\mid X=\ell_i,Y=\epsilon\ell_j].
$$

Each expectation uses a one-dimensional Gaussian. Starting at $(A,\pi/2,\pi/2)$ with deficit $(1-\alpha)D_x+2tT_x$, integrate along $(A,\theta,\theta)$, then vary $C$. N574–576 integrate enclosing bounds, including the cost of moving from a corner to any point of its rectangle. In units of $2^{-38}$ the smallest lower bound over the three angle ranges is $11303$. Singular endpoints follow by continuity, since marginal threshold equalities have probability zero.

### 4.2　High levels, $9/10\le\alpha<1$

Return to bin notation. Write $\delta=1-\alpha$ and $H_{ijk}=\mathbb E[E_i(B_j-A_j)(C_k+E_k)]$ for distinct indices. Conditional on $Z_j$, the symmetric box for $(Z_i,Z_k)$ has even log-concave probability in the conditioning value [N54, N567]. Thus $H_{ijk}\ge0$. A bin identity gives

$$
 D_R=\tfrac12\sum_{i,j,k\ {\rm distinct}}H_{ijk}
 +\sum_{i<j}\big(CE_{|R_{ij}|}+\Pr(E_iE_j A_k)\big)+\Pr(E_1 E_2 E_3)-\delta ,
$$

where $k$ in the pair sum is the remaining index. For $\sqrt{1-x^2}\ge0.175$ the terms after the first sum have strictly positive total unless $x=0$ [N568]. Below that cutoff N569 keeps the disagreement of the closest pair and obtains a positive lower bound $0.002\delta\sqrt{1-x^2}/0.175$ when $x<1$. At $x=1$ apply §2. This completes Theorem 1.

## 5　Four tests at low levels

Fix $t=\alpha/4$, $\ell_k=z(kt)$, $b=\ell_2>2.23$, $h=\max_{i\ne j}|R_{ij}|$. Work first with positive definite $R$. For an ordered pair $(i,j)$ change signs so $r=R_{ij}\ge0$. From the two remaining coordinates compute $U$ and $W$, the largest total counts when one and two members respectively are forced, omitting $j$ in the first computation. Thus $1\le U<W\le4$. With only $i$ forced and $j$ restored, the count is $W$ if $p_j\le Wt$, and $U$ otherwise.

Set $A_q(x)=\min(1,G(x)/(qt))$, $\sigma^2=1-r^2$ and

$$
 \begin{aligned}
 M_\pm&=\mathbb E[(A_U(x)-A_k(x))\mathbf1_{\{W=k\}}\mid Z_i=x,Z_j=\pm\ell_k],\\
 f_\pm&=\phi((\ell_k\mp rx)/\sigma)/\sigma .
 \end{aligned}
$$

Integrate the forced share by parts in $x$. The remaining conditional density translates with $x$, so its derivative is a sum of spatial derivatives. Boundary jumps occur at $\pm\ell_k$. Pairing the signs gives [N79, N790, N1046]

$$
 D_R=t\sum_{i\ne j}\sum_{k=2}^4r\int_{\ell_k}^\infty
       [(f_+-f_-)M_+ +f_-(M_+-M_-)]\,dx .
$$

The first term is nonnegative. For the second term, $W=k$ and $U<k-1$ require at least one extra p-value in $((k-1)t,kt]$. This narrower interval matters when the largest correlation is close to one.

### Exhaustion by the strongest edge

**Weak edges.** If $h\le1/2$, N1047–1048 allocate losses on triangles and give

$$
 \frac{D_R}{t^2b^2}\ge
 \begin{cases}0.04\sum_{i\ne j}R_{ij}^2,& h\le1/10,\\
 0.0004,&1/10<h\le1/2.\end{cases}
$$

**Strong triangle.** If three edges on one triangle are at least $0.6$ in magnitude, N1052–1057 restrict the boundary measure according to membership of the fourth test. When a row has two very close neighbors, the whole triangle can be merged down to one direction. Otherwise the three row bounds include the alternatives $0.43-2(0.153)>0$ and $2(0.085)-0.153>0$, with the remaining uniformly strong case covered by N1050. See N1057 §3 for the singular limit.

## 6　Finishing the unrestricted four-test ranges

**Remaining low-level cases.** Now $h>1/2$ and there is no strong triangle. At each other vertex the smaller absolute correlation with the endpoints of a maximal edge is at most $0.6$. Put $s=\sqrt{1-h^2}$.

- If $bs\ge0.16$, N1051, N1053 and N1058 retain positive contributions from both orientations of the maximal edge. Their joint lower bound pays for the negative terms on all six edges, with $D_R\ge0.03t^2$.
- If $bs<0.16$, then $h>0.95$ and $b\tan(\arccos h)=bs/h<0.17$. N1057 bounds rejection by the mean after replacing both endpoints by either one. Each new model has multiplicities $2,1,1$. N1059 proves this case separately using the previously established strong triangle and edge estimates, the two-group case and direct bounds for the remaining three labels. This order avoids a circular use of Theorem 2.

N1057 §2 handles strictness under merging. The case $h=1$ already has duplicates and uses N1059 directly. N1060–1061 assemble the branches and identify the finite inequalities in each.

### Four tests at $0.9999\le\alpha<1$

Combine duplicate lines. For a remaining line $i$ of relative weight $w_i$, write $E_i=\{|Z_i|<z(\alpha)\}$, with probability $\delta=1-\alpha$. Let $W_j$ be the standardized residual of $Z_j$ after regression on $Z_i$. The function $-\log G(\sqrt y)$ is concave, increasing and zero at zero [N578]. Subadditivity implies

$$
 z(\alpha q)^2\ge z(\alpha)^2+z(q)^2 .
$$

On $E_i$, a successful set of relative mass $q$ omits $i$. Since $|Z_j|^2\le Z_i^2+W_j^2$, every selected residual exceeds $z(q)$ in magnitude. With $n=4(1-w_i)$ residual copies, the resulting test has level $n/4$ independently of $\alpha$. By Theorem 1 and §2 the conditional acceptance probability is at least $w_i$.

An overlap correction is required. N577 merges lines within $0.10$ radians. For separated lines N580 handles maximum absolute correlation $x\le0.10$ by N87. Otherwise, putting $s=\sqrt{1-x^2}$, N580–582 give each endpoint of a strongest pair an extra acceptance probability $h_*$ with $2h_*>6\cdot10^{-4}/s$. Each intersection $E_i\cap E_j$ costs at most $\delta^2/s$ by the centered conditional normal bound. Hence acceptance exceeds $\delta$. N577 supplies the equality analysis. This proves Theorem 2.

## 7　Four tests in a plane

We prove Theorem 3. By Theorem 2 it suffices to treat $\alpha\ge0.05$. Represent the observations as projections of a two-dimensional standard Gaussian and combine coincident lines. Write $x_i\in\mathbb R/\pi\mathbb Z$ for the $n$ remaining angles, with multiplicities $d_i$ summing to four. Put $z_k=z(k\alpha/4)$. With angular distance measured modulo $\pi$, define

$$
 g_k(u)=\exp(-z_k^2\sec^2 u/2),\qquad
 f(\theta;x)=\max_{\varnothing\ne S\subseteq[n]}\min_{i\in S}g_{\sum_{j\in S}d_j}(\theta-x_i).
$$

Set the profile to zero at the perpendicular and extend periodically. It is smooth there for $\alpha<1$. With $g_0=0$, use zero also for any out-of-range upper estimate of distance in a merge comparison. The radius has survival function $\exp(-r^2/2)$, so

$$
 F(x)=\frac{1}{\pi}\int_0^\pi f(\theta;x)\,d\theta .
$$

Equivalently sort the four distances with repetitions, and maximize $g_k$ at distance number $k$. One and two distinct lines were treated in §2. We proceed by induction on $n=3,4$.

### A weighted merge

Take two lines at distance at most $\beta$. Replace both by one of them, chosen with probability proportional to multiplicity. For a maximizing set containing both or neither, each replacement preserves a lower bound of $f$. Otherwise let $a$ be the included multiplicity, $b$ the excluded one, $v$ the total of the other selected lines and $u$ the greatest selected distance. For $K=v+a+b$ it suffices that

$$
 (a+b)g_{v+a}(u)\le a g_K(u)+b\max\{g_v(u),g_K(u+\beta)\}.
$$

Indeed one can keep all the selected lines and their new copies when the included line is chosen. Otherwise one can drop the pair or include both at distance at most $u+\beta$. Take the second option's bound to be zero if $u+\beta\ge\pi/2$. Section 10 verifies the inequality for all seven triples $(a,b,v)$ needed here.

After either replacement there are $n-1$ lines. For $n=3$ the remaining line cannot be perpendicular to both distinct candidates. For $n=4$ each replacement leaves three distinct lines in a plane. Thus at least one comparison is strict by induction. It remains to prove strictness for lines separated by the corresponding $\beta$.

## 8　Second variation of the angular average

Fix the level. Write $M_k=\max|g_k'|$. Substituting $X=z_k^2\sec^2u$ gives

$$
 M_k=X_k\sqrt{X_k/z_k^2-1}\ e^{-X_k/2},\qquad
 X_k=\frac{3+z_k^2+\sqrt{(3+z_k^2)^2-8z_k^2}}{2}.
$$

Indeed $X\sqrt{X/z_k^2-1}\ e^{-X/2}$ has just this critical point above $z_k^2$, by logarithmic differentiation. Decreasing $z_k$ enlarges the domain and increases the integrand at fixed $X$. Hence $M_1\le\cdots\le M_4$. The derivative has one extremum on each side of a center, so $\int_0^\pi(-g_k'')_+=2M_k$.

**Lemma.** On a segment $x+tv$ without line collisions, with $w=\max_i v_i-\min_i v_i$, the function $F(x+tv)+n^2 M_3 w^2 t^2/(2\pi)$ is convex.

**Proof.** Near any fixed configuration of distinct lines, the maximizing expression is locally a single smooth profile at almost every angle. Indeed all equalities at positive height between two different lines are given by

$$
 (u_i/z_k\ \pm\ u_j/z_\ell)\cdot(\cos\theta,\sin\theta)=0,
 \qquad u_i=(\cos x_i,\sin x_i).
$$

Each vector in parentheses is nonzero. Different ranks on one line cannot tie at positive height. Finite maxima and minima are uniformly Lipschitz in the angles. Dominated convergence first gives differentiability of the average, then continuity of its first derivatives.

At an ordinary switch, let $a,b$ be the angular slopes of the profiles on the left and right, attached to lines $i,j$. The crossing is transverse by the displayed equation. Its angular speed is $(a v_i-b v_j)/(a-b)$. Differentiate the integral on each smooth piece twice. The first boundary terms cancel by continuity. The integral of the second derivative contributes the endpoint slopes times the squared velocities. Adding the moving boundary term gives the following contribution to $\pi F''$.

$$
 a v_i^2-b v_j^2+\frac{(a v_i-b v_j)^2}{b-a}
 =\frac{ab}{b-a}(v_i-v_j)^2.
$$

The signs determine which of these contributions require a bound. The next page also handles segments with simultaneous switches.

## 9　Counting switches and rounding the lines

**Continuation of the proof.** At a switch with the same rank, distinct maximizing sets of that rank are impossible. Their union would have a higher rank, improving every selected profile at the common positive height. Thus a single set switches its limiting member by a minimum. Equal distances for distinct lines have opposite slopes, with $a>0>b$. The corner contribution is nonnegative.

If the ranks differ and there is no triple tie at the active height, each competing set has a unique limiting member. The switch is a maximum, so $a<b$. A negative contribution requires $a<0<b$, a local minimum. Its magnitude is at most

$$
 \frac{|a|b}{|a|+b}w^2\le\min(|a|,b)w^2\le M_3 w^2,
$$

since one of the two ranks is at most three. Local maxima occur only at a line center or at one of the two bisectors of a pair. There are at most $n+2\binom n2=n^2$ such locations. The envelope is positive, has finitely many pieces and has no constant arc. On the circle the counts of local minima and maxima agree. Summation proves $\pi F''\ge-n^2 M_3 w^2$ at ordinary configurations.

A positive triple tie uses three distinct lines. For fixed signs and ranks it forces the determinant of two of the displayed comparison vectors in §8 to vanish. This analytic condition has empty interior, since with the first two lines fixed there are finitely many possible directions of the third. Choose a generic starting point so none of these finitely many determinants vanish there. On the compact segment their zeros are isolated and finite by analyticity. At every other time the active switches are ordinary. Simultaneous ties at different heights do not affect the active pieces. The continuous first derivative extends the convexity statement across the exceptional times. Approximate any collision-free segment by these segments and pass to the limit. This proves the lemma.

### A common random shift

Choose $H=\pi/N$ and a single uniform $U$ on $[0,1)$. Lift the angles in circular order and set $X_i=H\lfloor x_i/H+U\rfloor$. Then $\mathbb E X_i=x_i$ and the range of $X_i-x_i$ is at most $H$. Every gap, including the last, retains at least $d=\lfloor\beta/H\rfloor$ grid units. In the computations $d\ge1$, so the interpolation has no collision. Apply the tangent inequality in §8 at $t=0$ and take expectations. The linear term cancels, yielding

$$
 F(x)\le\max_X F(X)+\frac{n^2\pi M_3}{2N^2}.
$$

A common shift is essential to this particular gap guarantee. It preserves the cyclic order without conditioning the rounded angles on a separation event.

## 10　A finite certificate for continuous angles

### 10.1　Admissible merge distances

For the merge of §7 take $(a,b)=(1,1),(1,2),(2,1)$ and $0\le v\le4-a-b$ integral. The radii are in radians. Either neighboring row is valid at a shared endpoint.

| Level | $[.05,.10]$ | $[.10,.25]$ | $[.25,.50]$ | $[.50,.98]$ | $[.98,1)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\beta$ | $0.20$ | $0.22$ | $0.26$ | $0.28$ | $0.26$ |

For $j<K$, $z_j^2-z_K^2$ decreases with $\alpha$. Indeed the derivative of $z_j^2$ with respect to $\log\alpha$ is $-2z_jG(z_j)/g(z_j)$, and

$$
 xG(x)/g(x)=\int_0^\infty\exp(-s-s^2/(2x^2))\,ds
$$

increases with $x>0$. Divide the merge inequality by $g_K(u)>0$. On a rectangle $[p,q]\times[l,r]$ in level and angle, upper-bound $(a+b)g_{v+a}/g_K-a$ at $(q,l)$. If that is negative we are done. Otherwise compare with $b g_v/g_K$ or $b g_K(u+\beta)/g_K(u)$ at $(p,r)$ when available. Both lower bounds follow from monotonicity of the gaps above and of $\sec^2(u+\beta)-\sec^2u$. Ignore an option extending past the perpendicular. The [interval program](../../../statistics/gaussian-simes/notebook/checks/check_flat_ends.py) bisects unresolved rectangles, starting with $[0,1.5708]$ in angle. At $q=1$ use the limit. All leaves pass with 136-bit Arb arithmetic.

### 10.2　Quadrature on the angular grid

For the rounded lines of §9 set $L=4N$. Every ordering switch of two distances lies at an endpoint of an integration cell of length $h=\pi/L$, since bisectors are on the half-step grid. Inside each cell $f$ is a maximum of fixed smooth profiles. All jumps in its first derivative are upward. For a cell $[c,c+h]$, integration by parts on smooth pieces gives the integral minus the trapezoid as

$$
 -\tfrac12\int_{[c,c+h]}(\theta-c)(c+h-\theta)\,d f'(\theta).
$$

Interior jumps can only decrease this quantity. The negative smooth curvature is bounded by summing $(-g_k'')_+$ over the $n$ lines and four ranks. With the kernel bounded by $h^2/8$, §8 gives the following upper error for the angular average, including rounding of the configuration,

$$
 E(n,N)=\frac{n\pi\sum_{k=1}^4 M_k}{4L^2}
           +\frac{n^2\pi M_3}{2N^2}.
$$

## 11　Completing the planar proof

### 11.1　Levels from $0.05$ through $0.99$

Write $U=10^9$. At a right endpoint $b/U$ the [table generator](../../../statistics/gaussian-simes/notebook/checks/check_flat_mesh.py) uses 128-bit Arb enclosures to round $U g_k(j\pi/L)$ upward to integers. Set the perpendicular value exactly to zero. The [enumerator](../../../statistics/gaussian-simes/notebook/checks/flat_mesh.cpp) takes the largest integer sum $S$ over configurations, after maximizing over ranks at each of $L$ angles. The periodic trapezoid is the simple average of these values.

For three lines place the double line at zero and enumerate gaps $a,b',c$ summing to $N$ with each gap at least $d$ and $a\le c$ by reflection. For four lines keep the lexicographically least gap word under rotations and reflections. Its first gap is smallest, and its last is at least its second, justifying the loop bounds. Orbit sizes must sum to $\binom{N-nd+n-1}{n-1}$. A second implementation by sorting verifies the reported maximizer at each endpoint.

For every row $[a/U,b/U]$ the certificate checks

$$
 \lceil S/L\rceil+\lceil U E(n,N)\rceil\le a-65453 .
$$

Since rejection is nondecreasing in level, the bound at $b/U$ controls the entire row for each configuration separated by its specified $\beta$. Otherwise use §7. The [certificate](../../../statistics/gaussian-simes/formal/Grid.lean) contains 102 rows for three lines and 59 for four, grouped into 24 bands, with $48\le N\le288$ and [686,749 configuration-level evaluations](../../../statistics/gaussian-simes/notebook/results/flat-mesh.txt). The margin applies to this separated calculation only.

### 11.2　Levels from $0.99$ to one

Let $D$ be the least gap, so $0.20\le D\le\pi/n$. Use §6 with $w_i=d_i/4$ and $z(\alpha)<0.013$. Given $E_i$, all other residuals agree up to sign with the same independent normal $V$. Acceptance has conditional probability at least $w_i$ because rejection requires $|V|\ge z(1-w_i)$. At either endpoint of the closest pair, a successful set must omit another copy or contain every other line. The latter requires the neighbor to cross with residual coefficient $\sin D$. Thus the extra acceptance probability is at least

$$
 B(D)=\min_{w\in\{1/4,1/2\}}\left[1-G\left(\min\left\{z(3/4-w),
 \frac{z(1-w)-0.013}{\sin D}\right\}\right)-w\right].
$$

For each interval $[l,r]$ with cuts $(.20,.45,.70,.90,1.048)$ for $n=3$, or $(.20,.45,.70,.786)$ for $n=4$, the [endpoint check](../../../statistics/gaussian-simes/notebook/results/flat-ends.txt) gives $2B(r)\sin l/\binom n2>0.013$. The surplus $2\delta B(D)$ exceeds the overlap cost $\binom n2\delta^2/\sin D$. This proves strictness, completing the induction and Theorem 3.

## 12　Verification and limitations

The proofs combine three distinct forms of evidence. The analytic steps specify what must be bounded. Interval programs evaluate the finite inequalities. Lean checks discrete and real-algebra implications, the finite calibration result in §2 and the coverage of the two planar lists. None of these components alone verifies a Gaussian theorem.

| Claim | Evidence in this version |
| --- | --- |
| Theorem 1 | Appendix A, N561–569 and N573–576. Six recorded outputs including 64 bin patterns and the angular cover. |
| Theorem 2 | Appendix B, N1046–1061. Eight low-level outputs. Appendix C, N577–578 and N580–582. One additional high-level output plus two checks shared with Theorem 1. |
| Theorem 3 | Sections 7–11, two logs, 161 explicit rows and a generator for the Lean data. It uses the low-level part of Theorem 2. |
| Deterministic checks | [Lean project](../../../statistics/gaussian-simes/formal/) with pinned Mathlib, plus five polynomial checks in [Z3](../../../statistics/gaussian-simes/formal/algebra.smt2). Appendix D contains supporting analyses in their original notation. |

Calibration is an assumption of the finite-law theorem. The Lean statement for the planar transfer takes monotonicity and the right-endpoint bounds as hypotheses. Its finite inputs specify sums, errors, radii and sample counts. The kernel does not compute Gaussian tails, establish the curvature lemma, or certify the enumeration program. The rigorous interpretation of numerical outputs requires correct analytic reductions, outward enclosures, adequate arithmetic ranges and exhaustive implementation of the stated partitions. Replaying these computations tests reproducibility. Independent mathematical review remains necessary.

**Remaining question.** For unrestricted four-dimensional matrices the two end intervals leave $0.05<\alpha<0.9999$ outside Theorem 2. The planar argument covers some singular matrices there. A rank-three matrix need not be planar. No conclusion about arbitrary finite dimension, false nulls or general false discovery rates is inferred.

### Provenance and use of the appendices

The project initiator selected the question as a personal experiment in experiencing AI-assisted exploration. OpenAI Codex developed and assembled the mathematics, wrote the programs and ran the reported checks. Prior work remains credited to its authors. This draft has no claim of institutional endorsement or human scholarly priority.

The appendices retain the numbering of the underlying Chinese proof notes so that corrections and programs can be traced. Local symbols reset in each note. A linked arrow opens its source. Historical comments refer to the date of that note. The consolidated statements of §1 specify the scope of this article. [Build, replay and audit instructions](README.md) accompany the source.

## 13　References and guide to the appendices

### Selected references

1. R. J. Simes (1986). [An improved Bonferroni procedure for multiple tests of significance](https://doi.org/10.1093/biomet/73.3.751). *Biometrika* 73, 751–754.
2. S. K. Sarkar (1998). [Some probability inequalities for ordered MTP₂ random variables. A proof of the Simes conjecture](https://doi.org/10.1214/aos/1028144846). *Annals of Statistics* 26, 494–504.
3. Xianyang Zhang (2026). [Exact Simes inequalities for two-sided Gaussian tests](https://arxiv.org/pdf/2611.02513v1). Preprint, arXiv:2611.02513v1. See especially Theorems 2.1 and 3.1 and Corollary 3.2.
4. A. Prékopa (1973). [On logarithmic concave measures and functions](https://acta.bibl.u-szeged.hu/14411/). *Acta Scientiarum Mathematicarum* 34, 335–343. Used for preservation of log-concavity in §4.
5. Related public working notes, [Gaussian Simes research](https://github.com/Yolanda101/gaussian-simes-research). See the discussion in N573. This article does not import their numerical certificates.

### 中文阅读与复核建议

**附录 A　先看三项。** 第 561 篇把拒绝事件拆成四个区间上的有限比较。第 562 至 566 篇控制低水平。第 567 至 569 篇处理接近 1 时的接受概率。第 573 至 576 篇以独立坐标为积分起点，覆盖中段及奇异边界。

**附录 B　再看四项的低水平。** 可从第 1060 篇的分类和第 1061 篇的复核表读起，再回查第 1046 至 1059 篇。关键是最大相关边给出的正贡献，能否抵消其他边在切换门槛时的损失。

**附录 C　四项高水平。** 第 578 篇解释为何删去一组后，剩余三项的水平固定为 $3/4$。第 580 至 582 篇估计中心事件的重叠。平面情形在正文第 11 节使用同一投影原理，残差只有一个独立方向。

**附录 D　辅助证明。** 主要用到独立组、对数凹性、强制入选后的份额、条件回归和成对密度下界。第 962 篇保留更正说明。各篇中的“已核验”按其具体对象理解。单个程序通过不能代替对整篇证明的独立审查。

平面部分另附[中文推导](../../../statistics/gaussian-simes/notebook/1230-1231/1231-planar.md)。[形式化范围表](../../../statistics/gaussian-simes/formal/README.md)列出 Lean 已证明的命题及外部假设。
