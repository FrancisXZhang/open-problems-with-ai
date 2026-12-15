**English**　|　[中文](README.zh-CN.md)

# 001 · Two-sided Gaussian Simes tests

[Full paper](../../preprints/001-gaussian-simes/low-dimensions/paper.pdf) · [Source](../../preprints/001-gaussian-simes/low-dimensions/) · [Lean](formal/) · [Replay](REPRODUCE.md) · [Earlier drafts](../../preprints/001-gaussian-simes/)

[Sensor example](#one-decision-from-three-sensors) · [Comparison table](REFERENCES.md#three-tests-in-context) · [Meng’s Corollary 4](REFERENCES.md#connection-to-corollary-4) · [Research notes](notebook/README.md) · [Selected prompts](PROMPTS.md)

<details>
<summary>Contributions</summary>

I chose the question and directed this personal experiment. OpenAI Codex developed the arguments, wrote the manuscript and code, and ran the checks. The [related work](REFERENCES.md) identifies overlapping results. I make no priority claim.

</details>

## One decision from three sensors

Suppose a robot checks motor temperature, vibration and current. When the motor is healthy, each sensor flags 5% of readings. If the three tests are independent and any flag triggers an alarm, the chance of a false alarm in one check is 1 − 0.95³, or about **14.26%**.

The Simes test combines three two-sided p-values into one. **Validity at every level** means that a 5% threshold gives at most a 5% chance of a false alarm, a 1% threshold gives at most 1%, and the same guarantee holds for any threshold chosen in advance. The draft assumes that under normal operation the three test statistics are jointly Gaussian with standard normal margins. Their correlations can have either sign and need not be known.

<details>
<summary>How two readings together trigger a 5% alarm</summary>

Suppose the three p-values, sorted from smallest to largest, are 0.020, 0.030 and 0.800. Simes multiplies each by three divided by its rank, then takes the minimum.

**min(3 × 0.020, 1.5 × 0.030, 0.800) = 0.045**

The smallest p-value, 0.020, exceeds the first cutoff of 0.05/3 (about 0.0167). The second, 0.030, falls below the second cutoff of 2 × 0.05/3 (about 0.0333). Together the two readings trigger an alarm at 5%. At 1% the same readings would give no alarm.

The guarantee covers one check of three prespecified signals. Identifying which signal changed or controlling false alarms over a continuous stream requires further analysis.

</details>

## Research question and results

Let $Z\sim N_m(0,R)$, with $R$ any correlation matrix, possibly singular. Set $p_i=2\Phi(-|Z_i|)$ and sort in increasing order. Does the following hold for every finite $m$ and every $0<\alpha<1$?

$$
\Pr\left(\exists\, k\in\{1,\ldots,m\}:\ p_{(k)}\le k\alpha/m\right)\le\alpha .
$$

**Open here**　For three tests the drafts cover all levels. For four they cover $0<\alpha\le0.05$ and $0.9999\le\alpha<1$. At rank at most two, four tests are covered for every level. The growing row sums result requires sufficiently large $m$. Subsequent rows require sufficiently small $\alpha$. Independent review is pending.

| Draft | Range | Assumption |
| --- | --- | --- |
| [Three tests](notebook/573-576/) | $m=3$, $0<\alpha<1$ | Any correlation matrix |
| [Four tests in a plane](notebook/1230-1231/1231-planar.md) | $m=4$, $0<\alpha<1$ | Rank at most two |
| [Four tests up to 5%](notebook/1046-1062/proof.md) | $m=4$, $0<\alpha\le0.05$ | Any correlation matrix, with equality cases |
| [Four tests](notebook/577-582/) | $m=4$, $0.9999\le\alpha<1$ | Any correlation matrix |
| [Any number of tests](notebook/1063-1073/README.md) | Any weights, levels up to 5% | Absolute correlations at least 0.48. Separate bounds allow some zeros |
| [Two pairs with equal cross correlations](notebook/1224-1229/README.md) | Four tests, all levels | Within-pair absolute correlations at most $0.75$. Includes the singular example with all correlations $-1/3$ |
| [Spectral intervals](notebook/1217-1223/README.md) | Four to six equal weights, all levels | Maximum eigenvalue deviation from 1 of $0.85,0.75,0.70$ respectively. No required zero entries |
| [Two groups of Gaussian tests](notebook/1209-1216/README.md) | Four to six equal weights, all levels | Independent within each group. Cross operator norm up to $0.98$ for two pairs or $0.85$ for five and six tests |
| [Nearly equal singular values](notebook/1206-1208/README.md) | Four equal weights, all levels | Two pairs, independent within each. Equal singular values up to $0.98$ and an explicit tolerance |
| [Two pairs of Gaussian tests](notebook/1196-1205/README.md) | Four equal weights, all levels | Independent within pairs. Largest cross singular value at most $0.9$ or product at most $10^{-4}$ |
| [Three independent tests and a fourth](notebook/1188-1195/README.md) | Four equal weights, all levels | Unrestricted fourth direction. Also covers a triple with absolute correlations at most $10^{-10}$ |
| [Four tests near a standardized sum](notebook/1178-1187/README.md) | All levels, four equal weights | Three orthogonal directions and their standardized sum, each moving by at most $1/250$ in Euclidean distance |
| [Fourth test at zero mass](notebook/1178-1187/1180-three-insertion.md) | Initial slope below one | Three independent tests of equal mass. The added test may lie in their span, excluding exact copies and independence |
| [Adding one correlated test](notebook/1172-1177/README.md) | Initial slope below one, with a lower-dimensional premise | Independent original tests, sum of squared correlations with new test in $(0,4/5]$ |
| [Unequal outside weights](notebook/1157-1171/README.md) | All levels in one case, fixed cap below 1 in the other | One concentrated group and a lower bound on outside shares, or up to two substantial groups and separated outside directions. Fixed outside count bound and sufficiently small total outside weight |
| [A fixed number of exceptions](notebook/1143-1156/README.md) | All levels for sufficiently many equal-weight tests | All but a fixed number of directions near one line, constants unspecified |
| [Two concentrated groups](notebook/1133-1142/README.md) | All levels and arbitrary weights | Sufficiently high absolute correlations within groups, threshold unspecified, arbitrary cross-correlations |
| [Near one line](notebook/1108-1115/README.md) | Every level, arbitrary positive weights and any finite number of tests | Every absolute correlation is at least $1-5\cdot10^{-13}$ |
| [Concentrated groups at small levels](notebook/1098-1107/README.md) | All sufficiently small levels, upper endpoint unspecified | Fixed positive minimum group weight with arbitrary cross-correlations, or more groups with separated representatives |
| [Arbitrary cross-correlations](notebook/1093-1097/README.md) | Two groups, levels from 1% to 95% | Each group weighs at least 1/3, absolute correlations within groups at least 0.99998 |
| [Two dependent groups](notebook/1088-1092/README.md) | Levels up to 5%, each group has weight at least 1/3 | Absolute correlations at least 0.98 within groups and a small explicit cross-correlation bound |
| [Any number and size of groups](notebook/1082-1087/README.md) | Levels up to 5%, independent groups | Equal group weights and absolute correlations at least 0.87 within groups suffice. Unequal weights also covered under stated conditions |
| [Independent Gaussian groups](notebook/1074-1081/README.md) | 48 rank bounds and 22 size bounds | Lower bounds on within-group absolute correlations. Includes a growing-size result |
| [All independent Gaussian triples](notebook/976-982/README.md) | Equal weights, levels up to 5% | Independent groups of at most three, any positive semidefinite correlation matrix in each group |
| [Independent groups of bounded size](notebook/983-990/README.md) | Sufficiently small levels | Arbitrary correlations within groups, sharp asymptotic coefficient |
| [Large systems at fixed levels](notebook/991-995/README.md) | Any fixed level cap below 1 | Bounded independent groups, sufficiently many tests |
| [Graphs of bounded degree](notebook/996-1003/README.md) | Fixed level cap below 1 and sufficiently small individual masses | Quantitative margin and sharp small-level coefficient, bounded weight ratio |
| [Forests, chains, stars](notebook/788-797/README.md) | $0<\alpha<1$, any weights | Acyclic correlation graph with absolute row sums off the diagonal at most $1/4$. Larger bounds for chains and stars |
| [Independent triples](notebook/798-804/README.md) | $0<\alpha<1$, any weights | Three equal correlations in $[-1/5,0]$ per triple after sign flips |
| [Equal negative correlations](notebook/805-817/README.md) | $0<\alpha<1$, any weights | Independent groups of size $n\ge3$, each with common correlation $-r$ and $0\le r\le 1/(2^{38}n+n-1)$ |
| [Unequal correlations in triples](notebook/818-824/README.md) | $0<\alpha<1$ | Independent triples with equal weights within each triple and absolute correlations up to $0.001$ |
| [Bounded groups](notebook/825-832/README.md) | $0<\alpha<1$ | Independent groups of size at most $N$ with equal weights within each group and weak correlations |
| [Dependent pairs](notebook/837-846/README.md) | $0<\alpha<1$, any weights | Nearly coincident pairs with weakly correlated centers and arbitrary dependence among contrasts. Includes singular matrices |
| [Weighted operator norm](notebook/847-852/README.md) | $0<\alpha<1$, any weights | After absolute values and logarithmic weighting, operator norm off the diagonal at most $2^{-72}$ |
| [Signed spectrum and row sums](notebook/853-861/README.md) | Any positive weights | A signed weighted norm for all levels, or an absolute row sum bound depending on the level |
| [Triples up to 0.995](notebook/968-974/README.md) | Equal weights, levels up to 5% | Any positive semidefinite triple with absolute correlations up to 0.995. Independent groups or the stated norm bound |
| [Triples allowing zero correlations](notebook/961-967/README.md) | Equal weights, levels up to 5% | Each correlation within a triple in $[-0.5,0.5]$. Groups independent or subject to the stated norm bound |
| [Either sign within and between triples](notebook/955-960/README.md) | Absolute correlations from 0.2 to 0.5 within triples | Equal weights, levels up to 5% and normalized operator norm up to 0.0001 between triples |
| [Equal weights with correlated triples](notebook/949-954/README.md) | Normalized operator norm up to 0.0001 between triples | Levels up to 5% and each within-group correlation from −0.5 to −0.2 after sign changes |
| [Correlations between triples](notebook/942-948/README.md) | Strong negative correlations within triples, small operator norm between them | Up to 5%, including dense singular examples with arbitrarily many triples |
| [A wider range of negative correlations](notebook/936-941/README.md) | Independent triples, each correlation from −0.5 to −0.2 | Levels up to 5% with arbitrary positive weights and an explicit margin |
| [Unequal correlations at 5%](notebook/930-935/README.md) | Independent triples, all correlations at most −1/3 after sign changes | Up to 5% with arbitrary positive weights, including singular triples |
| [Independent triples up to 10%](notebook/924-929/README.md) | Equal negative correlations within each triple, including −0.5 | Arbitrary positive weights and any finite number of independent groups |
| [Averaging over other triples](notebook/918-923/README.md) | Independent triples with common correlation within each group | All levels down to correlation −0.35 for a largest to smallest weight ratio at most 1.4 |
| [Singular triples](notebook/910-917/README.md) | Two independent normals and their standardized sum | Any number of independent triples at levels up to 0.9315 with equal weights within groups, further cases at all levels |
| [Three equal absolute correlations](notebook/904-909/README.md) | One triple and independent tests, any positive weights | Every feasible sign pattern and strength |
| [Conditional shares for triples](notebook/897-903/README.md) | Independent triples, all levels and positive weights | Equal correlations in $[-1/3,0]$ after sign changes in each group |
| [One radius for all weights](notebook/889-896/README.md) | $0<\alpha<1$, any finite dimension and positive weights | Every eigenvalue of $R$ within $2^{-615}$ of 1 |
| [Keeping the signs](notebook/882-888/README.md) | $0<\alpha<1$, any weights | Signed spectral bound with logarithmic dependence on dimension |
| [Two operator norms](notebook/874-881/README.md) | $0<\alpha<1$, any weights | Separate bounds before and after taking entrywise absolute values |
| [All levels and weights](notebook/869-873/README.md) | $0<\alpha<1$, any weights | Eigenvalues within $2^{-227}(m+1)^{-3/2}$ of 1 |
| [Uniform spectral radius](notebook/862-868/README.md) | $0<\alpha\le\alpha_0<1$, any weights | Each eigenvalue differs from 1 by at most $2^{-199}(1-\alpha_0)^6$ |
| [Growing row sums](notebook/297-300/) | $\alpha\le 1-m^{-1/1500}$ | $\max_i\sum_{j\ne i}\rho_{ij}^2\le m^{1/1500}$ |
| [Two passes](notebook/262-267/) | $m\le\alpha^{-19/20}$ | Any correlation matrix |
| [Local shares](notebook/243-separated.md) | $m\le\alpha^{-21/20}$ | $\sqrt{1-\rho_{ij}^2}\ge\alpha^{1/500}$ for $i\ne j$ |
| [Unequal groups](notebook/277-282/) | $m\le\alpha^{-L}$, fixed $L\ge1$ | Row and eigenvalue bounds after merging |
| [Local weight](notebook/262-267/267-two-pass.md) | Any finite $m$ | $\min_i\sum_{j:\sqrt{1-\rho_{ij}^2}\le10^{-4}} 1\ge m\alpha^{19/20}$ |

[One group](notebook/770-777/README.md) · [Independent groups](notebook/778-787/README.md) · Each group adds one linear combination to independent Gaussian tests. A common small-level interval works if each added weight is at least a fixed fraction of the largest weight.

[Approximate equality](notebook/737-743/README.md) · At fixed rank, a single pair statistic controls the distance from equality across all levels and all finite table sizes.

[Three regimes near level one](notebook/1040-1045/README.md) · The remaining two regimes have matching bounds, with two competing constructions at equal exponents.

[When the level approaches one](notebook/1035-1039/README.md) · Matching bounds when row sums grow and the level approaches one at restricted rates.

[Growing row bounds](notebook/1029-1034/README.md) · A finite exchange identity yields sharp margins for slowly growing row bounds.

[Dense correlation matrices](notebook/1023-1028/README.md) · A sharp limit under a fixed row bound, with a transition at the fourth power.

[Sharp asymptotic margins](notebook/1016-1022/README.md) · The limiting smallest normalized gap for a fixed maximum degree and level.

[A deletion obstruction at every level](notebook/1010-1015/README.md) · A positive integral rules out the proposed deletion step at each fixed level.

[Every single deletion](notebook/1007-1009/README.md) · At 5% even the best deletion can lower the probability. An induction step fails.

[Averaging over deletions](notebook/1004-1006/README.md) · A 5% example disproves an induction step while satisfying Simes strictly.

[Nearly parallel directions](notebook/726-736/README.md) · A pair integral explains how closely spaced directions affect the auxiliary ratio. A separate estimate restricts possible violations in finite block models.

[Adjacent dimensions](notebook/718-725/README.md) · At fixed positive parameters, the difference between the auxiliary minima in dimensions $r-1$ and $r$ is $o(1/r)$.

[Finite auxiliary models](notebook/705-717/README.md) · A small change to the auxiliary objective forces finite support. The bound grows as the change vanishes.

[Interior directions](notebook/699-704/704-projected-kernel.md) · A positive semidefinite matrix constraint for the directions with private noise in the selected auxiliary model.

[Unit directions](notebook/690-698/697-dimension-zero.md) · In the selected auxiliary model, the supported unit vectors form a set of Hausdorff dimension zero if present. The set may still be uncountable.

[A gap in noise levels](notebook/676-689/688-uniform-interior-gap.md) · In the auxiliary minimizer selected from a hypothetical counterexample, all positive private noise levels have a common positive lower bound.

[Near the sphere](notebook/671-675/) · A necessary concentration bound for interior directions converging in norm to a unit vector.

[Second variation](notebook/653-670/) · At the selected minimum, changes of direction weights must satisfy a weighted inequality comparing pairs of times.

[Adding one test](notebook/650-652/) · Small random masses contribute to the second derivative at a repeated test.

[Identical tests](notebook/636-649/) · In the selected minimizing model a unit atom must be isolated up to sign.

[Support of a minimizer](notebook/630-635/) · If a strict counterexample exists, one can choose a limiting model with a positive lower bound on every supported direction’s mean squared correlation.

[Critical scale](notebook/615-629/) · A Brownian bridge formula, an endpoint restriction on minimizers and a bound on the number of tests needed to witness a specified shortfall.

[One dependent block](notebook/607-614/) · Any fixed finite Gaussian block satisfies the inequality at every level after sufficiently many independent tests are added.

[Sparse matrices](notebook/603-606/) · An equivalent asymptotic question for positive definite matrices.

[Projections and limits](notebook/595-602/) · Six necessary lines when all gains vanish in a component with an edge, and a positive bound at fixed rank.

[Central projection](notebook/583-591/) · Strict gain for triangle-free graphs, with a conditional reduction near level one.

[Last three ranks](notebook/567-572/) · $m\ge4$, $1-\alpha\le1/(4096m^4)$. This separate result covers the final three ranks.

[Two factors at 5%](notebook/310-312/) · 13 explicit conditions.

[5% example](../../preprints/001-gaussian-simes/five-percent.pdf) · [Derivation](notebook/268-276/276-five-percent.md) · One model with 1,001 tests and three directions.

[Initial selections](notebook/553-558/) · The last two crossings under arbitrary correlations and an identity for the remaining loss.

[Joint changes of mass and direction](notebook/536-544/) · A necessary second-order condition for a counterexample and two interval checks.

[A finite worst case at fixed rank](notebook/529-535/) · A finite real-weight maximizer and a test for adding any direction.

[Random representatives under arbitrary correlations](notebook/521-528/) · A local comparison and a counterexample to its stronger form at 5%.

[When representatives disagree](notebook/512-520/) · A sharp comparison under conditional independence and an error bound for arbitrary correlations.

[Nearly repeated tests](notebook/498-511/) · All levels for two sufficiently tight groups, each with weight bounded below.

[Early and late crossings](notebook/489-497/) · Two strict bounds and an equivalent question at each fixed level.

[Mean squared correlation](notebook/478-488/) · A bound uniform in the testing level as the mean squared correlation tends to zero.

[Shared Gaussian inputs](notebook/466-477/) · An asymptotic union bound for many low-level Simes tests.

[Crossing at different times](notebook/459-465/) · An asymptotic bound for many small groups with independent noise components.

[Several correlation scales](notebook/448-458/) · A bound with variable cutoffs and a sampling argument.

[Overlapping neighbourhoods](notebook/439-447/) · Each test has its own cutoff.

[Unequal weights](notebook/428-438/) · A bound independent of the smallest weight.

[Nearly identical tests](notebook/417-427/) · A strict gap under a correlation bound.

[Gaussian groups](notebook/406-416/) · A limit formula for a class of large groups.

[First crossings](notebook/398-405/) · A necessary condition for approaching equality under a correlation bound.

[Relative error](notebook/390-397/) · All levels, with an error of order $\max_{i\ne j}|R_{ij}|^{1/9}$.

[Groups on different scales](notebook/383-389/) · A sufficient condition within groups, with arbitrary cross-correlations.

[Many tests from few Gaussian variables](notebook/377-382/) · A rank condition and a limit for signed sums.

[A correlation bound independent of dimension](notebook/370-376/) · All finite $m$ with a fixed noise floor and sufficiently weak correlations.

[Counting correlated pairs](notebook/362-369/) · A sufficient condition for $0<\alpha\le0.05$.

[Correlations of order $1/\log m$](notebook/355-361/) · Any fixed $C>0$ in $|\rho_{ij}|\le C/\log m$ for $i\ne j$.

[An average over pairs](notebook/340-354/) · All $0<\alpha\le a$ for fixed $a<1$ under a dependence condition.

[Two averages at 5%](notebook/331-339/) · Both sums include the diagonal.

[Adding tests](notebook/301-304/) · Arbitrary Gaussian extensions of a specified size under subset bounds.

[Correlations approaching one](notebook/319-324/) · $\alpha\le1-1/\log g$ for sufficiently many groups in one family. · [Earlier group bound](notebook/246-group-range.md)

[Audit guide](GUIDE.md) · [References](REFERENCES.md) · [Initiator’s prompts](PROMPTS.md) · [Catalogue](../../CONTENTS.md)
