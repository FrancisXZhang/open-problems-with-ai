#set document(title:"The two-sided Gaussian Simes inequality at small levels",author:"Open Problems with AI",date:datetime(year:2026,month:12,day:13))
#let ink = rgb("#18272c")
#let accent = rgb("#155f60")
#let muted = rgb("#4d6062")
#let root = "https://github.com/FrancisXZhang/open-problems-with-ai/blob/main/statistics/gaussian-simes/"
#let url(path, body) = link(path)[#text(fill:accent,weight:"medium")[#body]]
#let note(path, body) = url(root+"notebook/"+path+".md",body)
#let book = ("217-standalone","218-global-count","219-three-weights","220-selective-triples","221-group-count","222-group-loss","223-halfplus","224-partner-pairs","225-triangle-cost","226-weak-support","227-all-groups","228-four-fifths")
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
#text(size:11pt,fill:accent)[Proof outline · Revision 2 #h(6pt) · #h(6pt) Partial result, pending independent review]
#v(8pt)
How often does a combined test reject when every null hypothesis is true? Simes’ rule compares the $k$th smallest $p$-value with $(k alpha)/m$. Under independence the probability of rejection is exactly $alpha$ when all null hypotheses hold. Does the same upper bound survive arbitrary Gaussian dependence for two-sided tests?

#block(inset:(x:13pt,y:12pt),fill:rgb("#f1f6f5"),stroke:(left:1.6pt+accent),width:100%)[
  #term[Proposed bound.] Let $Z$ be a centered Gaussian vector with $m$ unit-variance coordinates. Allow either sign of correlation and any rank. Write $p_i = 2 Phi(-abs(Z_i))$ and order the values increasingly. The draft claims there is an absolute $alpha_0>0$ such that, whenever $0<alpha<=alpha_0$ and $m<=alpha^(-0.8)$,
  $ Pr( exists k in {1,dots,m} : p_((k)) <= (k alpha)/m ) <= alpha. $
]
The cutoff $alpha_0$ is unknown. For all sufficiently large $m$, the claim would cover every $0<alpha<=m^(-5/4)$. It gives no guarantee at a prescribed fixed level such as $0.05$.

#term[Weighted claim.] Assign weights $w_i >= w_0 = alpha^gamma$ with $gamma=4/5$ and $sum_i w_i=1$. A nonempty set $S$ succeeds if every member satisfies $p_i<=alpha w(S)$, where $w(S)=sum_(i in S) w_i$. Let $F$ be the probability of some success. For $a=Phi^(-1)(1-alpha/2)$, $r_(i j)=abs(rho_(i j))$ and $sigma_(i j)=sqrt(1-r_(i j)^2)$, we propose an absolute $c>0$ such that
$ alpha-F >= c a^2 alpha^2 V, quad V=sum_(i<j) w_i w_j r_(i j)^2 sigma_(i j). $
Equal weights recover the Simes event by taking the $k$ smallest values. The bound gives strict inequality whenever a correlation has absolute value strictly between zero and one.

#term[Equality.] Exact copies, including sign reversals, have identical $p$-values. Combining their weights preserves $F$ and $V$ since a successful set meeting one copy can include them all. If $V=0$, only independent tests remain after this step. Forcing a single $p$-value to zero and conditioning on the others gives the weighted equality $F=alpha$ by #ref(217)[Note 217, §5].

#term[Reduction.] As $V<=1/2$, we need only treat sequences $alpha arrow.r 0$ on which $F>=alpha-a^2 alpha^2$. We group nearly identical directions (§2), estimate the deficit on one representative per group (§§3–4), then compare the two rules on the same sample (§5).

#term[Context.] The problem goes back to #url("https://doi.org/10.1093/biomet/73.3.751")[R. J. Simes (1986)]. For the small-level Gaussian setting, compare the share and pair arguments of #url("https://arxiv.org/abs/2611.02513")[Xianyang Zhang (2026)], especially Appendices A and C. See also #url("https://arxiv.org/abs/2611.40273")[Zijian Wei (2026)] for bounds on the global-null rejection probability.

