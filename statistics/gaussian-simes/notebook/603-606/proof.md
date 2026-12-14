# Independent additions and a sparse family for the Gaussian Simes problem

14 December 2026. Proof draft awaiting independent review. The open step is the lower bound in Section 5.

## 1. The statistic

For a vector of positive masses $t$ of total $|t|<1$, write $F(t)$ for the probability of a nonempty set $S$ with $p_i\le t(S)=\sum_{j\in S}t_j$ for all $i\in S$. Define
$$
 B(t)=\frac{1-F(t)}{1-|t|}.
$$
Equal masses $\alpha/m$ recover the ordinary Simes event. Copies of a p-value can be merged by adding their masses. Indeed a successful set can be enlarged by all copies of each included member. For uniform marginals the finite-table probability varies continuously in the masses, so rational approximation and copying give the same infimum of $B$ with equal or arbitrary positive masses at a fixed level.

Adding a single independent uniform p-value of mass $s$ gives, for $|t|+s<1$,
$$
 B_\perp(t,s)=(1-|t|)B(t)+\sum_j t_j B(t+s e_j). \tag{1}
$$
For a direct proof, fix the old p-values. If the old test rejects, so do all tests on the right. Otherwise let $C$ be the union of all nonempty sets passing at the raised thresholds $t(S)+s$, or the empty set if none pass. When nonempty this union passes too. The new test rejects exactly when the new p-value is at most $s+t(C)$. Assigning $s$ instead to old index $j$ gives rejection exactly when $j\in C$. Integrating gives (1) after normalization. This works for arbitrary fixed old inputs.

## 2. Random mapping and conditioning on a forest

Add $N$ independent uniform p-values of masses $s_a$, independent of the $k$ old ones. Put $D=1-\sum_a s_a$, $\delta=D-|t|>0$, $x=t/D$ and $\beta=|x|$. Use one vertex for each old or added index and a root 0 with mass $\delta$. Each added vertex points independently to one vertex drawn from all vertices according to the initial masses, including itself. The old vertices and 0 have no arrows.

Assign each added mass to the old root reached along its path. If it reaches 0 or a cycle, assign it to 0. Let $T$ be the resulting vector of old masses including their original amounts. Then
$$
 B_\perp(t;s)=\mathbb E B(T).
$$
Expose and delete one added vertex at a time. Follow its arrow through the previously deleted vertices to the first surviving vertex, assigning earlier cycles to 0. Each surviving vertex is hit with probability equal to its current mass. A return to the vertex being deleted creates a cycle and has the same effect as hitting 0. This is precisely (1), with the remaining additions treated as old inputs at this step.

Let $\mathcal F$ be the event of no directed cycle. Inclusion-exclusion gives $\Pr(\mathcal F)=D$. For a nonempty fixed set of added vertices, disjoint cycles covering that set correspond to permutations. Every permutation has the same probability weight, the product of the masses of the vertices in the set. The sign in inclusion-exclusion is the permutation sign times $(-1)$ to the power of the set size. All contributions from sets of size at least two cancel.

Specify the vertices eventually reaching each old root. Arrows of the remaining added vertices must stay among those vertices or reach 0. Under that restriction they remain independent and their target probabilities are renormalized by $1-|T|$. The same cycle calculation gives
$$
 \Pr(\mathcal F\mid T)=\frac{\delta}{1-|T|},\qquad
 1-F_\perp(t;s)=D\,\mathbb E[1-F(T)\mid\mathcal F]. \tag{2}
$$

## 3. Exact covariance

Let $\ell$ be the unconditioned expected total added mass whose paths enter cycles. Drawing the starting point according to initial mass, a path until its first repeated added vertex can be coupled to independent draws stopping at the first root. Summing the probability of a repeat of $a$ at positions $i<j$ bounds
$$
 \ell\le\sum_a\sum_{1\le i<j}s_a^2(1-D)^{j-2}
       =\sum_a s_a^2/D^2 .
$$
First forget the distinction between the roots. Conditional on this unlabelled graph, each edge entering a root independently chooses its actual root, with probabilities $x_i$ for old indices and $1-\beta$ for 0. The same is true conditional on $\mathcal F$. On that event the masses of added vertices sharing each final edge have total $1-D$. Consequently $\mathbb E[T\mid\mathcal F]=x$ and the conditional covariance is $K(\operatorname{diag}x-xx^\top)$ for a scalar $K$, the conditional expected sum of squares of these group masses.

Unconditionally $\mathbb E|T|=(1-\ell)\beta$. By (2),
$$
 \mathbb E[(1-|T|)|T|\mid\mathcal F]
   =(1-\beta)(1-\ell)\beta=(1-K)\beta(1-\beta).
$$
Thus $K=\ell$. For old uniform marginals a change of decision requires some p-value to cross one of its subset thresholds. Hence $|F(T)-F(x)|\le k2^{k-1}\|T-x\|_1$. Using (2) and the covariance gives
$$
 |B_\perp(t;s)-B(x)|
 \le\frac{k2^{k-1}}{1-\beta}\sqrt{k(\beta-\|x\|_2^2)\ell}. \tag{3}
