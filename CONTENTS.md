**English**　|　[中文](CONTENTS.zh-CN.md)

# Manuscript map

[Overview](overview.pdf) · [History](history.md)

## Statistics

### 001 · Two-sided Gaussian Simes inequality

[Full paper](preprints/001-gaussian-simes/low-dimensions/paper.pdf) · [Source](preprints/001-gaussian-simes/low-dimensions/) · [Lean](statistics/gaussian-simes/formal/) · [Replay](statistics/gaussian-simes/REPRODUCE.md) · [Earlier drafts](preprints/001-gaussian-simes/)

The [drafts](statistics/gaussian-simes/) await independent review. For three tests the drafts cover all levels. For four they cover $0<\alpha\le0.05$ and $0.9999\le\alpha<1$. At rank at most two, four tests are covered for every level. The growing row sums result requires sufficiently large $m$. Subsequent rows require sufficiently small $\alpha$.

| Draft | Range | Extra assumption |
| --- | --- | --- |
| [Three tests](statistics/gaussian-simes/notebook/573-576/) | $m=3$, $0<\alpha<1$ | Any correlation matrix |
| [Four tests in a plane](statistics/gaussian-simes/notebook/1230-1231/1231-planar.md) | $m=4$, $0<\alpha<1$ | Rank at most two |
| [Four tests up to 5%](statistics/gaussian-simes/notebook/1046-1062/proof.md) | $m=4$, $0<\alpha\le0.05$ | Any correlation matrix, with equality cases |
| [Four tests](statistics/gaussian-simes/notebook/577-582/) | $m=4$, $0.9999\le\alpha<1$ | Any correlation matrix |
| [Any number of tests](statistics/gaussian-simes/notebook/1063-1073/README.md) | Any weights, levels up to 5% | Absolute correlations at least 0.48. Separate bounds allow some zeros |
| [Two pairs with equal cross correlations](statistics/gaussian-simes/notebook/1224-1229/README.md) | Four tests, all levels | Within-pair absolute correlations at most $0.75$. Includes the singular example with all correlations $-1/3$ |
| [Spectral intervals](statistics/gaussian-simes/notebook/1217-1223/README.md) | Four to six equal weights, all levels | Maximum eigenvalue deviation from 1 of $0.85,0.75,0.70$ respectively. No required zero entries |
| [Two groups of Gaussian tests](statistics/gaussian-simes/notebook/1209-1216/README.md) | Four to six equal weights, all levels | Independent within each group. Cross operator norm up to $0.98$ for two pairs or $0.85$ for five and six tests |
| [Nearly equal singular values](statistics/gaussian-simes/notebook/1206-1208/README.md) | Four equal weights, all levels | Two pairs, independent within each. Equal singular values up to $0.98$ and an explicit tolerance |
| [Two pairs of Gaussian tests](statistics/gaussian-simes/notebook/1196-1205/README.md) | Four equal weights, all levels | Independent within pairs. Largest cross singular value at most $0.9$ or product at most $10^{-4}$ |
| [Three independent tests and a fourth](statistics/gaussian-simes/notebook/1188-1195/README.md) | Four equal weights, all levels | Unrestricted fourth direction. Also covers a triple with absolute correlations at most $10^{-10}$ |
| [Four tests near a standardized sum](statistics/gaussian-simes/notebook/1178-1187/README.md) | All levels, four equal weights | Three orthogonal directions and their standardized sum, each moving by at most $1/250$ in Euclidean distance |
| [Fourth test at zero mass](statistics/gaussian-simes/notebook/1178-1187/1180-three-insertion.md) | Initial slope below one | Three independent tests of equal mass. The added test may lie in their span, excluding exact copies and independence |
| [Adding one correlated test](statistics/gaussian-simes/notebook/1172-1177/README.md) | Initial slope below one, with a lower-dimensional premise | Independent original tests, sum of squared correlations with new test in $(0,4/5]$ |
| [Unequal outside weights](statistics/gaussian-simes/notebook/1157-1171/README.md) | All levels in one case, fixed cap below 1 in the other | One concentrated group and a lower bound on outside shares, or up to two substantial groups and separated outside directions. Fixed outside count bound and sufficiently small total outside weight |
| [A fixed number of exceptions](statistics/gaussian-simes/notebook/1143-1156/README.md) | All levels for sufficiently many equal-weight tests | All but a fixed number of directions near one line, constants unspecified |
| [Two concentrated groups](statistics/gaussian-simes/notebook/1133-1142/README.md) | All levels and arbitrary weights | Sufficiently high absolute correlations within groups, threshold unspecified, arbitrary cross-correlations |
| [Near one line](statistics/gaussian-simes/notebook/1108-1115/README.md) | Every level, arbitrary positive weights and any finite number of tests | Every absolute correlation is at least $1-5\cdot10^{-13}$ |
| [Concentrated groups at small levels](statistics/gaussian-simes/notebook/1098-1107/README.md) | All sufficiently small levels, upper endpoint unspecified | Fixed positive minimum group weight with arbitrary cross-correlations, or more groups with separated representatives |
| [Arbitrary cross-correlations](statistics/gaussian-simes/notebook/1093-1097/README.md) | Two groups, levels from 1% to 95% | Each group weighs at least 1/3, absolute correlations within groups at least 0.99998 |
| [Two dependent groups](statistics/gaussian-simes/notebook/1088-1092/README.md) | Levels up to 5%, each group has weight at least 1/3 | Absolute correlations at least 0.98 within groups and a small explicit cross-correlation bound |
| [Any number and size of groups](statistics/gaussian-simes/notebook/1082-1087/README.md) | Levels up to 5%, independent groups | Equal group weights and absolute correlations at least 0.87 within groups suffice. Unequal weights also covered under stated conditions |
| [Independent Gaussian groups](statistics/gaussian-simes/notebook/1074-1081/README.md) | 48 rank bounds and 22 size bounds | Lower bounds on within-group absolute correlations. Includes a growing-size result |
| [All independent Gaussian triples](statistics/gaussian-simes/notebook/976-982/README.md) | Equal weights, levels up to 5% | Independent groups of at most three, any positive semidefinite correlation matrix in each group |
| [Independent groups of bounded size](statistics/gaussian-simes/notebook/983-990/README.md) | Sufficiently small levels | Arbitrary correlations within groups, sharp asymptotic coefficient |
| [Large systems at fixed levels](statistics/gaussian-simes/notebook/991-995/README.md) | Any fixed level cap below 1 | Bounded independent groups, sufficiently many tests |
| [Graphs of bounded degree](statistics/gaussian-simes/notebook/996-1003/README.md) | Fixed level cap below 1 and sufficiently small individual masses | Quantitative margin and sharp small-level coefficient, bounded weight ratio |
| [Forests, chains, stars](statistics/gaussian-simes/notebook/788-797/README.md) | $0<\alpha<1$, any weights | Acyclic correlation graph with absolute row sums off the diagonal at most $1/4$. Larger bounds for chains and stars |
| [Independent triples](statistics/gaussian-simes/notebook/798-804/README.md) | $0<\alpha<1$, any weights | Three equal correlations in $[-1/5,0]$ per triple after sign flips |
| [Equal negative correlations](statistics/gaussian-simes/notebook/805-817/README.md) | $0<\alpha<1$, any weights | Independent groups of size $n\ge3$, each with common correlation $-r$ and $0\le r\le 1/(2^{38}n+n-1)$ |
| [Unequal correlations in triples](statistics/gaussian-simes/notebook/818-824/README.md) | $0<\alpha<1$ | Independent triples with equal weights within each triple and absolute correlations up to $0.001$ |
| [Bounded groups](statistics/gaussian-simes/notebook/825-832/README.md) | $0<\alpha<1$ | Independent groups of size at most $N$ with equal weights within each group and weak correlations |
| [Dependent pairs](statistics/gaussian-simes/notebook/837-846/README.md) | $0<\alpha<1$, any weights | Nearly coincident pairs with weakly correlated centers and arbitrary dependence among contrasts. Includes singular matrices |
| [Weighted operator norm](statistics/gaussian-simes/notebook/847-852/README.md) | $0<\alpha<1$, any weights | After absolute values and logarithmic weighting, operator norm off the diagonal at most $2^{-72}$ |
| [Signed spectrum and row sums](statistics/gaussian-simes/notebook/853-861/README.md) | Any positive weights | A signed weighted norm for all levels, or an absolute row sum bound depending on the level |
| [Triples up to 0.995](statistics/gaussian-simes/notebook/968-974/README.md) | Equal weights, levels up to 5% | Any positive semidefinite triple with absolute correlations up to 0.995. Independent groups or the stated norm bound |
| [Triples allowing zero correlations](statistics/gaussian-simes/notebook/961-967/README.md) | Equal weights, levels up to 5% | Each correlation within a triple in $[-0.5,0.5]$. Groups independent or subject to the stated norm bound |
| [Either sign within and between triples](statistics/gaussian-simes/notebook/955-960/README.md) | Absolute correlations from 0.2 to 0.5 within triples | Equal weights, levels up to 5% and normalized operator norm up to 0.0001 between triples |
| [Equal weights with correlated triples](statistics/gaussian-simes/notebook/949-954/README.md) | Normalized operator norm up to 0.0001 between triples | Levels up to 5% and each within-group correlation from −0.5 to −0.2 after sign changes |
| [Correlations between triples](statistics/gaussian-simes/notebook/942-948/README.md) | Strong negative correlations within triples, small operator norm between them | Up to 5%, including dense singular examples with arbitrarily many triples |
| [A wider range of negative correlations](statistics/gaussian-simes/notebook/936-941/README.md) | Independent triples, each correlation from −0.5 to −0.2 | Levels up to 5% with arbitrary positive weights and an explicit margin |
| [Unequal correlations at 5%](statistics/gaussian-simes/notebook/930-935/README.md) | Independent triples, all correlations at most −1/3 after sign changes | Up to 5% with arbitrary positive weights, including singular triples |
| [Independent triples up to 10%](statistics/gaussian-simes/notebook/924-929/README.md) | Equal negative correlations within each triple, including −0.5 | Arbitrary positive weights and any finite number of independent groups |
| [Averaging over other triples](statistics/gaussian-simes/notebook/918-923/README.md) | Independent triples with common correlation within each group | All levels down to correlation −0.35 for a largest to smallest weight ratio at most 1.4 |
| [Singular triples](statistics/gaussian-simes/notebook/910-917/README.md) | Two independent normals and their standardized sum | Any number of independent triples at levels up to 0.9315 with equal weights within groups, further cases at all levels |
| [Three equal absolute correlations](statistics/gaussian-simes/notebook/904-909/README.md) | One triple and independent tests, any positive weights | Every feasible sign pattern and strength |
| [Conditional shares for triples](statistics/gaussian-simes/notebook/897-903/README.md) | Independent triples, all levels and positive weights | Equal correlations in $[-1/3,0]$ after sign changes in each group |
| [One radius for all weights](statistics/gaussian-simes/notebook/889-896/README.md) | $0<\alpha<1$, any finite dimension and positive weights | Every eigenvalue of $R$ within $2^{-615}$ of 1 |
| [Keeping the signs](statistics/gaussian-simes/notebook/882-888/README.md) | $0<\alpha<1$, any weights | Signed spectral bound with logarithmic dependence on dimension |
| [Two operator norms](statistics/gaussian-simes/notebook/874-881/README.md) | $0<\alpha<1$, any weights | Separate bounds before and after taking entrywise absolute values |
| [All levels and weights](statistics/gaussian-simes/notebook/869-873/README.md) | $0<\alpha<1$, any weights | Eigenvalues within $2^{-227}(m+1)^{-3/2}$ of 1 |
| [Uniform spectral radius](statistics/gaussian-simes/notebook/862-868/README.md) | $0<\alpha\le\alpha_0<1$, any weights | Each eigenvalue differs from 1 by at most $2^{-199}(1-\alpha_0)^6$ |
| [Growing row sums](statistics/gaussian-simes/notebook/297-300/) | $\alpha\le 1-m^{-1/1500}$ | $\max_i\sum_{j\ne i}\rho_{ij}^2\le m^{1/1500}$ |
| [Two passes](statistics/gaussian-simes/notebook/262-267/) | $m\le\alpha^{-19/20}$ | None |
| [Local shares](statistics/gaussian-simes/notebook/243-separated.md) | $m\le\alpha^{-21/20}$ | $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for $i\ne j$ |
| [Unequal groups](statistics/gaussian-simes/notebook/277-282/) | $m\le\alpha^{-L}$, fixed $L\ge1$ | Row and eigenvalue bounds after merging |
| [Local weight](statistics/gaussian-simes/notebook/262-267/267-two-pass.md) | Any finite $m$ | $\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} 1\ge m\alpha^{19/20}$ |

