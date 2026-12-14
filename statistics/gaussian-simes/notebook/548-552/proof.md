# A two-sided Gaussian Simes bound for three lines with gaps between 54° and 66°

Proof draft, 14 December 2026. Independent review pending. See the [Chinese derivation](548-three-sectors.md) and the [interval checks](../checks/check_angle_window.py). All terminating decimals in inequalities denote exact rationals.

## Statement

Take three lines in the plane, with each successive gap modulo $\pi$ in $[54^\circ,66^\circ]$, including the last gap back to the first line. Let $X_i$ denote the projection of the same standard Gaussian vector onto a unit vector on line $i$. Write $G(x)=2\bar\Phi(x)$, $g=2\phi$, $H=1-G$, $z_t=G^{-1}(t)$, $a=z_\alpha$ and $a_0=0.065$. Here $\Phi,\phi$ denote the standard normal distribution function and density.

Let $0<\alpha<1$, $w_i>0$, $\sum w_i=1$, $t_i=\alpha w_i$ and $W=1-\max_i w_i$. Let $F$ be the probability that some nonempty set $D$ satisfies $G(|X_i|)\le\sum_{j\in D}t_j$ for every $i\in D$. Then

$$
 \alpha-F\ge
 \begin{cases}
 0.00095\,\alpha^2 w_1w_2w_3 & (a\ge a_0),\\
 0.001\,(1-\alpha)\alpha W & (a\le a_0).
 \end{cases}
$$

For rational weights, making copies in these proportions gives the usual unweighted Simes rule. A successful set can be enlarged to include all copies of each line it uses. This argument leaves general correlation matrices open.

## Conditional representation

On the event that $i$ has the smallest absolute projection, choose axes with $i$ at angle zero and the other two lines $j,k$ at $A,\pi-B$. Put $C=\pi-A-B$, $s_D=\sin D$, $c_D=\cos D$. Reflect the whole sample through the origin if necessary to make the second coordinate nonnegative. The resulting coordinates $x,Y$ are independent standard normal and half-normal respectively. The other projections are $s_A Y+c_A x$ and $s_B Y-c_B x$. Both exceed $-|x|$ almost surely. The condition for $i$ to be smallest is

$$
 Y\ge E(x)=\max\{x\cot(B/2),-x\cot(A/2)\}.
$$

If $|x|\ge a$, all three meet the joint cutoff. Otherwise $i$ cannot contribute to a successful set. Put $b=b_i=z_{\alpha-t_i}$, $u=z_{t_j}$, $v=z_{t_k}$ and

$$
 P=\frac{b-c_Ax}{s_A},\quad Q=\frac{b+c_Bx}{s_B},\quad
 U=\frac{u-c_Ax}{s_A},\quad V=\frac{v+c_Bx}{s_B},\qquad
 T=\max(E,\min(U,V,\max(P,Q))).
$$

The three options are the two singletons and the pair. Consequently

$$
 1-F=\sum_i\int_{-a}^a\phi(x)[H(T)-H(E)]\,dx. \tag{1}
$$

Only $I_i=\int_{-a}^a\phi(x)G(T)\,dx$ depends on the mass allocation in the corresponding contribution to $F$.

## Derivatives for fixed total mass

Define
$$
 \nu=\frac{s_B-s_A}{s_C}=\frac{\sin((B-A)/2)}{\cos(C/2)},\quad
 x_0=\nu b,\quad d=\frac{s_Bu-s_A b}{s_C},\quad
 r_j=\frac{u\sin(B/2)}{\sin(A+B/2)} .
$$
On the right of $x_0$, $Q\ge P$, $V>Q$ and $Q>E$. Thus $T=Q$ up to $d$, then $U$ up to $r_j$, then $E$, intersecting all intervals with $[-a,a]$. Here $d>x_0$ and $d<a$ implies $r_j>d$, by $U(d)=Q(d)>E(d)$ for $0<d<a$ and $r_j>0$ otherwise. If $r_j<a$, one has $Q(r_j)>U(r_j)$ and hence $d<r_j$. If $d<-a$, then $r_j>a$ since $|\nu|\le n=\sin(6^\circ)/\cos(33^\circ)<\sin(27^\circ)$. For the other side swap $(j,A,u)$ with $(k,B,v)$ and negate $x$.

Extend $b,u,v$ as functions of three independent masses with $\alpha$ fixed, so that $b_i$ depends only on $t_i$. Denote truncation to $[-a,a]$ by $[\,\cdot\,]_a$ and put $L_z=1/g(z)$. In the two derivatives $\partial_i I_i,\partial_j I_i$ the respective contributions from the right side are

