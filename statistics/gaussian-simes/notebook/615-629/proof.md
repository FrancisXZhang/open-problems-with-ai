# A recursion and a finite witness bound

[Overview](README.md) · [Bridge and notation](bridge.md) · [The minimum](minimum.md)

Proof draft for [626](626-bridge-recursion.md) through [629](629-finite-grid.md). The conclusion gives a finite problem at a specified scale and tolerance. No large search is reported here.

## 1. Reinforcing a sampled value

Let $A,c>0$, $H=A+c$. Given $\nu$, draw $p\sim\nu$ independently of the bridge and put $\nu_t^+=(A\nu+t\delta_p)/(A+t)$. Write $q(c)=\Psi(A,c;\nu)$ and $q^+(t,c)=\Psi(A+t,c;\nu_t^+)$. Then
$$
 q(c)=\int_0^\infty e^{-Ht-t^2/2}
             \left[(c+t)q(c+t)+A q^+(t,c)\right]dt. \tag{1}
$$
For $\Xi$ the same formula holds with the two weights replaced by $c(H+t)/H$ and $A(H+t)/H$.

Indeed, in a finite model multiply the density $K$ by $1=y+\sum_i v_i$ and use
$$
 \int_0^\infty f_{s+t}(u)\,dt=g_s(u),\qquad
 \int_0^\infty (s+t)g_{s+t}(u)\,dt=u g_s(u).
$$
The $y$ term gives the $c+t$ kernel, while $v_i f_{a_i}(v_i)=a_i g_{a_i}(v_i)$ gives the kernel at $a+t e_i$ with coefficient $a_i$. Normalization gives $g_{H+t}(1)/g_H(1)=e^{-Ht-t^2/2}$. These are pointwise density identities. Integrate the normalized acceptance, allowing ties. For $\Xi$ start with $P$ and use the first identity on every coordinate, including the vacancy.

For an arbitrary random measure of uniform mean take conditionally iid empirical approximations. By exchangeability the chosen value can be the first draw. Both empirical laws converge, including the extra atom for each fixed $t$. Use [continuity](minimum.md). To dominate the integrals, $\Psi\le H/c$ and $\Xi\le H/c+A/(Hc^2)$ by dropping the event and differentiating the normalization of $f_c(y)f_A(1-y)/f_H(1)$ in $c$.

In the Gaussian case draw $x\sim\mu$ and use the new unit direction $(x,\sqrt{1-\|x\|^2})$. Place all original common directions in the first summand. Conditional on $x$ this realizes the additional atom as a legal Gaussian model. The extra coordinate shares the chosen draw's private noise across all its copies.

The sum over repeated increases in $c$ before changing the block is explicit. Put $U(c)=A\int_0^\infty e^{-Ht-t^2/2}q^+(t,c)\,dt$. For $J=q-U$ the first term of (1) gives $J'=AJ-cU$. Since $0\le J\le1+A/c$, integration yields
$$
 q(c)=U(c)+\int_0^\infty(c+s)e^{-As}U(c+s)\,ds .
$$
The total increase $r=s+t$ at the first reinforcement has density $A e^{-Ar}$. For fixed $r$ the terms after removing that factor sum to $e^{-cr-r^2/2}+\int_0^r(c+s)e^{-c(r-s)-(r^2-s^2)/2}ds=1$.

## 2. An explicit bound and the gap at fixed scale

Under $P$, $\mathbb E v_i=a_i/H$. Weighting the marginal of $v_i$ by $v_i/\mathbb E v_i$ gives the density $g_{a_i}(u)f_{H-a_i}(1-u)/g_H(1)$. Its likelihood ratio with respect to the same formula at $a_i=0$ is increasing, as seen from the exponential factors. The latter distribution is that of $U_0=N^2/(H^2+N^2)$ for standard normal $N$. Thus for decreasing nonnegative $f$,
$$
 \mathbb E_P\sum_i v_i f(v_i)\le (A/H)\mathbb E f(U_0). \tag{2}
$$
Given a success, divide 1 among its members in proportion to their masses. Each share is at most $v_i/\max(v_i,p_i)$. Integrating in the p-values and using (2) gives $\mathbb E_P F\le(A/H)(1+\log(1+H^2)+2)$ since $\mathbb E(-\log N^2)_+<2$. Empirical approximation extends this to give
$$
 q(c)\ge1-L(A,c),\qquad L(A,c)=A(2+\log(1+(A+c)^2))/c .
$$

If $\Delta=1-b_*>0$, choose $C$ with $L(A,C)\le\Delta/2$. This bound improves as $c$ increases. For $c<C$, subtract $b_*$ from (1) and discard the nonnegative reinforcement term. Iterate the vacancy term until its parameter reaches $C$. For $n$ intermediate values in $(c,C)$ the ordered integral contributes $(\int_c^C s\,ds)^n/n!$. The exponential differences telescope. Summing gives
$$
 q(c)-b_*\ge\frac{\Delta}{2}e^{-A(C-c)}
     \int_0^\infty(C+t)e^{-At-Ct-t^2/2}\,dt
 \ge\frac{\Delta}{2}e^{-AC}\frac{C}{A+C}.
$$
The last integral is the Laplace transform at $A$ of a variable with survival $e^{-Ct-t^2/2}\le e^{-Ct}$. Right continuity handles zero. This positive gap holds at every bounded scale if $b_*<1$.

If $b(A)=1-d<1$, take a minimizing $c>0$ and now choose $C$ using $d/2$ in place of $\Delta/2$. In (1) the vacancy part never decreases the minimum and improves it by at least $d/2$ for $t\ge C-c$. This range has vacancy probability at least $P_D=C e^{-HD-D^2/2}/(A+C)$ with $D=C-c$. The reinforcement part must therefore lower the average by at least $dP_D/2$. Beyond $T=\sqrt{H^2+2\log(4/(dP_D))}-H$ the entire probability is $dP_D/4$. Some single direction reinforced by $0<t\le T$ thus gives a value at most $b(A)-dP_D/8$ at the same $c$. The scale has increased, so minimality at the original scale is preserved.

