#set document(title:"The two-sided Gaussian Simes inequality at small levels",author:"Open Problems with AI",date:datetime(year:2026,month:12,day:13))
#let ink = rgb("#18272c")
#let accent = rgb("#155f60")
#let muted = rgb("#4d6062")
#let root = "https://github.com/FrancisXZhang/open-problems-with-ai/blob/main/statistics/gaussian-simes/"
#let url(path, body) = link(path)[#text(fill:accent,weight:"medium")[#body]]
#let note(path, body) = url(root+"notebook/"+path+".md",body)
#let book = ("217-standalone","218-global-count","219-three-weights","220-selective-triples","221-group-count","222-group-loss","223-halfplus")
#let ref(n, body) = note(book.at(n - 217),body)
#let minor(body) = text(size:9.6pt,fill:muted)[#body]
#let rule() = line(length:100%,stroke: .4pt + rgb("#94afaf"))
#let part(n,title) = block(above:0pt,below:12pt)[#text(size:18pt,weight:"bold")[#text(fill:accent)[#n] #h(5pt) #title]]
#let term(title) = text(weight:"bold",fill:accent)[#title #h(2pt)]
#set page(paper:"a4",margin:(x:23mm,y:24mm),header:[
  #minor[#smallcaps[Open Problems with AI] #h(1fr) Statistics #h(6pt) / #h(6pt) 001]
  #v(-4pt)
  #rule()
],footer:[
  #rule()
  #v(-4pt)
  #minor[Research draft #h(5pt) · #h(5pt) 13 December 2026 #h(1fr) #context counter(page).display("1 / 1",both:true)]
])
#set text(font:"Libertinus Serif",size:11.4pt,lang:"en",fill:ink)
#set par(leading:.7em,spacing:1.01em,justify:true)
#show math.equation.where(block:true): set block(above:.58em,below:.58em)
#text(size:24pt,weight:"bold")[The two-sided Gaussian Simes inequality #linebreak() at small levels]
#v(3pt)
#text(size:11pt,fill:accent)[Proof outline #h(6pt) · #h(6pt) Partial result, pending independent review]
#v(8pt)
How often does a combined test reject when every null hypothesis is true? Simes’ rule compares the $k$th smallest $p$-value with $(k alpha)/m$. Under independence the probability of rejection is exactly $alpha$ when all null hypotheses hold. Does the same upper bound survive arbitrary Gaussian dependence for two-sided tests?

#block(inset:(x:13pt,y:12pt),fill:rgb("#f1f6f5"),stroke:(left:1.6pt+accent),width:100%)[
  #term[Proposed bound.] Let $Z$ be a centered Gaussian vector with $m$ unit-variance coordinates. Allow either sign of correlation and any rank. Write $p_i = 2 Phi(-abs(Z_i))$ and order the values increasingly. The draft claims there is an absolute $alpha_0>0$ such that, whenever $0<alpha<=alpha_0$ and $m<=alpha^(-0.505)$,
  $ Pr( exists k in {1,dots,m} : p_((k)) <= (k alpha)/m ) <= alpha. $
]
The cutoff $alpha_0$ is unknown. For all sufficiently large $m$, the claim would cover every $0<alpha<=m^(-200/101)$. It gives no guarantee at a prescribed fixed level such as $0.05$.

#term[Why weights enter.] Assign weights $w_i >= w_0 = alpha^gamma$ with $gamma=101/200=0.505$ and $sum_i w_i=1$. A nonempty set $S$ succeeds if every member satisfies $p_i<=alpha w(S)$, where $w(S)=sum_(i in S) w_i$. Let $F$ be the probability that some set succeeds. We aim to show $F<=alpha$. Equal weights recover the displayed claim by taking the $k$ smallest values. Weights allow two coincident tests to be combined without changing any other threshold.

#term[Reduction.] Suppose there are strict violations along a sequence $alpha arrow.r 0$. At each level choose a violation with the fewest coordinates. Two perfectly correlated or anticorrelated coordinates have equal $p$-values. Merging them preserves rejection, since a successful set meeting either can include both. Thus all distinct pairs have $r_(i j)=abs(rho_(i j))<1$.

#term[Outline.] A local comparison bounds how many pairs can be strongly correlated (§2). Merging a group of nearly identical tests then gives a strict gain (§3), forcing every such group to be a singleton. Finally we compare the reduction in rejection due to pairs with the error from larger sets (§§4–5).

