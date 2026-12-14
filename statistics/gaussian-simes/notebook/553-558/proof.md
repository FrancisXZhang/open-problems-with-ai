# A Gaussian tail comparison and a decomposition of the two-sided Simes probability

**Proof draft for partial results. Independent verification is pending.** Sections 1 and 2 allow arbitrary correlations, singularity and all levels. They leave a term whose control in general is open here. Sections 3–5 give sufficient conditions and examples. [Chinese notes and index](README.md).

Let $Y$ be a finite-dimensional standard Gaussian vector and let $X_i=\langle u_i,Y\rangle$ for unit vectors $u_i$. Put $G(x)=2\bar\Phi(x)$ for $x\ge0$, $g=2\phi$, $z_q=G^{-1}(q)$ and $p_i=G(|X_i|)$. The weights $w_i>0$ sum to one. Write $I=\{1,\ldots,n\}$, $t_i=\alpha w_i$, $0<\alpha<1$, and use parentheses for sums over sets, as in $t(I)=\alpha$.

Write $E_L(q)=\{p_i\le q\text{ for all }i\in L\}$. A nonempty set $S$ succeeds if $E_S(t(S))$ holds. This is equivalent, for the existence of a success, to testing sorted prefixes with cumulative weights. In fact one may add every index up to the largest p-value of a successful set without losing success. The rule includes ordinary Simes with equal weights and allows copies to be merged. Unions of successful sets succeed. Let $T$ be the largest successful set, empty if there is none, and $F=\Pr(T\ne\varnothing)$.

## 1. Tightening a common threshold

Let $C$ be any convex Borel set symmetric about zero. For nonempty $L$ and $0<r<q<1$,
$$
 D(L,C;q,r):=\frac{\Pr(C\cap E_L(q))}{q}
             -\frac{\Pr(C\cap E_L(r))}{r}\ \ge0. \tag{1}
