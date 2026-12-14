# Strict gain from standardizing a central projection

14 December 2026. Computer-assisted proof draft, pending independent review. [Chinese notes](583-projection-equality.md) give further details.

## 1. Statement and notation

Let $G(t)=2\bar\Phi(t)$ and $z_q=G^{-1}(q)$. Write the Gaussian variables as projections onto unit vectors $u_i$ spanning $\mathbb R^d$. First combine identical p-values into distinct unoriented lines with positive weights $w_i$ summing to one. Draw an edge between $i$ and $j$ when $\rho_{ij}=u_i^\top u_j\ne0$. Write $N(i)$ for the neighbours of $i$, and $s_{ij}=\sqrt{1-\rho_{ij}^2}$ for $i\ne j$.

On $V_i=u_i^\perp$ let $v_{ij}=(u_j-\rho_{ij}u_i)/s_{ij}$, and define
$$
 H_i(y)=\max_S\frac{\min_{j\in S}|v_{ij}^\top y|}{z_{w(S)}},
 \qquad
 L_i(y)=\max_S\frac{\min_{j\in S}|u_j^\top y|}{z_{w(S)}} .
$$
Here $S$ runs through nonempty sets omitting $i$ and $w(S)=\sum_{j\in S}w_j$. Thus $L_i$ uses the original projections conditional on the $i$th observation being zero, and $H_i$ standardizes their variances. For a standard Gaussian $Y_i$ in $V_i$, put
$$
 P_i=\Pr\{H_i(Y_i)\ge1\},\qquad J_i=\Pr\{H_i(Y_i)\ge1>L_i(Y_i)\}.
$$

**Geometric theorem.** For $m$ distinct lines of equal weight whose graph has at least one edge, some $J_i>0$ if the graph is triangle-free or has maximum degree at most three. All signs and singular correlation matrices are allowed. Section 7 explains the conditional consequence for the original Simes event. The geometric theorem uses no lower-dimensional Simes assumption.

## 2. Consequences of zero gain

Assume all $J_i=0$. Since $H_i\ge L_i$ and both are continuous and positively homogeneous, they coincide everywhere on $V_i$. A strict difference could be scaled to a strict crossing on an open ball.

At any nonzero $y\in V_i$, take a maximizing set $S$ for $L_i$ and let $c$ be the smallest absolute projection there. This is positive by spanning. Some member attaining $c$ is orthogonal to $i$, or standardization would increase the minimum. Every excluded label other than $i$ has standardized absolute projection less than $c$, or it could be added after standardization, strictly decreasing the denominator. In particular the vectors orthogonal to $i$ span $V_i$. Hence for $g$ distinct lines the maximum degree satisfies $\Delta\le g-d$.

For an edge $i,j$ take $y=v_{ij}$. Then $j$ must be selected, and some $k\in N(j)$ orthogonal to $i$ attains the minimum. Comparing with the standardized singleton $j$ gives
$$
 |\rho_{jk}|=c s_{ij}\le s_{ij}^2,\qquad
 w(S)\ge G(c z_{w_j}),\qquad
 |\rho_{jl}-\rho_{ij}\rho_{il}|\ge|\rho_{jk}|\quad(l\in S). \tag{1}
$$
Each directed edge must therefore admit an additional neighbour of its head orthogonal to its tail.

Two useful observations follow.

* On a line segment in $V_i$ where all absolute projections onto vectors orthogonal to $i$ are nondecreasing, $L_i$ is nondecreasing. It is a continuous selection among a finite number of those projections divided by fixed positive thresholds. Partitioning the segment at their breakpoints and intersections proves the claim.
* At $y=u_k$, deletion of any $i$ orthogonal to $k$ gives the same original optimum and the same maximizing sets. All these sets include $k$ and otherwise only neighbours of $k$. If a nonsingleton maximizes, at least two neighbours attain its minimum. Otherwise let $j$ be the only one. Use (1) for $k,j$ to find $i\perp k$ adjacent to $j$. Then $j$ cannot be the sole minimizer in $V_i$.

If $N(j)\setminus(\{i\}\cup N(i))=\{k\}$ for an edge $i,j$, the singleton $k$ is strictly suboptimal at $u_k$. Indeed, orient $\rho_{jk}>0$. Move on the segment from $(u_j-\rho_{ij}u_i)/\rho_{jk}$ to $u_k$. Among directions perpendicular to $i$, the $k$ projection is constantly 1 and all others start at zero. At the start $j$ has projection $s_{ij}^2/\rho_{jk}\ge1$ by (1). Thus $L_i(u_k)\ge1/z_{w_j+w_k}>1/z_{w_k}$.