#v(1fr)
#rule()
#minor[The initiator chose the question. OpenAI Codex drafted the argument and ran the initial checks. Credit for prior work belongs to its authors. This project makes no priority claim. #linebreak()
This outline uses technical estimates from the linked Chinese notes. #linebreak()
#ref(228)[Main draft · Note 228] #h(12pt) #url(root+"GUIDE.md")[Audit guide] #h(12pt) #url(root+"REPRODUCE.md")[Reproduction] #h(12pt) #url(root+"REFERENCES.md")[References]]
#pagebreak()
#set par(leading:.55em,spacing:.8em)
#part[2][Counting correlated pairs before merging]
Let $G(x)=2 Phi(-x)$, $g(x)=2 phi(x)$ with $phi$ the standard normal density, $a=G^(-1)(alpha)$, $z(q)=G^(-1)(alpha q)$ and $lambda(r)=(1-r)/(1+r)$. All errors in exponents are uniform as $alpha arrow.r 0$. By Gaussian tail bounds $a^K=alpha^(-o(1))$ for fixed $K$. We use $K,k>0$ for absolute constants.

#term[Local comparison.] Successful sets are closed under unions. Distribute one unit over the largest successful set of mass $q$ in shares $w_i/q$. Fix a coordinate $i$. After sign changes, conditional on $x=abs(Z_i)$ the absolute projections are $abs(r_(i j) x+V_j)$, with a centered Gaussian residual vector independent of $x$ and $sigma_(i j)^2=op("Var")(V_j)=1-r_(i j)^2$.

Keep only positive projections with slope at least $(2a)^(-2)$, retaining the weights. Let $Q(x)$ be the largest successful mass containing $i$, zero if absent, and $X$ its first positive location. Then $Q$ is nondecreasing and $Q(X)>=G(X)/alpha$. Define
$ Delta = 1 - integral_X^infinity g(x)/(alpha Q(x)) dif x, quad D_i=bb(E) Delta, quad P_i=G(b_i)/alpha, $
where $b_i$ is a median of $X$. Monotonicity gives $Delta>=0$. The early contributions with $x<X$ and the concentration of $X$ are estimated in #ref(217)[Note 217, §2]. The near-equality hypothesis suffices for
$ sum_i w_i D_i <= K a^4 alpha, quad bb(E) abs(X-b_i) <= K a^2 D_i. $

#term[Groups.] Put $d=a^(-6)$, $h=a^(-10)$ and $W_i(u)=sum_(j : sigma_(i j)<=u) w_j$. For retained slopes with $sigma_(i j)>d$ let $T_(i j)$ denote the band
$ b_i sqrt(lambda(r_(i j))) - 4h <= V_j / sigma_(i j) <= b_i sqrt(lambda(r_(i j))) - 3h. $
A band hit either increases $Q$ just after $X$ or contributes to the shortfall $Delta$. For standardized residuals between the band’s upper edge plus $2h$ and $4a$, mixing with an independent copy gives each coordinate probability at least $k h^2/a$ to land in its band. The resulting truncated mass comparison gives $0.9 W_i(3d)<=P_i<=2 W_i(d)$. Summing the single-partner bound of #ref(221)[Note 221, §§1–4] over the neighborhood shows that $sigma_(i j)<=d$ implies $W_i(d) sigma_(i j)<=K a^K alpha$. Since $sigma$ is a distance between the rank-one projectors up to scale, this forces transitivity. Every group $C$ of weight $W_C$ and diameter $s_C$ satisfies $W_C s_C<=K a^K alpha$.