#term[Context.] The problem goes back to #url("https://doi.org/10.1093/biomet/73.3.751")[R. J. Simes (1986)]. For the small-level Gaussian setting, compare the share and pair arguments of #url("https://arxiv.org/abs/2611.02513")[Xianyang Zhang (2026)], especially Appendices A and C. See also #url("https://arxiv.org/abs/2611.40273")[Zijian Wei (2026)] for bounds on the global-null rejection probability.

#v(1fr)
#rule()
#minor[The initiator chose the question. OpenAI Codex drafted the argument and ran the initial checks. Credit for prior work belongs to its authors. This project makes no priority claim. #linebreak()
This outline uses technical estimates from the linked Chinese notes. #linebreak()
#ref(223)[Main draft · Note 223] #h(12pt) #url(root+"GUIDE.md")[Audit guide] #h(12pt) #url(root+"REPRODUCE.md")[Reproduction] #h(12pt) #url(root+"REFERENCES.md")[References]]
#pagebreak()
#set par(leading:.55em,spacing:.8em)
#part[2][Counting correlated pairs before merging]
Let $G(x)=2 Phi(-x)$, $g(x)=2 phi(x)$ with $phi$ the standard normal density, $a=G^(-1)(alpha)$, $z(q)=G^(-1)(alpha q)$ and $lambda(r)=(1-r)/(1+r)$. All errors in exponents are uniform as $alpha arrow.r 0$. By Gaussian tail bounds $a^K=alpha^(-o(1))$ for fixed $K$. We use $K,k>0$ for absolute constants.

#term[Local comparison.] Successful sets are closed under unions. Distribute one unit over the largest successful set of mass $q$ in shares $w_i/q$. Fix a coordinate $i$. After sign changes, conditional on $x=abs(Z_i)$ the absolute projections are $abs(r_(i j) x+V_j)$, with a centered Gaussian residual vector independent of $x$ and $sigma_(i j)^2=op("Var")(V_j)=1-r_(i j)^2$.

Keep only positive projections with slope at least $(2a)^(-2)$, retaining the weights. Let $Q(x)$ be the largest successful mass containing $i$, zero if absent, and $X$ its first positive location. Then $Q$ is nondecreasing and $Q(X)>=G(X)/alpha$. Define
$ Delta = 1 - integral_X^infinity g(x)/(alpha Q(x)) dif x, quad D_i=bb(E) Delta, quad P_i=G(b_i)/alpha, $
where $b_i$ is a median of $X$. Monotonicity gives $Delta>=0$. The early contributions with $x<X$ and the concentration of $X$ are estimated in #ref(217)[Note 217, §2]. A strict violation implies
$ sum_i w_i D_i <= K a^4 alpha, quad bb(E) abs(X-b_i) <= K a^2 D_i. $

#term[Groups.] Put $d=a^(-6)$, $h=a^(-10)$ and $W_i(u)=sum_(j : sigma_(i j)<=u) w_j$. For retained slopes with $sigma_(i j)>d$ let $T_(i j)$ denote the band
$ b_i sqrt(lambda(r_(i j))) - 4h <= V_j / sigma_(i j) <= b_i sqrt(lambda(r_(i j))) - 3h. $
A band hit either increases $Q$ just after $X$ or contributes to the shortfall $Delta$. For standardized residuals between the band’s upper edge plus $2h$ and $4a$, mixing with an independent copy gives each coordinate probability at least $k h^2/a$ to land in its band. The resulting truncated mass comparison gives $0.9 W_i(3d)<=P_i<=2 W_i(d)$. Summing the single-partner bound of #ref(221)[Note 221, §§1–4] over the neighborhood shows that $sigma_(i j)<=d$ implies $W_i(d) sigma_(i j)<=K a^K alpha$. Since $sigma$ is a distance between the rank-one projectors up to scale, this forces transitivity. Every group $C$ of weight $W_C$ and diameter $s_C$ satisfies $W_C s_C<=K a^K alpha$.