## 3. When a singleton is forced

Suppose $N(k)$ is an orthogonal family. Then only the singleton maximizes at $u_k$. For a contrary maximizing set take its minimizing neighbours $M$, sign them to have the same positive projection $c$, and choose $j\in M$. Use (1) for $k,j$ to find $i\perp k$ adjacent to $j$. Let $M_0$ be the nonempty set of members of $M$ orthogonal to $i$. Set $q=|M_0|$ and move to
$$
 y=u_k+\epsilon\left(\sum_{l\in M_0}u_l-qc\,u_k\right)\in V_i .
$$
The $k$ projection stays fixed. Orthogonality and $j\in M\setminus M_0$ give $(q+1)c^2\le1$ by Bessel's inequality. Each $M_0$ projection grows at rate $1-qc^2>0$. All other neighbours have their absolute projections multiplied by $1-\epsilon qc$, including $j$. For small $\epsilon>0$ the original score for the chosen set decreases. Other tied sets have different minima, since all entries at least as large as a maximizing minimum must be included. Their minimizing projections cannot increase. All previously inferior sets stay below the initial maximum by continuity. Yet for the chosen standardized set, the $M_0$ entries increased and the other minimizing entries already started strictly above $c$ because of standardization. This contradicts $H_i=L_i$.

With a unique original singleton in a neighbourhood of $u_k$, no standardized nonsingleton can tie there at $u_k$ with a unique minimizing neighbour. Such a neighbour has standardized absolute projection strictly between 0 and 1. Move in its signed standardized direction projected perpendicular to $u_k$ within $V_i$. The standardized minimum increases while the singleton stays fixed. In particular
$$
 \frac{|\rho_{jk}|}{s_{ij}}<\frac{z_{w_j+w_k}}{z_{w_k}}
 \qquad(i\perp k,\ j\in N(k)). \tag{2}
$$

For completeness the original singleton is also forced when the maximum degree is three, even with triangles. Any two nonsingleton maximizers would have disjoint sets of minimizing neighbours, each of size at least two. Thus only the singleton can tie with a nonsingleton. Use $M,j,i,M_0,c$ as above.

* If $|M|=2$, write $M_0=\{l\}$ and move along $u_l-c u_k$. The $k$ projection stays fixed. The $l$ projection grows at rate $1-c^2>0$ while the $j$ projection grows at the strictly smaller rate $\rho_{jl}-c^2$. After standardizing, $j$ starts strictly higher. The standardized branch thus beats both possible original branches for a small positive move.
* If $|M|=3$, at least one $j$ in $M$ has no neighbour in $M$. Otherwise one member is adjacent to the other two and already uses all three edges, contrary to (1) applied from $k$ to that member. Move along $v=\sum_{l\in M_0}u_l-|M_0|c u_k$. The $k$ projection stays fixed and the $j$ projection decreases. The members of $M_0$ have equal rates since there are at most two. The sum of these rates is $\|v\|^2>0$, since $u_j^\top v<0$. Again standardization strictly improves the decision boundary.

Under maximum degree three, a triangle would now contradict the segment argument at the end of Section 2. For its directed edge $i,j$, the additional neighbour of $j$ given by (1) is the unique one orthogonal to $i$. We may thus assume the graph triangle-free in both cases of the theorem. Every nonisolated vertex has degree at least three, since (1) excludes degree one and the segment argument excludes degree two. Each neighbourhood is orthogonal, so $\Delta\le d$ and $\Delta\le g-d$, giving $\Delta\le g/2$.

## 4. The weakest edge

For the remainder give each of the $m$ lines weight $1/m$ and put $c_h=z_{h/m}/z_{1/m}$. Multiply both functions by $z_{1/m}$ so a set of size $h$ is scored by its smallest absolute projection divided by $c_h$.

Choose a weakest edge $i,j$, taking $j$ to be the endpoint of greater or equal degree. Let $D=\deg(j)$, $r=|\rho_{ij}|$, $s=s_{ij}$ and $v=r/s$. At $y_0=v_{ij}$ order and orient the directions in $N(j)\setminus\{i\}$ as $e_1,\dots,e_{D-1}$ with projections
$$
 b_1\ge\cdots\ge b_{D-1}\ge v,\qquad
 \sum_l b_l^2\le1,\qquad u_j^\top e_l=s b_l.