#term[Count.] Take the member of each group minimizing $D_i$ as representative. Use $i,j$ for representatives, $W_i$ for group weights, $x_i=1+(log W_i)/(log alpha)$ and $delta=10^(-5)$. Call pairs with $r_(i j)>=delta$ strong. Define
$ E_(i j)=max(x_i,x_j)+lambda(r_(i j)) min(x_i,x_j), quad M=max(1,sum_(i<j : r_(i j)>=delta) alpha^(E_(i j)-2)). $
#ref(224)[Note 224] proves $M<=alpha^(-o(1))$. Orient strong pairs toward the lighter partner. Group one row’s outgoing partners in cells of width $1/log(1/alpha)$ by exponent $y$ and correlation $r$. For $Y=sum_j(W_j/W_i) bold(1)_(T_(i j))$ over one such cell, the group band estimate controls $bb(E) min(1,Y)$ by $K a^K (D_i+alpha^100)$. Using a single partner gives $E_(i j)>=2-o(1)$ and hence $r_(i j)<0.81$.

For a cell of $N$ partners, the number of ordered pairs among them near mutual correlation $t>=delta$ is at most $min(N^2,2 M alpha^(2-2y/(1+t)-o(1)))$. Its geometric mean bound is linear in $N$. For $t<delta$ use $N^2<=N alpha^(1-y-o(1))$. A Gaussian sum bounds the joint band hits. The resulting estimates and Cauchy–Schwarz give
$ bb(E) Y^2<=bb(E) Y (1+sqrt(M) alpha^(1/40-o(1))), quad
  bb(E) Y <= (2+sqrt(M) alpha^(1/40-o(1))) bb(E) min(1,Y). $
Multiplying by $W_i$, summing and dividing by $alpha$ gives $M<=1+alpha^(-o(1))(2+sqrt(M) alpha^(1/40-o(1)))$. Absorption gives the claimed count before any change to the tests.
#pagebreak()
#set par(leading:.62em,spacing:.94em)
#part[3][From pairs to triples]
For a set $S$ of representatives, let $A_S$ indicate rejection using only those tests with weights $W_i$ unchanged. Set $A_emptyset=0$. Define
$ B_T=sum_(S subset.eq T) (-1)^(abs(T)-abs(S)) A_S, quad P_(i j)=-bb(E) B_({i,j}), quad D=sum_(i<j)P_(i j). $
For $A$ the rejection indicator on all representatives put $H=A-sum_(abs(T)<=2)B_T$. Then the rejection probability is $F_"rep"=alpha-D+bb(E) H$.

#term[Pair deficit.] Write $x=x_i<=y=x_j$, $r=r_(i j)$, $t=alpha W_i$, $u=alpha W_j$, $v=t+u$ and $L(l,v)=Pr(p_i<=l,p_j<=v)$. Direct enumeration gives $P_(i j)=L(t,v)+L(u,v)-L(v,v)$. The ratio $L(l,v)/l$ is nonincreasing in $l$ because the conditional absolute Gaussian tail increases with $abs(Z_i)$. Thus $P_(i j)>=0$. For weak pairs $P_(i j)>=k a^2 r^2 t u$. For strong pairs #ref(225)[Note 225, §1] proves
$ P_(i j)>=alpha^(J_(i j)+o(1)), quad J_(i j)=y+ (max(0,sqrt(x)-r sqrt(y)))^2/(1-r^2) <= E_(i j). $
The lower bound integrates the derivative of the conditional tail over an interval of length $k/a$ ending at the smaller of the high quantile and $(G^(-1)(v))/r$.

#term[Positive errors.] If $N$ singletons succeed and $N_2$ counts successful pairs with both singleton tests failing, then $H=A-N+binom(N,2)-N_2$. For $N>=3$, $H<=binom(N,3)$. Otherwise positive error requires a successful set of at least three with no successful singleton or pair. #ref(225)[Note 225, §2] bounds $H$ by a sum of nonnegative triple contributions $C_T$. It allocates mass by products of three weights when every member has less than a quarter of the total. Otherwise failure of the leading pair forces one of their values into a short interval.