[One group](statistics/gaussian-simes/notebook/770-777/README.md) · [Independent groups](statistics/gaussian-simes/notebook/778-787/README.md) · Each group adds one linear combination to independent Gaussian tests. A common small-level interval works if each added weight is at least a fixed fraction of the largest weight.

[Approximate equality](statistics/gaussian-simes/notebook/737-743/README.md) · At fixed rank, a single pair statistic controls the distance from equality across all levels and all finite table sizes.

[Three regimes near level one](statistics/gaussian-simes/notebook/1040-1045/README.md) · The remaining two regimes have matching bounds, with two competing constructions at equal exponents.

[When the level approaches one](statistics/gaussian-simes/notebook/1035-1039/README.md) · Matching bounds when row sums grow and the level approaches one at restricted rates.

[Growing row bounds](statistics/gaussian-simes/notebook/1029-1034/README.md) · A finite exchange identity yields sharp margins for slowly growing row bounds.

[Dense correlation matrices](statistics/gaussian-simes/notebook/1023-1028/README.md) · A sharp limit under a fixed row bound, with a transition at the fourth power.

[Sharp asymptotic margins](statistics/gaussian-simes/notebook/1016-1022/README.md) · The limiting smallest normalized gap for a fixed maximum degree and level.

[A deletion obstruction at every level](statistics/gaussian-simes/notebook/1010-1015/README.md) · A positive integral rules out the proposed deletion step at each fixed level.

