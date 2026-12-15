# Four two-sided Gaussian Simes tests at levels through 5%

Technical appendix B · Francis Xiatian Zhang · 15 December 2026 · Independent review pending

[Article](../../../../preprints/001-gaussian-simes/low-dimensions/README.md) · [Checks](../../REPRODUCE.md) · [Source notes](1062-four-guide.md)

Section numbers match the original calculations. Equations are numbered locally within each section.

# 1046　The extra coordinates that actually move a threshold

[Calculation 1046](1046-four-boundary.md)

For $Z\sim N_4(0,R)$ write

$$
 G=2\bar\Phi,\quad g=2\phi,\quad\lambda=g/G,\quad z_q=G^{-1}(q),\quad
 p_i=G(|Z_i|),\qquad t=\alpha/4,\qquad 0<\alpha\le 1/20 .
$$

Let $F$ denote the rejection probability, $l_k=z_{kt}$, $z=l_4$ and $b=l_2$. Start with positive definite $R$. Neither of the two remaining coordinates needs to be independent of the selected pair or of the other remaining coordinate.

## 1　Decomposition by rank

Let $S_i$ be the share of the largest successful set from §3 of the article. For the directed edge $i,j$, choose signs with $R_{ij}=r\ge0$ and put $\sigma^2=1-r^2$. Compute counts from the two remaining labels by

$$
       Q(d)=d+\max\{|T|:\ p_v\le(d+|T|)t\ (v\in T)\},
           \qquad U=Q(1),\quad W=Q(2).
$$

where $T$ ranges over their subsets. We have $1\le U<W\le4$. With $i$ forced, the total is $W$ if $p_j\le Wt$, and $U$ otherwise.

Let $A_q(x)=\min(1,G(x)/(qt))$ and write $P_\pm$ for the remaining conditional law given $Z_i=x,Z_j=\pm l_k$. Define

$$
 J_k=(A_U(x)-A_k(x))\mathbf1_{\{W=k\}},\quad M_\pm=\mathbb E_\pm J_k,
 \qquad f_\pm=\phi((l_k\mp rx)/\sigma)/\sigma .
$$

Then the boundary identity is

$$
 \alpha-F=t\sum_{i\ne j}D_{ij},\qquad
 D_{ij}=\sum_{k=2}^4 r\int_{l_k}^\infty
            \big[(f_+-f_-)M_+ +f_-(M_+-M_-)\big]\,dx. \tag{1}
$$

Indeed the forced share is $\mathbf1_{\{p_i\le Qt\}}/Q$ at forced count $Q$. Given $Z_i=x$, the remaining normal density translates with velocity equal to the vector of correlations. Integrate $-A'_Q(x)$ against that density over the positive half-line to obtain $\mathbb E S_i/t$. Integration by parts in $x$ gives the endpoint value one and a density derivative. Replace it by the negative spatial derivative along the translation vector. Integrate along each coordinate, grouping jumps according to $W$. This gives (1), with the sign choice local to each edge. The first term is nonnegative.

## 2　Bounds using one additional label at a time

Call the other coordinates $Y_1,Y_2$. Put

$$
  B=\{W\ne2\},\quad B_k(v)=\{l_k\le |Y_v|<l_{k-1}\}\quad(k=3,4).
$$

At $k=2$ we have $M_\pm=(A_1-A_2)(1-P_\pm(B))$ and

$$
 B\ \subseteq\ \bigcup_v \{|Y_v|\ge l_4\}.
$$

so $M_+-M_-\ge-(A_1-A_2)\sum_v P_+(|Y_v|\ge l_4)$. For $k=3,4$ use

$$
 M_-\ \le\sum_{v=1}^2\left[
 \frac{A_{k-1}-A_k}{k-2}\,P_-(|Y_v|\ge l_k)
 +(A_1-A_{k-1})P_-(B_k(v))\right]. \tag{2}
$$

Indeed $W=3$ requires one p-value at most $3t$ and the other above $4t$, while $W=4$ requires both at most $4t$. Of the $k-2$ additional values at most $kt$, at least one must exceed $(k-1)t$ for $U<k-1$. Only this strip incurs the second cost. When $W\ne k$ the upper bound remains nonnegative.

## 3　Normalization

Let $p=G(x)/(kt)$, $a_i(p)=\min(1,kp/i)$. Then $A_i(x)=a_i(p)$, $a_k=p$, and $-dx=dp/(p\lambda(x))$. In units of $tb^2$, monotonicity of $\lambda$ and $x\ge l_k$ give

$$
  \frac{r f_-}{t b^2\lambda(x)}
        \le \frac{k r}{2\sigma b^2}e^{-l_k^2r/(1-r)}. \tag{3}
$$

For $k=2$ and $0<r\le1/2$ the paired-density estimate of [Note 962](../961-967/962-paired-density.md) gives

$$
   \frac{r(f_+-f_-)}{t b^2\lambda(x)}\ge2r^2
       \quad\text{for }p\ge p_0,\qquad
   p_0=\begin{cases}1/64&r\le1/4,\\1/8&r>1/4.\end{cases} \tag{4}
$$

For its extension to $1/64$ in the small-$r$ branch, $rx/b\le\sqrt{1+2\log(64)/2.23^2}/4<1/2$. This uses the two comparisons $w\le2$ or $w\ge2,\ q\le1/2$ in that note. A zero edge contributes zero.

# 1047　A joint translation estimate for weak dependence

[Calculation 1047](1047-four-small.md)

Suppose every absolute correlation is at most $h=1/10$. We prove

$$
              \alpha-F\ge0.04\,t^2 b^2\sum_{i\ne j}R_{ij}^2. \tag{1}
$$

The sum is directed. The least eigenvalue is at least $1-3h$. Write $a=1.95,b_0=2.23$. Thus $z>a,b>b_0$ and $b-z\le\log 2/\lambda(a)<0.305$.

## 1　Positive contribution

On the sign-adjusted edge write $s,q$ for the two columns of correlations of the other variables with $i,j$, and $V$ for their correlation matrix. Set

$$
     C=\frac{s-rq}{1-r^2},\qquad E=\frac{q-rs}{1-r^2},\qquad
     L=V-Cs^\top-Eq^\top .
$$

Given $Z_i=x,Z_j=\pm l_k$, the remaining vector has law $N(Cx\pm E l_k,L)$. Its diagonal variances are at most one and

$$
        L\succeq dI,\qquad d=1-h-\frac{4h^2}{1-h}.
$$

since $V\succeq(1-h)I$ and the subtracted matrix has norm at most $(\|s\|^2+\|q\|^2)/(1-r)$. For $k=2,p\ge1/64$ integration of $\lambda(x)\ge x$ gives

$$
 x-b\le\sqrt{b_0^2+2\log64}-b_0<1.45 .
$$

Since $C+E=(s+q)/(1+r)$ and $|C_v|\le h/(1-r)<0.112$, each positive-endpoint mean has magnitude at most $(z+0.305)/5+0.112\cdot1.45$. Write

$$
     \gamma=a-(a+0.305)/5-0.112\cdot1.45>0,
$$

The near and far tails then give $P_+(W=2)\ge1-2(\bar\Phi(\gamma)+\bar\Phi(a))$. Retain only this region in the first term of 1046 (1). From 1046 (4) and

$$
        2\int_{1/64}^1(a_1(p)-p)\,dp/p=2\log2-1/32>1.355 ,
$$

we obtain more than $1.03tb^2r^2$ if $r>0$.

## 2　Even translations

For an even measurable $H$ with $0\le H\le1$, let $f(v)=\mathbb E H(N+v)$ where $N$ is standard normal. For each unit vector $u$,

$$
     |\partial_{uu} f(v)|=\left|\mathbb E H(N+v)((u^\top N)^2-1)\right|
                 \le 2\phi(1).
$$

The positive and negative parts of the centered square each integrate to $2\phi(1)$. The density derivatives are integrable. The symmetric Hessian has operator norm at most $2\phi(1)$. Integrating the mixed difference in two directions and using evenness gives

$$
 |f(v+w)-f(v-w)|
 =\tfrac12|f(v+w)-f(-v+w)-f(v-w)+f(-v-w)|
 \le4\phi(1)\|v\|\|w\|.
$$

Divide $J_k$ by $A_1-A_k$ when nonzero. Absorb $L^{1/2}$ into $H$ and use $v=L^{-1/2}Cx,w=L^{-1/2}El_k$. This gives

$$
 |M_+-M_-|\le(A_1-A_k)\cdot0.968\,x l_k\,
        \frac{\|s\|^2+\|q\|^2}{2(1-r)^2d}.
$$

Here $4\phi(1)<0.968$ and $\|C\|\|E\|\le(\|s\|^2+\|q\|^2)/(2(1-r)^2)$. A single translation would lose a small-correlation factor.

## 3　Summation

For $c_k=1+\max(0,1-(5/3)\log(k/2))/b_0^2$,

$$
        l_k\lambda(l_k)/b^2\le c_k .
$$

Integration by parts gives $\lambda(l)\le l+1/l$. On $l\ge a$ use $\lambda(l)/l\le6/5$ from Note 962, giving $b^2-l_k^2\ge(5/3)\log(k/2)$. Use $x/\lambda(x)\le1$, $f_-\le\phi(l_k)e^{-l_k^2r/(1-r)}/\sigma$ and $\int_0^1(a_1-p)\,dp/p=\log k$. The normalized absolute cost of the second term of 1046 (1) is at most

$$
 \frac{\|s\|^2+\|q\|^2}{4}
 \frac{0.968\, h e^{-a^2 h/(1-h)}}{\sqrt{1-h^2}(1-h)^2 d}
               \sum_{k=2}^4 k c_k\log k
       \ \le\ 0.99\frac{\|s\|^2+\|q\|^2}{4}.
$$

Indeed $r e^{-a^2r/(1-r)}$ increases up to $h$ because $a^2 h<(1-h)^2$. Each undirected edge occurs in four other edge neighborhoods. Summing the first factor over directed edges gives $\sum_{i\ne j}R_{ij}^2$. Subtracting the costs and restoring $t^2b^2$ proves (1). [Constants](../checks/check_four_triangles.py).

# 1048　Allocating costs to triangles

[Calculation 1048](1048-four-triangles.md)

For $h=\max|R_{ij}|\le1/2$ over distinct indices the target is

$$
 \alpha-\Pr(\exists k:\ p_{(k)}\le kt)
 \ \ge\ t^2 b^2
 \begin{cases}
 0.04\sum_{i\ne j}R_{ij}^2& h\le1/10,\\
 0.0004 & 1/10<h\le1/2 .
 \end{cases} \tag{1}
$$

The first row follows from Note 1047. Work initially with positive definite matrices and write $a=1.95,b_0=2.23$.

## 1　One additional coordinate

For an oriented edge and a third label $v$, write $r=R_{ij}\ge0,s=R_{iv},q=R_{jv},u^2=(s^2+q^2)/2$. Given $Z_i=x,Z_j=\epsilon l_k$, the conditional mean and variance of $Z_v$ satisfy

