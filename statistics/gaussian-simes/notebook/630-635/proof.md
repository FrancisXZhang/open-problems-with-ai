# Variation of a Brownian barrier and a restriction on the support

[Overview](README.md) · [Preceding definitions](../615-629/minimum.md)

These are conditional results and approximation bounds. None implies the full Simes inequality by itself.

## 1. Moving a barrier

Let $A,c>0$, $H=A+c$. With a standard Brownian motion $W$, set $X_t=W_t+Ht$, $M_t=\max_{v\le t}X_v$, and write $\tau_b$ for first passage to $b$. For a random probability measure $\nu$ independent of this motion and with uniform mean, consider $R(t)=A\nu([0,t])$ and $E_R=\{M_t>R(t),\ 0<t\le1\}$. Conditioning the motion on its endpoint $H$ and stopping at $A$ gives
$$
 \Psi(A,c;\nu)=\mathbb E\left[\mathbf1_{E_R}\mathbf1_{\{\tau_A<1\}}
                 k(1-\tau_A)\right],\qquad
 k(r)=r^{-3/2}\exp(-(c-Hr)^2/(2r)).
$$
The weight is zero for $\tau_A\ge1$. This follows from the transition density after hitting $A$ divided by the endpoint density, with the extra reciprocal factor from the [bridge definition](../615-629/bridge.md). At $r\ge c/(2H)$ use the power bound directly. Otherwise bound the exponential by $\exp(-c^2/(8r))$. Thus $k\le K=\max((2H/c)^{3/2},(12/c^2)^{3/2})$.

At time $s$ the maximum $m=M_s$ and drawdown $l=M_s-X_s$ have density
$$
 j_s(m,l)=\frac{2(m+l)}{\sqrt{2\pi}\,s^{3/2}}
   \exp\left(-\frac{(m+l-Hs)^2}{2s}-2Hl\right).
$$
Differentiate the zero-drift reflection formula at the maximum level and multiply by the drift likelihood. Moreover
$$
 \int_0^\infty\sup_{m\ge0} j_s(m,l)\,dl\le 6/\sqrt{s}. \tag{1}
$$
With $b=H\sqrt s$ it suffices to bound $\int_0^\infty e^{-2bu}\sup_{z\ge u} z e^{-(z-b)^2/2}du$ by 6. For $b\ge1$ use $(b+1)/(2b)$. For $b\le1$ the part below 2 costs at most 4, and above 2 integrate $u e^{-(u-1)^2/2}$.

Given $l$ and the increments after $s$, $M_t=m+G_s(t)$ where
$$
 G_s(t)=\max(0,\max_{s\le v\le t}(X_v-X_s)-l).
$$
Thus the decision on $[s,u]$ uses a single threshold for $m$. Two deterministic barriers differing by at most $\delta$ there give differing decisions with probability at most $6\delta/\sqrt s$. This holds also for zero drift.

## 2. Uniform sampling and correlation bounds

Draw $n$ conditionally independent samples from $\nu$ and write $\nu_n$ for their empirical distribution. For $D(u)=\sup_{t\le u}|\nu_n([0,t])-\nu([0,t])|$ one has $\mathbb ED(u)\le\min(2u,4\sqrt{u/n})$. For the second bound replace the true distribution by an independent sample via Jensen, exchange the members of each pair by independent fair signs and apply the triangle inequality. This costs twice the expected maximum absolute partial sum of independent signs after ordering the points at most $u$, divided by $n$. For $l$ points stopping at the first absolute crossing of $a$ gives tail at most $l/a^2$ by the second moment. Integrating gives $2\sqrt l$ and $\mathbb E l=nu$.

Apply (1) on $[2^{-j-1},2^{-j}]$. Sum the square-root bound for $j<J=\lceil\log_2 n\rceil$ and the other bound thereafter. The result is
$$
 |\Psi(A,c;\nu_n)-\Psi(A,c;\nu)|\le
 6\sqrt2 A K(4J+7)/\sqrt n . \tag{2}
