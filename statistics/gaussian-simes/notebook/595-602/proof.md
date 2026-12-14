# Conditional projections and limits at fixed rank

14 December 2026. Analytic proof notes awaiting independent review. For detail see the linked Chinese drafts.

## 1. From a failed contact condition to paired directions

Use distinct unit lines spanning $\mathbb R^d$ with positive weights of total at most one. Write $G(t)=2\bar\Phi(t)$, $z_q=G^{-1}(q)$, and
$$
 f(y)=\max_{\varnothing\ne S\subsetneq\{1,\ldots,g\}}
 \frac{\min_{l\in S}|u_l^\top y|}{z_{w(S)}} .
$$
Suppose all gains $J_i$ in [Note 583](../583-591/583-projection-equality.md) vanish. By continuity and homogeneity the standardized and original scores then agree everywhere on $u_i^\perp$. Near each nonzero point of that hyperplane one has $f(x)\le f(P_i x)$ for the orthogonal projection $P_i$ onto $u_i^\perp$. Indeed zero entries cannot belong to a maximizing set nearby. For each originally nonzero entry not perpendicular to $i$, standardizing after projection strictly increases its magnitude at the point and hence in a neighbourhood. The perpendicular entries are unchanged.

For a proper nonzero span $E$ of original directions put $W=E^\perp$. Near any nonzero $y\in W$, one has $f(x)\le f(\operatorname{proj}_W x)$ by cycling the individual projections. Their product fixes $W$ and strictly contracts $E$ in operator norm by compactness. See [Note 592](../592-594/592-simultaneous-centres.md).

Write $\mathcal C(E)$ if at every such $y$ some maximizing set has a minimizing member in $W$. This holds for one generator since otherwise standardization would increase the minimum. The condition implies that the original lines in $W$ span it.

Suppose $\mathcal C(E)$ fails. Choose a point of failure outside the finite family of proper hyperplanes equating distinct vectors of the form $\operatorname{proj}_W(\pm u_l)/z_{w(S)}$ when paired with $y$. This is possible since the contact locus is closed. Orient positive projections towards $y$. For each maximizing $S$, write $c_S=f(y)z_{w(S)}$ and let $M_S$ be its minimizers. By the choice of $y$, all $l\in M_S$ have $W$ projection $c_S a$ with one fixed vector $a$ across all ties. Select $S_*$ with largest $c_S$. Then
$$
 \lambda_S=\sqrt{c_S^{-2}-\|a\|^2}>0
$$
is smallest at $S_*$. In any unit direction $n\in E$, the right derivative divided by $f(y)$ is
$$
 \max_S\min_{l\in M_S}\frac{u_l^\top n}{c_S}\ \in[-\lambda_*,0]
$$
where the maximum is over the original ties. The lower bound uses $S_*$ and the upper bound uses local maximality.

Let a generated hyperplane $D$ in $E$ satisfy $\mathcal C(D)$, with unit normal $n$ in $E$. At $y+t n$ for small positive $t$, a winning minimum is attained in $W\oplus\mathbb R n$. It belongs to an original tied branch $T$ and has slope $\pm\lambda_T$ after division by $f(y)$. The bounds force exactly $-\lambda_*$. Thus the minimum for $S_*$ itself attains its Cauchy lower bound. Repeating for $-n$ forces both lines
$$
 p\pm r n,\qquad p=c_{S_*}a,\quad r=\sqrt{1-\|p\|^2}\in(0,1).
$$
The same $p,r$ work for every such hyperplane. [Note 595](595-facet-slopes.md) supplies the details.

## 2. Six lines

Work within any component with a nonzero edge, restricting the scores to its span and retaining the original weights. Suppose there are no orthogonal original $u,v$ with all four lines $p\pm r u,p\pm r v$ present for $p\perp u,v$, $\|p\|^2=1-r^2$, $0<r<1$. Every proper span of an orthogonal family then satisfies $\mathcal C$ by induction, using Section 1 on deleting any basis direction.

Now take a pair $i,j$ of largest absolute correlation $\mu>0$. Their span enlarged by any orthonormal family perpendicular to both also satisfies $\mathcal C$ whenever proper. Induct on the number added. Deleting $i$ or $j$ gives an orthogonal family. The two corresponding unit normals have absolute inner product $\mu$, so failure would give two distinct lines with inner product $1-r^2+r^2\mu>\mu$ after choosing signs.

The spanning consequence now fills the common perpendicular space with an orthonormal basis of original directions. Delete $j$ from the resulting basis. The remaining orthogonal span has $\mathcal C$, forcing a winning minimum of 1 at the normalized projection of $j$ perpendicular to $i$. But every maximizing set there includes $j$, since its standardized projection is 1 and adding an omitted entry at least as large as the minimum improves the denominator. Its original projection is $\sqrt{1-\mu^2}<1$, a contradiction. Thus the six lines must occur and $\mu\ge\max(r,1-r^2)\ge(\sqrt5-1)/2$. See [Note 596](596-six-lines.md).

## 3. Rank four

Suppose $d=4$ and $\mu\le2/3$. A plane failing $\mathcal C$ can only have pairs of absolute correlation $t\le1/3$. Indeed Section 1 applied to its two generators gives $\mu\ge1-r^2(1-t)$ and $\mu\ge r\sqrt{1-t^2}$, so $t\le\mu^2/(1-\mu)-1$.

