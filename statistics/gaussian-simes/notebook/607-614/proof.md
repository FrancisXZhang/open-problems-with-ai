# An all-level bound for one dependent Gaussian block

14 December 2026. Analytic proof draft, pending independent review. The numbered links give the detailed Chinese arguments.

## 1. Statement

For $m$ equally weighted Gaussian tests let $F_{m,R}(\alpha)$ be the probability that at least one ordered two-sided p-value $p_{(i)}$ is at most $i\alpha/m$. Suppose $R=R_k\oplus I_{m-k}$ after relabeling, with $R_k$ any positive semidefinite correlation matrix. Write
$$
 r_{ij}=|(R_k)_{ij}|,\quad \sigma_{ij}=\sqrt{1-r_{ij}^2},
 \qquad V_k=k^{-2}\sum_{i<j\le k}r_{ij}^2\sigma_{ij}.
$$
For each $\mu>0$ there exists $\kappa(\mu)>0$ such that, for $m\ge16$,
$$
 V_k\ge\mu,\quad 2\le k\le\kappa(\mu)\sqrt m
 \quad\Longrightarrow\quad F_{m,R}(\alpha)<\alpha\quad(0<\alpha<1).
$$
The same constant works for all levels. A fixed finite block therefore satisfies the inequality at every level after sufficiently many independent tests are added. If $V_k=0$, the block consists of independent groups of identical p-values. Merging each group and using [Note 39](../001-050/39-independent.md) gives equality at all levels in this case.

## 2. A weighted table

Assign masses $v_i>0$ of sum $T<1$ to a finite list. A nonempty set succeeds if each of its p-values is at most its total mass. Write $F$ for the probability of some success and $B=(1-F)/(1-T)$. In descending order of mass define
$$
 H_2=\sum_{i\ge2}v_i(1+\log(1/v_i))^2,\qquad H_3=\sum_{i\ge3}v_i(1+\log i).
$$
We first prove
$$
 (1-B)_+\le C\min\{T H_2,H_3\}. \tag{1}
$$
Constants denoted by $c,C$ are positive and absolute and may change between occurrences.

**Retaining a pair.** As in [Note 607](607-two-retained.md), retain any two labels, temporarily numbered 1 and 2. Put $s=T-v_1-v_2$, $a=v_1+s$, $b=v_2+s$. Their joint distribution function $J$ is concave in each variable separately by conditioning on either absolute Gaussian value. Thus $J(u,v)\ge uv$ and $D(u,T)=J(u,T)-(u/T)J(T,T)\ge0$. The distribution is exchangeable. Any success meeting the pair implies $p_1\le a$, $p_2\le b$ or both p-values at most $T$. The probability of this union is
$$
 T+s(1-J(T,T)/T)-D(a,T)-D(b,T).
$$
Outside the union, at least one retained p-value exceeds $T$. Conditional on either such exceedance, each remaining p-value has distribution function at most the identity. For a successful set of mass $q$ disjoint from the pair, the shares $v_i/q$ sum to one and are bounded by $v_i\mathbf1_{\{p_i\le s\}}/\max(v_i,p_i)$. Integrating these decreasing functions yields
$$
 B-1\ge\frac{D(a,T)+D(b,T)}{1-T}
 -s-2\sum_{i\ne1,2}v_i(1+\log(s/v_i)). \tag{2}
$$
Retain the two largest masses. Comparing the probabilities $v_i/s$ of the remaining labels with $i^{-2}$ by $\log x\le x-1$ bounds the error by $C H_3$. This also suffices for $C T H_2$ when $T\ge G(1)$, where $G=2\bar\Phi$.

**First inclusion.** Suppose $T<G(1)$ and write $z_u=G^{-1}(u)$, $g=2\phi$. The union of all successful sets is successful whenever nonempty. Allocate its indicator among its members in proportion to mass. Fix label $i$. By sign changes and Gaussian regression, at $x=|Z_i|$ all absolute projections have the form $|Y_j(x)|=|r_{ij}x+\sigma_{ij}U_j|$, where the residual projections $U_j$ are standard Gaussian when needed, independent of $x$. Write $b_i=z_{v_i}$, $d=(1+b_i^2)^{-1}$. Use a local rule restricted to $r_{ij}\ge d$ and positive projections $Y_j(x)$ only. Its first inclusion $X$ of $i$ is in $[z_T,b_i]$. The largest local successful mass subsequently stays above $G(X)$.

