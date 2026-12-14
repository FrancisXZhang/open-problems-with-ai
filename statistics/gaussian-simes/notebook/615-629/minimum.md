# The minimum at fixed scale

[Bridge and notation](bridge.md) · [Next, recursion and finite witnesses](proof.md)

Proof draft for [621](621-bridge-compactness.md) through [625](625-endpoint-exclusion.md). Let $G=2\bar\Phi$.

## 1. The class of Gaussian limits

For a deterministic probability measure $\mu$ on the unit ball of real $\ell^2$, let $\nu_\mu$ be the conditional law given independent standard normals $Y=(Y_j)$ of
$$
 G\left(\left|\langle x,Y\rangle+\sqrt{1-\|x\|^2}N\right|\right),
 \qquad x\sim\mu ,
$$
where $x,N,Y$ are independent and $N$ is standard normal. The series converges almost surely for fixed $x$ and hence jointly almost surely. Put
$$
 V(\mu)=\tfrac12\iint r^2\sqrt{1-r^2}\,d\mu(x)d\mu(u),\qquad r=\langle x,u\rangle.
$$
The pairs $(\operatorname{Law}(\nu_\mu),V(\mu))$ form a compact set and are exactly the limits of finite Gaussian empirical laws with their corresponding pair statistic.

To see this, represent a finite table by unit vectors $u_i$. Use a decreasing eigenbasis of $k^{-1}\sum_i u_i u_i^\top$, padding with zeros. The unit ball in coordinatewise topology is compact metrizable, so pass to a weak limit of the empirical direction measures. For two independent draws the second moment of the tail inner product past coordinate $l$ is $\sum_{j>l}\lambda_j^2\le1/(l+1)$. Thus for any fixed sample size the Gram matrices converge in law, retaining diagonal 1 and taking off-diagonal entries from inner products of independent draws. This explains the residual noise. Gaussian laws depend continuously on these matrices even at singular points. Sampling with replacement identifies all joint moments of integrals of continuous functions against the random empirical measure. These determine its law by polynomial approximation on compact boxes and a countable dense family of functions. Two draws give convergence of the pair statistic.

Conversely sample the $x_i$ independently and use $x_i\oplus\sqrt{1-\|x_i\|^2}e_i$ with orthogonal private directions. Conditional on $Y$ the p-values are iid. The strong law and Fubini allow a deterministic sequence of $x_i$ to be fixed. For the pair statistic the bounded off-diagonal average has variance $O(1/k)$ by independence for disjoint indices. Use summability on square indices, then fill the gaps by boundedness. A diagonal approximation by finite tables now gives compactness.

When $V=0$, continuity of the nonnegative integrand on the norm support forces all inner products there into $\{0,1,-1\}$. Norm and coordinate Borel sets agree by separability. Taking both points equal shows only zero and unit vectors are possible. The different unit lines are orthogonal, so there are at most countably many. Thus $\nu_\mu$ is a mixture of uniform mass and point masses at independent uniforms. Its finite realization has independent groups of copies. Merging each group and using [independent deletion](../001-050/39-independent.md) gives normalized acceptance 1. The growing-block limit and right continuity at zero give $\Psi=1$ for every $c\ge0$.

## 2. Taking minima

Write
$$
 b(A,c)=\inf_\mu\Psi(A,c;\nu_\mu),\qquad b(A)=\inf_{c\ge0}b(A,c).
$$
The bridge argument works for general independent random measures with $\mathbb E\nu([0,t])\le C t^\gamma$, $\gamma>1/2$. With a bounded continuous weight in $Y_*=1-\tau_A$, the masked expectation is continuous in $(A,c,\operatorname{Law}(\nu))$ at $A>0,c\ge0$ under a common such bound. Couple all bridges by the same centered path. Use [the grid argument](bridge.md) with interior grid points avoiding atoms of the limiting mean measure. The cumulative mass at 1 is fixed. The small-time error is now $O(A h^{\gamma-1/2})$. For $1/Y_*$ take increasing truncations to get lower semicontinuity. The stopped change of density gives continuity for $c>0$ even with weight $1/Y_*^2$, and right continuity for fixed $A,\nu$ at zero with weight $1/Y_*$.