$$

Here are two uses of this bound.

**Correlation pairs.** Suppose every pair in an $n$-test Gaussian table has $r=|\rho|\le\eta$ or $\sqrt{1-r^2}\le\eta$ for $\eta\le1/4$. The second relation groups the directions. Indeed, two directions close to the same one have absolute inner product at least $1-2\eta^2>\eta$ and must satisfy the second relation. Choose representatives, adjust signs and couple the representatives of correlation $S$ as $S^{1/2}Z$ for independent normals $Z$. This is possible also for singular $S$ by filling its null space with fresh noise. Each representative differs from the corresponding independent coordinate in root mean square by at most $\|(S-I)e_j\|\le\sqrt n\,\eta$. Each member differs from its representative by at most $\sqrt2\eta$ in this norm. Outside a set of probability $u$, every p-value differs from its independent group value by at most $z=3\sqrt n\eta\sqrt{2\log(2n/u)}$.

Compare with all independent group p-values shifted uniformly by $z$ or $-z$. Moving one independent group at a time changes the unconditional decision probability by at most $z$ by monotonicity and uniformity. Thus for any weights of sum $T$,
$$
 |F_R-T|\le u+nz.
$$
If $\Psi\le1-d$ at any $c\ge0$, switch to $c'=c+d/(2A)$ as in [628](../615-629/628-finite-witness.md), retaining a shortfall of $d/2$. Put $D=1+2A^2/d$ and choose $n\ge2$ making (2) at most $d/8$ for all $c'\ge d/(2A)$. Take $u=d/(16D)$ and $\eta=u/(3n^{3/2}\sqrt{2\log(2n/u)})$. If $p$ is the probability that two independent parameter draws meet neither pair condition, a sampled table is good except with probability at most $\binom n2 p$. On good tables the averaged ratio is at least $1-2uD$ by the $P$ formula. Its mean over all tables is at most $1-3d/8$ by (2). Thus $p\ge d/(4\binom n2)$, as in [631](631-correlation-gap.md).

**Computability at fixed scale.** For rational $A>0$ and tolerance $\epsilon\in(0,1)$ restrict $c$ to $[\epsilon/(4A),C]$ with $L(A,C)\le\epsilon/2$ from [627](../615-629/627-first-reinforcement.md). This costs at most $\epsilon/2$ by the stopped density formula at the lower end and the independent model at the upper end. Sampling to error $\epsilon/4$ gives a finite equal-parameter minimum between $b(A)$ and $b(A)+3\epsilon/4$. For mesh cost $h=\epsilon/16$ per parameter type, use the bounded derivative in $c$ and the [rational direction grid](../615-629/629-finite-grid.md). When all p-values move by at most $\lambda$, bracket the decision by common shifts of $\pm\lambda$. Given the original data the ordered prefix masses have a fixed law independent of the data because the $P$ masses are exchangeable. Thus a p-value within $\lambda$ of a prefix mass has union probability at most $2n^2\lambda$. This permits uniformly small rounding error. For each grid point enclose the density integral on the mass simplex and a truncated box of independent normals. Positive parameters make the density continuous with zero boundary values. Each threshold equality is null. Refining interval bounds therefore terminates at error $h$. Taking minima and allowing $2h$ for the parameter meshes leaves total width at most $3\epsilon/4+3h<\epsilon$. [632](632-scale-approximation.md) details these bounds. This procedure need not distinguish exact equality from an arbitrarily small shortfall.

## 3. The directional formula

Let $R'=A\nu'([0,t])$ for another coupled random measure of uniform mean, $D=R'-R$, $R_\theta=R+\theta D$. Write $q(\theta)$ for the corresponding $\Psi$. We claim that for dyadic $h$ there are nonnegative integrable weights $w_h$ and times $t_h\in[h,1]$ depending on the original barrier and auxiliary randomness alone such that
$$
 \lim_{\theta\downarrow0}\frac{q(0)-q(\theta)}{\theta}
 =\lim_{h\downarrow0}\mathbb E[w_hD(t_h)] . \tag{3}