Order a triple by exponents $x<=y<=z$. Write $a_i=(1+sum_(j!=i)r_(i j))^(-1)$ within this triple and $b=sum_i a_i$. For any choice of signs the covariance satisfies $theta^top Sigma theta<=sum_i theta_i^2/a_i$. Exponential tilting with $theta_i=a_i l_i$ at positive thresholds $l_i$ preserves all marginal variances, even in the singular case. On the simultaneous tail, the inverse likelihood ratio is at most $exp(-sum_i a_i l_i^2/2)$. Integrating the three contributions gives
$ bb(E) C_T <= alpha^(min(a_1 x+a_2 y+a_3 z,(b-1)x+z)-o(1)). $

#term[Counting triples.] In each parameter cell let $N_(i j)$ count possible ordered pairs at positions $i,j$. The triangle count is at most $sqrt(N_12 N_13 N_23)$ by Cauchy–Schwarz on the three incidence matrices. For two strong pairs bound their counts by $2D alpha^(-J_(i j)-o(1))$ and use the global count or the total weight for the third. Alternatively fix one strong pair and count possible third members. The #url(root+"notebook/checks/audit_four_fifths_triples.py")[integer certificate] for #ref(225)[Note 225, §§4–5] verifies a gap of $1/100$ in the limiting exponents using the better bound. Compactness retains half the gap. Summing over all triples containing a strong pair gives $o(D)$.
#pagebreak()
#set par(leading:.67em,spacing:.95em)
#part[4][Signed terms on weakly correlated sets]
Call a set weak if every pair in it is weak. Put $I={i:p_i<=alpha}$ and let $cal(E)$ be the event that $I$ contains a strong pair. The support of $B_T$ lies in $T subset.eq I$. Keep the signed sum $U$ of $B_T$ over all weak sets with $3<=abs(T)<60$. If $cal(E)$ fails and $abs(I)<60$, inclusion–exclusion gives $H=U$. In general #ref(226)[Note 226, §2] gives
$ H <= U + sum_("strong triples") C_T
    + bold(1)_(cal(E)) sum_("weak sets") R_T + K N_60, $
where the second sum has the same range as $U$, $R_T=abs(B_T)+bold(1)_(abs(T)=3) C_T$ and $N_60$ counts weak 60-sets within $I$.

#term[Cancellation.] For a weak set of size $k$ in this range, write $L,M,S$ for its largest, second largest and smallest weights at distinct positions. Nonzero $B_T$ requires every member to have $p_i<=k alpha L$. Pairing subsets that differ by the lightest member forces at least one coordinate into an interval of length $alpha S$ with at most $k 2^k$ possible choices. The support under independence has probability at most $K_k alpha^k L^(k-1) S$.
Both the expectation and its first derivative along the correlation interpolation vanish at independence, by the weighted equality and sign symmetry. A second derivative bound on this support gives
$ abs(bb(E) B_T)<= K_k (alpha^k L^(k-1) S)^(theta_k) sum_(i<j in T) r_(i j)^2, quad
 theta_k=1/(1+(k-1)delta)-0.001. $
Summing over the other $k-2$ members for each fixed pair gives $bb(E) U=o(D)$.

#term[When a strong pair is present.] A strong pair inside $I$ can meet the weak set or lie entirely outside it. In the first case, choose an outside member and its strongest connection $r$ to $T$. In the second case with no such connection, take an outside strong pair of correlation magnitude $r$. Gaussian tilting bounds the expected contribution of $R_T$ on the specified outside tail event by
$ alpha^(b-o(1)) (L S+(L M S)^(2/3)). $
The exponent is $b=k+h_k(r)-k(k-1)delta$ in the first case and $b=k+2/(1+r)-k(k+3)delta$ in the second. Here $h_k(r)=(1-k r)^2/(1-k r^2)$ for $k r<1$ and zero otherwise. A short interval abutting zero needs care. If the largest test succeeds alone, all subsets containing it cancel in $B_T$. Otherwise its own value has to fall in a second short interval, unless it already supplies the first. See #ref(226)[Note 226, §§3–4] for the joint estimate and the comparison with the relevant pair deficit.