For $x<X$ with $i$ in the original largest success of mass $q$, removing ineligible members loses at most a fraction
$$
 M=\sup_{v_i\le u\le T}u^{-1}\sum_{j\ne i}v_j
 \mathbf1_{\{|\sigma_{ij}U_j|\ge z_u-1/b_i\}} .
$$
The tail ratio $G(z_u-1/b_i)/G(z_u)$ is bounded. Integrating each summand's supremum gives $\mathbb E M\le C(T-v_i)(1+\log(T/v_i))$. If $M\le1/2$, increasing $x$ by at most $2M/(d z_q)$ restores success of the retained set, by the lower bound $g(z)/G(z)\ge z$. Hence $z_q(X-x)\le 2M/d$. Where $x\le2z_q$, integration of $g(x)/q\le Cx$ over $x(X-x)\le4M/d$ costs at most $CM/d$ by splitting at $X/2$. Where $x>2z_q$, the integrand is bounded and the width at most $2M/d$. For larger $M$ integrate $g(x)/G(x)$ from $z_T$ to $b_i$. The mean extra share is at most $C v_i(T-v_i)(1+\log(1/v_i))^2$. Summing gives $C T H_2$, since the contribution of the largest mass can be charged to the others. See [Note 608](608-secondary-mass.md). This proves (1).

## 3. The independent additions

Set $t=\alpha/m$, $\delta=1-\alpha$, $\tau=k^2t$, and take $k\le\sqrt m$. Each added label independently points to any one of the $m$ labels with probability $t$ each, or to a vacant root with probability $\delta$. The original $k$ labels are roots. Let $N_i$ count the labels whose paths end at root $i$, including itself. A path entering a cycle reaches no original root. Use the **unconditioned** mapping. By the single-label recursion of [Note 603](../603-606/603-random-mapping.md),
$$
 \frac{\alpha-F_{m,R}(\alpha)}{1-\alpha}=\mathbb E(B-1)
$$
for the random masses $t N_i$. The recursion follows by deleting each added label and transferring its mass according to the target reached through previously revealed arrows.

For one root,
$$
 \Pr(N_i=a)=a^{-1}\binom{m-k}{a-1}(at)^{a-1}(1-at)^{m-k-a+1}.
$$
Choose its other $a-1$ labels. All their arrows stay inside, with conditional probability $1/a$ of no cycle by [Note 604](../603-606/604-rooted-forest.md). Every outside arrow avoids this group. Conditioning on the exact group leaves the same model with parameters $(m-a,k-1,t/(1-at))$. Maximizing the binomial point probability over its parameter and applying Stirling bounds gives the uniform conditional tail $C/\sqrt h$ at $N_i\ge h$. [Note 609](609-basin-sizes.md) also gives, with
$$
 L=\max(1,\lfloor\min(m,\delta^{-2})/16\rfloor),\qquad w=tL,
$$
the estimate $c/L\le\Pr(E_{ij})\le C/L$ for $E_{ij}=\{L\le N_i,N_j<2L\}$. Indeed the joint mass at $a,b$ in this range is $1/(ab)$ times a trinomial point probability. The first two counts differ from their means by $O(\sqrt L)$, and the point probability is comparable to $1/L$ when $L\ge2$. For $L=1$ use $(1-2t)^{m-k}$.

## 4. A bound uniform up to level one

Put $\ell=1+\log(1/\tau)$. We claim
$$
 \mathbb E(1-B)_+\le C\tau^{3/2}\ell^4. \tag{3}