$$
 \begin{aligned}
 |\mu|&\le u\sqrt{\left(\frac{2l_k+\delta}{1+\epsilon r}\right)^2+
                  \left(\frac{\delta}{1-\epsilon r}\right)^2},\quad \delta=x-l_k,\\
        1-\frac{2u^2}{1-r}&\le\tau^2\le1 .
 \end{aligned} \tag{2}
$$

Write the mean as $(s+\epsilon q)(2l_k+\delta)/(2+2\epsilon r)+(s-\epsilon q)\delta/(2-2\epsilon r)$ and apply Cauchy–Schwarz. Use the lower eigenvalue of the conditioning matrix for the variance.

Keep the positive term at $k=2$ and apply Note 1046 §2 to the losses. Split the constant one equally between the two possible labels $v$. Apply the density lower bound to the actual nonnegative probability **before** distributing the bound. One of the resulting summands may be negative. Define

$$
 T_2=P_+(|Z_v|\ge l_4),\quad
 T_k=P_-(|Z_v|\ge l_k),\quad H_k=P_-(l_k\le|Z_v|<l_{k-1})\quad(k=3,4).
$$

Here $T_2$ uses the $k=2$ conditional law. Assign to one label

$$
 \begin{aligned}
 B(r;s,q)={}&r^2\int_{p_0}^1(1-2T_2)(a_1-p)\frac{dp}p\\
  &-\frac{r}{2\sigma b_0^2}
          \sum_{k=2}^4 k e^{-l_k^2r/(1-r)}\int_0^1 C_k\,\frac{dp}p,\\
 C_2={}&T_2(a_1-p),\\
 C_k={}&T_k(a_{k-1}-p)/(k-2)+H_k(a_1-a_{k-1})\quad(k=3,4).
 \end{aligned} \tag{3}
$$

Use $a_i=\min(1,kp/i)$ at each rank. Set $p_0=1/64$ for $r<1/5$ and $1/8$ otherwise. Both choices satisfy 1046 (4) and both labels use the same cutoff. Thus $D_{ij}/(tb^2)\ge\sum_v B(r;s,q)$.

## 2　Interval enclosures

The [120-bit check](../checks/check_four_triangles.py) uses boxes of side $1/n$ with $10\mid n$. Use $r_-,r_+$ for the edge bounds, and round $u$ at the other upper endpoints upward to a multiple of $1/n$. Initially exclude grid boundaries so that $p_0$ agrees across refinements.

Use $d_2=2.23,d_3=2.06,d_4=1.95$, all lower bounds on $l_k$. On each probability interval use $\delta\le D=\sqrt{d_k^2-2\log p_-}-d_k$. For $k=2$ take $(T,U_*)=(a,a+\log(2)/2.3)$ and $(v,w)=(1+r_-,1-r_+)$. Otherwise take $(T,U_*)=(d_k,d_k)$ and $(v,w)=(1-r_+,1+r_-)$.

For $2u_+\le v$ and $p_->0$, the near threshold minus the absolute mean is at least

$$
    e=T-u_+\sqrt{((2U_*+D)/v)^2+(D/w)^2}.
$$

For $k=2$ use $l_2\le z+\log(2)/2.3$, then lower $z$ to $a$. At the other ranks lower $l_k$ to $d_k$. The subtracted square-root term grows at rate at most $2u_+/v\le1$. When the conditions fail use $e=-1$ only to select the trivial bound or take the positive part.

For $e>0$ use $T_k\le\min(1,\bar\Phi(e)+\bar\Phi(T))$, otherwise one. For $\tau_0^2=1-2u_+^2/(1-r_+)>0$ also use

$$
 H_k\le\frac{\log(k/(k-1))}{2.3\,\tau_0}
             [\phi(\max(e,0))+\phi(T)] .
$$

This bounds strip width times density using $\lambda(a)>2.3$ and $\tau_0\le\tau\le1$. Always $H_k\le T_k$.

Split each dyadic interval in $[2^{-14},1]$ into two or three parts, and include $[0,2^{-14}]$. Holding the probability bounds fixed, integrate $a_i(p)/p$ from zero to $x$ exactly as $\min(kx/i,1)+\max(0,\log(kx/i))$, with value zero at zero. The first-line positive and negative parts of (3) use $r_-^2,r_+^2$ respectively. Use $r_+$ in the loss numerator and in $\sigma$, and $d_k,r_-$ in the exponential.

## 3　Summation and closure

Sort the three absolute correlations. Start with spacing $1/10$, bisect each axis on failure and retain ordered boxes. Each of the two partitions gives lower bounds $-0.0014$ below maximum $0.1$ and $0.0015$ above $0.1$ through $0.5$, for the sum over one direction per edge. The finest spacing is $1/320$. Volumes counting permutations are $1/1000$ and $31/250$. The $5^4$ first-crossing patterns are also checked.

At least two of four triangles contain a maximal edge. Counting both orientations gives $2(2\cdot0.0015-2\cdot0.0014)=0.0004$. Approach singular and grid-boundary matrices by first mixing slightly with the identity, then perturbing off-diagonal entries. Marginal continuity preserves the bounds. The calculation certifies sufficient inequalities on three parameters.

# 1049　Gaussian perimeter and joint selection

[Calculation 1049](1049-member-perimeter.md)

Allow any $m\ge2$ and $0<\alpha<1$. Assume positive definiteness. Use $t=\alpha/m,l_k=G^{-1}(kt)$, $A_k$ and $S_i$ as before, and $D_i=1-\mathbb E S_i/t$. Thus $\alpha-F=t\sum_i D_i$.

## 1　Sets in the residual space

Fix $i$, adjust signs to make $r_j=R_{ij}\ge0$, and write $\sigma_j=\sqrt{1-r_j^2},v_j=r_j/\sigma_j$. Given $Z_i=x\ge0$ represent the other coordinates as

$$
       Y_j=r_j x+\sigma_j \langle u_j,N\rangle ,
$$

Here $N$ is standard normal in $m-1$ dimensions and the unit vectors $u_j$ are linearly independent. Force $i$. Let $E_j(x)$ denote selection of $j$ with $Y_j>0$, a finite union of polyhedra up to faces. Pairwise success and the global threshold give

$$
       \{Y_j\ge l_2\}\subseteq E_j(x)\subseteq\{Y_j\ge l_m\}.
$$

Write $\mathcal P$ for the Gaussian density integrated over the external faces. Then

$$
 \mathcal P(E_j(x))\ \ge\
 H_j(x):=\min\left\{\phi\left(\frac{l_2-r_jx}{\sigma_j}\right),
                    \phi\left(\frac{l_m-r_jx}{\sigma_j}\right)\right\}. \tag{1}
$$

Indeed the two half-spaces bound the mass, $I(q)=\phi(\Phi^{-1}(q))$ is concave, and perimeter is at least $I$ of the mass.

## 2　The perimeter inequality

Let $\gamma$ be standard Gaussian measure, $P_s f(y)=\mathbb E f(e^{-s}y+\sqrt{1-e^{-2s}}N)$ and $f=\mathbf1_E$. Put $f_\epsilon=\epsilon+(1-2\epsilon)f$ with $0<\epsilon<1/2$, $u=P_s f_\epsilon$, $s>0$. For $0\le h\le1$ and unit $v$, $\mathbb E[h(N)\langle v,N\rangle]\le I(\mathbb E h)$. Compare with the upper half-space of the same mass after subtracting its threshold from the projection. Differentiating the translated density gives

$$
    |\nabla u|\le\frac{e^{-s}}{\sqrt{1-e^{-2s}}}I(u).
$$

Alternatively integrate its flux over the faces. Taking absolute values and averaging over $y$ restores standard Gaussian density on each face with factor $e^{-s}(1-2\epsilon)$. Thus

$$
     \int|\nabla u|\,d\gamma\le e^{-s}\mathcal P(E).
$$

Truncation introduces vanishing Gaussian boundary integrals. The kernel gives $\partial_s u=\Delta u-y\cdot\nabla u$. Since $I''=-1/I$, Gaussian integration by parts yields

$$
 \frac{d}{ds}\int I(u)\,d\gamma
      =\int\frac{|\nabla u|^2}{I(u)}\,d\gamma
      \le\frac{e^{-2s}}{\sqrt{1-e^{-2s}}}\mathcal P(E).
$$

On compact positive time intervals spatial derivatives are bounded and $u$ stays away from zero and one. The scalar coefficient integrates to one from zero to infinity. Bounded convergence at the two ends gives $\int I(f_\epsilon)d\gamma$ and $I(\int f_\epsilon d\gamma)$. Send $\epsilon$ to zero to get the claimed inequality.

## 3　Accounting for faces

Cross an effective face $Y_j=\pm l_k$ toward larger absolute value. With $W=k$, the selected count grows from $U$ to $k$ and retains every old member. At most $k-U$ positive selection events gain a boundary, or $k-U-1$ on the negative face since $j$ enters with negative sign. These exhaust the faces since $l_m>0$. Define

$$
  J(x)=\min_{2\le k\le m}(A_{k-1}(x)-A_k(x)).
$$

Assign $cJ(x)$ per unit of perimeter for $0\le c\le\min_{j\ne i}v_j$. The boundary formula gives each effective face its Gaussian area times

$$
          \pm v_j(A_U(x)-A_k(x))
$$

before integrating over $x$. Changing to the unit normal accounts for $1/\sigma_j$, and the whole plane has area $\phi((l_k\mp r_j x)/\sigma_j)$. Positive faces suffice since $A_U-A_k\ge(k-U)J$. For negative faces subtract both the loss and the allocation, use $U\ge1$ and extend to the entire plane. Hence

$$
 \boxed{\begin{aligned}
 D_i\ge\sum_{j\ne i}\int_0^\infty\bigg[
    c J(x)H_j(x)-
    \sum_{k=2}^m \phi\left(\frac{l_k+r_jx}{\sigma_j}\right)
    \Big(v_j(A_1(x)-A_k(x))+c(k-2)J(x)\Big)
                           \bigg]\,dx .
 \end{aligned}} \tag{2}
$$

All integrals converge since the differences and $J$ are bounded at infinity by $G(x)/t$. The bound only uses row $i$. If it contains a zero correlation the common choice must be $c=0$.

# 1050　Four tests with every absolute correlation at least 0.325

[Calculation 1050](1050-four-strong.md)

For positive semidefinite $R$ in this region and $0<\alpha\le1/20$,

$$
  \boxed{\quad \Pr(\exists k:\ p_{(k)}\le k\alpha/4)\le\alpha.\quad} \tag{1}
$$

Equality requires four identical p-values. Start with positive definite $R$, $t=\alpha/4,z=l_4,b=l_2$, and

$$
 d_2=b_0=2.23,\quad d_3=2.06,\quad d_4=a=1.95,\qquad c=0.34 .
$$

Then $l_k\ge d_k$, $b-z\le\log(2)/\lambda(a)<0.305$ and $c<r/\sqrt{1-r^2}$ throughout the indicated range below one. Use this $c$ in 1049 (2).

## 1　Tail spacings

For $l\ge d>0,G(l+\delta)=pG(l)$ with $0<p\le1$,

$$
   \delta\le D_d(p)=\sqrt{d^2+2\log(1/p)}-d,\qquad
   l\delta\ge M_d(p)=d\left(\sqrt{\lambda(d)^2+2\log(1/p)}-\lambda(d)\right).