Consequently $b(A,c)$ is attained, jointly lower semicontinuous, continuous at positive $c$ and right continuous at zero with $A$ fixed. For prescribed $k/\sqrt m\to A$ and $(1-\alpha_m)\sqrt m\to c>0$, the minima over all Gaussian blocks converge to $b(A,c)$. Extract empirical subsequences for the lower bound and realize a minimizing measure for the upper bound. At $c=0$ the same argument gives the lower bound. If the level sequence may be chosen, a diagonal choice along positive $c$ decreasing to zero attains equality.

Here are three more details from [622](622-critical-minimum.md).

* With $h=1/(256(1+A^2))$ the centered bridge and reflection bound the chance of an early failure by $\sum_{j\ge0}2A\sqrt{2^{-j}h}<1/2$. Use the bridge ending at $A$ as a lower comparison for the event. On $[0,h]$ its path minus $(t/h)X_h^A$ is independent of $X_h^A$. Early survival and $X_h^A>A$ are increasing events of this scalar conditional on the remainder and $\nu$. The latter event ensures all later comparisons. Thus $b(A)\ge\bar\Phi(A\sqrt{(1-h)/h})/2>0$.
* For $A<1$, [610](../607-614/610-sparse-error.md) gives $b(A)\ge1-C A^3(1+\log(1/A^2))^4$. For $c\ge1$, [608](../607-614/608-secondary-mass.md) and [612, §§1–2](../607-614/612-random-pair-moments.md) give $b(A,c)\ge1-C A^2c^{-2}(1+\log c)^2$. The latter moment argument only needs $k\le m$ as explained in [614, §5](../607-614/614-all-level-sparse.md). A separate explicit bound is in [627](627-first-reinforcement.md). Since independent models give 1, $b(A)$ is attained.
* Adding $D\sqrt m$ independent background tests to the block by reclassification leaves the finite test unchanged. Taking limits shows $\Psi(A+D,c;(A\nu_\mu+D\,\mathrm{Unif})/(A+D))=\Psi(A,c;\nu_\mu)$, first at positive $c$ and then at zero. The new measure is realized by adding mass at the zero vector. Hence $b(A)$ decreases weakly to the global infimum $b_*$ by the finite transfer in [616](616-critical-test.md).

## 3. Differentiation and strict comparison

For $c>0$ put $\Xi=c\,\mathbb E[\mathbf1_E/Y_*^2]/(A+c)$. The stopped change of density gives
$$
 \partial_c\Psi=(A+c)(\Psi-\Xi).
$$
For finite tables $\Xi=\mathbb E_P B$. Merge identical p-values. For each remaining label $i$, delete it and use residuals $Z_j-\rho_{ji}Z_i$ with their actual variances. Let $\mathcal B^{(i)}$ denote the resulting average. Then
$$
 \lim_{c\downarrow0}\Xi=\sum_i\frac{a_i}{A}\mathcal B^{(i)}(a_{-i},a_i).
$$
Indeed, as $y\downarrow0$ acceptance needs some $p_i>1-y$. Each such event has probability $y$, pair intersections are $O_R(y^2)$, and conditioning on that strip gives the residual table in the limit. For fixed $u$ in the positive unit simplex, $B((1-y)u)$ tends to the sum of residual acceptance probabilities with masses $u_{-i}$. Under $P$, $y\to0$ in probability as $c\downarrow0$. Given $y$, the density of $u$ is proportional to $\prod_i f_{a_i/\sqrt{1-y}}(u_i)$ and tends in total variation to $\prod_i f_{a_i}(u_i)/f_A(1)$. This equals $a_i K_{a_{-i},a_i}(u_{-i})/(A u_i)$. Use $B\le d$. An empty residual table has ratio 1. The right derivative at zero follows by the mean value theorem.

For a general measure, fix $x$ and set
$$
 D_x=\{u:|\langle x,u\rangle|=1\},\quad w_x=\mu(D_x),\quad
 A_x=A(1-w_x),\quad c_x=Aw_x.
$$
Draw $u$ from the normalized restriction outside $D_x$. Form $Z_x,Z_u$ as in §1 with separate noises $N_0,N$ and common $Y$. Let $\nu_x^0$ be the law of $G(|Z_u-rZ_x|)$ given $(Y,N_0)$, where $r=\langle x,u\rangle$. Define $L_x=\Psi(A_x,c_x;\nu_x^0)$, or 1 if $w_x=1$. Then $L_x\ge b(A)$, strictly if $0<|r|<1$ has positive probability. Standardizing the residual makes p-values smaller and gives a permitted measure with common coefficient
$$
 ((u,0)-r(x,\sqrt{1-\|x\|^2}))/\sqrt{1-r^2}.