#term[Count.] In each group take a representative minimizing $D_i$. Write $x_C=1+(log W_C)/(log alpha)$, $r_(C B)$ for the representatives’ absolute correlation and
$ E_(C B)=max(x_C,x_B)+lambda(r_(C B)) min(x_C,x_B). $
For $delta=0.001$, #ref(221)[Note 221, §§5–6] and #ref(218)[Note 218, §§1–2] give
#math.equation(block:true,numbering:"(1)")[$ M=max(1,sum_(C<B : r_(C B)>=delta) alpha^(E_(C B)-2)) <= alpha^(-o(1)). $] <count>
Each term then gives $E_(C B)>=2-o(1)$, so $r_(C B)<=gamma+o(1)<0.51$. These estimates use representatives for counting only. The tests themselves have yet to be merged.

To see the role of the second moment, orient each pair toward the lighter partner and group the outgoing partners by weight exponent and correlation in cells of width $1/log(1/alpha)$. In one cell at $C$, set $Y=sum_B (W_B/W_C) bold(1)_(T_(i j))$ for the corresponding representatives. The band estimate controls $bb(E) min(1,Y)$ by $K a^K (D_i+alpha^100)$. Joint band hits cost more when the partners are weakly correlated. For strongly correlated partners the sum defining $M$ bounds their number. The resulting estimate
$ bb(E) Y^2<=bb(E) Y (1+M alpha^(0.005-o(1))) $
and Cauchy–Schwarz bound $bb(E) Y$ by $(2+M alpha^(0.005-o(1))) bb(E) min(1,Y)$. Multiplying by $W_C$, summing the cells and dividing by $alpha$ gives $M<=alpha^(-o(1))+M alpha^(0.005-o(1))$. This proves (1) by absorption.
#pagebreak()
#set par(leading:.65em,spacing:.94em)
#part[3][Comparing actual rejections under a merge]
Suppose $C$ has several members. Move its full weight $W$ to its representative $i$, leaving all other tests unchanged. Work on the same Gaussian sample before and after the move. Write $s=max_(k in C) sigma_(i k)>0$. Then $W s<=K a^K alpha$ and $s<=alpha^(0.495-o(1))$.

#term[Gain.] For $x=abs(Z_i)$ in $[z(W),z(W)+s/4]$, with residual probability $1-o(1)$ no outside projection reaches $a$. Indeed $x<1.23 a$. For outside representatives in a small cell near correlation $r$, the tail bound costs an exponent $f(r)=(1-1.23r)^2/(1-r^2)$. By (1) and the dimension bound, the exponent for their number is at most $b(r)=min(0.51,3.02/(1+r)-2)$, up to $o(1)$. There is a uniform positive gap $f(r)-b(r)$ on $[0,0.51]$. The small diameters extend the conclusion to each entire group.

After orienting members toward $i$, all members of $C$ are within $10 a s$ of $x$ with residual probability $1-o(1)$. No proper subset can succeed since
$ z(W-w_0)-z(W)>=w_0/(2a W) >> a s. $
For a member at distance $s$, the residual is at most $-s/2$ with fixed positive probability. That member misses $z(W)$ while the merged representative clears it. Integration over the interval gives a gain of at least $k s a alpha W$.

#term[Loss.] On a lost rejection, any previously successful set of weight $q$ must meet $C$ but omit $i$. Some member $k$ satisfies $abs(Z_k)>=z(q)$ while $abs(Z_i)<z(q+w_0)$, since otherwise adding $i$ and replacing the group preserves success. If $s<alpha^0.51$, the threshold gap $w_0/(2a)$ and the Gaussian difference bound make the loss $o(s a alpha W)$.

Otherwise the gain is at least $k a alpha^2.015$ and $W<=alpha^0.48$. Outside an event of probability $alpha^100$ or less, the within-group differences in absolute projections are bounded by $40a$ times their respective diameters, using $s$ for $C$. Comparing $z(q)-z(q+w_0)$ with $40a s$ gives $q>=w_0/(160a^2 s)>=q_0=alpha^0.012$. Put $epsilon=alpha^0.47$. Denote by $V$ the sum of the *full* weights of outside groups $B$ represented in this set. Their representatives and that of $C$ obey
$ V>=q_0/2, quad q<p_C/alpha<=q+epsilon, quad W_B-epsilon<p_B/alpha<=q+epsilon. $