$$

Use $\lambda(x)\ge x$ for the first inequality. For the second, positivity of the conditional tail variance $1+x\lambda(x)-\lambda(x)^2$ gives $\lambda'<1$. Integrating $\lambda(d+s)\le\lambda(d)+s$ proves the claim at $l=d$. At fixed $p$ use monotonicity of $x/\lambda(x)$ from §9 of the article.

$$
 \frac{d}{dl}(l\delta)=\delta+l\left(\frac{\lambda(l)}{\lambda(l+\delta)}-1\right)
          \ge\delta-l\delta/(l+\delta)\ge0.
$$

## 2　Two integrals on one edge

Write $\sigma=\sqrt{1-r^2},v=r/\sigma$. For the positive term take $p=G(x)/(2t)$ on $x\ge b$. Then

$$
 J=\min(p/6,1-p),\qquad -dx=dp/(p\lambda(x)).
$$

Below $b$, $J=0$. Set $D=D_{b_0}(p),M=M_{b_0}(p)$. The positive term divided by $t$ has lower bound

$$
  P(r)=c\int_0^1 \min(1/6,1/p-1)
                  \frac{\exp(\min(A,B))}{1+D/\lambda(b_0)}\,dp, \tag{2}
$$

$$
 A=\frac{r}{1+r}(b_0^2+M)-\frac{r^2 D^2}{2\sigma^2},\qquad
 B=\frac{b_0^2}2-\frac{[rD+0.305-(1-r)b_0]_+^2}{2\sigma^2}.
$$

Here $t=\phi(b)/\lambda(b)$ and $\lambda(x)\le\lambda(b)+D$. If the larger distance in 1049 (1) is $b-rx$, expand $b^2/2-(b-rx)^2/(2\sigma^2)$ to get $A$. Otherwise use $rx-z\le rD+0.305-(1-r)b_0$ to get $B$.

In each negative term put $p=G(x)/(kt)$ on $x\ge l_k$. The loss divided by $t$ is at most

$$
 \begin{aligned}
 N(r)=\sum_{k=2}^4\frac k2\int_0^1&
 \exp\left[-\frac r{1-r}\big(d_k^2+M_{d_k}(p)\big)\right]\\
 &\ \cdot\left[
 v(\min(1/p,k)-1)+
 c(k-2)\max(0,\min(1/p-k/2,k/12))
 \right]\,dp .
 \end{aligned} \tag{3}
$$

since $\phi(l_k)=kt\lambda(l_k)/2$, $\lambda(l_k)\le\lambda(x)$ and

$$
 \frac{(l_k+rx)^2}{2\sigma^2}-\frac{l_k^2}2
 =\frac r{1-r}(l_k^2+l_k(x-l_k))+\frac{r^2(x-l_k)^2}{2\sigma^2}.
$$

The last bracket term uses $J=\max(0,\min(1-kp/2,kp/12))$.

## 3　Certification and limits

For $13/40\le r\le0.85$ the [program](../checks/check_four_surface.py) bisects $r$ and partitions $p$ uniformly. In (2) take $M$ and the weight at the right end and $D$ at the left, omitting the initial positive cell. Use the lower $r$ in the first part of $A$, the upper in the deductions of $A,B$. In (3) use lower $r$ and upper $p$ in the exponent, upper $r$ in $v$, and lower $p$ in the remaining factors with limits at zero. Both 256 and 321 cells at 120 bits give $P-N>0.003$.

For $0.85\le r<1$ retain $0.6\le p\le0.8$ in (2). Then $D<0.23,D/\lambda(b_0)<0.1$, and both exponents exceed $-0.15/\sigma^2$. Drop $M$ in (3). With $v,c\le1/\sigma$ the bracket integrates to at most $(\log k+(k-2)\log(7/6))/\sigma$. Since $d_k^2r(1+r)>5$,

$$
 P>0.01e^{-0.15/\sigma^2},\qquad N<\frac7{\sigma}e^{-5/\sigma^2}.
$$

The first exceeds the second by $-\log\sigma\le1/(2\sigma^2)$ and $\exp(4.35/(1-0.85^2))>700$.

For singular matrices mix with a small fraction of the identity. The strict choice of $c$ persists even at $13/40$. Each original edge below one has positive limiting net bound by continuity on a compact neighborhood. An initially perfect edge has nonnegative limiting contribution. Marginal continuity gives strictness unless all four values coincide.

# 1051　Paying for all six losses from the two directions of a largest edge

[Calculation 1051](1051-maximum-edge.md)

Use 1046 for $0<\alpha\le1/20$, $t=\alpha/4$, $z=l_4$, $b=l_2$ and rejection probability $F$. Start with a positive definite matrix. Let $h=|R_{ij}|$ dominate the four edges incident to $i$ or $j$. Ties are allowed and the opposite edge may be larger. Suppose

$$
  0.5\le h\le0.95,\qquad
  \min(|R_{iv}|,|R_{jv}|)\le0.6\quad(v\notin\{i,j\}).
$$

We obtain $\alpha-F\ge0.03t^2$.

## 1　Losses

In the unsimplified version of 1046 (1) count $r f_+M_+$ and $-r f_-M_-$ at $W=k$. Work in units of $t^2$, averaging the two orientations before multiplying by two. Using $M_-\le A_1-A_k$ and 1050 (3) with $c=0$, each edge costs at most

$$
 L(r)=\frac{r}{\sqrt{1-r^2}}\sum_{k=2}^4\frac k2\int_0^1
   e^{-\frac r{1-r}(d_k^2+M_{d_k}(p))}
            (\min(1/p,k)-1)\,dp . \tag{1}
$$

per direction for $0\le r<1$. Use $d_2=b_0=2.23$, $d_3=2.06$, $d_4=a=1.95$. The [check](../checks/check_four_maximum.py) gives $L(r)<0.32$ everywhere and $L(r)<0.025$ for $r\ge0.5$. Use these two bounds on the opposite edge and the chosen edge respectively. Keep the finer table on the four incident edges.

## 2　Gain from two directions

Keep only the positive contribution of the chosen edge for $W=2$. Orient signs to make its correlation $h$. Given $Z_i=x\ge b,Z_j=b$, failure of $W=2$ implies at least one remaining p-value is at most $3t$ or both are at most $4t$. Hence

$$
 \mathbf1_{\{W\ne2\}}\le\frac12\sum_{v\notin\{i,j\}}
       (\mathbf1_{\{|Z_v|\ge l_3\}}+\mathbf1_{\{|Z_v|\ge l_4\}}).
$$

Use the same $x$ for the reverse direction. For each remaining index $v$, let $T_v$ average its four conditional crossing probabilities over the two directions and the two thresholds. The average success probability is at least $1-\sum_v T_v$.

Writing $p=G(x)/(2t)$ gives the average gain

$$
 \int_0^1 \frac{h\,\phi((b-hx)/\sqrt{1-h^2})}{t\lambda(x)\sqrt{1-h^2}}
     \min(1,1/p-1)\,P_{\rm av}(W=2)\,dp .
$$

With $D=D_{b_0}(p), M=M_{b_0}(p)$ as in 1050, the coefficient of the probability is bounded below by

$$
 B_h(p)=\frac{h\,\min(1,1/p-1)}{\sqrt{1-h^2}(1+D/\lambda(b_0))}
   \exp\left(\frac{h(b_0^2+M)}{1+h}-\frac{h^2D^2}{2(1-h^2)}\right). \tag{2}
$$

Choose one weight $0\le B(p)\le B_h(p)$, possibly supported on a subinterval, while the probability is still nonnegative. Then substitute its lower bound and split the sum. This gives

$$
          \sum_{v\notin\{i,j\}}\int_0^1 B(p)(1/2-T_v)\,dp . \tag{3}
$$

The individual brackets can be negative, so lowering their coefficients separately after the split would be unjustified.

## 3　Conditional law of one more variable

For each $v$, order the endpoints by decreasing absolute correlation with $v$ and change signs to write

$$
 s=R_{iv}\in[0,h],\qquad q=R_{jv},\quad |q|\le\min(s,0.6),\quad R_{ij}=h .
$$

The average is invariant under this exchange. Put

$$
  \gamma=\frac{s+q}{1+h},\quad \nu=\frac{s-q}{1-h},\quad
  C=\frac{\gamma+\nu}2,\quad E=\frac{\gamma-\nu}2,\quad
  \tau^2=1-\frac{(s+q)^2}{2(1+h)}-\frac{(s-q)^2}{2(1-h)} .
$$

The two laws are normal with variance $\tau^2$ and means $\gamma b+C(x-b)$ and $\gamma b+E(x-b)$, where $0\le\gamma\le2h/(1+h)<1$.

For $k=3,4$ use $d=d_k$ and $\delta_k=0.17,0.305$ respectively. The bound $b-l_k\le\delta_k$ follows from $\log(k/2)/\lambda(d_k)$. For $m=C,E$ set

$$
   u_m(l)=\max\{\gamma(l+\delta_k)+[m]_+D,\ [-m]_+D-\gamma l\}.
$$

As $0\le x-b\le D$, this bounds the absolute mean at $l=l_k$. The folded normal upper tail increases with the absolute mean, and $l\pm u_m(l)$ are nondecreasing because the two slopes in $u_m$ are $\pm\gamma$. Thus the crossing probability is at most

$$
        \bar\Phi((d-u_m(d))/\tau)+\bar\Phi((d+u_m(d))/\tau). \tag{4}
$$

No uniform positive lower bound on the conditional variance is needed.

Using the same weight throughout a short interval of $h$, the check detailed in 1053 gives, for each $v$,

$$
          \int_0^1 B(p)(1/2-T_v)\,dp-L(s)-L(|q|)>0.18 .
$$

Subtracting the other two losses leaves more than $2\cdot0.18-0.32-0.025=0.015$. Multiply by $2t^2$.

# 1052　A strong triangle with an unrestricted fourth variable

[Calculation 1052](1052-four-core.md)

Use 1046 with $0<\alpha\le1/20$, $t=\alpha/4$. Suppose three absolute correlations on a triangle all lie in $[0.6,0.9]$. We show $\alpha-F\ge0.033t^2$, starting with a positive definite matrix.

## 1　Allocate perimeter to two labels

Fix a row $i$ on the triangle and choose signs as in 1049. For each of the other two internal labels use the positive selection event $E_j(x)$ in that note. Allocate $cJ(x)$ per unit of Gaussian perimeter with $c=3/4$. Allocate nothing to the fourth label. Write

$$
   b=l_2,\quad z=l_4,\quad b_0=2.23,\quad a=1.95,
   \qquad V=\exp\left(\tfrac38(b^2-b_0^2)\right)\ge1 .
$$

Work in units of $t^2$. For an internal label, $v_j=r/\sqrt{1-r^2}\ge c$, so its positive faces cover the allocation. On negative faces charge both the loss and the allocation using 1050 (3). The charge on each directed internal edge is bounded by

$$
   \sum_{k=2}^4\frac{k c}2
       \left(\log k+(k-2)\log(7/6)\right)
                           e^{-1.5d_k^2}<0.012 . \tag{1}
$$

Here we dropped $M_{d_k}$ and used the decrease of $v_j\exp(-d_k^2r/(1-r))$ for $r\ge0.6$, which follows from $d_k^2r(1+r)>1$.

