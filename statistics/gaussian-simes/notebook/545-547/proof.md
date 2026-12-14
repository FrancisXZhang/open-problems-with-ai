# A strict Simes bound for three equiangular lines

[Chinese version / 中文证明](545-equiangular.md) · [Numerical examples / 算例](547-three-clusters.md)

Proof draft, 14 December 2026. Independent review is pending.

Let $X_i$ be the projections of a standard Gaussian vector onto unit directions at angles $0,\pi/3,2\pi/3$ in a common plane. Put $G=2\bar\Phi$, $g=2\phi$, $z_t=G^{-1}(t)$ and $a=z_\alpha$. For $t_i=\alpha w_i>0$ with $\sum_i w_i=1$ and $0<\alpha<1$, write $F$ for the probability that some nonempty $S$ satisfies $G(|X_i|)\le\sum_{k\in S} t_k$ for every $i\in S$. We claim
$$
 F\le \alpha-\sqrt3\,\alpha^2(1-e^{-4a^2/3})w_1w_2w_3 .
$$
This includes any positive integer number of copies of each direction, since a successful set can always be enlarged to include the rest of each group it meets.

### Six sectors

Keep $\alpha$ fixed. All three absolute projections exceeding $a$ accounts for a term independent of the mass allocation. On the remaining event let $i$ have the smallest and $j$ the largest absolute projection. Ties have probability zero. Given $|X_i|=x<a$, the other absolute values have the form $|\sigma W\pm x/2|$ with $\sigma=\sqrt3/2$ and $W$ an independent standard normal. The larger of these two labels is determined by the sign of $W$, independently of $|W|$. For $i$ to be smallest we need $\sigma|W|\ge3x/2$. The two larger values then equal $\sigma|W|\pm x/2$.

Set $u=z_{t_j}, b=z_{\alpha-t_i}$, so $u>b>a$. The one- and two-member prefixes of the decreasing absolute values give the following contribution for this ordered pair,
$$
 I=\int_0^a \phi(x)G\left(
 \frac{\max(3x/2,\min(u-x/2,b+x/2))}{\sigma}
 \right)dx.
$$
Here $2\phi(x)$ is multiplied by the label probability $1/2$. Summing over the six ordered pairs and adding the constant term gives $F$.

### Curvature in the mass triangle

Use $t_i,t_j$ as coordinates, with the third mass determined by their sum. Write $d=u-b$, $m=\min(a,d)$ and $h=\min(a,u/2)$. Up to $m$ the threshold in the numerator is $b+x/2$. If $d<a$ then $d<h$, and the next two pieces are $u-x/2$ up to $h$ and $3x/2$ thereafter. Endpoint terms cancel on differentiation. Since
$$
 \phi(x)g((z\pm x/2)/\sigma)/g(z)=\phi((x\pm z/2)/\sigma),
$$
the derivatives are
$$
 I_i=\Phi(b/(2\sigma))-\Phi((m+b/2)/\sigma),\qquad
 I_j=\left[\Phi((h-u/2)/\sigma)-\Phi((u/2-b)/\sigma)\right]_+ .
$$
These are continuous and locally Lipschitz throughout the open triangle. Off the curves $d=a$ and $u=2a$ write $L_z=1/g(z)$, $B_0=\phi(b/(2\sigma))$, $B_1=\phi((u/2-b)/\sigma)$ and $B_2=\phi((u-b/2)/\sigma)$.

If $d<a$, differentiation using $\partial_i b=L_b$, $\partial_j u=-L_u$ gives
$$
 2\sigma I_{ii}=L_b(B_0+B_2),\quad
 2\sigma I_{jj}\ge L_u B_1,\quad
 \sigma I_{ij}=L_b B_1=L_u B_2.
$$
Consequently
$$
 2\sigma(I_{ii}+I_{jj}-I_{ij})
 \ge L_b B_0+(L_u-L_b)^2 B_1/L_u.
$$
If $d>a$, only $I_{ii}$ remains and
$$
 2\sigma I_{ii}=L_b B_0(1-e^{-(a^2+ab)/(2\sigma^2)}).
$$
As $L_b B_0=e^{b^2/3}/2$ and $b>a$, both cases yield
$$
 I_{ii}+I_{jj}-I_{ij}>(1-e^{-4a^2/3})/(4\sigma).
$$

Let $\mathcal L$ sum the three second derivatives along $e_1-e_2,e_2-e_3,e_3-e_1$ without normalizing these directions. On each sector term this is twice the last left-hand side. Summing six terms, and using $\mathcal L(t_1t_2t_3)=-2\alpha$, gives
$$
 \mathcal L H>0,\qquad
 H=F+\frac{\sqrt3}{\alpha}(1-e^{-4a^2/3})t_1t_2t_3
$$
off the finitely many switching curves.

### Boundary and exceptional curves

The function $H$ is continuous on the closed triangle by continuity of the marginal p-values. On an edge let the remaining masses be $s,t$, $s+t=\alpha$, and let $J(v,w)$ denote the joint lower tail probability of their two p-values. Directly,
$$
 \alpha-F=J(s,\alpha)+J(\alpha,t)-J(\alpha,\alpha)\ge0 .
$$
Indeed the conditional probability that the second absolute projection exceeds $a$ is nondecreasing in the first absolute projection, by differentiating the two Gaussian tails. Thus $J(s,\alpha)\ge(s/\alpha)J(\alpha,\alpha)$ and likewise for the other term. At a vertex $F=\alpha$.

If $H>\alpha$ anywhere, subtracting any sufficiently small linear function of the two mass coordinates still gives an interior maximum. The gradient of $H$ is locally Lipschitz, so the image of the finitely many switching curves under the gradient has area zero. Choose a small slope outside that image. At the resulting maximum all three second derivatives are nonpositive, contradicting $\mathcal L H>0$. Therefore $H\le\alpha$, as claimed.