#term[Summation.] For distinct outsiders $B,D$, set $c_(B D)=9/(3+2(r_(C B)+r_(C D)+r_(B D)))$. A Gaussian sum bounds the probability that all three representatives have $p<=2alpha$ by $alpha^(c_(B D)-o(1))$. #ref(222)[Note 222, §3] combines this bound with (1) to obtain
$ sum_(B,D) W_B W_D alpha^(c_(B D)) <= alpha^(2.053-o(1)). $
When all $W_B<=V/2$, the participating ordered products sum to at least $V^2/2$. The loss is at most $alpha^(2.029-o(1))$ after division by $q_0^2$ up to constants. Otherwise some $B$ has $L=W_B>V/2$. Write $u=V-L$. Both $p_C/alpha$ and $p_B/alpha$ lie in $[L-2epsilon,L+u+2epsilon]$.
If $u<=epsilon$, two intervals of length $5epsilon$ and a bivariate density estimate give $o(alpha^2.015)$ after summing over $B$. For $b/2<u<=b$ with $u>epsilon$, weight the other outside participants $D$ by $2W_D/b$ and multiply by $4W_B/q_0$. The restriction on $p_C/alpha$ now uses the fixed interval with right endpoint $L+b+2epsilon$. A Gaussian tilt gives an extra factor $O(b/q_0)$, canceling the inverse scale in the weights. See #ref(222)[Note 222, §4] for the resulting $alpha^(2.029-o(1))$ bound. A merged system therefore still violates the bound, contradicting minimality. Hence (1) holds for the original tests.
#pagebreak()
#set par(leading:.7em,spacing:1.02em)
#part[4][A deficit for pairs and a bound for triples]
For a subset $S$, let $A_S$ indicate rejection using only those tests with their original weights. Define $A=A_([m])$, $A_emptyset=0$ and
$ B_T=sum_(S subset.eq T) (-1)^(abs(T)-abs(S)) A_S, quad P_(i j)=-bb(E) B_({i,j}), quad D=sum_(i<j) P_(i j). $
Inclusion–exclusion and uniform marginal $p$-values give the exact identity
$ F=alpha-D+bb(E) H, quad H=A-sum_(abs(T)<=2) B_T. $

#term[Pair deficit.] Put $t=alpha w_i$, $u=alpha w_j$, $v=t+u$ and $J(l,v)=Pr(p_i<=l,p_j<=v)$. Direct enumeration gives
$ P_(i j)=J(t,v)+J(u,v)-J(v,v). $
The ratio $J(l,v)/l$ is nonincreasing in $l$ since the conditional absolute Gaussian tail increases with $abs(Z_i)$. Hence $P_(i j)>=0$. Integrating its conditional derivative on a quantile interval of length at least $k/a$ gives the bounds in #ref(217)[Note 217, §5] with the constants of #ref(223)[Note 223, §1].
$ P_(i j)>= k_delta a^(-1) alpha^(E_(i j)) quad (r_(i j)>=delta), quad
  P_(i j)>= k a^2 r_(i j)^2 t u quad (r_(i j)<=0.02). $

#term[Triple events.] Let $N$ count successful singletons and $J_2$ count successful pairs whose members both miss their singleton thresholds. Then $H=A-N+binom(N,2)-J_2$. Positive contributions require at least three successful singletons or a successful set with no successful singleton or pair. For the latter, #ref(217)[Note 217, §6] splits the mass among triples, distinguishing whether a single weight reaches one quarter of the successful mass.

#term[Singular triples.] Order a triple by decreasing weights, writing $x<=y<=z$ for their exponents $1+(log w_i)/(log alpha)$. Set $a_i=(1+sum_(j!=i) r_(i j))^(-1)$ within this triple and $c=sum_i a_i$. For any choice of signs let $Y$ be the signed vector with covariance $Sigma$. By $2 abs(u v)<=u^2+v^2$,
$ theta^top Sigma theta <= sum_i theta_i^2/a_i. $
For positive thresholds $b_i$ take $theta_i=a_i b_i$. Tilting by $exp(theta^top Y-(theta^top Sigma theta)/2)$ preserves each marginal variance. On $Y_i>=b_i$ for all $i$ the likelihood ratio is at least $exp(sum_i a_i b_i^2/2)$. The original probability is at most its reciprocal times the tilted probability. Summing over eight signs needs no inverse covariance.