$$
By (2) at $e_1$, $b_1<c_2$. Every other neighbour $h$ of $i$ has absolute projection $r|\rho_{ih}|/s<v$ by absence of triangles. All remaining entries except $j$ are zero. By (1) a maximizing original set includes $j$ and has a minimizing member among the $e_l$. Its score is at least 1 by the standardized singleton $j$. Hence
$$
 b_a\ge t=c_{a+1}\quad\text{for some }2\le a\le D-1,\qquad a t^2\le1 . \tag{3}
$$
Also $r\le R=\min(1/\sqrt D,c_{D+1})$ by orthogonality and the original singleton comparison at $u_j$. Write $S=\sqrt{1-R^2}$.

There is a second important bound whenever (3) holds,
$$
 b_{a-1}\le t/s. \tag{4}
$$
Take a neighbour $h$ of $e_a$ other than $j$. It is orthogonal to $j$. In $H_h(u_j)$ the projection on the standardized $e_a$ is at least $b_a$ since $r$ is a smallest edge magnitude. The preceding $a-1$ projections are at least $s b_{a-1}$. If (4) failed the set of these $a$ neighbours and $j$ would beat its singleton or give a tie with a unique minimizing neighbour, both excluded by Section 3.

**Large counts.** With $L=a+1$, (3) requires $(L-1)z_{L/m}^2\le z_{1/m}^2$ somewhere on $[3,m/2]$. The left side has its minimum at an endpoint. In the variable $u=z_{L/m}$ its derivative is $mu[2G(u)-2/m-u g_0(u)]$ with $g_0=2\phi$. The bracket has derivative $(u^2-3)g_0(u)$ and negative limit, so it can only change sign from positive to negative. Both endpoint ratios to $z_{1/m}^2$ increase for $m\ge19$. Indeed the logarithmic derivative of $z_{k/m}$ with respect to $m$ for fixed $k$ is $1/e(z_{k/m})$, where $e(u)=ug_0(u)/G(u)$ is increasing and exceeds $u^2$ for $u>0$ by the normal tail bound. The ratio at $m/2$ has logarithmic derivative $m/(m-2)-2/e(z_{1/m})>0$ since $z_{1/19}^2>2$. At 19 the ratios exceed 1.062 and 1.029 respectively. Similarly $a=2$ is impossible from $m=16$ on. Numerical comparisons are described in Section 8.

## 5. Both endpoints have degree three

Here $6\le m\le15$ by (3). Write $B=b_1$, $C=b_2$, $p=c_2$, $q=c_3$ and $t=c_4$. Then $B\ge C\ge q$ and (4) gives $sB\le q$. Thus
$$
 B^2+C^2\le E=\min(1,2q^2/S^2).
$$
For $m=9$ tighten $E$ by taking the minimum with $2q^2(1+t^2)$. Indeed $q\sqrt{1-t^2}>t$. In $H_h(u_j)$ for a neighbour $h$ of $i$ different from $j$, the two $e_l$ have projections above $t$, and the standardized $i$ has projection at least $r/s$. Thus $r/s\le t$ by the four-item comparison.

Let $A=\sqrt{E/2}-q$, $D_0=\sqrt2 A$. The finite checks give
$$
 2q^2<E<p^2+q^2,\quad S>q,\quad Rp+D_0<q.
$$
Take
$$
 y=y_0+(C-q+\epsilon)((C/B)e_1-e_2)
$$
for sufficiently small $\epsilon>0$. The displacement has norm at most $D_0+\sqrt2\epsilon$. It is perpendicular to $u_i$ and $u_j$, so the standardized singleton $j$ still scores 1. The second projection is now $q-\epsilon$, and the first is less than $p$ because
$$
 B+(C/B)(C-q)\le\sqrt{B^2+C^2-q^2}<p.
$$
The difference of the squares in the first comparison is $(C-q)^2(1-C^2/B^2)\ge0$. Each other neighbour $h$ of $i$ starts below $rp$, using (2) at $u_h$ with the $j$ coordinate removed, so it ends below $q-\epsilon$.

An initially zero projection cannot enter a set scoring at least 1. For $m\le8$ or $m\ge13$ in this case, $D_0<c_{m-1}$. For $9\le m\le12$ the checks give
$$
 D_0<c_{m-2},\quad Ap<c_{m-1},\quad D_0^2<(m-6)c_{m-1}^2 .