[Every single deletion](statistics/gaussian-simes/notebook/1007-1009/README.md) · At 5% even the best deletion can lower the probability. An induction step fails.

[Averaging over deletions](statistics/gaussian-simes/notebook/1004-1006/README.md) · A 5% example disproves an induction step while satisfying Simes strictly.

[Nearly parallel directions](statistics/gaussian-simes/notebook/726-736/README.md) · A pair integral explains how closely spaced directions affect the auxiliary ratio. A separate estimate restricts possible violations in finite block models.

[Adjacent dimensions](statistics/gaussian-simes/notebook/718-725/README.md) · At fixed positive parameters, the difference between the auxiliary minima in dimensions $r-1$ and $r$ is $o(1/r)$.

[Finite auxiliary models](statistics/gaussian-simes/notebook/705-717/README.md) · A small change to the auxiliary objective forces finite support. The bound grows as the change vanishes.

[Interior directions](statistics/gaussian-simes/notebook/699-704/704-projected-kernel.md) · A positive semidefinite matrix constraint for the directions with private noise in the selected auxiliary model.

[Unit directions](statistics/gaussian-simes/notebook/690-698/697-dimension-zero.md) · In the selected auxiliary model, the supported unit vectors form a set of Hausdorff dimension zero if present. The set may still be uncountable.