$$
The error of the right-hand truncation is $O_{A,c}(h^{1/4})$ uniformly over the coupling.

Stop instead at $b\in(A+c/3,A+2c/3)$ with weight
$$
 W_b=\mathbf1_{\{\tau_b<1\}}\sqrt{2\pi}\,f^H_{H-b}(1-\tau_b)/c,\qquad
 f^H_a(r)=f_a(r)e^{Ha-H^2r/2}.
$$
This is bounded uniformly for the indicated $b$. The first passage convolution gives the original weight after conditioning at $A$, so the full expectation is unchanged. Retain this weight for decisions on $[h,1]$.

Condition on the barriers, $l=M_h-X_h$ and the increments after $h$. The new threshold for $m$ is $m_\theta=\max_{t\in[h,1]}(R_\theta(t)-G_h(t))$. Let $t_h$ be the last maximizer for $\theta=0$. All maximizers have the same $G_h$ value almost surely. Otherwise choose rational $r<s$ between two maximizers with $G_h(r)<G_h(s)$. On this event the maximum after $s$ comes entirely from increments since $r$ plus the starting value. Conditional on the path up to $r$ the resulting largest difference on $[s,1]$ has no atoms by (1) at time $s-r$, so cannot equal the earlier maximum on $[h,r]$. Take a countable union. The no-atom calculation uses the future expression before imposing the strict increase.

Consequently $R$ is constant on the maximizing set and $R'$ takes its largest value there at $t_h$. The right derivative of $m_\theta$ is $D(t_h)$. For the upper bound pass to convergent subsequences of maximizers. Upper semicontinuity makes their limits maximizers, $R$ along the subsequence converges to its value there by continuity of $G_h$, and upper semicontinuity bounds $R'$ from above. The lower bound uses $t_h$ itself.

Between $m_0$ and $m_\theta$ the level $b>A$ has not been reached before $h$. Its hitting time is read off from $G_h$ at height $b-m$. Choose a single $b$ by Fubini so this weight is continuous at $m_0$ for almost all realizations at every dyadic $h$. The inverse of a monotone maximum has only countably many discontinuities, and $m_0$ is independent of the choice of $b$. Integrate over $m$ using density $j_h(m,l)/p_h(l)$ with $p_h$ the drawdown marginal. The truncated derivative is the right-hand expression in (3) with $w_h=W_b(m_0,l,G_h) j_h(m_0,l)/p_h(l)$, using the right limit at zero. Equation (1) dominates the difference quotients.

To remove the truncation after division by $\theta$, an early disagreement costs $O_A(\theta\sqrt h)$ by (1) on dyadic intervals since $\mathbb E\sup_{t\le u}|D(t)|\le2Au$. If both fail early but only one passes the suffix, charge the interval $[h,2h]$ the same way. For later dyadic $[s,2s]$ stop at a failure before $h$ of the barrier passing the suffix. Use the first failure on $[a,h]$ and let $a$ decrease to zero. Its probability is $O_A(\sqrt h)$ by reflection. The old maximum cannot help the passing barrier later since it is nondecreasing. A later failure of the other barrier remains a failure using only the fresh maximum. Conditional on the stopped path, (1) for the new increments costs $C\theta\sup_{t\le2s}|D(t)|/\sqrt s$ since the elapsed time is at least $s/2$. Use the mean bound for $D$, or its absolute bound $A$ times the early failure probability. Summing $C_A\theta\min(\sqrt s,\sqrt{h/s})$ costs $O_A(\theta h^{1/4})$. The weights are bounded. This proves (3) by the Cauchy criterion. See [633](633-bridge-variation.md).

## 4. What a counterexample would imply