$$
 \begin{aligned}
 D_i&=\Phi(([x_0]_a+c_Bb)/s_B)-\Phi(([d]_a+c_Bb)/s_B),\\
 D_j&=\Phi((\min(a,r_j)-c_Au)/s_A)-\Phi(([d]_a-c_Au)/s_A).
 \end{aligned}
$$

Indeed the boundary terms cancel between adjacent pieces, and $\phi(x)g((z\pm c_Dx)/s_D)/g(z)=\phi((x\pm c_Dz)/s_D)$. Locally bounded difference quotients justify differentiation under the integral even at switches, since for fixed masses the pointwise exceptional set is finite. The gradient is locally Lipschitz by these formulas. On the mass triangle the switch sets $x_0=\pm a$, $d=\pm a$, $r_j=a$ and their permutations have area zero. Each fixes one mass or determines one mass as a function of another.

Let $\mathcal L=\sum_{i<j}\partial^2_{e_i-e_j}$. In the extension, half this operator equals $\sum_i\partial_{ii}-\sum_{i<j}\partial_{ij}$. Away from the switches the right contribution is $\partial_i D_i+\partial_j D_j-\partial_j D_i$. Set
$$
 h=\tan(C/2),\quad f_B(x)=\phi((x+c_Bb)/s_B),\quad
 f_A(x)=\phi((x-c_Au)/s_A),\quad R=L_u/L_b .
$$

The following list gives all the terms for $x_0<a$. For $x_0>a$ the side is absent.

| Condition | Term |
| --- | --- |
| $-a<x_0<a$ | $h L_b\phi(hb)$ |
| $x_0<-a<d$ | $\cot B\,L_b f_B(-a)$ |
| $-a<d<a$ | $L_b f_B(d)[c_C(1+R^2)-R]/s_C$ |
| $x_0<a<d$ | $-\cot B\,L_b f_B(a)$ |
| $d<-a$ | $-\cot A\,L_u f_A(-a)$ |
| $d<a<r_j$ | $\cot A\,L_u f_A(a)$ |
| $r_j<a$ | $\cot(A+B/2)L_u\phi(u\cot(A+B/2))$ |

For the third row the arguments at $d$ are $(u-c_C b)/s_C$ and $(c_C u-b)/s_C$, so $f_A(d)=R f_B(d)$. The last row cancels after swapping $i,k$ and keeping $j$ as the singleton. This exchanges $A,C$ and replaces $A+B/2$ by its supplement, leaving $r_j$ unchanged. The row occurs on both sides of this pairing whenever $r_j<a$. Write $T_i^*$ for the sum of the first six rows over both orientations for the given $i$. Thus $\mathcal L F=2\sum_i T_i^*$.

## The bound for $a\ge a_0$

Put $s=\sin54^\circ$, $S=\sin66^\circ$, $c=\cos66^\circ$, $c'=\cos54^\circ$, $L=c/S$, $U_0=c'/s$, $h_-=\tan27^\circ$, $h_+=\tan33^\circ$. We claim that

$$
 2T_i^*\ge0.4\min(ab_i,0.1)-1.47\nu_i^2 . \tag{2}
$$

The [constant checks](../results/angle-window-checks.txt) use 160-bit balls. With $\lambda=2c/S^2$, concavity and the value at $0.1$ give $L(1-e^{-\lambda y})\ge0.4\min(y,0.1)$ for $y\ge0$. In row three the coefficient of $L_b f_B(d)$ is at least $-J_*$ with $J_*=(1/(4c)-c)/s<0.258$ by completing the square. It is nonnegative for $C\le60^\circ$. Also $f_B$ decreases to the right of $x_0$.

If the centre is outside, take the orientation $x_0<-a$. When $d>a$ the result is
$$
 2T_i^*=2L_b f_B(-a)\cot B(1-e^{-2abc_B/s_B^2}).
$$
Here $0<(-a+c_B b)/s_B<b$, so the first factor $2L_b f_B(-a)$ is at least one. For $d<-a$ the same bound applies with $u,A,f_A(a)$, since $a<nb<c_Au$. In either case (2) follows. If $|d|<a$, the second and third rows give $2T_i^*\ge L-J_*>0.04$.

If the centre is inside, set $D_b=2L_b\phi(hb)=e^{(1-h^2)b^2/2}\ge1$. With two interior switches $d$ the bound is $2T_i^*\ge 2(h_--J_*)D_b$. With one such switch it is at least $(2/\sqrt3-J_*-U_0)D_b$ for $C>60^\circ$ and $(2h_--U_0)D_b$ otherwise. Each lower bound exceeds $0.04$.