#term[The tail.] If the maximum absolute correlation $mu>=alpha^2$, a signed Gaussian sum bounds $bb(E) N_60$ by $alpha^(60/(1+59delta)-60gamma-o(1))=o(D)$. For $0<mu<alpha^2$, full-matrix interpolation on the remainder $H-U$ retains a factor $mu^2$ in its second derivative. Together these estimates give $F_"rep"<=alpha-D+o(D)$. The independent case has equality.
#pagebreak()
#part[5][Replacing all groups on the same sample]
For this section let $s_i$ be the largest distance from a member of group $i$ to its representative. Put $B=alpha a sum_i W_i s_i$. We compare the original rule with the rule that puts every group’s mass on its representative. The latter need not satisfy the near-equality assumption.

#term[Gain.] For a nontrivial group $i$, take $abs(Z_i)$ in $[z(W_i),z(W_i)+s_i/4]$. Conditional on this value, with probability $1-o(1)$ there is no nonempty set of outside groups of total weight $V'$ whose representatives all have $p_j<=2 alpha(W_i+V')$. For $V'<=W_i$ use a single outside hit. For $Q/2<V'<=Q$ with $V'>W_i$, the sum of $min(1,2W_j/Q)$ over representatives with $p_j<=4alpha Q$ must reach one. Write $x=x_i$ and $u=1+(log Q)/(log alpha)$. By the pair count of §2, the exponent for the expected contribution near correlation $r$ on strong pairs is at least
$ 2-x+(max(0,sqrt(u)-r sqrt(x)))^2/(1-r^2)-u lambda(r)-o(1). $
Completing the square bounds the main term below by $2-x-x/9$. Equality at zero would require $x=1.8$, $r=1/2$ and $u=0.8$, inconsistent with $u>=1$. Compactness gives a uniform gap. Weak pairs need only the dimension bound.

A proper subset of group $i$ faces a threshold increase of at least $w_0/(2 a W_i)$, much larger than $a s_i$. With fixed positive conditional probability the farthest member misses the full group threshold as well. The new representative succeeds alone. These events for different groups are disjoint by the outside restriction, giving total gain at least $k B$.

#term[Loss.] On a lost rejection some group omits its representative from an original successful set. This forces a projection difference of at least $w_0/(2a)$. If all $s_i<alpha^0.81$, the loss is $o(B)$ by a Gaussian tail. Otherwise $B>=a alpha^2.61$. Outside a set of probability at most $alpha^100$, a participating member ensures that its representative meets the same threshold after replacing $p_i$ by $p'_i=p_i/(1+eta_i)$ with $eta_i=200a^2 s_i$.

A single participating group cannot cause loss since $eta_i W_i=o(w_0)$. Choose a smallest relaxed successful set among those of size at least two and let its weight be $Q$. Some original representative has $alpha Q<p_i<=(1+eta_i)alpha Q$. For size at least three, removing this member forces a second $p'_j/alpha$ into $(Q-W_i,Q]$. For size two the other original value lies just above its singleton threshold. #ref(227)[Note 227, §§3–5] uses these intervals for pairs and weak sets, and the triple estimates of §§3–4 for sets containing a strong pair. The total loss is $o(B+D)$.

Hence $alpha-F>=D+k B-o(D+B)$. Comparing the original directions with their representatives as in #ref(228)[Note 228, §3] gives $a^2 alpha^2 V<=K(D+B)$, proving the proposed estimate subject to the linked arguments.
#v(1fr)
#rule()
#minor[*Verification scope.* The #url(root+"REPRODUCE.md")[checks] include continuous parameter boxes, finite sample configurations and eight real-algebra queries for this revision. The analytic proof still requires independent review.]
