#set document(title:"Two-sided Gaussian Simes tests at small levels · Addendum",author:"Open Problems with AI",date:datetime(year:2026,month:12,day:13))
#let ink = rgb("#18272c")
#let accent = rgb("#155f60")
#let muted = rgb("#4d6062")
#let root = "https://github.com/FrancisXZhang/open-problems-with-ai/blob/main/statistics/gaussian-simes/"
#let url(path, body) = link(path)[#text(fill:accent,weight:"medium")[#body]]
#let note(path, body) = url(root+"notebook/"+path+".md",body)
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
#set text(font:"Libertinus Serif",size:12.1pt,lang:"en",fill:ink)
#set par(leading:.76em,spacing:1.10em,justify:true)
#show math.equation.where(block:true): set block(above:.80em,below:.80em)
#let path = root + "notebook/262-267/"
#let fragment(file,body) = url(path+file+".md",body)
#text(size:23pt,weight:"bold")[Two-sided Gaussian Simes tests #linebreak() at small levels]
#v(2pt)
#text(size:11pt,fill:accent)[Addendum to Revision 4 #h(5pt) · #h(5pt) Proof outline, pending independent review]
#v(9pt)
What happens when the number of tests grows as the significance level falls? For a centered Gaussian vector $Z$ with unit marginal variances, write $p_i = 2 Phi(-abs(Z_i))$ and order these values increasingly. The proposed range extends the exponent in #note("250-fourteen-fifteenths")[Revision 4] from $14/15$ to $19/20$.

#block(inset:(x:13pt,y:12pt),fill:rgb("#f1f6f5"),stroke:(left:1.6pt+accent),width:100%)[
  #term[Claim for equal weights.] There is an absolute $alpha_0 > 0$ such that, for $0 < alpha <= alpha_0$ and $m <= alpha^(-19/20)$,
  $ Pr( exists k in {1,dots,m} : p_((k)) <= (k alpha)/m ) <= alpha. $
  The correlation matrix may be singular. Both signs of correlation are allowed.
]
For all sufficiently large $m$ the proposed range includes every $0 < alpha <= m^(-20/19)$. The cutoff $alpha_0$ is unknown. The claim gives no guarantee at a prescribed level such as $0.05$.

#term[Nearby coordinates.] Let $w_i > 0$ sum to one and set $sigma_(i j) = sqrt(1-rho_(i j)^2)$. A nonempty set succeeds if every member has $p_i$ at most $alpha$ times the total weight of that set. Denote the probability that at least one set succeeds by $F$. Write
$ a = Phi^(-1)(1-alpha/2), quad V = sum_(i<j) w_i w_j rho_(i j)^2 sigma_(i j). $
The stronger claim in #fragment("267-two-pass")[Note 267] is that for some absolute $c>0$ and all sufficiently small $alpha$,
$ min_i sum_(j: sigma_(i j) <= 10^(-4)) w_j >= alpha^(19/20) quad ==> quad alpha - F >= c a^2 alpha^2 V. $
Every coordinate counts itself. For equal weights this gives the boxed claim. It also allows larger systems. For example, split the tests into equally sized groups with $sigma_(i j)<=10^(-4)$ inside each group. Only the number of groups needs to be at most $alpha^(-19/20)$.

 If $V=0$, all absolute correlations are zero or one. Merging identical two-sided tests leaves independent tests and gives equality.

#term[Why count twice?] With many tests, a rare simultaneous crossing can appear in many different triples. #note("239-triple-obstruction")[Note 239] exhibits failure of the direct sum at exponent $2 sqrt(2)/3$, below $19/20$. The first count uses only triples with a specified unfavorable edge. Its conclusion limits how many strongly correlated pairs can occur in a system close to equality. The second count uses that limit to handle all triples.
#v(1fr)
#minor[Statement and proof in Chinese #h(4pt) #fragment("267-two-pass")[Note 267] #h(1fr) Computational checks #h(4pt) #url(root+"REPRODUCE.md")[Reproduction guide]]

#pagebreak()
#text(size:19pt,weight:"bold")[Two counts and the final comparison]
#v(4pt)
Assume the proposed bound fails along a sequence with $alpha -> 0$, $V>0$ and $F>=alpha-o(a^2 alpha^2 V)$. The grouping argument of #note("256-261/261-local-mass")[Note 261] gives representatives with weights $W_i >= alpha^(19/20)$ and absolute correlations $r_(i j)<0.97$. Let $S$ be the weighted mean of the group radii defined in #note("256-261/256-trimmed-radius")[Note 256]. Summed over groups, the probability that a representative succeeds alone exceeds the corresponding sum for the actual groups by at least $alpha^(1+1/1000) S / 4$.

#term[First count.] Put $x_i = 1 + (log W_i) / (log alpha)$ and call a pair strong if $r_(i j) >= 1/300000$. For $x_i >= x_j$ set
$ J_(i j)=x_i + ((sqrt(x_j)-r_(i j) sqrt(x_i))_+)^2/(1-r_(i j)^2), quad M=sum_("strong pairs") alpha^(J_(i j)-2). $
Use the other ordering by symmetry. A second moment bound gives $M <= alpha^(-0.010-o(1))$. This permits growth. To improve it, #fragment("262-first-count")[Note 262] temporarily increases the total weight used by sets of at least two representatives by $a^2 S$ and slightly relaxes individual thresholds.

At each center, use a strong neighbor $j$ of $i$ only when $rho_(i j) Z_i Z_j > 0$. Give that center its weight divided by the augmented mass of its largest successful local set containing the center, or zero if none exists. After pair corrections, #fragment("263-marked-triples")[Note 263] bounds missing contributions by triples containing a weak or sign-inconsistent edge and a term for the added mass. Integrating over the center projection controls the possible choices of a missing neighbor. In #fragment("264-first-margin")[Note 264] the individual threshold increases cancel in the comparison with the actual groups. Near equality now forces $M <= alpha^(0.049-o(1))$.

#term[Second count.] Return to the original representative thresholds. Write $F_(i j)$ for the probability of success using just representatives $i,j$, keeping their original group weights. Define
$ D = sum_(i<j) (alpha (W_i+W_j)-F_(i j)). $
 #fragment("265-second-count")[Note 265] uses the improved bound on $M$ to control triples and sets with an outside strong pair. For three weakly related tests with a common neighbor, #fragment("266-external-tensor")[Note 266] uses even tensor powers and Cauchy–Schwarz. Each of the two squared norms must retain a factor $D$. The error at this stage is $o(D)$, even if $D$ is tiny.

#term[Transfer.] Coupling the tests to their representatives gives the proposed estimate
$ alpha-F >= D+1/4 alpha^(1+1/1000) S-o(D+alpha^(1+1/1000) S). $
With $T=sum_(i<j) W_i W_j r_(i j)^2$, the pair bounds give $D>=c_1 a^2 alpha^2 T$. Note 261 gives $V<=3T+C S$. These bounds contradict the assumed sequence.

 The six programs check selected inequalities and finite cases. The probability arguments and their combination still require review.
#v(1fr)
#minor[Personal experiment initiated by the repository owner. OpenAI Codex drafted the argument and ran the checks. Credit for prior work belongs to its authors. #url(root+"REFERENCES.md")[References]]