It remains to treat an interior centre with both sides truncated before their switches. Put
$$
 \Delta_B=\frac{hb(a-x_0)}{s_B}+\frac{(a-x_0)^2}{2s_B^2},
 \qquad
 \Delta_A=\frac{hb(a+x_0)}{s_A}+\frac{(a+x_0)^2}{2s_A^2}.
$$
Using $2h=(\cot A+\cot B)(1-\nu^2)$ gives
$$
 \begin{aligned}
 2T_i^*/D_b
 &=\cot A(1-e^{-\Delta_A})+\cot B(1-e^{-\Delta_B})
   -(\cot A+\cot B)\nu^2\\
 &\ge L(1-e^{-2hab/S})-\frac{2h\nu^2}{1-\nu^2}.
 \end{aligned}
$$
Here $\Delta_A+\Delta_B\ge2hab/S$. If $T_i^*\ge0$ this proves (2) since $D_b\ge1$, $2h_-/S>\lambda$ and $K=2h_+/(1-n^2)<1.47$. Otherwise let $X=Kn^2/L<1$. Then $1-e^{-2hab/S}<y=2h\nu^2/(L(1-\nu^2))\le X$. From $-\log(1-y)\le y/(1-X)$,
$$
 b<b_*=\frac{Sn^2}{a_0L(1-n^2)(1-X)}<0.53,\qquad
 D_bK\le K e^{(1-h_-^2)b_*^2/2}<1.47 .
$$
This proves (2) also for a negative contribution.

The deviations $q_i$ of the three gaps from $\pi/3$ sum to zero and have magnitude at most $\epsilon=\pi/30$. Their positive sum is at most $\epsilon$, as is the sum of their negative magnitudes. Thus $\sum q_i^2\le2\epsilon^2$ and
$$
 \sum_i \nu_i^2\le\frac{\sum_{j<k}(q_j-q_k)^2}{4\cos^2(33^\circ)}
 \le\frac{3\epsilon^2}{2\cos^2(33^\circ)}<0.024 .
$$
Convexity of $z_t$ gives $\sum_i\min(ab_i,0.1)\ge\min(3a_0 z_{2G(a_0)/3},0.1)>0.093$. Therefore $\mathcal L F>0.00192$. For $M=F+0.00095t_1t_2t_3/\alpha$ this gives $\mathcal L M>0$ because $\mathcal L(t_1t_2t_3)=-2\alpha$.

Continuity up to the boundary follows from continuous marginal p-values. On a boundary edge only two masses $s_1+s_2=\alpha$ remain. For the joint distribution function $J$ of the two p-values, $\alpha-F=J(s_1,\alpha)+J(\alpha,s_2)-J(\alpha,\alpha)\ge0$. Indeed the conditional chance of exceeding a given absolute threshold increases with the other absolute projection by differentiation of the Gaussian two-tail probability. Thus $J(s_1,\alpha)\ge s_1J(\alpha,\alpha)/\alpha$, and likewise for the second term. At a vertex $F=\alpha$.

If $M$ exceeded $\alpha$ in the interior, subtracting any sufficiently small linear function would still give an interior maximum. In two mass coordinates the locally Lipschitz gradient sends the exceptional set to a null set, by a countable compact cover. Choose the slope outside this image. The first-order condition then puts the maximum at a regular point, where all three second derivatives would be nonpositive. This contradicts $\mathcal L M>0$ and proves the first bound.

## The bound for $0<a\le a_0$

Let $p=H(a)$, $g_0=g(0)$, $\alpha_0=G(a_0)$, $w_0=0.086$ and $\tau=\alpha W$. Let $h$ now label an item of largest weight and write $\mathcal A$ for acceptance.