By 1049 (1) and 1050 (2) the total allocation per internal label divided by $t$ is at least $1.01cV$. Indeed the exponents $A,B$ in the latter formula can be improved by $\frac{r}{1+r}(b^2-b_0^2)$ and $\frac12(b^2-b_0^2)$ respectively, each at least $\log V$. The [check](../checks/check_four_core.py) bounds $P(r)/c$ below by $1.01$ for $0.6\le r\le0.9$.

## 2　Extra cost of the fourth label

Let $w$ be its absolute correlation with $i$, and $v=w/\sqrt{1-w^2}$. Its ordinary negative loss is $L(w)<0.32$ by 1051. Its positive faces may leave some allocation unpaid, and its negative faces may also incur allocation costs.

For $x\ge b$ write $p=G(x)/(2t)$, so $J=\min(p/6,1-p)$, $A_1=\min(1,2p)$ and $A_k=2p/k$ for $k\ge2$. Below $b$ there is no extra cost. When the fourth label switches at $Y_{j_*}=\pm l_k$ and the count rises from $U$ to $k$, let $n$ count newly selected positive internal labels. Then $n\le k-U-1$. For $k=2$ or $n=0$ there is no extra cost. Otherwise

$$
     A_U-A_k\ \ge\ n\,b_k J,\qquad
 \begin{array}{c|cc}
          &b_3&b_4\\ \hline
 0<p\le2/3&5&3\\
 2/3<p\le1&3&2
 \end{array} \tag{2}
$$

For $k=3$ only $U=n=1$ matters. For $k=4$ check $(A_1-A_4)/2$ and $A_2-A_4$, using $A_1/p\ge3/2$ on the first piece and $A_1-A_2\ge J$, $A_2-A_3\ge2J$, $A_3-A_4\ge J$ on the second. The extra coefficients on positive and negative faces are bounded by $nJ[c-b_k v]_+$ and $nJc$ respectively.

### Count across both signs

For $k=3$ each sign admits at most one new internal label. For $k=4$ the **sum of the conditional expected counts across the two signs is at most two**. A new label must have $z\le Y_{v_*}<b$, since reaching $b$ would already select it with $i$. Given $Z_i=x,Y_{j_*}=\pm z$ the two means are $\mu\pm ez$ and their common variance is

$$
          \tau^2=1-r^2-e^2(1-w^2)
$$

Here $e$ is the regression coefficient of the fourth variable and $r$ is the internal absolute correlation with $i$. If $2|e|z\ge b-z$, coupling by the same noise makes the two interval events disjoint. Otherwise

$$
 \tau^2\ge1-0.9^2-(0.305/(2a))^2>0.42^2 .
$$

The two probabilities sum to at most $2\cdot0.305/(0.42\sqrt{2\pi})<1$. Each of the two labels therefore contributes at most one before weighting by face area.

## 3　Areas of the faces

Let $\theta=\min(w/(1+w),3/11)$. The positive extra cost vanishes for $w\ge3/8$, explaining the truncation. Where the positive bound is needed, $x\ge b\ge l_k$ gives

$$
 \begin{aligned}
 \frac{\phi((l_k-wx)/\sqrt{1-w^2})}{t\lambda(x)}
  &\le\frac k2 e^{\theta l_kx}
  \le\frac k2 V e^{\theta b_0^2}p^{-\theta}.
 \end{aligned} \tag{3}
$$

Use $l_k^2/2-(l_k-wx)^2/(2(1-w^2))=\theta l_kx-w^2(x-l_k)^2/(2(1-w^2))$ and $\phi(l_k)=kt\lambda(l_k)/2$, then $b(x-b)\le\log(1/p)$ and $\theta\le3/8$. For the negative face,

$$
        \frac{\phi((l_k+wx)/\sqrt{1-w^2})}{t\lambda(x)}
         \le\frac k2 e^{-a^2 w/(1-w)}
         \le\frac k2 Vp^{-\theta} e^{-a^2 w/(1-w)} .
$$

Let $n_-=c e^{-a^2 w/(1-w)}$ and in each row put $n_k=[c-b_kv]_+ e^{\theta b_0^2}$. By the count across signs the combined extra cost for ranks three and four divided by $V$ is at most

$$
           \sum_{\text{two parts}} I\left[
                  \tfrac32(n_3+n_-)+4\max(n_4,n_-)\right],
     \quad
 I=\begin{cases}
  (3/2)^\theta/(9(1-\theta))&\text{first part},\\
  (3/2)^\theta(\log(7/6)-1/9)&\text{second part}.
 \end{cases} \tag{4}
$$

Here $I$ bounds $\int Jp^{-\theta}dp/p$. Integrate directly on the first piece and bound $p^{-\theta}$ by its left endpoint value on the second, using $\int_0^1 Jdp/p=\log(7/6)$. At rank four use twice the larger area bound. This does not require equal conditional probabilities for the two signs.

Interval arithmetic bounds (4) above by $0.84$. Each internal row can also cover the reverse loss $L(w)$, leaving at least

$$
       (2\cdot1.01\cdot0.75-0.84)V-2\cdot0.012-2\cdot0.32
             \ge0.011 .
$$

Indeed, for each row and $x$, subtract both internal perimeter allocations from the signed face contributions, bound the remainder face by face and add back the allocations from §1. The fourth row incurs only its ordinary losses. Summing the three internal rows gives $0.033$ in units of $t^2$.

The product of the three internal correlations cannot be negative since then the determinant would be at most $1-3\cdot0.6^2-2\cdot0.6^3<0$. Choose signs to make them positive and approximate a singular matrix by mixing with a correlation matrix having internal correlations $0.75$ and independent fourth coordinate. Marginal continuity gives the same bound in the limit.

# 1053　Interval checks for the largest edge and the strong triangle

[Calculation 1053](1053-four-audit.md)

The calculations in 1051 and 1052 use Python integers and Arb via python-flint 0.9.0 with assertions enabled.

## 1　Losses and normal tails

The [largest-edge program](../checks/check_four_maximum.py) uses the constants and integration grid of the [perimeter program](../checks/check_four_surface.py). For 1051 (1) split each correlation bin of width $1/200$ into four and take an upper sum with 160 equal $p$ cells. Use lower $r$ in the exponent, right $p$ in $M$, upper $r$ in $r/\sqrt{1-r^2}$ and left $p$ in $\min(1/p,k)-1$. For $r\ge0.85$ use $7e^{-5/\sigma^2}/\sigma<10^{-6}$ from 1050. Rounded upper bounds on the maximum are $0.315048$ overall and $0.019625$ for $r\ge0.5$.

At scale $S=10^6$ choose $j$ from an Arb lower endpoint and verify $j\le Sx\le j+1$. Store $j+1$ for $x=\bar\Phi(i/K)$, $1\le i\le6K$, with one half at zero. On the positive side use the grid point to the left, capped at 6. On the negative side round the absolute argument up and subtract the entry from $S+1$, using $S$ beyond 6. For $\bar\Phi(u/\tau)$ use upper $\tau$ if $u\ge0$, lower otherwise, allowing a probability bound of one if the latter endpoint is nonpositive.

## 2　Common weights

Start with $h$ intervals of width $0.005$. In each, use $N$ equal $p$ cells. In 1051 (2) use upper $D$ at the left end and lower $M,\min(1,1/p-1)$ at the right. Use lower $h$ in the positive factor and positive exponent term, upper $h$ for deductions. Round down at scale $S$ to obtain $w_i$. The last weight vanishes. Discard the first $\lfloor m N/128\rfloor$ cells using the largest applicable threshold.

| Lower endpoint of $h$ at least | 0.5 | 0.55 | 0.60 | 0.68 | 0.77 | 0.81 | 0.85 | 0.88 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $m$ | 5 | 11 | 16 | 23 | 31 | 45 | 55 | 64 |

For $h\in[h_-,h_+]$ start from $[0,h_+]\times[-\min(h_+,0.6),\min(h_+,0.6)]$. Tighten each rectangle by $s\ge|q|$. If $A_\pm,B_\pm$ bound $s+q,s-q$ respectively, then

$$
  1-\frac{A_+^2}{2(1+h_-)}-\frac{B_+^2}{2(1-h_+)}
  \le\tau^2\le
  1-\frac{A_-^2}{2(1+h_+)}-\frac{B_-^2}{2(1-h_-)} .
$$

Discard nonpositive upper bounds for positive definite matrices. Compute standard deviations by outward integer square roots with variances at scale $S^2$. Bound $\gamma$ between $A_-/(1+h_+)$ and $\min(A_+/(1+h_-),2h_+/(1+h_+))$, and $\nu$ between $B_-/(1-h_-)$ and $B_+/(1-h_+)$. This bounds $C,[E]_+,[-E]_+$.

In 1051 (4) raise $u_m(d)$, using $d+\delta_k=2.255,2.230$ and lower $\gamma$ in $-\gamma d$. Folded normal monotonicity permits this before evaluating the two tails. Write $T_i^*$ for the integer sum of the four probability bounds and $L_s^*,L_q^*$ for maximum loss entries over all bins touched by the corresponding absolute projections. Check

$$
       \sum_i (2S-T_i^*)w_i>4NS(L_s^*+L_q^*+180000).
$$

Bisect a failing rectangle on its longer axis. If both widths reach two integer units without success, bisect the entire $h$ interval, recompute shared weights for each child and cover $s,q$ anew. The children must cover the parent exactly. Both extra labels thus use the same $B$.

Runs at $(N,K)=(128,2000),(192,1536)$ with 120 and 160 bits both require 91 intervals in $h$. There are 2427 and 2367 terminal rectangles respectively, including exclusions.

## 3　Strong triangle

The [triangle check](../checks/check_four_core.py) uses the lower sum of 1050 for $P/c$ with 384 and 513 cells. For 1052 (4) use mesh widths $1/1024$ and $1/1504$ on $[0,3/8]$, taking lower $v$ on the left, upper $\theta$ on the right and upper $n_-$ on the left. On $[3/8,1)$ both $n_k$ vanish, with $\theta=3/11$ and $n_-$ still bounded on the left. Precision is 120 bits. Multiple grids help detect errors. The logical guarantee depends on the one-sided enclosures and the analytic reduction.

# 1054　Perimeter inside the region where the fourth variable stays out

[Calculation 1054](1054-relative-perimeter.md)

## 1　Relative Gaussian perimeter of a slab

Let $\gamma$ be finite-dimensional standard Gaussian measure, $C$ the open slab where a unit projection lies in $(a_1,a_2)$ and $M=\gamma(C)>0$. For a finite polyhedral union $E$ whose faces have no positive-area intersection with the slab boundary, write $\mathcal P_C(E)$ for its Gaussian surface integral inside $C$. Then

$$
                 \mathcal P_C(E)\ge M I(\gamma(E\cap C)/M),
              \qquad I(q)=\phi(\Phi^{-1}(q)). \tag{1}
$$

Use the slab normal as first coordinate and transform that coordinate by

$$
   T(u)=\Phi^{-1}\big(\Phi(a_1)+M\Phi(u)\big)
$$

