**English**　|　[中文](history.zh-CN.md)

# History

[Catalogue](CONTENTS.md)

## 2026-12-15

**001 · [Research draft, revision 2](preprints/001-gaussian-simes/low-dimensions/paper.pdf)**

The rewritten paper leads with unrestricted triples at every level. Section 2 identifies [overlapping work](statistics/gaussian-simes/REFERENCES.md). Section 15 separates numerical reproduction from formal verification. The paper, overview and reading guides now have separate language editions. [Citation information](preprints/001-gaussian-simes/low-dimensions/README.md#citation) is available.

**001 · [Archived first draft](https://github.com/FrancisXZhang/open-problems-with-ai/blob/4e06c9164e789df22f58cd1c17bba619652cf83b/preprints/001-gaussian-simes/low-dimensions/paper.pdf)**

The article brings together the three-test proof, both unrestricted four-test end intervals and the all-level planar argument. It includes 43 supporting notes, [replay instructions](statistics/gaussian-simes/REPRODUCE.md) and [partial Lean verification](statistics/gaussian-simes/formal/). [Notes 1230–1231](statistics/gaussian-simes/notebook/1230-1231/) include a separate extension of the two-pair model. The general problem remains open here.

**001 · [Two pairs with a shared direction](statistics/gaussian-simes/notebook/1224-1229/README.md)**

All levels are covered when the two within-pair correlations are in $[-0.75,0.75]$ and the four cross correlations are equal. This includes the singular case with all correlations $-1/3$. A comparison estimate gives a small explicit neighborhood. The general conjecture remains unresolved here and the drafts await independent review.

**001 · [Spectral intervals](statistics/gaussian-simes/notebook/1217-1223/README.md)**

Averaging over signed permutations gives a coefficient bound in every finite dimension. Interval checks cover all levels when the eigenvalues lie in $[0.15,1.85]$ for four tests, $[0.25,1.75]$ for five or $[0.30,1.70]$ for six. Mixed signs are allowed. The general conjecture remains unresolved here and the drafts await independent review.

**001 · [Two groups of Gaussian tests](statistics/gaussian-simes/notebook/1209-1216/README.md)**

With independence within each group, the two-pair bound now allows any second singular value up to the first, which may reach $0.98$. The bound for five and six tests is $0.85$ for every split. A limiting argument covers tight clusters of unbounded size with restricted representatives. These drafts await independent review.

**001 · [Nearly equal singular values](statistics/gaussian-simes/notebook/1206-1208/README.md)**

A cosine expansion handles all rotations for two pairs with equal cross singular values up to $0.98$. The draft also gives a small explicit allowance for unequal singular values. Independent review is pending.

**001 · [Two pairs of Gaussian tests](statistics/gaussian-simes/notebook/1196-1205/README.md)**

For four tests independent within each pair, the new all-level draft covers a largest cross singular value up to $0.9$ or a product of singular values up to $10^{-4}$. It includes rank-one cross-correlation at the singular boundary. The proofs and interval programs await independent review.

**001 · [Three independent tests and an arbitrary fourth](statistics/gaussian-simes/notebook/1188-1195/README.md)**

The all-level draft now allows any fourth direction when the first three tests are independent. The proof uses a Bernstein recurrence, a comparison along one correlation and a separate argument near exact copies. A perturbation bound also permits three pairwise absolute correlations up to $10^{-10}$ within a triple. Independent review is pending.

**001 · [Three tests and their standardized sum](statistics/gaussian-simes/notebook/1178-1187/README.md)**

For four equal weights, a neighborhood of three independent normals and their standardized sum now has an all-level draft. Two calculations check the middle range. Separately, for the initial derivative when adding a test to three independent equal masses, the squared projection can reach one. Both arguments await independent review.

**001 · [Adding one correlated test](statistics/gaussian-simes/notebook/1172-1177/README.md)**

For the derivative at zero added mass, the sufficient upper bound on the squared projection increases from one third to four fifths. This requires the Simes inequality for the replacement tables. Two programs verify the bounded part of the shifted normal estimate. The analytic argument awaits independent review.

**001 · [Unequal outside weights](statistics/gaussian-simes/notebook/1157-1171/README.md)**

For a fixed bound on the outside count and sufficiently small total outside weight, one draft permits vanishing outside shares at a controlled rate for all levels. A second permits arbitrary shares with one or two substantial concentrated groups, separated outside directions and a fixed level cap below one. Constants are unspecified. Both drafts await independent review.

**001 · [A fixed number of exceptions](statistics/gaussian-simes/notebook/1143-1156/README.md)**

For any fixed number of exceptions, the proof draft allows those directions to be arbitrary. The remaining tests must be sufficiently concentrated and, in the equal-weight version, sufficiently numerous. Both thresholds depend on the number of exceptions and remain unquantified.

**001 · [Two concentrated groups at all weights and levels](statistics/gaussian-simes/notebook/1133-1142/README.md)**

The new draft handles the simultaneous limit of one group weight tending to zero and the level tending to one. A single within-group condition now covers all weights and levels. Its numerical threshold is unknown. The analytic proof awaits independent review.

**001 · [Two groups of arbitrary weights](statistics/gaussian-simes/notebook/1123-1132/README.md)**

The draft removes the minimum group weight for two sufficiently concentrated groups at levels up to any fixed upper limit below one. The correlation threshold is unknown. Twenty-four algebra checks and finite examples cover selected steps. The proof awaits independent review.

**001 · [Two concentrated groups at every level](statistics/gaussian-simes/notebook/1116-1122/README.md)**

With weights bounded below for both groups, a single within-group condition covers every level with unrestricted cross-correlations. The draft gives existence of the threshold. Its value is unknown. Fourteen polynomial implications were checked, and the proof still needs independent review.

**001 · [Near one line at all levels](statistics/gaussian-simes/notebook/1108-1115/README.md)**

For every finite number of tests and all positive weights, the same lower bound $1-5\cdot10^{-13}$ on all absolute correlations covers the entire level interval. The draft includes rational checks, real-algebra queries and finite tests of the interval construction. The argument awaits independent review.

**001 · [Concentrated groups at small levels](statistics/gaussian-simes/notebook/1098-1107/README.md)**

With group weights bounded below, one within-group condition covers all sufficiently small levels with arbitrary cross-correlations. Under a separation condition the number of groups can grow. These drafts give no numerical level cutoff. Z3 checks 21 polynomial implications. The probability arguments await independent review.

**001 · [Unscaled group means](statistics/gaussian-simes/notebook/1093-1097/README.md)**

The two-group draft permits arbitrary cross-correlations under strong within-group conditions. Two programs check all 52 parameter choices. A separate extension to more groups uses a finite-dimensional result with its equality cases. The arguments await independent review.

**001 · [Two groups with weak cross-correlations](statistics/gaussian-simes/notebook/1088-1092/README.md)**

The draft allows small nonzero cross-correlations of either sign between two groups under explicit conditions on their weights and internal correlations. A six-test example has canonical correlation one. The argument still needs independent review.

**001 · [Any number and size of independent groups](statistics/gaussian-simes/notebook/1082-1087/README.md)**

At levels up to 5%, the proof draft covers arbitrarily many independent groups of any finite size and rank when their total weights agree and within-group absolute correlations are at least 0.87. Other conditions allow unequal group weights. Independent review is pending.

**001 · [Independent Gaussian groups](statistics/gaussian-simes/notebook/1074-1081/README.md)**

Two proof drafts treat arbitrarily many independent groups. One bounds the rank of each group. The other averages over outside observations and bounds group size. For equal weights at levels up to 5%, absolute correlations of at least 0.60 within each group suffice for groups of up to 100 tests. The general conjecture remains unresolved.

**001 · [Row bounds for any number of tests](statistics/gaussian-simes/notebook/1063-1073/README.md)**

At levels up to 5%, a proof draft allows arbitrary weights if all absolute correlations are at least 0.48. Other sufficient conditions permit some zeros. Two programs check the 0.48 case using interval and integer arithmetic respectively. The general conjecture remains unresolved here.

**001 · [Four Gaussian tests at levels up to 5%](statistics/gaussian-simes/notebook/1046-1062/README.md)**

A computer-assisted proof draft covers arbitrary correlations, including singular matrices. Equality requires that the distinct groups of identical p-values be independent. Eight scripts accompany the draft. The analytic argument awaits independent review.

**001 · [Three regimes near level one](statistics/gaussian-simes/notebook/1040-1045/README.md)**

A distributional limit gives the other two regimes under the existing growth restrictions. On the critical line, the best asymptotic coefficient can differ between the maximum-degree and row sum of squares constraints.

**001 · [When the level approaches one](statistics/gaussian-simes/notebook/1035-1039/README.md)**

A product distribution and the quadratic term of an entropy bound sharpen the estimated gap when the level approaches one. Matching examples require an additional relation between the two growth rates.

**001 · [Growing row bounds](statistics/gaussian-simes/notebook/1029-1034/README.md)**

An exact identity pairs the two possible orders of adding two tests. The draft uses it to determine the best asymptotic coefficient for slowly growing row bounds. The finite identity was checked on 485 mass configurations.

**001 · [Dense correlation matrices](statistics/gaussian-simes/notebook/1023-1028/README.md)**

The new draft permits every correlation to be nonzero under a fixed bound on the sum of powers of absolute correlations in each row. At integer bounds the sharp limiting coefficient drops when the power increases past four.

**001 · [Sharp asymptotic margins](statistics/gaussian-simes/notebook/1016-1022/README.md)**

The draft derives the best asymptotic coefficient at each fixed level for bounded-degree correlation graphs. Matching examples use one weakly correlated pair with copies and an independent exterior. The starting dimension is unknown.

**001 · [A deletion obstruction at every level](statistics/gaussian-simes/notebook/1010-1015/README.md)**

At each fixed level between zero and one, positive definite examples defeat every single deletion with equal redistribution. An integral with a positive integrand determines the sign. The examples satisfy the original Simes inequality.

**001 · [Every single deletion](statistics/gaussian-simes/notebook/1007-1009/README.md)**

In a 512-test positive definite example at 5%, deleting any one test and redistributing the same level equally lowers the rejection probability. Every probability stays below 5%. This rules out the proposed induction step even when the correlation matrix is known.

**001 · [Averaging over deletions](statistics/gaussian-simes/notebook/1004-1006/README.md)**

Deleting a uniformly chosen test and redistributing the same total level need not increase the rejection probability on average. The examples satisfy Simes strictly. The draft includes a positive definite example at 5% and an analytic family starting at 16 tests.

**001 · [Graphs of bounded degree](statistics/gaussian-simes/notebook/996-1003/README.md)**

A connected-set expansion gives a quantitative bound for graphs of bounded degree and weights with bounded ratio. The sharp small-level coefficient is $4\log 2$. Note 300 already gives a qualitative equal-weight conclusion for a broader class of large systems.

**001 · [Large systems at fixed levels](statistics/gaussian-simes/notebook/991-995/README.md)**

With independent groups of bounded size, the proof draft covers all levels up to any fixed cap below 1 once the number of tests is sufficiently large. It gives no numerical starting size.

**001 · [Independent groups of bounded size](statistics/gaussian-simes/notebook/983-990/README.md)**

For each fixed maximum group size, the draft gives a positive level cutoff uniform in the number of independent groups and their internal correlation matrices. Under the normalization of Note 989 the sharp asymptotic coefficient is $4\log 2$. The cutoff is not numerical.

**001 · [All independent Gaussian triples](statistics/gaussian-simes/notebook/976-982/README.md)**

For equal weights and levels up to 5%, the draft removes the last restriction on correlations within independent groups of size at most three. It characterizes equality and treats correlations arbitrarily close to 1 by comparing a pair with two copies of one member.

**001 · [A direct six-test check](statistics/gaussian-simes/notebook/975/975-angular-audit.md)**

For one family of two independent singular triples at level 5%, angular integration gives a rejection probability below 0.0495 as the largest absolute correlation runs from 0.995 to 1.

**001 · [Triples up to 0.995](statistics/gaussian-simes/notebook/968-974/README.md)**

At levels up to 5%, the draft extends the equal-weight result to independent Gaussian triples with absolute correlations up to 0.995. The proof pairs two directions of the most correlated pair. A separate bound permits limited dependence between groups.

**001 · [Correction to the paired density estimate](statistics/gaussian-simes/notebook/961-967/962-paired-density.md)**

Two substitutions in the first version of Note 962 missed a factor. Section 1 now splits the derivative estimate into three cases. Section 2 gives the complete substitution. The script checks the additional endpoints. The statement of Note 966 is unchanged.

**001 · [Triples allowing zero correlations](statistics/gaussian-simes/notebook/961-967/README.md)**

For equal weights and levels up to 5%, each correlation inside independent triples may range from −0.5 to 0.5. The bound for dependence between groups uses the root mean square of the largest absolute correlation in each triple.

**001 · [Either sign within and between triples](statistics/gaussian-simes/notebook/955-960/README.md)**

The draft removes the sign restriction within triples. The same margin holds with equal weights, levels up to 5%, absolute correlations between 0.2 and 0.5 within groups and normalized operator norm at most 0.0001 between groups.

**001 · [A larger range of dependence between triples](statistics/gaussian-simes/notebook/949-954/README.md)**

For equal weights, the sufficient bound on the normalized operator norm between groups increases to 0.0001. The draft treats the two-group terms and the first triangle term separately before estimating the remaining series.

**001 · [Correlations between triples](statistics/gaussian-simes/notebook/942-948/README.md)**

The draft gives a small operator norm bound for correlations between triples at levels up to 5%. For equal weights and correlations within each triple from −0.5 to −0.2, the bound is independent of the number of groups. The examples include singular matrices with all entries nonzero.

**001 · [Three unequal correlations from −0.5 to −0.2](statistics/gaussian-simes/notebook/936-941/README.md)**

For independent triples at levels up to 5%, the draft compares the gain and loss at the same threshold ratio. This covers three unequal correlations in the stated range with arbitrary positive weights.

**001 · [Unequal negative correlations](statistics/gaussian-simes/notebook/930-935/README.md)**

At levels up to 5%, the draft covers independent Gaussian triples whose three correlations can all be made at most −1/3 by sign changes. This includes singular triples with three distinct correlations.

**001 · [Independent triples including the singular endpoint](statistics/gaussian-simes/notebook/924-929/README.md)**

At levels up to 10%, the draft covers independent triples with arbitrary positive weights and equal correlations from −0.5 to 0 within each group. Deleting whole groups avoids inverting a singular correlation matrix.

**001 · [Averaging over outside tests](statistics/gaussian-simes/notebook/918-923/README.md)**

The draft covers arbitrarily many independent triples at all levels with equal within-group correlations from −0.35 to 0 and a weight ratio of at most 1.4. It uses a change of variables on the outside tests where the conditional argument can fail.

**001 · [Singular triples](statistics/gaussian-simes/notebook/910-917/README.md)**

For two independent standard normal variables and their standardized sum, the draft gives a conditional cutoff near 0.9315. In the equal-weight model it covers all levels up to 10,000 tests from independent groups. A density comparison covers a single such group plus any finite number of independent single tests at all levels.

**001 · [Three equal absolute correlations](statistics/gaussian-simes/notebook/904-909/README.md)**

A second derivative comparison gives a proof draft for a single triple with equal absolute correlations, arbitrary positive weights and all levels. A circle average includes the singular endpoint. Two interval computations agree on 24 cases.

**001 · [Conditional shares for triples](statistics/gaussian-simes/notebook/897-903/README.md)**

In a Gaussian triple with common correlation $-r$, the draft gives a sharp cutoff of $r=1/3$ for the conditional share bound. It proves the Simes inequality for independent groups in that range. At $r=1/2$ a 5% example separates conditional failure from unconditional rejection control.

**001 · [One radius for all weights](statistics/gaussian-simes/notebook/889-896/README.md)**

A three-color representation of two nested thresholds gives the star margin and the signed error estimate a common scale. The draft obtains an explicit radius of $2^{-615}$ for all dimensions, levels and positive weights. The radius is extremely small and the proof awaits independent review.

**001 · [Keeping the signs](statistics/gaussian-simes/notebook/882-888/README.md)**

A determinant series and a random mapping estimate remove dimension dependence from the relative error in the star expansion. The bound on individual stars still depends on dimension. The draft awaits independent review.

**001 · [Two operator norms](statistics/gaussian-simes/notebook/874-881/README.md)**

Counting disjoint paths gives explicit bounds that decay more slowly with dimension. One uses the signed matrix and the other takes absolute values entry by entry. Both cover all positive weights and levels. Independent review is pending.

**001 · [All levels and weights](statistics/gaussian-simes/notebook/869-873/README.md)**

At fixed dimension, one explicit spectral radius now covers all positive weights and all levels. A separate bound uses the sum of squared weights. The constants are extremely small and independent review is pending.

**001 · [Uniform spectral radius](statistics/gaussian-simes/notebook/862-868/README.md)**

For any prescribed upper level below 1, the draft gives a spectral bound independent of the weights and the number of tests. It allows absolute row sums to grow without bound. The radius is very small and the proof awaits independent review.

**001 · [Two criteria for unequal weights](statistics/gaussian-simes/notebook/853-861/README.md)**

A weighted spectral bound preserves correlation signs at every level. A separate row sum criterion is uniform in the weights and dimension up to any prescribed level below 1. Both bounds are very small and await independent review.

**001 · [Weighted operator norm](statistics/gaussian-simes/notebook/847-852/README.md)**

The all-level draft allows unequal weights and a growing sum of squared correlations. It needs a very small operator norm after taking absolute values and applying logarithmic weights. Independent review is pending.

**001 · [Dependent pairs](statistics/gaussian-simes/notebook/837-846/README.md)**

The drafts cover nearly coincident pairs with arbitrary correlations among their differences, including a singular family of rank $N+1$ for $2N$ tests. A separate criterion uses a logarithmically weighted sum of squared correlations. Independent review is pending.

**001 · [A limit of conditioning](statistics/gaussian-simes/notebook/833-836/README.md)**

In a 32-test example the expected share of a triple exceeds its mass on a rare outside event. The unconditional Simes inequality holds strictly for the very same matrix. The proof draft awaits independent review.

**001 · [Bounded groups](statistics/gaussian-simes/notebook/825-832/README.md)**

The draft gives a positive correlation bound depending on the maximum group size for any number of independent groups with equal weights within each group. Its proof is nonquantitative and awaits independent review.

**001 · [Unequal correlations in triples](statistics/gaussian-simes/notebook/818-824/README.md)**

Pooling six directions gives an all-level draft for independent triples with equal weights within each triple and absolute correlations at most $0.001$. A separate condition allows unequal weights. Independent review is pending.

**001 · [Equal negative correlations](statistics/gaussian-simes/notebook/805-817/README.md)**

The draft covers a fixed fraction of the admissible negative correlation interval for every group size at every level, with arbitrary weights. The fraction is very small. Independent review is pending.

**001 · [Independent triples](statistics/gaussian-simes/notebook/798-804/README.md)**

The draft handles equal negative correlations of magnitude at most $1/5$ within each triple for all levels and weights. A separate mass condition allows stronger correlations. Independent review is pending.

**001 · [Correlation trees](statistics/gaussian-simes/notebook/788-797/README.md)**

A draft for every level and arbitrary positive weights covers acyclic correlation graphs with off-diagonal absolute row sums at most $1/4$. Chains and stars admit larger bounds. Independent review is pending.

**001 · [Independent groups](statistics/gaussian-simes/notebook/778-787/README.md)**

At sufficiently small levels the draft bounds the combined error from interactions between groups by a multiple of the level times the sum of the individual deficits. Each group adds one Gaussian linear combination with a weight comparable to the largest. Independent review is pending.

**001 · [Adding one test](statistics/gaussian-simes/notebook/744-761/README.md)** · [Unequal weights](statistics/gaussian-simes/notebook/770-777/README.md)

The drafts give a sufficient condition for unequal masses at small levels and estimate the worst initial increase in rejection probability. The latest extension compares the new weight with the largest original weight and allows all coefficients. Independent review is pending.

**001 · [Approximate equality](statistics/gaussian-simes/notebook/737-743/README.md)**

The draft compares both decisions on one Gaussian sample. It bounds the probability of disagreement at any given level in terms of the rank and a weighted pair statistic. This leaves the sign open. Independent review is pending.

**001 · [Nearly parallel directions](statistics/gaussian-simes/notebook/726-736/README.md)**

The draft gives a small-height limit and an example where every orthogonal projection retaining at least two but fewer than all dimensions increases the auxiliary ratio. A separate argument improves the error bound for a class of finite correlation matrices. Independent review is pending.

**001 · [Adjacent dimensions](statistics/gaussian-simes/notebook/718-725/README.md)**

At fixed dimension, the draft obtains finite support from weight variations alone. It then bounds the change of the auxiliary minimum when the dimension drops by one. The bound leaves room for a positive difference. Independent review is pending.

**001 · [Finite auxiliary models](statistics/gaussian-simes/notebook/705-717/README.md)**

Under the counterexample hypothesis, a small reward for atoms gives finite auxiliary minimizers. The draft derives weight and correlation constraints, including a contribution from ties. The bound on the number of directions depends on the perturbation. The general conjecture remains open here, and the proof awaits independent review.

**001 · [Interior directions](statistics/gaussian-simes/notebook/699-704/)**

The draft relates the gradient of the direction score to the second variation. In a model with only positive private noise levels, the resulting positive semidefinite matrix has a rank bound. For mixed models, the bound uses projections orthogonal to the directions with zero private noise. The argument awaits independent review.

**001 · [Unit directions](statistics/gaussian-simes/notebook/690-698/697-dimension-zero.md)**

Transferring weight between two unit directions gives constraints on the mass near them. In the auxiliary minimizer selected from a hypothetical counterexample, the unit directions in the support have Hausdorff dimension zero if present. Their [conditional p-value measure](statistics/gaussian-simes/notebook/690-698/698-singular-marks.md) is singular. This analytic argument awaits independent review. The general inequality is unresolved here.

**001 · [A gap in noise levels](statistics/gaussian-simes/notebook/676-689/688-uniform-interior-gap.md)**

The draft derives a common positive lower bound for nonzero private noise standard deviations in a selected auxiliary model, even in infinite dimensions. It still allows directions with zero private noise. The general conjecture remains open here. See the [proof guide and finite checks](statistics/gaussian-simes/notebook/676-689/689-cut-moment-checks.md). Independent review is pending.

**001 · [Near the sphere](statistics/gaussian-simes/notebook/671-675/)**

Sharing the noise in a small group gives a necessary condition for accumulation at the unit sphere. Two explicit sequences show the scope of this exclusion. The analytic argument awaits independent review.

## 2026-12-14

**001 · [Second variation](statistics/gaussian-simes/notebook/653-670/)**

The draft derives a one-sided second derivative for every Gaussian trial direction and a weighted inequality for redistributing mass at a selected minimum. A single group illustrates why taking the correlation limit before differentiation can change the result. The general conjecture remains unresolved here. Independent review is pending.

**001 · [Adding one test](statistics/gaussian-simes/notebook/650-652/)**

An exact formula identifies a positive contribution from small random masses. For an existing atom, two calculations of the second derivative agree. This local argument awaits independent review.

**001 · [Identical tests](statistics/gaussian-simes/notebook/636-649/)**

The draft rules out other supported directions arbitrarily close to a positive-mass unit direction in the selected minimizer, up to sign. It also derives a density for the first variation and gives an example where the leading square-root term vanishes. The general inequality remains open in this project. Independent review is pending.

**001 · [Support of a minimizer](statistics/gaussian-simes/notebook/630-635/)**

A first variation of the bridge barrier gives a conditional restriction. If a strict finite counterexample exists, one can choose a minimizing model in which a common finite-dimensional subspace captures a positive fraction of every supported direction. Orthogonal residuals remain. The proof awaits independent review.

**001 · [Critical scale](statistics/gaussian-simes/notebook/615-629/)**

For a block of order $\sqrt m$, the draft relates normalized acceptance to a Brownian bridge. If its minimum at fixed scale is below one, the minimizing endpoint parameter must be positive. A specified shortfall gives a finite test count that may be enormous. The grid at that count has not been searched. Independent review is pending.

**001 · [One dependent block at every level](statistics/gaussian-simes/notebook/607-614/)**

The draft gives a strict all-level bound for a block of at most $\kappa\sqrt m$ tests when a fixed fraction of its pair correlations stay away from zero and absolute value one. The remaining tests must be independent of the block and of each other. The constant depends on the correlation condition. Independent review is pending.

**001 · [A sparse sequence](statistics/gaussian-simes/notebook/603-606/)**

The draft uses random rooted forests to transfer any strict violation to higher levels. At one explicit sequence of levels, a sparse family of positive definite matrices recovers the global infimum of normalized acceptance in the limit. Whether this infimum equals one remains open here.

**001 · [Projections and limits](statistics/gaussian-simes/notebook/595-602/)**

The draft develops the six-line argument from Note 594 and gives a positive lower bound for normalized acceptance at each fixed rank. Both arguments await independent review.

**001 · [Simultaneous zeros](statistics/gaussian-simes/notebook/592-594/)**

Two drafts cover simultaneous conditioning and a projection comparison for components of rank at most three. A six-line configuration is recorded as an unverified outline. The general inequality remains open here.

**001 · [Projection and correlation graphs](statistics/gaussian-simes/notebook/583-591/)**

The draft proves strict gain in a projection comparison for distinct, equally weighted directions with a nonempty triangle-free graph or a nonempty graph of maximum degree three. Its implication for Simes near level one depends on lower-dimensional inequalities. The general conjecture remains open here.

**001 · [Four tests near level one](statistics/gaussian-simes/notebook/577-582/)**

The four-test draft covers all four ranks for $0.9999\le\alpha<1$ under any Gaussian correlation matrix. It uses the three-test result at $3/4$. The reduction to lower-dimensional tests at fixed levels is conditional for larger test counts. Independent review is pending.

**001 · [Three tests at every level](statistics/gaussian-simes/notebook/573-576/)**

The new angular calculation covers $0.05\le\alpha\le0.90$. Together the three drafts cover three equally weighted two-sided Gaussian tests for all levels and all correlation matrices. Independent review is pending. The general conjecture remains open here.

**001 · [Three tests and the last three ranks](statistics/gaussian-simes/notebook/567-572/)**

The new draft covers three equally weighted tests when $0.9\le\alpha<1$. For $m\ge4$ it covers the final three crossings together only when $0<1-\alpha\le1/(4096m^4)$. Independent review is pending.

**001 · [Three tests up to 5%](statistics/gaussian-simes/notebook/559-566/)**

A computer-assisted proof draft covers three equally weighted tests at every level $0<\alpha\le0.05$ for arbitrary Gaussian correlations, including singular matrices. The proof and equality cases await independent review.

**001 · [Initial selections and deletions](statistics/gaussian-simes/notebook/553-558/)**

A draft bounds the union of the final two Simes crossings for arbitrary Gaussian correlations and isolates the loss from early retention. It also gives six families at high levels. Independent review is pending.

**001 · [Gaps from 54° to 66°](statistics/gaussian-simes/notebook/548-552/)**

A draft extends the three-line result to an interval of angles with no lower bound on positive weights. It also gives a family where the sum of second derivatives changes sign near level one. Independent review is pending.

**001 · [Three equiangular lines](statistics/gaussian-simes/notebook/545-547/)**

A proof draft gives an explicit deficit for three equiangular lines with arbitrary weights at every level. A separate bound covers three equal groups near those lines at 5% in arbitrary dimension. Independent review is pending.

**001 · [Joint changes of mass and direction](statistics/gaussian-simes/notebook/536-544/)**

The draft reduces strict violations to regular configurations with a negative definite Hessian in selected coordinates. In a planar example the two separate blocks are negative definite while a mixed variation has positive curvature. Independent review is pending.

**001 · [A finite worst case at fixed rank](statistics/gaussian-simes/notebook/529-535/)**

Notes 529–532 give an attainment argument for real weights. Notes 533–535 study adding a direction and bound the size of a planar maximizer under an eigenvalue condition. Independent review is pending.

**001 · [Random representatives under arbitrary correlations](statistics/gaussian-simes/notebook/521-528/)**

Note 521 removes the conditional independence assumption for tight groups on interior level intervals. Note 527 gives examples at 5% and 50% where coefficient 1 fails. The lower-bound event in Note 520 was corrected because its old rectangle could already trigger rejection. Independent review is pending.

**001 · [When representatives disagree](statistics/gaussian-simes/notebook/512-520/)**

Notes 513 and 520 compare the original rejection probability with the average for representatives of tight groups, using the probability that two choices disagree on the same data. The sharp comparison needs conditional independence. Note 519 allows arbitrary correlations with an additive error. Independent review is pending.

**001 · [Nearly repeated tests](statistics/gaussian-simes/notebook/498-511/)**

Notes 507 and 510 compare groups of nearly repeated tests with one representative per group. The number of groups is fixed and each has weight bounded below. The draft covers all levels for two groups. Independent review is pending.

**001 · [Early and late crossings](statistics/gaussian-simes/notebook/489-497/)**

Notes 494–495 give sufficient conditions based on a Gram matrix fit or two correlation averages. Note 497 preserves the worst-case error probability at each fixed level by taking limits of replicated tests with independent noise. Independent review is pending.

**001 · [Mean squared correlation](statistics/gaussian-simes/notebook/478-488/)**

Note 478 gives a proposed asymptotic bound at all testing levels if the mean squared correlation tends to zero. Note 488 gives a strict margin for a family in which only half the tests need a specified correlation pattern. Independent review is pending.

**001 · [Shared Gaussian inputs](statistics/gaussian-simes/notebook/466-477/)**

Note 477 bounds the union of many low-level Simes tests with unrestricted overlap. A conditional estimate gives a strict margin for a family whose layers all span the same Gaussian space.

**001 · [Crossing at different times](statistics/gaussian-simes/notebook/459-465/)**

The draft assigns a time window to each retained test. An additional noise condition controls the union of rare events across many small groups. Note 465 gives an example beyond the criterion of Note 448.

**001 · [Several correlation scales](statistics/gaussian-simes/notebook/448-458/)**

The draft allows the correlation threshold to vary across p values. A sampling argument preserves the first crossing with controlled error and yields a strict example when combined with the new bound.

**001 · [Overlapping neighbourhoods](statistics/gaussian-simes/notebook/439-447/)**

A conditional median sets the time for each test. The bound restricts intermediate correlations and allows large, overlapping neighbourhoods. An extra condition yields a strict gap.

**001 · [Unequal weights](statistics/gaussian-simes/notebook/428-438/)**

The draft bounds the relative excess across multiple weight scales. A second condition yields a strict gap, including in a family of positive definite examples.

**001 · [Nearly identical tests](statistics/gaussian-simes/notebook/417-427/)**

Under a bound on an average of pairwise correlations, a positive fraction of tests with partners at a specified distance gives a strict gap for large systems. The draft allows overlapping neighbourhoods. Note 427 gives an independent calculation for a paired example.

**001 · [Gaussian groups](statistics/gaussian-simes/notebook/406-416/)**

The draft derives a limit formula for a class of large groups. In one example, stronger positive correlations first raise and then lower the limiting rejection probability.

**001 · [First crossings](statistics/gaussian-simes/notebook/398-405/)**

Under a bound on the distribution of correlations, the draft derives a subset criterion and a limit law for the first crossing as the rejection probability approaches the level.

**001 · [Relative error](statistics/gaussian-simes/notebook/390-397/)**

A gradient integral leads to a relative error bound uniform in the number of tests and the level. A strict bound requires additional assumptions.

**001 · [Groups on different scales](statistics/gaussian-simes/notebook/383-389/)**

A sufficient condition lets groups of tests end their comparisons at different thresholds. A separate limit formula accounts for overlaps between Gaussian subspaces.

**001 · [Many tests from few Gaussian variables](statistics/gaussian-simes/notebook/377-382/)**

A rank condition covers some singular matrices. For all signed sums of independent standard Gaussians, the draft derives a limiting Simes rejection probability.

## 2026-12-13

**001 · [A correlation bound independent of dimension](statistics/gaussian-simes/notebook/370-376/)**

For fixed $\xi>0$ and $0<\alpha_*<1$, the draft gives a positive correlation bound valid for all finite $m$ and $0<\alpha\le\alpha_*$ when $R\succeq\xi I$. Its value is unknown.

**001 · [A count of correlated pairs](statistics/gaussian-simes/notebook/362-369/)**

For sufficiently large systems with a noise component, the draft gives a sufficient condition on the total number of correlated pairs. Some rows can be independent of every other test.

**001 · [A bounded exponential average](statistics/gaussian-simes/notebook/355-361/)**

The draft covers correlations bounded by $C/\log m$ for any fixed $C$ and sufficiently large $m$, uniformly on $0<\alpha\le a<1$ for fixed $a$.

**001 · [An average over pairs](statistics/gaussian-simes/notebook/340-354/)**

One exponential average suffices for a fixed range of levels in sufficiently large systems. A second bound allows some fixed correlations.

**001 · [Weak and mixed correlations](statistics/gaussian-simes/notebook/331-339/)**

Two averages over the correlation matrix give a strict bound for sufficiently large systems. Another result allows unrestricted cross-correlations between two sets of tests subject to positive semidefiniteness.

**001 · [Conditions on the correlation matrix](statistics/gaussian-simes/notebook/325-330/)**

A finite threshold bound leads to conditions on row counts and row mean squares. One low-rank family lies outside the earlier residual condition.

**001 · [Correlations approaching one](statistics/gaussian-simes/notebook/319-324/)**

For a family of singular models with $g$ groups, the upper endpoint $1-1/\log g$ and the within-group correlations both tend to one.

**001 · [Comparing thresholds](statistics/gaussian-simes/notebook/313-318/)**

At 5%, the dense-case draft now allows absolute off-diagonal correlations through 0.60 under its row condition. The argument compares two thresholds for the same projection.

**001 · [Two common factors](statistics/gaussian-simes/notebook/310-312/)**

The new draft gives explicit thresholds for 13 parameter ranges at the 5% level, including singular examples.

**001 · [Dense dependence](statistics/gaussian-simes/notebook/305-309/)**

The new draft compares conditional Gaussian tails and allows a positive lower bound on each row’s mean squared correlation. The example has rank at most $3n+2$ for $6n$ tests.

**001 · [Adding tests](statistics/gaussian-simes/notebook/301-304/)**

A draft bound on how many neighbors cross a threshold covers an example with about $\sqrt m$ correlated partners per original test and a small set of arbitrary additional tests.

**001 · [Significance levels and dependence](statistics/gaussian-simes/notebook/297-300/)**

For sufficiently large $m$, the common exponent in the row and level bounds increases from $10^{-6}$ to $1/1500$. The cutoff is unknown.

**001 · [Growing row sums](statistics/gaussian-simes/notebook/292-296/)**

The new draft allows both row sums of squared correlations and counts of near copies to grow. Its level ceiling approaches one for sufficiently large dimensions. The cutoff is unknown.

**001 · [Growing dimension](statistics/gaussian-simes/notebook/288-291/)**

With a fixed bound on the sum of squared correlations in each row, the draft reaches $\alpha\le(\log m)^{-20\,000\,000}$ for sufficiently large $m$. The starting dimension is unknown.

**Correction**　With equal weights and a fixed row bound, [Notes 73–74](statistics/gaussian-simes/notebook/051-100/73-energy-clusters.md) already include fixed 5% for sufficiently large dimensions.

**001 · [A row bound](statistics/gaussian-simes/notebook/283-287/)**

For equally weighted tests and any fixed polynomial growth rate, the draft allows singular matrices and arbitrarily close directions under a bound on large correlations in each row.

**001 · [Repeated tests](statistics/gaussian-simes/notebook/277-282/)**

The new draft allows any fixed exponent $L\ge1$ in $n\le\alpha^{-L}$, with arbitrary multiplicities. It retains row and eigenvalue conditions after merging and requires sufficiently small $\alpha$.

**001 · [Unequal weights](statistics/gaussian-simes/notebook/268-276/) · [5% example](preprints/001-gaussian-simes/five-percent.pdf)**

Notes 268–275 propose a small-level bound under row and eigenvalue conditions after merging identical tests. Note 276 computes one model at 5% independently of the draft.

**001 · [Two passes](statistics/gaussian-simes/notebook/262-267/) · [PDF](preprints/001-gaussian-simes/two-passes.pdf)**

For sufficiently small $\alpha$, Notes 262–267 propose $m\le\alpha^{-19/20}$ for arbitrary correlations. The argument also extends the local weight condition. Six checks accompany the draft.

**001 · [Local weight](statistics/gaussian-simes/notebook/256-261/)**

Notes 256–261 extend the small-level draft to systems where each test has enough weight nearby. Three checks accompany the argument.

**001 · [Groups of nearly identical tests](statistics/gaussian-simes/notebook/251-255/)**

Notes 251–255 examine a limit of the triple estimate and propose a separate bound for tightly grouped tests with a small total weight outside the groups.

**001 · [Gaussian Simes · Revision 4](preprints/001-gaussian-simes/paper.pdf)**

[Note 250](statistics/gaussian-simes/notebook/250-fourteen-fifteenths.md) proposes $m\le\alpha^{-14/15}$ for sufficiently small $\alpha$ and arbitrary correlations. It uses a new count of edges between two sets of neighbors and separates cases by the pair deficit.

**001 · [Local shares](statistics/gaussian-simes/notebook/243-separated.md)**

With a separation condition, the draft reaches $m\le\alpha^{-21/20}$ for sufficiently small $\alpha$. [Note 239](statistics/gaussian-simes/notebook/239-triple-obstruction.md) shows why summing all triples can fail.

[Note 246](statistics/gaussian-simes/notebook/246-group-range.md) allows nearly coincident directions within groups of comparable total weight.

**001 · [Shared neighbors](statistics/gaussian-simes/notebook/238-eleven-twelfths.md)**

The supplement proposes $m\le\alpha^{-11/12}$ for sufficiently small $\alpha$. See the [English guide](statistics/gaussian-simes/GUIDE.md) for the two new counting steps.

**001 · [Gaussian Simes · Revision 3](https://github.com/FrancisXZhang/open-problems-with-ai/blob/b200262aadf30bc8897edc139606e1acea2967ba/preprints/001-gaussian-simes/paper.pdf)**

[Note 235](statistics/gaussian-simes/notebook/235-nine-tenths.md) proposes the same deficit bound up to $m\le\alpha^{-9/10}$ for sufficiently small $\alpha$. Independent review is pending.

**001 · [Weak-correlation supplement](statistics/gaussian-simes/notebook/230-growing-constants.md)**

[Notes 229–230](statistics/gaussian-simes/GUIDE.md) give a separate draft with an explicit small-level cutoff for equal weights under a correlation restriction.

**001 · [Gaussian Simes · Revision 2](https://github.com/FrancisXZhang/open-problems-with-ai/blob/198d45e2dc3c63ee4622e38cdb13ff76d70aa6af/preprints/001-gaussian-simes/paper.pdf)**

- [Note 228](statistics/gaussian-simes/notebook/228-four-fifths.md) extends the proposed small-level range to $m\le\alpha^{-4/5}$ and gives a quantitative deficit and equality criterion. The general problem remains open here.

**001 · [Revision 1](https://github.com/FrancisXZhang/open-problems-with-ai/blob/f23e7b6417ee5a7110816308ceb10c913d3d1e0a/preprints/001-gaussian-simes/paper.pdf)**

- Added a bilingual overview and an English proof outline for the small-level result. Grouped the working notes by number and separated programs from outputs. The mathematical claim is unchanged.

[First release](https://github.com/FrancisXZhang/open-problems-with-ai/tree/906c339c86fd3c1672b16c5b3306cf9adb421332) · [Previous index](https://github.com/FrancisXZhang/open-problems-with-ai/blob/afa7bf8e73b315108fbd8e5399d0492903f45e01/statistics/gaussian-simes/notebook/README.md)

The archive layout draws on [OpenAI’s mathematics collection](https://github.com/openai/math). This is an independent personal project.