$$
The first inequality would require all $m-1$ residuals to enter. At least $m-6$ start at zero. Any such direction adjacent to at most one of $e_1,e_2$ changes by at most $(A+\epsilon)p$ since every original edge magnitude is less than $p$ by the singleton comparison. The second inequality forces all initially zero directions to be neighbours of $e_1$. They are mutually orthogonal. The third inequality excludes having each displacement projection at least $c_{m-1}$.

A minimizing member perpendicular to $i$ must now be $e_1$ or $e_2$. If it is $e_1$ at most two entries can be used, with minimum below $p$. If it is $e_2$ at most three can be used, with minimum below $q$. Neither scores 1, a contradiction.

## 6. An endpoint of degree at least four

Here $8\le m\le18$. The index in (3) is unique. Indeed if also $b_h\ge c_{h+1}$ for $2\le h<a$, orthogonality gives
$$
 h c_{h+1}^2+(a-h)t^2\le1.
$$
The finite checks show this requires $h=a-1$ and $S c_{h+1}>t$, contrary to (4).

Write $b=D-1-a$ for the number of remaining projections. From (4) and the lower bound $v$ on the remaining projections,
$$
 b_a^2\le\min(t^2(1+v^2),(1-bv^2)/a).
$$
The first quantity increases and the second is nonincreasing in $v^2$. Their intersection, together with (4), gives
$$
 b_a\le U=\min\left(t/S,\ t\sqrt{(b+1)/(b+a t^2)}\right).
$$
Let $A=U-t$ and $B=\sqrt2 A$. The finite comparisons are
$$
 t/S+A<c_a,\quad B<c_{m-1},\quad R c_2+B<c_D,\quad
 c_2^2+\frac{2t^2}{(1+S)^2}<1.
$$
Move to
$$
 y=y_0+(b_a-t+\epsilon)\big((b_a/b_{a-1})e_{a-1}-e_a\big)
$$
for sufficiently small $\epsilon>0$. Again the standardized singleton $j$ scores 1. The projection on $e_a$ drops to $t-\epsilon$ and the preceding projection increases to at most $t/S+A+\epsilon<c_a$. By uniqueness of (3) every projection $e_l^\top y$ is now below $c_{l+1}$, using the original labels. All are at least $\min(v,c_D-\epsilon)$.

An initially zero projection is bounded by $B+\sqrt2\epsilon<c_{m-1}$. Any other neighbour of $i$ starts below $r c_2$ by (2), hence finishes below $c_D-\epsilon$. It also finishes below $v$ because
$$
 \frac{r c_2+\sqrt2(b_a-t)}{v}
 \le s c_2+\frac{\sqrt2\,tr}{1+s}
 \le\sqrt{c_2^2+2t^2/(1+S)^2}<1.
$$
A maximizing set for the original projections must score at least 1 and have a minimizing member perpendicular to $i$. That member must be one of the $e_l$, so none of the other neighbours of $i$ can enter. If $h\ge1$ entries from the list of $e_l$ enter, the largest label $l$ is at least $h$ and its projection is strictly below $c_{l+1}\le c_{h+1}$. At most $h+1$ entries are used. This contradiction proves the geometric theorem.

## 7. What follows for Simes near level one

Let $F_R(\alpha)$ denote the original rejection probability. For a fixed table, or tables converging to distinct limiting lines with fixed positive weights,
$$
 \lim_{\alpha\uparrow1}\frac{\alpha-F_R(\alpha)}{1-\alpha}
 =\sum_i(1-w_i-P_i+J_i), \tag{5}
$$
with quantities on the right evaluated at the limit. Indeed acceptance requires at least one central observation $|Z_i|<z_\alpha$. Pairwise overlaps cost at most $(1-\alpha)^2/s_{ij}$ by [central projection](../577-582/578-central-projection.md). On this central event $i$ cannot enter. The other projections converge conditionally to the unstandardized projections in $V_i$, so rejection tends to $P_i-J_i$. Individual limiting variances are strictly positive. This justifies the limit even if the joint rank drops, by coupling the projections in a common ambient space.