[A gap in noise levels](statistics/gaussian-simes/notebook/676-689/688-uniform-interior-gap.md) · In the auxiliary minimizer selected from a hypothetical counterexample, all positive private noise levels have a common positive lower bound.

[Near the sphere](statistics/gaussian-simes/notebook/671-675/) · A necessary concentration bound for interior directions converging in norm to a unit vector.

[Second variation](statistics/gaussian-simes/notebook/653-670/) · At the selected minimum, changes of direction weights must satisfy a weighted inequality comparing pairs of times.

[Adding one test](statistics/gaussian-simes/notebook/650-652/) · Small random masses contribute to the second derivative at a repeated test.

[Identical tests](statistics/gaussian-simes/notebook/636-649/) · In the selected minimizing model a unit atom must be isolated up to sign.

[Support of a minimizer](statistics/gaussian-simes/notebook/630-635/) · If a strict counterexample exists, one can choose a limiting model with a positive lower bound on every supported direction’s mean squared correlation.

[Critical scale](statistics/gaussian-simes/notebook/615-629/) · A Brownian bridge formula, an endpoint restriction on minimizers and a bound on the number of tests needed to witness a specified shortfall.

[One dependent block](statistics/gaussian-simes/notebook/607-614/) · Any fixed finite Gaussian block satisfies the inequality at every level after sufficiently many independent tests are added.

[Sparse matrices](statistics/gaussian-simes/notebook/603-606/) · An equivalent asymptotic question for positive definite matrices.

[Projections and limits](statistics/gaussian-simes/notebook/595-602/) · Six necessary lines when all gains vanish in a component with an edge, and a positive bound at fixed rank.

[Central projection](statistics/gaussian-simes/notebook/583-591/) · Strict gain for triangle-free graphs, with a conditional reduction near level one.

[Last three ranks](statistics/gaussian-simes/notebook/567-572/) · $m\ge4$, $1-\alpha\le1/(4096m^4)$. This separate result covers the final three ranks.