$$
For $k\le2$ this follows from (2). Otherwise, by successive conditional sampling, the ordered masses are bounded by $a_j=\min(1,C^2 t/U_{(j)}^2)$ for the increasing order statistics of $k$ independent uniform variables. Write $W_b=\sum_{j\ge b}v_j(1+\log j)^2$ for the ordered masses. Splitting at $v_j=\tau/j^2$ gives $H_2\le C\ell^2(\tau+W_2)$. By (1), $(1-B)_+\le C\ell\sqrt{W_1(\tau+W_2)W_3}$.

For $b=1,2,3$, $W_b\le C(a_b+Y)$ with $Y=\sum_{j\ge7}a_j(1+\log j)^2$. Given the three smallest uniforms, the conditional $L^{3/2}$ norm of $Y$ is at most $C\tau$. Indeed the remaining draws are uniform above the third, so for $j\ge7$ their relevant inverse third moments are bounded by $C(k/j)^3$ by the beta integral. Conditional Hölder reduces the estimate to the mean of $C\ell\prod_{b=1}^3\sqrt{a_b+\tau}$. Each factor is bounded by $C\sqrt\tau(1+h(U_{(b)}))$, with $h(u)=\mathbf1_{\{ku\le1\}}\min(\tau^{-1/2},1/(ku))$. Since $k\mathbb E h(U_i)\le\ell$, expanding and bounding every product by the sum over distinct original indices proves (3). See [Note 610](610-sparse-error.md).

A useful lower bound, from [Note 611](611-sparse-gain.md), is
$$
 \mathbb E(B-1)\ge c\tau w V_k-C\tau^{3/2}\ell^4. \tag{4}
$$
On $E_{ij}$ require the remaining mass $s\le w^2$. These events are disjoint over pairs. Then $T\in[2w,5w]$ and each retained threshold is between $T/5$ and $4T/5$. Here $D(u,T)\ge c w^2 r_{ij}^2\sigma_{ij}$. To see this, write $z=z_T$, $r=r_{ij}$, $\sigma=\sigma_{ij}$ and $H(x)=\Pr(|rx+\sigma N|\ge z)$ for a standard normal $N$. Integrate $u[H(z_{uy})-H(z_{Ty})]$ over $1-c_1\sigma\le y\le1$. For small absolute $b,c_1>0$ the integration in $x$ contains $[z+b\sigma/(1+z),z+2b\sigma/(1+z)]$, where $H'(x)\ge c r^2\phi(z)/\sigma$. This proves the bound, with $r=0,1$ immediate.

Given the two groups, the tail bound yields $\mathbb E[\min(w^2,tN_l)(1+\log(w^2/\min(w^2,tN_l)))]\le C\sqrt t\, w$ for each remaining label. Thus the expected error in (2) on $s\le w^2$ and the lost gain on $s>w^2$ together cost at most $C\sqrt\tau\,w$ conditionally. Sum over pairs using $\Pr(E_{ij})\asymp 1/L$ and pay (3) on the complement. This gives (4).

## 5. Small $w$ and the simultaneous gain

Let $\Lambda=1+\log(1/w)$ and $Q_*=w+\sqrt{\tau w}$. The conditional tail from Section 3 gives $\mathbb E N_i\le C\sqrt m$. Counting simple paths ending at a root also gives $\mathbb E N_i\le\sum_{h\ge0}\alpha^h=1/\delta$, valid after revealing other groups because the remaining total mass only decreases. Consequently
$$
 \mathbb E[tN_i]\le C t\sqrt L,\qquad
 \mathbb E[tN_i(1+\log(1/(tN_i)))^2]\le C t\sqrt L\,\Lambda^2
$$
conditionally as well. For the second inequality split at $w$ and sum the smaller sizes in dyadic intervals using the tail. Every mass except the largest is at most $T/2$. Expanding $T H_2$ using only distinct indices and applying the two conditional estimates gives $\mathbb E T H_2\le C\tau w\Lambda^2$. On $E_{ij}$ the conditional mean of the remaining total is at most $C k t\sqrt L$, so $\Pr(E_{ij},T\le C_0 Q_*)\ge c/L$ for a sufficiently large absolute $C_0$. See [Note 612](612-random-pair-moments.md).