The map $T_*$ leaving all other coordinates unchanged sends $\gamma$ to $\gamma(\cdot\mid C)$. By concavity of $I$,

$$
 I\left(M\Phi(u)+(1-M)\frac{\Phi(a_1)}{1-M}\right)\ge M I(\Phi(u))
$$

Thus $0<T'(u)\le1$. For $M=1$ use the identity.

For a Lipschitz function $0\le f\le1$ use

$$
 I\left(\int f\,d\gamma\right)\le\int I(f)\,d\gamma+\int|\nabla f|\,d\gamma. \tag{2}
$$

Indeed, in the semigroup argument of 1049 use $f_\epsilon=\epsilon+(1-2\epsilon)f$ and replace the face flux estimate by $\int|\nabla P_s f_\epsilon|d\gamma\le e^{-s}\int|\nabla f|d\gamma$. This follows by difference quotients for translations, bounded convergence at almost every point of differentiability and Gaussian stationarity. The time derivative and $I''$ are unchanged. Integrate and send $\epsilon$ to zero.

Close $E$ and remove redundant pieces without interior. Put $f_\delta(y)=[1-\operatorname{dist}(y,E)/\delta]_+$. Applying (2) to $f_\delta\circ T_*$ bounds the gradient integral by

$$
  \frac1{M\delta}\gamma\{y\in C:0<\operatorname{dist}(y,E)<\delta\}.
$$

Indeed $T_*$ contracts distances and the function is locally constant inside $E$ and beyond distance $\delta$. The limsup is at most $\mathcal P_C(E)/M$. Sweep each exterior face outward a distance $\delta$. Neighborhoods of lower-dimensional intersections have Gaussian mass $O(\delta^2)$ by projection onto their normal spaces. Normal integration divided by $\delta$ converges to the Gaussian face integral by dominated convergence, using a tangential Gaussian envelope on unbounded faces. The slab indicator is continuous almost everywhere on each face. Now $I(f_\delta)\to0$ gives (1). In one dimension sum over endpoints.

If both $\gamma(E)$ and $1-\gamma(E)$ are at least $\bar\Phi(d)$ for $d\ge0$, and $\gamma(C^c)\le B$, then

$$
           \mathcal P_C(E)\ge
                   \phi(d)\left[1-\frac{B}{\bar\Phi(d)}\right]_+. \tag{3}
$$

For $B<q=\bar\Phi(d)$ both conditional probabilities are at least $(q-\beta)/M\le q$ where $\beta=1-M$. Symmetry, concavity and $I(0)=0$ bound (1) below by $(1-\beta/q)I(q)$.

## 2　A row with two strongly correlated partners

Take four equal tests with $R$ positive definite, $t=\alpha/4$ and $0<\alpha\le1/20$. Put $b=l_2,d=l_3,z=l_4$. Choose signs as in 1049. For row $i$ suppose the remaining correlations satisfy

$$
    r\ge s\ge0.6,\qquad 0\le w<1 .
$$

Call the labels the first partner, second partner and outsider in this order. We impose no order on $w$ relative to $s$.

Given $Z_i=x$, let $C$ be the slab where the outsider has absolute value less than $z$. Remove the outsider while keeping mass $t$ on each remaining test, force $i$ and let $E$ denote positive selection of the second partner. Globally

$$
  \{Y_s\ge b\}\subseteq E\subseteq\{Y_s\ge d\} ,
$$

Here $Y_s$ is its normal value. Only the two partners' residuals enter $E$, so positive definiteness prevents face coincidence. Inside $C$ selection agrees with the original rule. Set

$$
  D_s(x)=\frac{\max(b-sx,sx-d)}{\sqrt{1-s^2}},\qquad
  B_w(x)=\bar\Phi\!\left(\frac{z-wx}{\sqrt{1-w^2}}\right)
              +\bar\Phi\!\left(\frac{z+wx}{\sqrt{1-w^2}}\right).
$$

Use (3) with $D_s(x)$ for the distance and $B_w(x)$ for the excluded mass bound.

Write $v_s=s/\sqrt{1-s^2}$. Allocate only to the second partner. Inside $C$ each triggering positive face can pay, per unit of perimeter,

$$
          v_s J_3(x),\qquad J_3(x)=\min(A_1-A_2,A_2-A_3),
$$

Indeed its speed is at least $v_s$ and the count is at most three. Ignore positive faces outside the slab. Its own boundary receives no allocation. Each partner's negative faces cost at most $0.012$ in units of $t^2$, including extra allocation. With $J_3$ only rank three can require extra allocation, to at most one label. For $p=G(x)/(2t)$,

$$
  \int_0^1 J_3\,dp/p=\int_0^1\min(1/3,1/p-1)\,dp=\log(4/3).
$$

Changing to $p=G(x)/(3t)$ preserves the integral since $J_3=0$ below $b$. Replace $v_s$ by the triggering speed. The exponential times this speed decreases on $[0.6,1)$, so the ordinary loss plus extra allocation per partner is at most

$$
  \sum_{k=2}^4\frac{3k}{8}e^{-1.5d_k^2}
      \left(\log k+\mathbf1_{\{k=3\}}\log(4/3)\right)<0.010<0.012 .
$$

Use $d_2=2.23,d_3=2.06,d_4=1.95$ in the [check](../checks/check_four_slab.py).

With $D_i=1-\mathbb E S_i/t$ and $L$ from 1051 (1) we get

$$
 \frac{D_i}t-L(w)\ \ge\
 \frac{v_s}{t}\int_b^\infty J_3(x)\phi(D_s(x))
       \left[1-\frac{B_w(x)}{\bar\Phi(D_s(x))}\right]_+dx
                 -0.024-2L(w). \tag{4}
$$

Two charges $L(w)$ account for the outsider's negative face in this row and its reverse in the outsider's row. Reserving the latter on the left facilitates summing three rows.

# 1055　Row bounds from the weaker partner

[Calculation 1055](1055-four-rows.md)

With the notation of 1054 write

$$
   L_s=b\sqrt{1-s^2},\quad b_0=2.23,\quad a=1.95,\qquad
   R_i^*=\frac{D_i}t-L(w) .
$$

Here $L_s$ is a scaled conditional standard deviation, distinct from the loss $L(w)$. We prove the table for $r\ge s$ and positive definite $R$.

| Partner range | Outsider | Lower bound on $R_i^*$ |
| --- | --- | ---: |
| $0.6\le s\le0.9$ | Any | $0.085$ |
| $s\ge0.9,\ L_s\ge0.9$ | $w\le0.4$ | $0.43$ |
| $s\ge0.9$ | $w\ge0.4$ | $-0.153$ |

## 1　Slab integral

First take $w\le1/4$ in row one and the full second row. In 1054 (4) set $p=G(x)/(2t)$, giving $J_3(x)/p=\min(1/p-1,1/3)$. Put $D=D_{b_0}(p)$ and $M=M_{b_0}(p)$. By 1050, $M/b\le x-b\le D$. For $s\in[s_-,s_+]$ write $v_u=u/\sqrt{1-u^2}$ and $\eta_u=(1-u)/\sqrt{1-u^2}$. The maximum $g$ of the last two columns bounds $D_s(x)$ above.

| Range | First | Second |
| --- | --- | --- |
| $[0.6,0.7],[0.7,0.8],[0.8,0.9]$ or subintervals | $\eta_{s_-}b-v_{s_-}m/b$ | $v_{s_+}D+0.17/\sqrt{1-s_+^2}-\eta_{s_+}b$ |
| $s\ge0.9,\ L_s\ge0.9$ | $0.23b$ | $(\log(1/p)+0.45)/0.9-0.45$ |

For $s_+\le0.8$ in the first row take $m=\min(M,1.45)$ or zero. Otherwise use zero. Use $b-d<0.17$, decreasing $\eta$ and increasing $v$. In the second row use

$$
 b(b-d)\le (1+0.17/2.06)\log(3/2)<0.45,\quad
 b(x-b)\le\log(1/p),\quad \frac{(1-s)b}{\sqrt{1-s^2}}=\frac{L_s}{1+s}\ge0.45 .
$$

If $w\le W$, then $B_w(x)$ is at most

$$
 B^*=\bar\Phi\left(\frac{b-0.305-W(b+D)}{\sqrt{1-W^2}}\right)
           +\bar\Phi\left(\frac{b-0.305+Wb}{\sqrt{1-W^2}}\right).
$$

Indeed $B_w(x)$ increases in $w$ when $x\ge b>z$. Differentiation reduces this to $\log((x+wz)/(x-wz))\le 2xzw/(1-w^2)$. The left side is at most $2w/(1-w^2)$ and $xz>1$. Now use $z>b-0.305$ and $b\le x\le b+D$.

The expression

$$
 \frac{\exp((b^2-g^2)/2)}{1+D/\lambda(b_0)}
                   \left[1-B^*/\bar\Phi(g)\right]_+ \tag{1}
$$

admits a lower bound obtained by setting $b=b_0$. To see this, $g\ge0$ since it bounds $D_s(x)$. In the first row the first function has slope at most $0.74$, since the maximum of $(1-u+1.45u/b_0^2)/\sqrt{1-u^2}$ on $[0.6,0.8]$ is at an endpoint by the derivative sign $u-1+1.45/b_0^2$. The second function is nonincreasing. Both arguments of $B^*$ have slope at least $\eta_W$, exceeding the corresponding slope in the first column for $W\le1/4$ and $W\le0.4$ respectively. If the bracket at $b_0$ is nonpositive use zero. Otherwise both arguments exceed $g$ and the gaps are nondecreasing. Increasing normal hazard implies each tail divided by $\bar\Phi(g)$ is nonincreasing. The exponential also increases since whenever $g$ grows, $0<g\le b$ and its slope is at most one.

Using $\lambda(x)\le\lambda(b)+D$ and $t=\phi(b)/\lambda(b)$, the integral with its prefactor in 1054 (4) is bounded below by integrating (1) at $b_0$ times $v_{s_-}\min(1/p-1,1/3)$ from zero to one. Use $s_-=0.9$ for the second row. Interval bounds are as follows.

| Partners | $W$ | Integral lower bound |
| --- | ---: | ---: |
| $[0.6,0.9]$ | 0.20 | 0.77 |
| $[0.6,0.9]$ | 0.25 | 0.69 |
| $s\ge0.9,\ L_s\ge0.9$ | 0.40 | 1.10 |

Use $L(w)<0.32$ in the first and last cases and $L(w)<0.29$ on $0.2\le w\le0.25$. Subtract $0.024+2L(w)$.

## 2　Larger outside correlations

For $0.6\le s\le0.9,w\ge1/4$ allocate only to the second partner on the full space. Use $c=3/4,J=\min(p/6,1-p)$ for $x\ge b$ as in 1052. This retains at least $1.01c$, and each partner costs at most $0.012$ on negative faces.

At most one label needs allocation when the outsider triggers. If so, $U=1$ for $k=3$ and $U\le2$ for $k=4$. In both cases $A_U-A_k\ge3J$ by $A_1-A_2\ge J,A_2-A_3\ge2J,A_3-A_4\ge J$. Since $v_w\ge1/4$ the positive face pays the allocation. The negative face costs, beyond its ordinary loss, at most