[Two factors at 5%](statistics/gaussian-simes/notebook/310-312/) · 13 explicit conditions.

[5% example](preprints/001-gaussian-simes/five-percent.pdf) · [Derivation](statistics/gaussian-simes/notebook/268-276/276-five-percent.md) · One model with 1,001 tests and three directions.

[Initial selections](statistics/gaussian-simes/notebook/553-558/) · The last two crossings under arbitrary correlations and an identity for the remaining loss.

[Joint changes of mass and direction](statistics/gaussian-simes/notebook/536-544/) · A necessary second-order condition for a counterexample and two interval checks.

[A finite worst case at fixed rank](statistics/gaussian-simes/notebook/529-535/) · A finite real-weight maximizer and a test for adding any direction.

[Random representatives under arbitrary correlations](statistics/gaussian-simes/notebook/521-528/) · A local comparison and a counterexample to its stronger form at 5%.

[When representatives disagree](statistics/gaussian-simes/notebook/512-520/) · A sharp comparison under conditional independence and an error bound for arbitrary correlations.

[Nearly repeated tests](statistics/gaussian-simes/notebook/498-511/) · All levels for two sufficiently tight groups, each with weight bounded below.

[Early and late crossings](statistics/gaussian-simes/notebook/489-497/) · Two strict bounds and an equivalent question at each fixed level.

[Mean squared correlation](statistics/gaussian-simes/notebook/478-488/) · A bound uniform in the testing level as the mean squared correlation tends to zero.

[Shared Gaussian inputs](statistics/gaussian-simes/notebook/466-477/) · An asymptotic union bound for many low-level Simes tests.

[Crossing at different times](statistics/gaussian-simes/notebook/459-465/) · An asymptotic bound for many small groups with independent noise components.

[Several correlation scales](statistics/gaussian-simes/notebook/448-458/) · A bound with variable cutoffs and a sampling argument.

[Overlapping neighbourhoods](statistics/gaussian-simes/notebook/439-447/) · Each test has its own cutoff.

[Unequal weights](statistics/gaussian-simes/notebook/428-438/) · A bound independent of the smallest weight.

[Nearly identical tests](statistics/gaussian-simes/notebook/417-427/) · A strict gap under a correlation bound.

[Gaussian groups](statistics/gaussian-simes/notebook/406-416/) · A limit formula for a class of large groups.

[First crossings](statistics/gaussian-simes/notebook/398-405/) · A necessary condition for approaching equality under a correlation bound.

[Relative error](statistics/gaussian-simes/notebook/390-397/) · All levels, with an error of order $\max_{i\ne j}|R_{ij}|^{1/9}$.

[Groups on different scales](statistics/gaussian-simes/notebook/383-389/) · A sufficient condition within groups, with arbitrary cross-correlations.

[Many tests from few Gaussian variables](statistics/gaussian-simes/notebook/377-382/) · A rank condition and a limit for signed sums.

[A correlation bound independent of dimension](statistics/gaussian-simes/notebook/370-376/) · All finite $m$ with a fixed noise floor and sufficiently weak correlations.

[Counting correlated pairs](statistics/gaussian-simes/notebook/362-369/) · A sufficient condition for $0<\alpha\le0.05$.

[Correlations of order $1/\log m$](statistics/gaussian-simes/notebook/355-361/) · Any fixed $C>0$ in $|\rho_{ij}|\le C/\log m$ for $i\ne j$.

[An average over pairs](statistics/gaussian-simes/notebook/340-354/) · All $0<\alpha\le a$ for fixed $a<1$ under a dependence condition.

[Two averages at 5%](statistics/gaussian-simes/notebook/331-339/) · Both sums include the diagonal.

[Adding tests](statistics/gaussian-simes/notebook/301-304/) · Arbitrary Gaussian extensions of a specified size under subset bounds.

[Correlations approaching one](statistics/gaussian-simes/notebook/319-324/) · $\alpha\le1-1/\log g$ for sufficiently many groups in one family. · [Earlier group bound](statistics/gaussian-simes/notebook/246-group-range.md)

- [Computational checks](statistics/gaussian-simes/REPRODUCE.md) · [Audit guide](statistics/gaussian-simes/GUIDE.md)
- [Research notes](statistics/gaussian-simes/notebook/) · [References](statistics/gaussian-simes/REFERENCES.md) · [Initiator’s prompts](statistics/gaussian-simes/PROMPTS.md)