We give the gain argument of [Note 613](613-moving-band.md) for correlations in a fixed interval $[\eta,1-\eta]$, which suffices for the theorem. Constants in this paragraph and the gain estimates may depend on $\eta$. With $A=\sqrt{2\Lambda}$, consider a realized table where $2w\le T\le C_0 Q_*$, $w$ sufficiently small. For a label $i$ with $v_i\ge w$ the local rule of Section 2 has $a=z_T\le X\le b_i\le A$ and slope cutoff $d=(1+b_i^2)^{-1}$. In particular $a\to\infty$ uniformly since $Q_*\le2\sqrt w$. Write $q(x)=G(x)/T$, $p=q(X)$ and let $Q_i(x)$ be the local successful mass divided by $T$, set to zero before inclusion of $i$. Then
$$
 \Delta=1-\int_X^\infty\frac{g(x)}{T Q_i(x)}\,dx
 \ge\frac{G(y)}{G(X)}\left(1-\frac p{Q_i(y)}\right)\quad(y\ge X).
$$
The expected share after $X$ is at most $v_i(1-D_i)$ with $D_i=\mathbb E\Delta$.

For a median $b$ of $X$ we have $\mathbb E|X-b|\le C D_i/d$. Indeed, integrating $1/p-1/Q_i(x)$ first over the intermediate masses gives
$$
 D_i=\int_0^1 v^{-2}\int_0^v
 [\Pr\{Q_i(z_{Tu})\ge v\}-\Pr\{X\le z_{Tv}\}]\,du\,dv.
$$
Put $s=z_{Tv}$. For $z_{Tu}\ge s+1/s$ the first event contains the $d/s$ neighborhood of the second in residual space. For a closed finite union of polyhedra with Gaussian probability $l$, its $\epsilon$ neighborhood adds at least $c\epsilon\min(l,1-l)$ for $0<\epsilon\le1$. This follows by integrating the clipped distance function along a quarter circle joining independent Gaussian vectors as detailed in [Section 2 of Note 613](613-moving-band.md). The indicated $u$ interval has length at least $cv$ by the normal hazard bound. Now $|dv|/v\ge s\,ds$ gives the median estimate.

For each chosen partner $j$ of $i$ let $\omega_j=v_j/T$, $\lambda_j=(1-r_{ij})/(1+r_{ij})$. Put $h=A^{-3}$ and
$$
 S=\sum_j\omega_j e^{-\lambda_j a^2/2},\quad
 M_x=\sum_j\omega_j\mathbf1_{\{-4h\le U_j-x\sqrt{\lambda_j}\le-3h\}}.
$$
We claim that either some $x\in[a,b]$ has $\Pr(M_x\ge2q(x))\ge c A^{-19} S$, or $\mathbb E\min(1,M_b/q(b))\ge c A^{-11}S$.

For $S>0$, write $U_j=\langle u_j,W\rangle$ for a standard Gaussian vector $W$. Choose an independent $J$ with probabilities $\pi_j=\omega_j e^{-\lambda_j a^2/2}/S$. Follow $W_x=W+x d_J$ with $d_j=\sqrt{\lambda_j}u_j$ on a grid of at most $2A^2$ points including both endpoints and step at most $1/A$. The density relative to Gaussian measure at each fixed position is
$$
 L_x(z)=\sum_j\pi_j\exp(x\langle d_j,z\rangle-x^2\lambda_j/2).
$$
With probability at least $c A^{-3}$, label $J$ is in the band throughout, since $U_J(W)\in[-4h,-3h]$ suffices. Discard paths where at any grid point the conditional probability of this event given $W_x$ is below $A^{-6}$ while the event holds. The cost is at most $2A^{-4}$. On retained paths the band terms contribute at least $A^{-6}L_x(W_x)$. Bounding their exponents above by $x^2\lambda_j/2$ gives
$$
 M_x(W_x)/q(x)\ge A^{-6}S L_x(W_x),\qquad L_a(W_a)\le A^6/S.