$$
For a fixed target level $\alpha>\beta$ take $D=(1-\alpha)/(1-\beta)$, $t=Dx$, and $N$ equal independent additions of total mass $1-D$. The right side tends to zero. Thus the infimum of $B$ over all finite two-sided Gaussian tests is nonincreasing as a function of the level, allowing the table to change. In particular a strict counterexample at one level would imply a finite strict counterexample at every higher level below one.

## 4. Perturbing copies

For Gaussian tests, replace copies of $Z_i$ by $\sqrt{1-\sigma^2}Z_i+\sigma E_{il}$, with mutually independent standard normals $E_{il}$ independent of the old table. Use the two-sided p-values throughout. For any allocation of nonnegative masses totalling less than one to the copies, expected absolute p-value change for each copy is at most $\sqrt2\,\sigma$ by the Lipschitz bound for $2\bar\Phi$.

Write $v_i$ for the total assigned to copies of $i$. With probability at least $1-\sqrt2\,\sigma/(\eta\lambda)$, copies changing by more than $\eta$ have total mass at most $\lambda$. Exclude also the event that an old p-value in some $S$ lies in $(v(S)-\eta-\lambda,v(S)]$, of probability at most $k2^{k-1}(\eta+\lambda)$. Else any successful old set remains successful after discarding the changed copies with errors greater than $\eta$. This bound holds conditionally on any forest mass allocation since it is independent of the Gaussian inputs. Apply (2) before and after adding noise to the same copies. The increase in normalized acceptance is at most
$$
 \frac{2k2^{k-1}+\sqrt2}{1-\beta}\sigma^{1/3}, \tag{4}
$$
taking $\eta=\lambda=\sigma^{1/3}$. This bound does not depend on the number of copies.

## 5. The equivalent asymptotic question

Let $b_*$ be the infimum of $B$ over all finite equal-mass Gaussian problems, all correlation matrices and all levels. For sufficiently large integer $m$ set
$$
 n=\lceil(\log_2m)^{1/4}\rceil,\quad h=\lceil\sqrt m\rceil,\quad
 \delta_m=n/h,\quad \alpha_m=1-\delta_m .
$$
Take $1\le k\le n$, $\theta\in\{1/n,\ldots,(n-1)/n\}$ and any positive definite $k$-dimensional correlation matrix $R$ on the grid of multiples of $1/n$. Put
$$
 r=\left\lfloor\frac{\theta\delta_m m}{(1-\theta)k\alpha_m}\right\rfloor,\quad
 K=kr,\quad N=m-K .
$$
For $r\ge1$ and $K<m$, include the following matrix in $\mathcal R_m$, together with the identity as a separate choice. Here $J_r$ is the all-ones matrix.
$$
 R_m=\big[(1-1/n)(R\otimes J_r)+(1/n)I_K\big]\oplus I_N.
$$
**Claim.** With all $m$ masses equal to $\alpha_m/m$,
$$
 \lim_{m\to\infty}\min_{R_m\in\mathcal R_m}
 \frac{1-F_{m,R_m}(\alpha_m)}{\delta_m}=b_* .
$$
The lower bound follows from the definition of $b_*$. Fix any finite original $k,R_0,\beta_0$. Approximate $\beta_0$ by $\theta$ on the grid. Shrink $R_0$ towards the identity by $n^{-1/2}$, then round its off-diagonal entries symmetrically to the nearest grid point. The operator norm error is at most $(k-1)/(2n)$, giving positive definite approximants for large $n$ even if $R_0$ is singular.

Merge the copies before perturbation. Then $t_i=r\alpha_m/m$, $s_a=\alpha_m/m$, $D=\delta_m+K\alpha_m/m$ and $\beta=|t|/D\to\beta_0$ since rounding costs at most $k\alpha_m/m=o(\delta_m)$. Also $\sqrt{\sum s_a^2}/D\le1/(\sqrt m\,\delta_m)\to0$. Apply (3), then (4) with $\sigma=1/\sqrt n$. Both errors tend to zero for the fixed original $k$. Continuity in the original level and correlation matrix follows by coupling via matrix square roots, since none of the finitely many limiting marginal thresholds has an atom. The limit superior is at most the normalized acceptance for this arbitrary original table, as required.

There are $m^{o(1)}$ candidate matrices, each with minimum eigenvalue at least $1/n$ and at most $O(m\log m)$ nonzero off-diagonal entries. This count gives no bound on the cost of a single probability evaluation. The conjecture is equivalent to proving a uniform upper bound $F_{m,R_m}(\alpha_m)\le\alpha_m+o(\delta_m)$ in this family. **That estimate is still missing.**

[Note 606](606-sparse-diagonal.md) also gives a version with a fixed eigenvalue floor and $O(m)$ nonzero entries, with constants depending on a hypothetical strict counterexample. The [rational audit](../checks/audit_random_forest.py) tests the mapping and forest identities on finite grids. It does not check the limiting estimate.