For any pair of absolute correlation greater than $1/2$, its plane $E$ therefore satisfies $\mathcal C$. Its perpendicular plane is spanned by original lines and must fail $\mathcal C$. Otherwise the lines in $E$ would be equally spaced. To see this, take a closest pair $i,j$ in $E$ with angle $\theta$. At the normalized projection of $j$ perpendicular to $i$, every winning minimum is at most $\sin\theta$. In $E$, only nearest neighbours of $i$ can attain this positive minimum. Moving a little in the $i$ direction to increase the $j$ projection, the minimum can still be chosen in $E$ by $\mathcal C(E^\perp)$. Without the reflected neighbour the score would increase, contradicting local maximality. Repetition gives equal gaps $\pi/N$, incompatible with $1/2<\cos(\pi/N)\le2/3$. See [Note 597](597-plane-reflections.md).

In fact each failing plane contains just two orthogonal lines. Otherwise take $u,v$ in it with $0<t=u^\top v\le1/3$. Section 1 forces $k_\pm=p\pm r n$ with $n$ perpendicular to $v$ in their plane. Then $a^2=|u^\top k_\pm|^2\ge(1-\mu)(1+t)\ge1/3$. Both $W_\pm=\operatorname{span}(u,k_\pm)^\perp$ fail and intersect in a line $\mathbb R w$. Project $v$ onto them to obtain $qz_\pm$ with $q^2=1-t^2/(1-a^2)\ge4/5$. Thus $z_+^\top z_-\ge3/5$.

Choose two original lines per plane. Orient them as $\sqrt{1-b^2}w+b z_\pm$. Their correlations with $v$ give $|b|\le\sqrt5/3$. The within-plane bound $1/3$ forces opposite signs and $|b|>1/3$. Choosing one positive $b$ per plane gives distinct lines with inner product at least
$$
 \sqrt{1-b_+^2}\sqrt{1-b_-^2}+\tfrac35 b_+b_- .
$$
Separate concavity on $[1/3,\sqrt5/3]^2$ reduces the minimum to corners, all above $2/3$. See [Note 598](598-four-dimensional-planes.md).

Take the failing plane perpendicular to a closest pair. It contains just two orthogonal original lines $u,v$. By Section 1 there are $A_\pm=b z\pm r u$ and $B_\pm=b z\pm r v$ with $(u,v,z,w)$ orthonormal, $1/3\le r^2\le4/9$ and $b^2=1-r^2$. The pair $u,A_+$ forces its perpendicular plane to contain two orthogonal original lines, hence $w$ since $v$ is present. The pair $A_+,B_+$ forces the line $h=(r z-b u-b v)/\sqrt{1+b^2}$ since $w$ is present. Yet $|h^\top A_-|^2\ge10/21>4/9$. This proves the rank-four claim in [Note 599](599-rank-four.md).

## 4. Varying numbers of tests

Write $b_d$ for the infimum of the acceptance probability divided by $1-\alpha$ in dimension at most $d$, with $b_0=1$. [Note 601](601-short-projections.md) proves $b_d>0$ by induction. It also treats projections of lengths $s\le1$ with offsets at most $(1-\epsilon)z_\alpha$ in absolute value for fixed $\epsilon>0$. At levels tending to one, for any fixed $M\ge1$ the ratio is at least
$$
 b_{d-1}\sum_j w_j\min(M,1/s_j)-o(1).
$$
Here and below division by zero in a length factor gives positive infinity.

The main steps are as follows. Pass to a weak limit of the joint direction and length measure. A nonatomic part in the direction marginal forces divergence by [Note 145](../142-181/145-random-circles.md) and radial shrinking by $\epsilon$. For each direction atom $u$, write $q_u$ for its mass and $\ell_u$ for the minimum of the support of its conditional length law. For each $L<1/\ell_u$ take a positive-mass cluster shrinking in direction around $u$ and restricted to a fixed interval near $\ell_u$. The one-dimensional covering argument in [Note 148](../142-181/148-atomic-limit.md) gives a central interval of length $2Lz_\alpha$ blocking all small thresholds. For lengths near zero use unshifted zeros and $Ls<\epsilon$. For the remaining thresholds, project onto $u^\perp$ and delete the atom. The lower-dimensional bound gives conditional acceptance of at least $b_{d-1}q_u$. Finite sets of these shrinking strips can be counted disjointly up to negligible error, giving a lower limit of at least $b_{d-1}\sum_u q_u/\ell_u$. The unit case and a radius bound away from level one then give $b_d>0$.

Suppose $b_{d-1}=1$, as would hold at the first rank admitting a strict counterexample. For any sequence in dimension at most $d$ with levels tending to one and normalized acceptance at most one, [Notes 145 and 148](../142-181/148-atomic-limit.md) force a purely atomic limiting direction measure and conditional unscaled acceptance exactly $q_i$ at each atom $i$. If there were infinitely many, along distinct $u_i\to u$ the conditional test would have level $1-q_i\to1$. Projecting again, [Note 600](600-second-projection.md) gives a lower limit for its acceptance divided by $q_i$ of at least
$$
 \sum_j q_j/\sqrt{1-(u^\top u_j)^2}\ \ge\ 1+\tfrac12 u^\top\left(\sum_j q_j u_j u_j^\top\right)u>1.
$$
This contradicts equality. The limiting support is therefore finite. All its projection gains vanish, so Sections 2 and 3 apply. [Note 602](602-finite-limits.md) also gives a uniform support bound when the smallest eigenvalue of the displayed matrix stays bounded away from zero.

These restrictions on possible high-level counterexamples leave open whether $b_d=1$ for all $d$.