If $b(A_0)<1$, take $\kappa=(1-b(A_0))/(2A_0)$ and minimize $b(A)+\kappa A$ on $[0,A_0]$ with $b(0)=1$. The [compactness and endpoint arguments](../615-629/minimum.md) give a minimizing model $(A,c,\mu)$ with $A,c>0$, $b(A)<1$ and $b(A-s)\ge b(A)+\kappa s$ for $0\le s\le A$.

With the common Gaussian sequence $Y$ and independent normal $N$ put
$$
 P_x=2\bar\Phi(|\langle x,Y\rangle+\sqrt{1-\|x\|^2}N|),\qquad
 J(x)=\lim_{h\downarrow0}\mathbb E[w_h(\mathbf1_{\{P_x\le t_h\}}-t_h)] .
$$
The limit is uniform in $x$ by applying (3) twice, once with the conditional law of $P_x$ given $Y$ and once with uniform mass. In particular $J(0)=0$. The score is upper semicontinuous on the weak unit ball. For fixed $h$, weak convergence of the coefficients gives joint convergence with any finite set of common coordinates by covariance convergence. Approximate arbitrary integrable weights depending on $Y$ and the auxiliary randomness in $L^1$ by finite-coordinate ones. This gives weighted convergence for continuous functions of $P_x,t_h$. Approximation from above for the closed comparison gives upper semicontinuity, which passes to the limit.

For any direction measure $\zeta$, mixing $\mu$ toward $\zeta$ gives derivative of the decrease equal to $A(\int J\,d\zeta-\int J\,d\mu)$. Thus $J\le\int J\,d\mu$ everywhere, with equality on the weak support by upper semicontinuity. Mixing toward $\delta_0$ gives the value at smaller scale $A(1-\theta)$ by independent reclassification. The slope bound yields $\int J\,d\mu\ge\kappa$. Hence zero is outside the support. The weakly continuous function $e_\mu(x)=\int|\langle x,y\rangle|^2d\mu(y)$ is positive at every nonzero support point by taking a weak neighborhood of that point. Compactness gives a common positive lower bound.

[635](635-uniform-active.md) makes it uniform over these minimizing models. If $e_{\mu_n}(x_n)\to0$, along any subsequence with $\nu_{\mu_n}$ converging in law the added $P_{x_n}$ becomes an independent uniform in the limit. Indeed its squared cross-covariances with any fixed number of sampled directions have expectation tending to zero. Apply continuity for finite Gaussian matrices and the joint integral moment argument.

For completeness, to pass this limit through (3) use zero drift for all auxiliary motions and a common stopping height $b$ with weight $f_{H-b}(1-\tau_b)/(c g_H(1))$ on $\tau_b<1$. This is uniformly bounded locally in the positive parameters. For fixed $h$ and fixed auxiliary motion the maxima converge under weak convergence of measures by closed-set upper bounds and continuity points approaching from the right. Any subsequential limit of last maximizing times is a maximizer. If it were strictly earlier than the last limiting one, both the cumulative barrier and $G_h$ would be constant between them. If the plateau of $G_h$ extends to the left, monotonicity of each approximating barrier prevents convergence to the earlier time. The same applies if the interval begins at $h$. Otherwise the earlier time must be a left endpoint of a nontrivial constant interval of the limiting barrier, since an earlier constant value would give a larger difference. There are countably many such fixed points. A positive running maximum cannot begin a plateau at any of them with positive probability, by the reversed-increment reflection formula. Fubini, the choice of $b$ and (1) now give convergence of the truncated scores to zero since the limiting uniform is independent. The truncation error in (3) is uniform on compact positive parameter rectangles. All the penalized minimizers lie in such a rectangle by the endpoint restriction and compactness. This rules out a sequence with vanishing $e_{\mu_n}(x_n)$ on their supports.

In a decreasing eigenbasis of $\int yy^\top d\mu(y)$ the tail operator norm beyond rank $r$ is at most $1/(r+1)$ by the trace bound. If $e_\mu\ge\lambda$ on the support, $r\ge2/\lambda$ therefore captures squared length at least $\lambda/2$ for each supported direction. This still leaves potentially influential orthogonal residuals.