$$
    \frac38\log(7/6)\sum_{k=3,4} k e^{-d_k^2/3}<0.12 .
$$

Use $d_3=2.06,d_4=a$, the first negative density bound in 1052 §3 and $\int Jdp/p=\log(7/6)$. Then $L(w)<0.24$ gives $R_i^*>1.01\cdot0.75-0.024-0.12-0.48>0.085$.

For the last row discard all gains. For $w\ge0.4$ use $L(w)<0.076$, and for $r,s\ge0.9$ use $L\le10^{-6}$. Thus $R_i^*\ge-2\cdot0.076-2\cdot10^{-6}>-0.153$.

## 3　Arithmetic

The [program](../checks/check_four_slab.py) verifies the loss bounds with the [table from 1051](../checks/check_four_maximum.py) at 132 bits. Use 320 and 451 equal cells, skipping the first. Take $D,\log(1/p)$ on the left and $M,\min(1/p-1,1/3)$ on the right. Bound $g,B^*$ above and (1) below, using zero unless positivity of the bracket is certified. These enclosures also apply at the actual $b$ before reducing to $b_0$. Both runs succeed on the three original $s$ intervals.

# 1056　Two positive crossing times at the third threshold

[Calculation 1056](1056-three-crossing.md)

Use 1054–1055 with positive definite $R$. We show

$$
 r\ge s\ge0.9,\quad 0.10\le L_s=b\sqrt{1-s^2}\le0.9,\quad w\le0.4
          \quad\Longrightarrow\quad R_i^*\ge0.43 . \tag{1}
$$

by direct integration over two positive faces at rank three.

## 1　Residual representation

Given $Z_i=x$ write the partners and outsider as

$$
      Y_r=rx+N_r,\qquad Y_s=sx+N_s,\qquad Y_w=wx+N_w ,
$$

The residuals have their joint Gaussian law with variances one minus the squared correlations. Treat $x$ as variable and put

$$
     T_r=(d-N_r)/r,\qquad T_s=(d-N_s)/s,\qquad T=\max(T_r,T_s),
                  \qquad d=l_3 .
$$

Ties have probability zero. At $x=T\ge d$ with $|Y_w(T)|<z$, the last partner $j$ to pass $d$ triggers a switch from at most two to three. Forcing $i,j$ yields count three because the other partner passes $3t$ and the outsider fails $4t$. The gain is at least $A_2(T)-A_3(T)$.

Write $P_i$ for all positive contributions to this row, in the same units as $D_i$. Then

$$
       P_i\ge\mathbb E\big[(A_2(T)-A_3(T))
                       \mathbf1_{\{T\ge d,\ |Y_w(T)|<z\}}\big]. \tag{2}
$$

Evaluate the bracket only on $T\ge d$. On $T=T_r$ substitute $N_r=d-rx$ to obtain $r\,dx$ times the endpoint density, integrating the other residuals conditionally. This is exactly the positive face in 1046 (1). The part $T=T_s$ is disjoint up to a null set. Other positive faces may be dropped.

## 2　Integration over the gain

Let $\sigma=\sqrt{1-s^2}$ and $\ell=\sigma b\in[l,L]$, where $0.1\le l\le L\le0.9$. For $0<u<1/3$ and $x\ge d$,

$$
 A_2(x)-A_3(x)\ge u\quad\Longleftrightarrow\quad
       2u\le G(x)/(3t)\le1-u .
$$

Write $x=d+\sigma v/s$. Since $d/b\ge1-0.17/b_0>0.923$ and $s\ge0.9$,

$$
 0.923\,l v\ \le\ \log\frac{G(d)}{G(x)}
 \ \le\ \frac{1.2 L v}{0.9}+\frac12\left(\frac{L v}{0.9 b_0}\right)^2 .
$$

Use $\lambda\ge d$ on one side, $\lambda(d)\le1.2d,\lambda'<1$ on the other. Thus set

$$
 y=\frac{-\log(1-u)}{0.923 l},\quad
 Y=\frac{0.9 b_0^2}{L}
      \left(\sqrt{1.2^2-2\log(2u)/b_0^2}-1.2\right),\quad
 V=\min(Y,j)
$$

with any positive $j$. When $y<V$, every $v$ between them gives the required gain.

For $x_v=d+\sigma v/s$,

$$
    \Pr(T>x_y)\ge\Pr(T_s>x_y)=\Phi(\sigma d/(1+s)-y)
                       \ge\Phi(0.923 l/2-y) .
$$

Also $\Pr(T>x_V)\le2\Phi(L/1.9-V)$ since $r\ge s$ and $(d-r x_V)/\sqrt{1-r^2}$ decreases in $r$ when $x_V\ge d$. No independence is needed.

The outsider reaches its maximum on the right and minimum on the left. Put

$$
       X=a+0.126+\frac{L V}{0.9 b_0},\qquad w_0=0.4 .
$$

The probability that $|Y_w|\ge z$ anywhere in the interval is at most

$$
       E=\bar\Phi\left(\frac{a-w_0 X}{\sqrt{1-w_0^2}}\right)+
              \bar\Phi\left(\frac{a(1+w_0)}{\sqrt{1-w_0^2}}\right). \tag{3}
$$

For the sum of the two endpoint tails use $x_y\ge z$ and $x_V\le z+0.126+L V/(0.9 b_0)$ from $d-z\le\log(4/3)/\lambda(a)<0.126$. Both arguments increase with $z$ so use $a$.

For $j\in\{1,1.5,2,2.5,3\}$, $X\le1.95+0.126+3/2.23<3.43$, giving $w_0X<a$. Replace $w_0$ in (3) by $w$. Multiplying the derivative by $(1-w^2)^{3/2}$ gives

$$
     (X-aw)\phi((a-wX)/\sqrt{1-w^2})
           -a(1+w)\phi(a(1+w)/\sqrt{1-w^2}).
$$

Since $X\ge a$ and $a-wX>0$ the first term is at least its value at $X=a$, where the difference is nonnegative by 1055 §1. This justifies using $w_0$.

## 3　Finite bounds

The probability of gain at least $u$ in (2) is therefore bounded below by

$$
 \max_{j:\,V>y}\big[\Phi(0.923 l/2-y)-2\Phi(L/1.9-V)-E\big]_+ ,
$$

Use zero for an empty maximum. Optimize separately for each $u$. The actual probability is nonincreasing in $u$.

The [calculation](../checks/check_four_slab.py) divides $[0,1/3]$ into 180 and 257 cells, using right endpoints and zero on the last cell. Monotonicity of the actual probability suffices for the lower sum. Bisection in $\ell\in[0.1,0.9]$ uses three terminal intervals each time. Both sums times 80 exceed $1.10$, so $P_i/t>1.10$ since $t\le1/80$. The costs in 1054 (4) remain valid with no perimeter allocation. Hence $R_i^*>1.10-0.024-0.64>0.43$.

# 1057　Merging nearly identical tests and finishing the strong triangle case

[Calculation 1057](1057-four-merging.md)

Let $0<\alpha\le1/20,t=\alpha/4,b=G^{-1}(2t)$. We prove two merge rules. Only the three-member rule enters the proof for triangles with all three absolute correlations at least $0.6$.

## 1　Merge criterion

Represent the four tests by projections of a standard Gaussian in four dimensions. The unit directions may be linearly dependent. For a group $B$ of two or three labels set $w=|B|/4$ and let $\beta$ be the largest unoriented angle within $B$. Suppose

$$
 b\tan\beta\le p,\qquad
 \begin{array}{c|cc}
 |B|&2&3\\ \hline
 p&0.17&0.21
 \end{array}
$$

For each $j$ in the group replace all its directions by direction $j$. The resulting probabilities satisfy

$$
                     F\le\frac1{|B|}\sum_{j\in B}F^{(j)}. \tag{1}
$$

Use the secant argument of A1. Condition on the direction of the four-dimensional vector. Its radius has the $\chi_4$ law with tail $H(x)=(1+x^2/2)e^{-x^2/2}$. For a nonempty subset of mass $q$ with maximum unoriented angle $u$ from this direction, the probability that all its p-values pass $\alpha q$ is

$$
    K(q,u)=H(z_{\alpha q}\sec u),\qquad z_y=G^{-1}(y).
$$

Use zero for the empty set or $u\ge\pi/2$. All events are lower bounds on the radius so take the maximum of these probabilities. Let $S$ attain it. If $S$ contains or misses all of $B$, each merge preserves this lower bound.

Otherwise take $u<\pi/2$, $v=|S\setminus B|/4$, $Q=v+w$ and $\xi=|S\cap B|/|B|$. Write $f(q)=K(q,u)$. Choosing a member of $S$ permits extending to all of $B$, giving at least $f(Q)$. For other choices discard the group or move it to the representative to get at least $\max(f(v),K(Q,u+\beta))$. Compare the average to $f(v+\xi w)$.

For $q>0$, $f'(q)$ is a positive constant times $z_{\alpha q}^3\sec^4u\,\exp(-z_{\alpha q}^2\tan^2u/2)$, so $f''(q)$ has the sign of $z_{\alpha q}^2\tan^2u-3$. It can change only from positive to negative. The secant slope $(f(Q)-f(q))/(Q-q)$ takes its minimum at an endpoint. Its derivative has the sign of $f(Q)-f(q)-(Q-q)f'(q)$, which vanishes at $Q$ and has derivative $-(Q-q)f''(q)$. Thus the slope cannot first decrease then increase. Using continuous endpoint values gives