$$
For consecutive $y<x$ the exponent of every term in the band at $x$ rises by at most $(x-y)(x+y)\le2$. Thus $L_x(W_x)\le e^2 A^6 L_y(W_y)$. If half the retained probability reaches density $A^8/S$, some fixed first crossing position accounts for probability at least $c A^{-5}$ with density at most $e^2 A^{14}/S$. Changing measure there proves the first alternative. Otherwise the endpoint expectation follows by weighting by $1/L_b(W_b)$ on the remaining paths. This proves the claim.

In the first case set $x'=x-4A^{-2}$. The band labels satisfy $Y_j(x')\ge x'$ and $G(x')\le2G(x)$. They succeed together with $i$, giving $X\le b-4A^{-2}$ on the event. The median estimate yields $D_i\ge c A^{-23} S$. In the second case omit $|X-b|>A^{-4}$ at cost $C A^6D_i$. Each band label at $b$ now satisfies $X-5A^{-3}\le Y_j(X)\le X-2A^{-4}$. If any was included at $X$, then $\Delta\ge c A^{-4}$. Otherwise increasing $X$ by $10/A$ allows all these labels to join. The tail ratio stays bounded below, so $\Delta\ge c\min(1,M_b/q(b))$. This again implies $D_i\ge c A^{-23} S$.

Sum the share improvements over rows, keeping only moderate pairs with $E_{ij}$ and $T\le C_0 Q_*$. These improvements add even when several pairs qualify. At every realized table the earlier share error is bounded by $C T H_2$. For a qualifying pair,
$$
 \frac{v_i v_j}T e^{-\lambda_j a^2/2}
 \ge w^2 T^{\lambda_j-1}\ge c w^2 w^{-r_{ij}/(1+r_{ij})}.
$$
Use $\Pr(E_{ij},T\le C_0 Q_*)\ge c/L$. If $V_k\ge\mu$, at least $\mu k^2/2$ pairs have $r_{ij}^2\sigma_{ij}\ge\mu$ and hence belong to a fixed moderate interval depending only on $\mu$. Together the estimates yield
$$
 \mathbb E(B-1)\ge\tau w
 \left[c_\mu\Lambda^{-23/2} w^{-\sqrt\mu/(1+\sqrt\mu)}-C\Lambda^2\right].
$$
Thus there exists $w_0(\mu)>0$ giving strict positivity when $w<w_0$. For $w\ge w_0$ use (4) and take $\kappa$ sufficiently small that $C\sqrt\tau\,\ell^4<c w_0\mu$ for all $0<\tau\le\kappa^2$. This proves the theorem. [Note 614](614-all-level-sparse.md) also records a version retaining a larger set of pairs.

The restriction on $k/\sqrt m$ still prevents applying this conclusion to every table in the [earlier reduction](../603-606/606-sparse-diagonal.md). The general Simes inequality remains unresolved here.

## 6. Larger blocks when $w$ tends to zero

Fix $D,\mu>0$ and $0<\nu\le1/2$. If $V_k\ge\mu$, $w\to0$ and $kt\sqrt L\le D w^\nu$, then the inequality is eventually strict, even allowing $k>\sqrt m$. The count and moment bounds still apply. For the lower bound on $\Pr(E_{ij})$, $L=1$ follows directly from $(1-2t)^{m-k}$. If $L\ge2$ then $\alpha\ge1/2$, so $k\sqrt L/m\le2D w^\nu\to0$. The two trinomial counts still differ from their means by $O(\sqrt L)$. On the selected events $T\le C_0(1+D)w^\nu$ and the final gain factor in Section 5 becomes $w^{-2\nu r_{ij}/(1+r_{ij})}$. For the specified moderate pairs it still dominates the logarithmic losses.

This includes any fixed multiple of $\sqrt m$ when $(1-\alpha)\sqrt m\to\infty$. At fixed $\alpha\in(0,1)$ it also covers $k=O(m^{1-\epsilon})$ for fixed $\epsilon>0$. The unresolved range of the earlier reduction includes blocks of order $\sqrt m$ at levels with $(1-\alpha)\sqrt m$ bounded.