**Case $W\le w_0$.** Start with $|X_h|<a$, an event of probability $p$. Put $b=z_\tau$, $b_*=z_{w_0}$, $u_*=z_{\alpha_0(1-w_0)}$ and $M=(c'u_*+a_0)/s$. Given $|X_h|=x$, orient the two lighter projections as $d_jx+\sigma_j Y$ and $d_kx-\sigma_kY$, with $c\le d_j,d_k\le c'$, $\sigma_l=\sqrt{1-d_l^2}$ and signed standard normal $Y$. The signs of the residuals are opposite since the two acute gaps lie on opposite sides of the heavy line.

For $x<a$, rejection requires at least one light projection of magnitude at least $b$. Consequently $|Y|\ge(b-ca_0)/S$ since $(b-da_0)/\sqrt{1-d^2}$ is increasing for $d\ge c$ by $b_*c>a_0$. The ratio $G((b-ca_0)/S)/G(b)$ decreases for $b\ge b_*$ since $(b_*-ca_0)/S>b_*$ and $g/G$ is increasing. The last fact follows by writing its reciprocal as $\int_0^\infty e^{-xt-t^2/2}\,dt$. The ratio at $b_*$ is below $0.748$, so the loss from the starting event is less than $0.748p\tau$.

For each light item $j$ take
$$
 a<x<z_{\alpha-t_j}\le u_*,\qquad
 (d_jx-a)_+/\sigma_j<|Y|<(d_jx+a)/\sigma_j
$$
with the sign opposing $d_jx$. These events are disjoint by sign. Item $j$ has absolute projection below $a$, the heavy p-value exceeds $\alpha-t_j$ and the other light projection has magnitude bounded by $c'u_*+SM<b_*$. Hence acceptance holds. The $x$ interval has probability $t_j$, and the signed $Y$ interval has length at least $(1+c)a/S$ within $[-M,M]$. Using $p\le2a\phi(0)$, the gain is at least $p\tau(1+c)e^{-M^2/2}/(2S)>0.754p\tau$. This proves the required bound.

**Case $W\ge w_0$.** Split (1) at zero. Swap $j,k$ and $A,B$ on the negative half and take $0<x<a$ on both sides. For each of the six ordered triples,
$$
 T\ge \frac{b_i-c'x+\min\{t_k/g_0,(c'+c)x\}}S .
$$
This follows from $Q\ge(b_i+cx)/S$, $V>Q$ and $U\ge(b_i+t_k/g_0-c'x)/S$, since $G(b_i)-G(u)=t_k$.

Compare $H(T)$ with $H(b_i/S)$ and put $l=g_0(c'+c)x$, $r_k=\min(t_k/l,1)$. We have $\alpha_0 w_0>g_0(c'+c)a_0$, so $r_h=1$ and the other two shares sum to at least one. In the two terms with $k=h$, $w_i\le1/2$ and $b_i\le z_{\alpha_0/2}$. Each gain is at least $g_0\eta c x/S$, where $\eta=\exp(-(z_{\alpha_0/2}+ca_0)^2/(2S^2))$. For each other term the loss is at most $g_0 c'(1-r_k)x/S$, by concavity between $(b_i-c'x)/S$ and $(b_i+cx)/S$. Each light index occurs twice as $k$, so these losses total at most $2g_0c'x/S$.

Each gap occurs twice as $B$ in $E=x\cot(B/2)$. By convexity the sum of $\cot(B/2)$ over the three gaps is bounded by $D=\cot27^\circ+\sqrt3+\cot33^\circ$, the value at every vertex of the gap polygon. As $H(E)\le g_0 E$ and the mean under density proportional to $\phi$ on $[0,a]$ is at most $a/2$, (1) gives
$$
 \Pr(\mathcal A)/p\ge\sum_i H(b_i/S)-B_*a,\qquad
 B_*=\tfrac12g_0(D+(c'-c\eta)/S).
$$

The function $f(v)=H(H^{-1}(v)/S)$ extended continuously to $[0,1]$ is increasing and concave, since its derivative is $S^{-1}\exp(-(S^{-2}-1)H^{-1}(v)^2/2)$. The sum of $f(p+\alpha w_i)$ is therefore minimized at a vertex of the weight polygon, a permutation of $(1-w_0,w_0,0)$. Thus $\Pr(\mathcal A)/p-1$ is bounded below by
$$
 f(1-\alpha w_0)+f(1-\alpha(1-w_0))+f(p)-1-B_*a .
$$
This expression is concave in $a$ because each argument of $f$ is nondecreasing and affine in $p=H(a)$. It exceeds $0.001$ at both endpoints $0,a_0$ by the [interval checks](../results/angle-window-checks.txt). Only the continuous expression is evaluated at zero. This finishes the second bound.

## Why split the level interval?

[Note 552](552-sign-change.md) takes the two gaps at the heavy line equal to $60^\circ-\delta/2$ and the remaining gap equal to $60^\circ+\delta$ with $0<\delta\le6^\circ$. When $t_2=t_3=a\downarrow0$ and $t_1=G(a)-2a$, the sum $\mathcal L F$ tends to a strictly negative limit for each such $\delta$. This rules out extending the positive sign argument alone to every level. The direct acceptance estimate remains valid.