$$
   f(v+\xi w)\le \xi f(Q)+(1-\xi)\max(f(v), f(Q)-w f'(Q)).
$$

Write $d=z_{\alpha Q}\in[1.95,b]$. If $d\tan u\ge\sqrt3$, convexity suffices. Otherwise $u+\beta<\pi/2$. The $\chi_4$ density decreases above $d$ and $\lambda(d)\le d+1/d$, so

$$
 \begin{aligned}
  \frac{f(Q)-K(Q,u+\beta)}{f'(Q)}
   &\le Qd\lambda(d)\left(\frac{\sec(u+\beta)}{\sec u}-1\right)\\
   &\le (1+1/1.95^2)\frac{p^2/2+\sqrt3p}{1-\sqrt3p/1.95^2}<w .
 \end{aligned}
$$

Use angle addition and $\sqrt{1+y^2}\le1+y^2/2$. With $\sqrt3<1.733$ the bounds for the two choices of $p$ are below $0.424$ and $0.540$. Integrating the conditional comparison gives (1).

## 2　Equality

Call the groups independent when distinct lines are orthogonal after coincident lines are merged. With arbitrary positive masses on independent tests, the forced threshold is independent of the test, so expected shares equal masses. With only two directions these are the only equality cases by the two-test argument of Appendix C.

Suppose this equality criterion is known in every merged model in (1). Consider a group with at least two distinct lines for which every merged model consists of independent groups. Each outside line must be perpendicular to every line in $B$. A parallel outside line would be neither parallel nor perpendicular to another distinct line in the group, because the angles are acute.

Condition on a direction equal to a group representative. Every outside projection vanishes. A proper subset of the group yields at most $H(z_{\alpha(w-1/4)})<H(z_{\alpha w})$. The original full group also yields strictly less than $H(z_{\alpha w})$ since one absolute projection is below one. To obtain strictness in the average, check that the full group attains the original maximum. Put $d=z_{\alpha w}$. By $\lambda(x)\le x+1/x$ and $z_t^2\le b^2+2\log2$,

$$
 \log\frac{z_{\alpha(w-1/4)}}{d}\ge\frac{\log(3/2)}{z_t^2+1}
      >\frac{0.2}{b^2}>\log(\sec\beta).
$$

Use $\log(\sec\beta)\le p^2/(2b^2)$ in the last step. Thus $H(d\sec\beta)>H(z_{\alpha(w-1/4)})$. Every representative preserves the full group's original lower bound and the chosen direction strictly improves it. Continuity gives strictness on a set of positive measure.

## 3　Any strong triangle

Assume positive definiteness first. For each internal row order the internal absolute correlations $r\ge s$, writing $w$ for the outside one. Use $R_i^*$ of 1055. By the loss bound 1051 (1),

$$
                   (\alpha-F)/t^2\ge\sum_{i=1}^3 R_i^* .
$$

If any row has $s\ge0.9$ and $b\sqrt{1-s^2}<0.1$, both adjacent angles are at most $\arcsin(0.1/b)$ and the triangle satisfies

$$
           b\tan\beta\le \frac{0.2\sqrt{1-0.01/b^2}}{1-0.02/b^2}<0.21 .
$$

Merge all three by (1). At most two directions remain, which proves the assertion including equality.

Otherwise each row with $s\le0.9$ contributes at least $0.085$. A row with $s>0.9$ contributes at least $0.43$ if $w\le0.4$ by 1055–1056, and at least $-0.153$ otherwise. One contribution of $0.43$ suffices as $0.43-2\cdot0.153>0$. Two of $0.085$ also suffice since $2\cdot0.085-0.153>0$. Any edge at most $0.9$ gives two such rows. The only remaining case has all internal edges above $0.9$ and outside edges above $0.4$. Apply 1050.

For a singular matrix merge directly when possible, or use 1050 if all outside edges exceed $0.4$. Otherwise choose signs making the internal correlations positive as in 1052. Mix with the positive definite matrix with internal correlations $0.75$ and independent fourth variable. Internal edges above $0.9$ cannot increase, and an outside edge stays at most $0.4$. Outside the merge case the strict bound $0.017t^2$ persists in the limit. This gives the equality criterion.

# 1058　Common weights near a perfectly correlated pair

[Calculation 1058](1058-four-close.md)

In 1051 take a reference edge of absolute correlation $h$, with

$$
     0.95\le h<1,\quad \sigma=\sqrt{1-h^2},\quad b\sigma\ge0.16,
             \qquad b=G^{-1}(2t),\quad t=\alpha/4,\quad 0<\alpha\le1/20 .
$$

The four incident edges must be at most $h$ in absolute value, and for each extra label the smaller absolute correlation with the endpoints must be at most $0.6$. The opposite edge is unrestricted. We prove

$$
                       \alpha-F\ge0.03\,t^2 . \tag{1}
$$

The same freedom for the opposite edge holds in 1051, where its cost is bounded by $0.32$. This matters for exact duplicates.

## 1　Positive contribution

Begin with positive definite $R$. As in 1051 average over orientations and keep only the positive term at $W=2$. Write

$$
  b_0=2.23,\qquad m=\max(0.16,b_0\sigma),\quad p=e^{-my},\quad
           0\le y\le1.35,\qquad x=G^{-1}(2tp).
$$

The change of variables has $0.16\le m<0.7$ and $m\le b\sigma$, giving $\delta=x-b\le my/b\le\sigma y$. The coefficient of $P_{\rm av}(W=2)$ becomes

$$
  \frac{hm}{\sigma}\min(p,1-p)\frac{\lambda(b)}{\lambda(x)}
      \exp\left(\frac{hb^2}{1+h}+\frac{hb\delta}{1+h}
                      -\frac{h^2\delta^2}{2\sigma^2}\right).
$$

Since $x/\lambda(x)$ increases, $\lambda(b)/\lambda(x)\ge e^{-\delta/b}$. Also $hb/(1+h)\ge1/b$ and $hb_0\exp(h b_0^2/(1+h))>23$. On a segment $[u,U]$ of standard deviations use the common lower weight

$$
      B(y)=23\min(1-e^{-\max(0.16,b_0 u)y},e^{-0.7y})e^{-y^2/2}. \tag{2}
$$

Round this down jointly on each integration cell. Replace the coefficient by a single function on the segment before splitting the probability bound between the two extra labels as in 1051 (3).

## 2　Regression near the endpoint

For one extra label order $s\ge|q|$, $|q|\le0.6$ as in 1051. Put

$$
       v=(s-hq)/\sigma,\qquad
       \gamma=q+\frac{\sigma}{1+h}v,\qquad
       \tau^2=1-q^2-v^2 .
$$

Here $v\in[0,1]$, $\gamma=(s+q)/(1+h)\in[0,1)$ and $q\ge-\sigma/(1+h)>-0.161$. The conditional means are

$$
          \gamma b+v\delta/\sigma,\qquad
          \gamma b+(\sigma q-hv)\delta/\sigma .
$$

The second correction coefficient has magnitude at most one because $\sigma q-hv=(q-hs)/\sigma$ is also a standardized residual correlation.

Use 1051 (4) with $d=d_k$, $\delta_4=0.305$ and $\delta_3=0.17$. Bound the absolute means in the tail expressions by

$$
   \gamma(d+\delta_k)+v y,\qquad
   \max\{\gamma(d+\delta_k)+[\sigma q-hv]_+y,\ y-\gamma d\} .
$$

First bound the means at $l_k$, then replace $l_k$ by $d$ in the two distances, both nondecreasing since $\gamma<1$. Bound $\gamma$ above by $q+Uv/1.95$ and below by $\max(0,q)$. Bound $[\sigma q-hv]_+$ above by $[U\max(0,q)-0.95v]_+$.

## 3　Cover and semidefinite limit

The [program](../checks/check_four_close.py) partitions $\sigma$ at $0,0.1,0.2,0.26,0.313$ since $\sqrt{1-0.95^2}<0.313$. In each segment start with $-0.161\le q\le0.6,0\le v\le1$. Exclude only nonpositive upper bounds for $\tau^2$ or negative upper bounds for $\gamma$. Use absolute ranges of $q,v$ for the variance. Divide $y$ equally in (2), skipping the first cell. Use left endpoints for increasing factors, right endpoints for decreasing factors and right $y$ for the mean bounds. Use 1053's integer arithmetic with the same scale for both tables. Given a lower bound $\underline q$ on $|q|$ use a table bound on $2\max_{x\ge\underline q}L(x)$ to pay $L(s)+L(|q|)$ without assuming monotonicity of $L$.

At 128 bits both grids $(N,K)=(96,2000),(151,1800)$, with $N$ integration cells and tail step $1/K$, leave more than $0.18$ per extra label after its two incident losses. Deduct the other two losses as in 1051.

Combining with 1051 proves (1) for semidefinite matrices with $0.5<h<1$, $b\sqrt{1-h^2}\ge0.16$ and the incident constraints. Mixing with the identity reduces all absolute correlations proportionally and increases $b\sigma$. For small mixtures $h$ stays above $0.5$ and may cross $0.95$. Marginal continuity handles the limit even when the opposite edge is perfect.

# 1059　Three tests with multiplicities 2, 1, 1

[Calculation 1059](1059-four-weighted.md)

Let $t=\alpha/4$, $0<\alpha\le1/20$ and give three standard Gaussian tests masses $n_i t$, with $(n_1,n_2,n_3)=(2,1,1)$ and arbitrary semidefinite correlation matrix. Reject if some nonempty subset has every two-sided p-value at most its total mass. We show $F\le\alpha$, with equality precisely for independent groups after merging coincidences.

Duplicate the first test to get four equal tests. Any successful set can include every copy of each p-value it contains. If the heavy test has absolute correlation at least $0.6$ with either partner, the duplicates give a strong triangle. Apply 1057 §3, which used only three-member merges.

If both correlations are smaller but the light pair has absolute correlation $h>0.6$, use that pair as reference when $b\sqrt{1-h^2}\ge0.16$. Apply 1058 §3 with the perfect edge opposite. Otherwise $h>\sqrt{1-(0.16/2.23)^2}>0.95$, so the angle satisfies $b\tan\beta<0.17$. Merge the two light tests by 1057 §§1–2. At most two directions remain and equality is known.

It remains to treat three absolute correlations at most $0.6$. Set $z=l_4,b=l_2,a=1.95,l_k=G^{-1}(kt)$. Begin with positive definite matrices.

## 1　Two ranks per directed edge

For an oriented edge $i,j$ choose signs making its correlation $r\ge0$. Write $s,q$ for correlations with the third test and put

$$
        x=n_i,\quad y=n_j,\quad k=x+y,\quad \sigma=\sqrt{1-r^2}.
$$

By the weighted share derivative in Note 790 §1, $\alpha-F$ is the sum over directed edges of

$$
   xt\sum_{\ell\in\{k,4\}}r\int_{l_\ell}^\infty
       \big[(f_+-f_-)M_++f_-(M_+-M_-)\big]\,dX ,\quad
   f_\pm=\phi((l_\ell\mp r X)/\sigma)/\sigma .
$$

Write $P_\pm$ for probabilities of the third coordinate $Y$ given $Z_i=X,Z_j=\pm l_\ell$. With $A_i$ as in 1046 the $M_\pm$ are conditional expectations of

$$
 J_k=(A_x-A_k)\mathbf1_{\{|Y|<z\}},\qquad
 J_4=(A_U-A_4)\mathbf1_{\{|Y|\ge z\}},\qquad
                 x\le U\le4-y .
$$

In fact $U$ takes only the endpoints according as the third test fails or succeeds with the first forced. Thus $0\le J_\ell\le A_x-A_\ell$.

Set $p=G(X)/(\ell t)$, $a_x=\min(1,\ell p/x)$ so $A_x-A_\ell=a_x-p$. Work in units of $t^2z^2$. Retain the positive first term only for $\ell=k,p\ge1/8$. There

$$
     \frac{r(f_+-f_-)}{kt\lambda(X)}
        \ \ge\ c(r) r^2 z^2,\qquad
 c(r)=\begin{cases}1&r\le1/2,\\ 1/2&1/2<r\le0.6.\end{cases} \tag{1}
$$

The first range uses Note 962. For the second divide the densities as in Note 968 §1 and put

$$
 B_r(l)=\frac r{2\sigma}e^{rl^2/(1+r)}(1-e^{-2rl^2/\sigma^2}).
$$

The left side of (1) is at least $B_r(l_k)\exp(-0.36\cdot0.88^2/(2\cdot0.64))$ since $X-l_k<0.88$ and $rl_k/(1+r)>1/l_k$. Also $B_r(l)/l^2$ increases above $a$ since the logarithmic derivative of the exponential factor in $l^2$ is at least $1/3>1/a^2$. As $B_r(a)$ increases in $r$, substitute $B_{1/2}(a)$ and use $r^2\le0.36$.

## 2　All absolute correlations at most $h=1/10$

On the positive endpoint in (1) the conditional mean $(s+q)l_k/(1+r)+(s-rq)(X-l_k)/(1-r^2)$ has magnitude at most $2h(z+0.305)+h\cdot0.88/(1-h)$. Put

$$
  \gamma=a-2h(a+0.305)-h\cdot0.88/(1-h),\quad C=1-\bar\Phi(\gamma)-\bar\Phi(a).
$$

The conditional standard deviation is at most one, hence $P_+(|Y|<z)\ge C$. Integrating $(a_x-p)/p$ gives a gain of at least

$$
           xk C\big[\log(k/x)-(k/x-1)/8\big]r^2\ge r^2 .
$$

For the error, the means are $c_1 X\pm c_2 l_\ell$ with $c_1=(s-rq)/\sigma^2,c_2=(q-rs)/\sigma^2$. The conditional variance satisfies $\tau^2\ge1-2h^2/(1-h)$. The even translation bound of 1047 §2 gives

$$
    |M_+-M_-|\le(A_x-A_\ell)\cdot0.968 X l_\ell\,
      \frac{s^2+q^2}{2(1-r)^2\tau^2}.
$$

Use $|c_1c_2|\le(s^2+q^2)/(2(1-r)^2)$. As in 1047 §3 use $f_-\le\phi(l_\ell)e^{-a^2r/(1-r)}/\sigma$ and $X/\lambda(X)\le1$. With $0.968\lambda(l_\ell)/l_\ell<1.162$ and $l_\ell^2/z^2\le1+2\log2/a^2<2$, the directed loss is at most

$$
  x U_*[k\log(k/x)+4\log(4/x)]\,(s^2+q^2)
        \le0.43(s^2+q^2),
\qquad
 U_*=\frac{1.162\,h e^{-a^2 h/(1-h)}}
 {2\sqrt{1-h^2}(1-h)^2(1-2h^2/(1-h))}.
$$

Check the constants for $(x,y)=(1,1),(1,2),(2,1)$. Summing six directions gives $\sum(s^2+q^2)=2\sum r^2$, leaving at least $0.14\sum r^2$ in normalized units.

## 3　Largest absolute correlation between 0.10 and 0.60

Let $T_k=P_+(|Y|\ge z)$ at $\ell=k$ and $T_4=P_-(|Y|\ge z)$ at $\ell=4$. By §1 each directed contribution is bounded below in the same units by

$$
   x k c(r)r^2\int_{1/8}^1(1-T_k)(a_x-p)\frac{dp}p
    -\frac{x r}{2\sigma a^2}\sum_{\ell\in\{k,4\}}
      \ell e^{-d_\ell^2r/(1-r)}
                 \int_0^1 T_\ell(a_x-p)\frac{dp}p . \tag{2}
$$

For the first rank use $M_+-M_-\ge-(A_x-A_k)T_k$. For the last discard $M_+$ and use $M_-\le(A_x-A_4)T_4$. The other factors come from $f_-$ and $\lambda(l_\ell)/\lambda(X)\le1$. Use $d_2,d_3,d_4=2.23,2.06,1.95$ respectively.

The [program](../checks/check_four_weighted.py) uses 128 bits. Take $\epsilon=+1$ for $\ell=k$ and $-1$ for $\ell=4$. In 1048 (2) let $u_+$ round $u=\sqrt{(s^2+q^2)/2}$ up to the current grid. Let $v,w$ bound $1+\epsilon r,1-\epsilon r$ below. Take $D=D_{d_\ell}(p)$ at the left endpoint and $B=a+\log(4/\ell)/2.3$. If $2u_+\le v$ and

$$
               e=a-u_+\sqrt{((2B+D)/v)^2+(D/w)^2}>0 ,
$$

then $T_\ell\le\min(1,\bar\Phi(e)+\bar\Phi(a))$. Indeed $l_\ell\le z+\log(4/\ell)/2.3$ and the square root times $u_+$ changes at rate at most one in the threshold. Use one otherwise and on the initial cell touching zero.

Divide each dyadic interval in $[2^{-13},1]$ into three or five equal parts and integrate with the primitive of 1048 §3 after bounding the probabilities. Since the lower bound on $1-T_k$ is nonnegative, use lower $r$ and choose $c(r)$ by upper $r$ for the first term in (2). In the loss use upper $r/\sigma$ and lower $r$ in the exponential.

Start with cubes of width $0.1$ in the three absolute correlations, excluding the interior with all below $0.1$. Sort the two edges incident to the heavy label and count permutations in the volume. Bisect failures in all three coordinates. The sum over six directions in (2) exceeds $0.0001$ on each successful box. The two runs give 662 and 636 leaves with finest width $1/80$ and total volume $0.6^3-0.1^3=43/200$.

Approximate by mixing with the identity. Boundaries lie in finitely many marginal threshold events, which have probability zero. At maximum correlation $0.1$ use §2. Otherwise either the uniform bound of §3 or the quadratic bound of §2 preserves strictness for dependent models in this range. Independence gives equality by the forced thresholds.

# 1060　Four tests at levels through 5%

[Calculation 1060](1060-four-low.md)

For any $4\times4$ semidefinite correlation matrix $R$, $Z\sim N_4(0,R)$ and $p_i=2\Phi(-|Z_i|)$, at every $0<\alpha\le1/20$ we obtain

$$
 \boxed{\Pr\left(\exists k\in\{1,2,3,4\}:\ p_{(k)}\le k\alpha/4\right)\le\alpha .}
$$

Equality holds precisely when every off-diagonal entry belongs to $\{-1,0,1\}$. Write $F$ for the probability, $t=\alpha/4$, $b=(2\bar\Phi)^{-1}(2t)>2.23$ and $h=\max_{i\ne j}|R_{ij}|$.

**Weak correlations.** For $h\le1/2$ use 1048 (1), strict unless $h=0$.

**Strong triangle.** If three tests have all pairwise absolute correlations at least $0.6$, apply 1057 §3. Its proof uses row bounds and a three-member merge to two directions. The fourth test is unrestricted.

**Remaining cases.** Choose $i,j$ attaining $h>1/2$. The four incident edges are bounded by $h$ and each extra label $v$ satisfies

$$
                  \min(|R_{iv}|,|R_{jv}|)\le0.6 .
$$

Otherwise a strong triangle would be present. If $b\sqrt{1-h^2}\ge0.16$, 1051 and 1058 §3 give $\alpha-F\ge0.03t^2>0$ even in singular cases. Otherwise realize $R$ by Gaussian projections with $\beta=\arccos h$. Since $h>\sqrt{1-(0.16/2.23)^2}>0.95$,

$$
                     b\tan\beta<0.16/0.95<0.17 .
$$

By 1057 §1, $F$ is at most the average for the two choices of representative. Both give three tests with multiplicities $2,1,1$. Apply 1059 and then the equality argument of 1057 §2.

**Sufficiency for equality.** When all correlations are zero or of unit magnitude, the distinct representatives are independent. Assign mass $w_j$ equal to the size of group $j$ times $t$. Complete successful sets by all copies. Forcing group $j$ to zero gives maximum successful mass $Q_j$. Closure under unions gives the restored share

$$
            \frac{w_j}{Q_j}\mathbf1_{\{p_j\le Q_j\}} .
$$

Here $Q_j$ is independent of the uniform group p-value and $0<Q_j\le\alpha$, hence the expectation is $w_j$. Sum to obtain $\alpha$.

Common replication of every test leaves the event unchanged. For $a$ copies the last rank for each test has threshold $ak\alpha/(4a)=k\alpha/4$, also in ties. The conclusion for these repeated models imposes no bound for arbitrary $4a$ tests.

# 1061　Audit of the lower range

[Calculation 1061](1061-four-review.md)

## 1　Analytic dependencies

The starting point in 1046 is the share identity of Note 79. Its weighted form uses the conditional translation calculation of Note 790 §1 for positive definite matrices. Use the revised density bounds in Note 962 §§1–2 and the extra comparison of 1059 for absolute correlations above one half.

In 1047–1048 the triangles sharing an edge must use the same lower integration endpoint for that edge's positive term. In 1051 and 1058 both extra labels must use the same nonnegative weight. The opposite edge need not be smaller. In 1054–1056 only the first section of 1052 is needed for the strong-edge constant. The slab calculation uses $\log(4/3)$ for the extra allocation at rank three, whereas the full-space calculation uses $\log(7/6)$.

The two-direction comparison is in Appendix C. Note 1057 first uses a three-member merge. Only after the resulting triangle argument and 1059 may 1060 reduce to three directions with unequal weights. For singular limits marginal continuity passes the weak inequality. Strictness requires a uniform margin or separate analysis.

## 2　Reproduction

Run from the statistics project with Python 3.10 or later and python-flint 0.9.0, keeping assertions enabled. Some programs import other checks in the directory.

~~~sh
python3 -B replay.py --four-low
~~~

| Check | Program | Record |
| --- | --- | --- |
| Triangle allocation | [triangles](../checks/check_four_triangles.py) | [Output](../results/four-triangles-checks.txt) |
| Perimeter | [surface](../checks/check_four_surface.py) | [Output](../results/four-surface-checks.txt) |
| Two orientations | [maximum](../checks/check_four_maximum.py) | [Output](../results/four-maximum-checks.txt) |
| Strong triangle | [core](../checks/check_four_core.py) | [Output](../results/four-core-checks.txt) |
| Slab and crossing times | [slab](../checks/check_four_slab.py) | [Output](../results/four-slab-checks.txt) |
| Near-perfect pair | [close](../checks/check_four_close.py) | [Output](../results/four-close-checks.txt) |
| Unequal weights | [weighted](../checks/check_four_weighted.py) | [Output](../results/four-weighted-checks.txt) |
| Direct tail enclosures | [direct](../checks/check_four_direct.py) | [Output](../results/four-direct-checks.txt) |

See also the [scalar density check](../checks/check_full_cube.py). The comparison uses recorded outputs without simulation.

## 3　A second implementation

The direct program evaluates Arb tails at 104 bits without importing the other seven programs. It covers the full domain under the same analytic reduction.

For $L$ in 1051 (1) divide $[0,0.85]$ into 680 intervals and $p$ into 132 cells. Use lower $r$ and upper $p$ in the exponent and upper $r$ in the speed. Integrate $\min(k,1/p)-1$ by its primitive from zero, $(k-1)x$ up to $1/k$ and $1+\log(kx)-x$ thereafter. Use the analytic tail above $0.85$.

For $0.5\le h\le0.95$ use 160 cells in $p$ and the truncation of 1053. Subdivide the incident edges with rational intervals. Use the shared real-valued weights, preserving signed brackets. Exclude only impossible orderings or nonpositive upper variance bounds. Redo the whole interval after splitting $h$. The 91 intervals have total length $9/20$ and 2408 terminal rectangles.

For $h\ge0.95$ use 1058 with cuts $0,0.096,0.193,0.255,0.313$ and 121 cells in $y$. The four terminal rectangle counts are 53, 29, 21 and 26. For nonnegative tail numerators use the upper standard deviation and otherwise the lower, allowing one if its positivity cannot be certified.

In both ranges every feasible terminal rectangle leaves more than $0.18$ per label after the two incident losses. Counts include exclusions. The two implementations share the same mathematical reduction, which still requires independent review.