$$
We identify sets of observations with events. We may assume $C$ has positive probability and first intersect it with a large closed ball about zero. Its boundary has measure zero. The Gaussian law $\mu$ conditioned on this bounded convex set is a 1-Lipschitz image of a standard Gaussian by [Caffarelli's contraction theorem, Theorem 1 in Fathi, Gozlan and Prod'homme](https://arxiv.org/pdf/1904.06053#page=1). The target potential relative to the Gaussian is constant on the closed set and infinite outside it.

For fixed signs $\epsilon_i$, let $v(t)=\mu\{\epsilon_i X_i\ge t,\ i\in L\}$. The open $h$-neighbourhood of the preimage at $t+h$ lies in the preimage at $t$, since each signed projection after composition is 1-Lipschitz. By [Gaussian isoperimetry, Theorem 4 in Li and Li](https://www.math.toronto.edu/undergrad/projects-undergrad/Project05.pdf#page=17),
$$
 v(t+h)\le\bar\Phi(\bar\Phi^{-1}(v(t))+h),
$$
with the zero case understood by continuity. One can take radii below $h$ and pass to $h$. Symmetry gives $v(0)\le1/2$ by a single coordinate. Thus for $a=z_q$ we have $v(a)\le\bar\Phi(a)$. For $v(a)>0$, set $d=\bar\Phi^{-1}(v(a))\ge a$ and $h=z_r-a$. Then
$$
 \frac{v(a+h)}{v(a)}\le\frac{\bar\Phi(d+h)}{\bar\Phi(d)}
 \le\frac{\bar\Phi(a+h)}{\bar\Phi(a)}=\frac rq.
$$
Indeed the reciprocal normal hazard is $\int_0^\infty e^{-xt-t^2/2}\,dt$, decreasing in $x$. Sum the disjoint sign events at positive thresholds, undo the conditioning and let the ball radius tend to infinity. This proves (1). Letting the larger p-value cutoff increase to one also gives $\Pr(C,p_j\le q)\le q\Pr(C)$.

For $S_0=\{i:p_i\le\alpha\}$ we obtain
$$
 \Pr(C,S_0\ne\varnothing,E_{S_0}(t(S_0)))
 \le E[\mathbf1_C w(S_0)]\le\alpha\Pr(C). \tag{2}
$$
For each nonempty $S$ intersect $C$ with the slabs $p_i>\alpha$ for $i\notin S$. Apply (1) to $L=S$ with the two cutoffs $t(S)$ and $\alpha$ (equality for $S=I$), then sum. The last step uses the single-coordinate result. With equal weights the event in (2) without $C$ contains the union of the last two Simes crossings. Indeed, if at most one index fails at $\alpha$, either all succeed or the penultimate crossing requires all the remaining indices to pass together. Success of a proper subset of a failing $S_0$ remains possible.

## 2. A tree for each root

Define $H_j=t_j/t(T)$ on $j\in T$, zero otherwise. Then $\sum_j H_j=\mathbf1_{\{T\ne\varnothing\}}$. For each $j$, start at $L=\{j\}, U=I, C=\mathbb R^d$. At a node set $q=t(U)$ and assign the value
$$
 V=\frac{t_j}{q}\mathbf1_{C\cap E_L(q)}.
$$
The root has mean $t_j$. If $L=U$ stop. Otherwise choose $k\in U\setminus L$ by a fixed rule based only on the previous branch answers.

* If $p_k\le q$, add $k$ to $L$.
* If $p_k>q$, delete $k$ from $U$ and replace $C$ by $C'=C\cap\{p_k>q\}$.

The second branch tightens the cutoff for all retained indices to $r=q-t_k$. Subtracting the sum of the two child expectations from the parent expectation gives exactly $t_j D(L,C';q,r)\ge0$ by (1). Write $G_j$ for the sum of these differences over all internal nodes. The sum of leaf values has expectation $t_j-G_j$.

On the path determined by each sample, $T\subseteq U$ persists because $p_k>t(U)$ precludes $k\in T$. Positive leaf values require all earlier branch decisions, since all retained indices then pass at the final, smallest cutoff. A paying leaf therefore has $L=U=T$. For $j\in T$ it pays $H_j$ unless some $k\notin T$ was retained. Let $B_j$ denote this mistake together with $j\in T$. Telescoping yields
$$
 \boxed{\alpha-F=\sum_j G_j-\sum_j E[H_j\mathbf1_{B_j}].} \tag{3}
$$
Both sums are nonnegative. For a positive definite matrix with $n\ge3$ every root has positive probability of a mistake, whatever its first choice $k$. Take $p_j<t_j$, $t_j+t_k<p_k<\alpha$, and all other p-values above $\alpha$. Thus discarding the loss term would give the wrong direction for an upper bound on $F$.

## 3. Three tests

With root $j$ check $k$ then $i$. Set $\beta_i=\alpha-t_i$, $C_i=\{p_i>\alpha\}$ and
$$
 A_{j;k}=\{p_j\le t_j,\ \beta_i<p_k\le\alpha,\ p_i>\alpha\}.
$$
At the first wrong retention, $L\subseteq T\subseteq U\setminus\{k\}$ and some $l\in U\setminus(T\cup\{k\})$ must fail at $t(U)$, since otherwise all of $U$ succeeds. Also $p_r>t(T)+t_r$ for every $r\notin T$, by maximality. Hence a mistake cannot first occur at the last check. For three tests it occurs precisely on $A_{j;k}$, where $T=\{j\}$ and $H_j=1$. Thus
$$
 \begin{aligned}
 t_j-EH_j={}&t_jD(\{j\},C_k;\alpha,\beta_k)\\
 &+t_jD(\{j\},C_k\cap\{p_i>\beta_k\};\beta_k,t_j)\\
 &+t_jD(\{j,k\},C_i;\alpha,\beta_i)-\Pr(A_{j;k}).
 \end{aligned} \tag{4}
$$

For distinct planar lines choose signs so $i,j,k$ have angles $0,A,\pi-B$ with $C=\pi-A-B>0$. Write $s_A=\sin A$ and similarly for the other gaps. With $a=z_\alpha$, $b_i=z_{\beta_i}$, $c_j=z_{t_j}$,
$$
 s_B X_j=s_A X_k+s_C X_i,\qquad
 \Pr(A_{j;k})>0\ \Longleftrightarrow\
 s_B c_j<s_A b_i+s_C a.
$$
Indeed the right side of the linear relation has supremum $s_A b_i+s_C a$ when $|X_i|<a$ and $a\le |X_k|<b_i$. It is approached with both positive, and $(X_i,X_k)$ has a positive density. For each $j$ it suffices to have
$$
 s_B c_j\ge\min(s_A b_i+s_C a,\ s_C b_k+s_A a).
$$
For equal weights, gaps at least $40^\circ$ and $\alpha\ge0.9$, this holds in both orders. All gaps lie in $[40^\circ,100^\circ]$. The lower margin $\sin(40^\circ)z_{\alpha/3}-z_{2\alpha/3}-z_\alpha$ exceeds $0.016$ at $0.9$ and has derivative at least $1/g(0)-\sin(40^\circ)/(3g(z_{0.3}))>0$.

If there is a strict planar counterexample on three lines at a fixed level, some root has $EH_j>t_j$, so both orders require strictly positive rectangles. One can also impose strict negative definiteness of the Hessian in the angles and masses after removing overall rotation and fixing total mass, with arbitrarily small first derivatives in these coordinates. Indeed two lines cannot fail. Every maximizer on the closed three-line parameter set is interior and its directed graph of active gaps is strongly connected by [Note 28](../001-050/28-stationarity.md). Each active set wins strictly in some direction and stays active under small changes. Thus strong connectivity holds in a neighbourhood of the compact maximizer set. The small linear perturbations of [Note 536](../536-544/536-strict-curvature.md) select regular strict counterexamples in that neighbourhood with the stated Hessian property. Ruling out these simultaneous requirements remains open here.

## 4. A quantitative first step

Return to any $n$. For root $j$ and first choice $k$, let $\rho=|\langle u_j,u_k\rangle|<1$, $\sigma^2=1-\rho^2$, $\lambda=\rho^2/(2\sigma^2)$ and $p=1-\alpha$. Put $h(x)=\Pr(|X_k|<a\mid |X_j|=x)$. Differentiating the normal interval probability shows it decreases weakly on $x\ge0$. With $f(v)=h(z_v)$, writing bars for averages, the root contribution is
$$
 \begin{aligned}
 t_j D(\{j\},C_k;\alpha,\beta_k)
 &=t_jw_k\left(\overline f_{[\beta_k,\alpha]}-\overline f_{[0,\beta_k]}\right)\\
 &\ge \frac{t_j^2w_k}{\beta_k}\left(h(b_k)-h(c_j)\right).
 \end{aligned}
$$
Use $f(t_j)$ as an upper bound up to $t_j\le\beta_k$, and $f(\beta_k)$ as an upper bound for the remainder of the left interval and a lower bound on the right. Dividing the conditional density by the marginal gives
$$
 \frac{h(x)}{p}=\frac1\sigma\int_0^a
 e^{-\lambda(x^2+y^2)}\cosh(\rho xy/\sigma^2)\frac{g(y)}p\,dy .
$$
Using $1\le\cosh v\le e^{v^2/2}$ gives lower and upper bounds $\sigma^{-1}e^{-\lambda(x^2+a^2)}$ and $\sigma^{-1}e^{-\lambda x^2(1-a^2/\sigma^2)}$.

For $\alpha\ge\alpha_0$ suppose $a\le A$, $b_k\le B$, $c_j\ge U_*$ and $0<\rho_-\le\rho\le\rho_+<1$. Define $\lambda_\pm$ by substituting $\rho_\pm$ for $\rho$ and set
$$
 H=U_*^2\left(1-\frac{A^2}{1-\rho_+^2}\right)-A^2-B^2 .
$$
When $H>0$ the difference of the two bounds at $b_k$ and $c_j$ is at least $\sigma^{-1}e^{-\lambda(A^2+B^2)}(1-e^{-\lambda H})$. Consequently $G_j\ge p\,g_j$ with
$$
 g_j=\frac{\alpha_0w_j^2w_k}{1-w_k}
 e^{-\lambda_+(A^2+B^2)}(1-e^{-\lambda_-H}). \tag{5}
$$
Use $g_j=0$ if any of these conditions fail.

**Three nearly dependent tests.** Suppose after sign changes $\|\sum l_i u_i\|\le0.02$, $0.8\le l_i\le1$, $0.30\le w_i\le0.37$ and $\alpha\ge0.9$. For each $j$ the inner product with $u_j$ gives a first choice $k$ with $\rho\ge0.39$. Since $0.78\le\|l_ju_j+l_ku_k\|\le1.02$, the signed inner product is negative and
$$
 \rho\le(l_j^2+l_k^2-0.78^2)/(2l_jl_k)\le 1-0.78^2/2<0.70 .
$$
The fraction increases in both variables on the indicated square. Taking $A=z_{0.9}$, $B=z_{0.567}$, $U_*=z_{0.37}$ and endpoints $0.39,0.70$ in (5) gives $H>0.435$ and $g_j>0.001126$.

On $A_{j;k}$ one has $|X_i|<a$ and
$$
 \left|\sum l_i X_i\right|>m(\alpha)=0.8z_{0.37\alpha}-z_{0.63\alpha}-z_\alpha.
$$
Here $m'(\alpha)\ge 1/g(0)-0.8\cdot0.37/g(z_{0.333})>0$. The single-coordinate version of (1) in the slab $|X_i|<a$ bounds the loss by $pG(m(0.9)/0.02)<0.000136p$ (zero for zero variance). Summing (4) gives $F<\alpha-0.0029(1-\alpha)$. This covers, for instance, equal correlations $-0.49994$ with all $l_i=1$. See [interval bounds](../results/pruning-bounds-checks.txt).

## 5. Perturbations of a planar reference

Let $v_i$ be reference unit vectors in a plane at distinct angles modulo $\pi$, with $\|u_i-v_i\|\le\delta$ after sign changes. Write $V_i=\langle v_i,Y\rangle$, $s_{rs}=|\sin(\theta_r-\theta_s)|$ and $b(D)=z_{\alpha w(D)}$. Choose a tolerance $\gamma>0$. At each node with proposed choice $k$, consider every
$$
 L\subseteq T\subseteq U\setminus\{k\},\quad l\in U\setminus(T\cup\{k\}).
$$
For $r\notin T$ put $D_l=U$, let $D_r$ for previously deleted $r$ be the upper set just before its deletion, and put $D_r=T\cup\{r\}$ otherwise. Require for each pair $(T,l)$ some distinct $r,s\notin T$ and $h\in T$ with
$$
 s_{rs}(b(T)-\gamma)>
 s_{hs}(b(D_r)+\gamma)+s_{hr}(b(D_s)+\gamma) \tag{6}
$$
at $\alpha_0$. Both children must pass recursively, and each root needs a tree. Since $-b'(D)=1/(\alpha(g/G)(b(D)))$ increases with $w(D)$, both $D_r,D_s$ strictly contain $T$, and $s_{rs}\le s_{hs}+s_{hr}$, the margin increases with $\alpha$.

At a first mistake, take the actual $T$ and an $l$ failing at $t(U)$ as in Section 3. Then $p_r>t(D_r)$ for each $r\notin T$ by current failure, earlier deletion or maximality. If all errors are at most $\gamma$, then $|V_h|\ge b(T)-\gamma$ while $|V_r|<b(D_r)+\gamma$ and similarly for $s$. Resolving $v_h$ in the planar basis $v_r,v_s$ gives $s_{rs}|V_h|\le s_{hs}|V_r|+s_{hr}|V_s|$, contradicting (6).

Any mistake also implies $T\ne I$, so some $|X_r|<a$. Since $\sum H_j\le1$, a union bound on pairs and (1) for an error projection in this slab give
$$
 \sum_j E[H_j\mathbf1_{B_j}]
 \le\sum_{r,h}\Pr(|X_r|<a,\ |X_h-V_h|>\gamma)
 \le n^2(1-\alpha)G(\gamma/\delta).
$$
Set the bound to zero if $\delta=0$. No independence is used. In (5) take $A=z_{\alpha_0}$, $B=z_{\alpha_0(1-w_k)}$, $U_*=z_{w_j}$ and $\rho_\pm=|\cos(\theta_j-\theta_k)|\pm2\delta$, valid by the triangle inequality for the inner products. Equation (3) yields
$$
 \alpha-F\ge(1-\alpha)\left(\sum_jg_j-n^2 G(\gamma/\delta)\right).
$$

With $\gamma=8\delta$ the [six parameter rows](558-tree-examples.md) give $F<\alpha-0.011(1-\alpha)$ throughout the indicated intervals. The [program](../checks/check_pruning_examples.py) visits every required pair at every accepted split using 192-bit Arb enclosures, and the [output](../results/pruning-examples-checks.txt) records each tree in preorder, passing branch first. Positive definite examples follow by taking $u_i=\sqrt{1-\varepsilon^2}v_i+\varepsilon e_i$ for sufficiently small positive $\varepsilon$ and orthonormal $e_i$ perpendicular to the plane.

At the starting levels and with no perturbation, use $(i,k)=(1,4),(3,2),(5,6)$ for four, five and six lines respectively, numbering from 1. Take a planar sample perpendicular to $v_i$ of length $(b(I\setminus\{i\})-a/10)/s_{ik}$. The program verifies $a<|V_k|<b(I\setminus\{i\})$ and $|V_h|>b(I\setminus\{i,k\})$ for every remaining $h$. Thus $S_0=I\setminus\{i\}$ fails while deleting $k$ gives success. All comparisons persist on an open set of positive probability. This illustrates why (2) alone leaves a gap.