## 3. From a specified shortfall to ordinary tests

Let $D_n$ denote the maximum of $F_{n,R}(\beta)-\beta$ over all finite $n$-test Gaussian correlation matrices and $0\le\beta\le1$. The maximum exists by compactness and null threshold ties. Suppose $\Psi(A,c;\nu_\mu)\le1-d$, $0<d<1$, $c\ge0$. Define
$$
 \gamma=\frac{d^2}{4A^2+2d}.
$$
Then for every integer
$$
 n\ge6400(1+A)^2/\gamma^4
 \qquad\text{one has}\qquad D_n\ge\gamma/2 . \tag{3}
$$

First take finite parameters $a_i$ and $c>0$. Draw masses from $P$ with sum $T$. Take $n$ independent draws of indices with probabilities $v_i/T$, independently of the data. Copies of each index use the same p-value. This gives a legal equal-weight Gaussian table at level $\beta=\min(1,T+\epsilon)$ for $0<\epsilon<1$.

If the original weighted data reject, select a successful set of mass $s$ without using the draws. Its sampled count $K$ is binomial with mean $ns/T$. Success persists if $\beta K/n\ge s$. For $\beta<1$ the chance of failure is at most $\exp(-ns\epsilon^2/(2T\beta^2))\le e^{-Ls}$ where $L=n\epsilon^2/2$, by the exponential Markov bound for a binomial lower tail. At $\beta=1$ there is no loss. Again distribute this bound by shares $v_i/s$. Since $p_i,v_i\le s$ on the chosen set the total loss is bounded in expectation by
$$
 \mathbb E_P\sum_i v_i\int_0^1\frac{e^{-Lx}}{\max(v_i,x)}\,dx .
$$
Apply (2). Using the density bound $\sqrt{2/\pi}$ for $|N|$,
$$
 \mathbb E\frac1{\max(U_0,x)}
 \le 1+\mathbb E\min(H^2/N^2,1/x)\le1+2\sqrt{2/\pi}\,H/\sqrt x .
$$
Integrating to infinity gives a loss at most $2A/(Hn\epsilon^2)+4A/(\epsilon\sqrt n)$. The level increased by at most $\epsilon$, and $\mathbb E_P(F-T)=c(1-\mathcal B)/H$. The deterministic maximum bounds this average from above. Approximate any Gaussian measure by the same finite sampling method as in §1, holding $n$ fixed, to obtain
$$
 D_n\ge\frac{c}{A+c}(1-\Psi(A,c;\nu_\mu))-\epsilon
           -\frac{2A}{(A+c)n\epsilon^2}-\frac{4A}{\epsilon\sqrt n}.
$$
Even at $c=0$, move to $c'=c+d/(2A)$. The stopped density formula yields $\Psi(A,c';\nu_\mu)\le e^{d/2}(1-d)\le1-d/2$, so the first term at $c'$ is at least $\gamma$. Take $\epsilon=\gamma/4$. The last two terms cost at most $\gamma^2/200+\gamma/5<\gamma/4$ under (3).

## 4. A finite rational grid

For rational $A,d$, take the ceiling in (3). Choose a half-integer $B=q+1/2$ with $B^2\gamma^3\ge4096n^4$ and an integer $M\ge16/\gamma$. Use levels $j/M$ with $1\le j<M$. With $h_i\in\{-q-1,\ldots,q+1\}^n$ use the rational unit vectors
$$
 u_i'=\frac{2B h_i}{B^2+\|h_i\|^2}
 \oplus\frac{B^2-\|h_i\|^2}{B^2+\|h_i\|^2} e_i .
$$
The private coordinates never vanish, giving positive definite rational Gram matrices. For any original unit directions $u_i$ round $Bu_i$ coordinatewise. The squared distance from $(u_i,0)$ is $2\|h_i/B-u_i\|^2/(1+\|h_i/B\|^2)\le n/(2B^2)$. Couple by a common standard normal vector and put $\lambda=\gamma/16$. The probability that any p-value changes by more than $\lambda/n$ is at most $n^4/(2B^2\lambda^2)\le\gamma/32$. Round $\beta+\lambda$ upward to the grid. If the original excess was at least $\gamma/2$, the new level remains below 1 and the new excess is at least $11\gamma/32$.

For each grid point an absolute lower approximation to the rejection probability with error at most $\gamma/16$ suffices. Truncate the $2n$ independent normal coordinates to $[-L,L]$ with $L^2\gamma\ge128n$. Use cells of side $1/J$ with $J^2\xi^2\ge2n$, $\xi=\gamma/(2048n^2)$. Evaluate center p-values within $\xi$. Count a cell only when some sorted approximation plus $2\xi$ is at most its threshold. The outside probability is at most $\gamma/64$. The missed interior probability is at most $4n^2\xi$ by the uniform marginals, since an actual p-value must be within $4\xi$ below a threshold. Compute cell probabilities by products of one-dimensional normal integrals with total downward rounding error at most $\gamma/64$. [629, §3](629-finite-grid.md) gives rational approximations. The error sum is below $\gamma/16$.

If any lower approximation exceeds its level, this supplies a strict counterexample. Otherwise $D_n<\gamma/2$, giving $b(A')>1-d$ for $0<A'\le A$ by attainment and monotonicity. This finite alternative still depends on both input parameters. Even $A=1,d=1/10$ gives a sufficient count of $796\,594\,176\,000\,000$ tests. The accompanying checks cover only small cases and constants.