The three bounds for a fixed triple are $alpha^(C_j-o(1))$, respectively, with
$ C_1=a_1 x+a_2 y+a_3 z, quad C_2=(c-2)x+y+z >= C_1, quad C_3=(c-1)x+z. $
For the first bound use the singleton thresholds. For the second take a dyadic scale $Q$ with successful mass in $(Q/2,Q]$. Distinct ordered products of three weights sum to at least a constant times $Q^3$ within the set. Dividing by this sum and using the common threshold $z(Q)$ gives a bound proportional to $alpha^c Q^(c-3) w_1 w_2 w_3$ up to powers of $a$. Use $Q>=w_1$ and $c<=3$.
 For the last, put $L=w_1$. One of the two largest members must have $p_l/alpha>w_1+w_2$. Under the tilt with all three thresholds $G^(-1)(4alpha L)$, the density of $p_l/alpha$ on $[L,4L]$ is at most $K/L$. Integrating $w_3/max(p_l/alpha-w_1-w_2,w_0)$ costs at most $K (1+log(1/alpha)) w_3/L$, as detailed in #ref(223)[Note 223, §2].
#pagebreak()
#part[5][Summing the error and checking the claim]
#term[Triples with a strong pair.] A pair is strong if $r_(i j)>=delta$. Let $e,f,g$ denote $E_12,E_13,E_23$, respectively, assigning $+infinity$ to weak pairs in this paragraph. For a triple with at least one strong pair set
$ B=min cases(
  e+min(z-1,f-2,g-2),
  f+min(y-1,e-2,g-2),
  g+min(x-1,e-2,f-2).) $
For example, fix pair $12$ and take a small cell in all six parameters. The number of choices for the third member is bounded by $alpha^(-min(z-1,f-2,g-2)-o(1))$ using the total weight and (1). The other two comparisons follow by permutation.

The #url(root+"notebook/checks/audit_halfplus_triples.py")[integer calculation] in #ref(219)[Note 219, §§3–4], with the ranges enlarged in #ref(223)[Note 223, §2], gives $min(C_1,C_3)>=B+1/50$ when all finite exponents $e,f,g$ are at least 2. It uses directed rounding on boxes with $1<=x<=y<=z<=1.51$ and correlations in $[0,0.51]$. Across the seven nonempty choices of strong pairs, 16,926 terminal boxes meet the bound and 1,208 are excluded by the premises.

By compactness the gap remains at least $1/100$ under the uniform condition $E_(i j)>=2-o(1)$ on strong pairs. For each cell choose a pair attaining the minimum at one point. The exponents vary by $o(1)$ throughout the cell. After summing over third members, its contribution per fixed pair is at most $alpha^(E_(i j)+1/100-o(1))=o(P_(i j))$. Only a power of $log(1/alpha)$ cells is needed. Summing gives $o(D)$.

#term[Remaining terms.] Put $mu=max_(i!=j) r_(i j)$. Independence gives equality if $mu=0$. For $mu>0$, #ref(220)[Note 220] with the comparisons in #ref(223)[Note 223, §3] gives the following three estimates.

- For $mu<=0.02$, expand the signed terms $B_T$ through order 15. The expectation and its first derivative in the correlation perturbation vanish at independence for $abs(T)>=2$. The second derivative bounds and the remainder requiring at least 16 active tests give $bb(E) H<=o(D)$ even as $mu arrow.r 0$.
- For $0.02<mu<=0.22$, retain signed triples whose three pairs are weak. A discrepancy in this comparison requires a fourth $p$-value at most $alpha$. For four weakly correlated coordinates put $nu=1/(1+3delta)$. The exponent $4nu-gamma(3-nu)$ exceeds $2(1+gamma)/(1+0.02)$. If the fourth coordinate introduces a strong pair, use $nu=1/(1+2delta+7r/4)$, where $r$ is the largest absolute correlation of the four. Now $4nu-gamma(3-nu)>2/(1+r)$. The resulting error sums to $o(D)$ by #ref(220)[Note 220, §4].
- For $mu>0.22$, weak triples cost at most $alpha^(3/(1+2delta)-gamma-o(1))$. Since $3/(1+2delta)-gamma>2(1+gamma)/(1+0.22)$, the pair attaining $mu$ alone dominates this error.

Thus the proposed estimates give $F<=alpha-D+o(D)<alpha$ along a strict violation sequence, a contradiction. The dimension restriction enters both the group comparison and the bounds on the higher-order terms. Removing it would require additional estimates.

#v(1fr)
#rule()
#minor[*Verification scope.* The #url(root+"REPRODUCE.md")[replay script] checks twelve stored outputs. Seven real-algebra queries return “unsat”. The Gaussian estimates, uniform limits and reductions to finite computations still need independent review. The general conjecture remains unresolved in this project.]