$$
Use $b(A_x,c_x)\ge b(A)$.

For strictness, two ordered cumulative barriers differing with positive probability must differ at some fixed interior time $s$ with positive probability. Condition on them. Almost surely the lower barrier is passed on some initial interval by the small-time bound. With positive conditional probability it is passed to some $h<s$ with running maximum still below a value strictly between the two barriers at $s$. Right continuity and the strict gap at $h$ allow a polygonal continuation rising quickly to this value, holding it through $s$, then rising above $H$ before returning to the endpoint. A sufficiently small uniform neighborhood passes the lower barrier only. It has positive conditional probability by positive joint densities on a fine grid and independent short centered bridges between grid points. Thus the masked expectation strictly increases when the barrier is lowered, provided the smaller expectation is finite. In the infinite case the desired strict bound against $b(A)$ holds already.

## 4. A lower limit uniform in the number of directions

We claim
$$
 \liminf_{c\downarrow0}\Xi(A,c;\nu_\mu)\ge\int L_x\,d\mu(x).
$$
The single unit line case is immediate. Otherwise draw $d$ marks as in §1 with equal parameters $A/d$ and merge exact duplicates. At each positive $c$ the averaged finite $\Xi_d(c)$ converges to $\Xi$ by continuity. On any sequence $c\downarrow0$ choose $d\to\infty$ making this error vanish. The following estimates need no rate for this choice.

Under $P$ count only groups $v_i\ge\eta$ on $y\le\epsilon<\eta<1/8$. Sum the probabilities that $p_i>1-y$ and the remaining table accepts, divide by $y$ and subtract pair overlaps. This gives a lower bound. Given two groups of total mass $r'$ and parameters $a,b$, the conditional mean of the first is $r'a/(a+b)$ by $u f_a(u)=a g_a(u)$ and convolution. Thus $\mathbb E_P v_i=a_i/H$ and conditioning on $v_i$ gives $\mathbb E_P v_i v_j\le a_i a_j/H^2$ for distinct groups. The expected overlap error is at most
$$
 \eta^{-2}\iint_{|r|<1}\min(1,C\epsilon/\sqrt{1-r^2})\,d\mu(x)d\mu(u),
$$
by the conditional normal density and expanding group sizes into distinct draws. This tends to zero at fixed $\eta$.

For the individual term set $z=v_i+y\ge2\eta$. The factor for the group obeys
$$
 f_{a_i}(z-y)\ge e^{-A^2\epsilon/(4\eta^2)}\,a_i g_{a_i+c}(z)/z.
$$
The division by $y$ has conditioned the data on $p_i>1-y$. Use a continuous cutoff $\chi_\eta(z)$ equal to 0 below $2\eta$, 1 above $3\eta$ and linear in between. The remaining kernel is $K_{a_{-i},c+a_i}$ with weight $\chi_\eta(z)/z$. After summing, the outside factor is
$$
 (A/H)e^{-A^2\epsilon/(4\eta^2)}\int_0^\epsilon f_c(y)\,dy .
$$
The chosen group has probability $a_i/A$, so by exchangeability use the group containing the first draw $x$. Draw $y$ from the truncated density proportional to $f_c$. Then $y\to0$ in probability and the group parameter tends to $Aw_x$. Conditional on $x$ and group membership, remaining marks have the restricted law above. Their Gaussian variables are residuals plus $r$ times a scalar of magnitude below $G^{-1}(1-y)$. This scalar tends to zero and changes every p-value by at most its magnitude. The conditional strong law therefore gives the residual empirical limit. The small-time bound needed for continuity holds uniformly with exponent $3/4$ since $\Pr(G(|q+sN|)\le t)\le C t^{3/4}$ for $|q|\le1$, $0\le s\le1$, by comparing Gaussian tails. Take $\epsilon$ small enough to ensure this bound.

Apply bounded-weight continuity, then let $\epsilon\downarrow0$ at fixed $\eta$, then $\eta\downarrow0$ by monotone convergence. This proves the claim. See [625](625-endpoint-exclusion.md) for the full sequence of integrations.

If $b(A)<1$ and a minimizer had $c=0$, §1 would imply $V(\mu)>0$. Then $\int L_x\,d\mu>b(A)$. By the derivative identity and right continuity, $\limsup_{c\downarrow0}\partial_c\Psi<0$, contradicting minimality. Compactness therefore keeps the minimizing parameters away from zero and infinity. Positive interior minima below 1 remain unexcluded.