**Four directions.** Take independent standard normals $X,Y$ and the four tests $X,Y,(X+Y)/\sqrt2,(X-Y)/\sqrt2$. Their graph is a cycle. Given $X=0$, the remaining absolute projections are $|Y|,|Y|/\sqrt2,|Y|/\sqrt2$. After standardization all three equal $|Y|$. Write $b=z_{3/4}$. The original conditional threshold for $|Y|$ is
$$
 \min(z_{1/4},\sqrt2\,z_{1/2},\sqrt2\,b)=\sqrt2\,b
$$
since $z_{1/4}>z_{9/16}\ge\sqrt2\,b$ by [Note 578](../577-582/578-central-projection.md). Thus the decision changes exactly on $b\le|Y|<\sqrt2\,b$. By symmetry each $P_i=3/4$ and each $J_i=3/4-G(\sqrt2\,b)\approx0.09773951$. This is the conditional probability of a change. For the original test, the limit in (5) is $4J_i\approx0.39095805$. See [Note 583](583-projection-equality.md) for code.

**Conditional result.** Fix $m\ge3$ and assume the equal-weight Gaussian inequality for $n=m-1,m-2$ at the respective single levels $n/m$, for all correlation matrices. Then there is $\epsilon_m>0$ such that the full $m$-test inequality, with equality exactly for independent groups of identical p-values, holds whenever
$$
 1-\epsilon_m\le\alpha<1,\qquad
 \max_{i<j<k}\min(|\rho_{ij}|,|\rho_{ik}|,|\rho_{jk}|)\le\epsilon_m .
$$
There is no equality hypothesis on the two lower counts.

Otherwise take a violating sequence, allowing extra equality cases, with levels tending to 1 and the displayed correlation statistic tending to zero. Pass to convergent directions. The limiting graph on the original labels is triangle-free. Each limiting coincident group has size at most two, and a group of two is orthogonal to all other groups. Apply the [angular merging bound](../577-582/577-discrete-merge.md) to these groups before taking the limit. The original probability is bounded by an average over finitely many choices of representatives. Each representative table has the same distinct limiting lines and weights. For orthogonal limiting groups the [spectral criterion](../051-100/87-regression-simes.md) applies eventually, with the strictness argument for merging in [Note 577](../577-582/577-discrete-merge.md).

Otherwise each $P_i\le1-w_i$ by the two lower-dimensional hypotheses. Some $J_i$ must be positive. To see this with duplicate isolated labels, restrict the functions in Section 1 to the span of nonisolated lines intersected with $V_i$. Isolated projections vanish, and all remaining weights equal $1/m$. The proof above applies unchanged. With $g'$ nonisolated lines of rank $d'$, the degree bound is $\Delta\le\min(d',g'-d')\le m/2$. All thresholds remain $z_{k/m}$ and at most $m-1$ residual positions are available. Thus (5) gives strictness eventually for every representative table. This contradicts the sequence.

**Without a graph restriction**, suppose no smaller test count $n$ has a strict counterexample at level $n/m$. Any sequence as above violating the conclusion near level 1, now without the correlation bound, must after merging limiting copies satisfy $P_i=1-w_i$ and $J_i=0$ for every group, by (5). The limiting graph before merging must contain a triangle. The limiting rank $d$ must satisfy $m-d\ge4$. Indeed $\Delta\ge3$ by [Note 585](585-projection-alternative.md) and $\Delta\le g-d$. If $g<m$ this suffices, while $g=m$ forces $\Delta\ge4$ by the geometric theorem. These conclusions concern the limiting rank. Individual matrices in the sequence may be nonsingular. The necessary conditions fall short of resolving the general conjecture.

## 8. Arithmetic

The [Arb program](../checks/check_projection_graph.py) checks the endpoint bounds, the comparisons in Section 5, and 127 candidate indices in Section 6. Of these, 46 survive the squared projection bound, giving 55 pairs of indices to check. Precision is 120 bits.

The [integer interval audit](../checks/audit_projection_graph.py) uses the Python standard library. It encloses $\pi$ by Machin's formula and alternating arctangent sums. For $0\le x\le2$ it integrates the alternating series for $\exp(-x^2/2)$ through terms 31 and 32 to enclose $G(x)$. The absolute term ratio is at most $2(2k+1)/((k+1)(2k+3))<1$. A grid of $10^{-24}$ and outward rounding with unbounded integers enclose each operation. It bisects 45 times per quantile, then checks both endpoints by exact comparisons. The two programs implement the same mathematical reductions with different arithmetic. They do not verify those reductions themselves. See the [replay instructions](../../REPRODUCE.md).
