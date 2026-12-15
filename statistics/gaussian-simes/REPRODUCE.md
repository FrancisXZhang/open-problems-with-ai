**English**　|　[中文](REPRODUCE.zh-CN.md)

# Reproduction

## Three and four tests

[Article](../../preprints/001-gaussian-simes/low-dimensions/) · [Lean 4 and Z3](formal/) · [Planar proof](notebook/1230-1231/1231-planar.md)

Run in statistics/gaussian-simes with Python 3.10+, assertions enabled, python-flint 0.9.0 and C++17. The paper option replays 17 distinct records. The planar option selects two of them. The contrast option separately checks [Note 1230](notebook/1230-1231/1230-second-contrast.md) against the stored margins for [Note 1226](notebook/1224-1229/1226-shared-certificate.md). Use the shared-pairs option to recompute those margins.

~~~sh
python3 -B replay.py --paper
python3 -B replay.py --planar
python3 -B replay.py --contrast
python3 -B replay.py --shared-pairs
~~~

The [planar endpoint check](notebook/checks/check_flat_ends.py) verifies the merge and high-level bounds. The [mesh check](notebook/checks/check_flat_mesh.py) uses the [integer enumerator](notebook/checks/flat_mesh.cpp) for the grid sums. [Endpoint log](notebook/results/flat-ends.txt) · [Mesh log](notebook/results/flat-mesh.txt) · [Contrast log](notebook/results/second-contrast.txt). See [formal](formal/) for the separate command to check Lean.

## Earlier manuscripts

[001 · Revision 4](../../preprints/001-gaussian-simes/paper.pdf) · [Proof notes](notebook/250-fourteen-fifteenths.md) · [Programs](notebook/checks/) · [Logs](notebook/results/)

From the repository root, use Python 3 and a C++17 compiler. Set the environment variable `CXX` to the compiler executable if it is not named `c++`. The default run uses Python’s standard library and a temporary directory for the compiled check.

~~~sh
cd statistics/gaussian-simes
python3 -B replay.py
~~~

| Check | Reference output |
| --- | --- |
| [Scalar bounds](notebook/checks/audit_slack_bounds.py) | [Intervals](notebook/results/slack-bounds-checks.txt) |
| [Triple exponents](notebook/checks/audit_slack_triples.cpp) | [10,918,199 + 542 boxes](notebook/results/slack-triples-checks.txt) |
| [Logarithm table](notebook/checks/audit_slack_logs.py) | [300,000 enclosures](notebook/results/slack-logs-checks.txt) |
| [Real algebra with Z3](notebook/slack-lemmas.smt2) | [14 × unsat](notebook/results/slack-lemmas-checks.txt) |
| [Alternative grid with NumPy](notebook/checks/audit_slack_direct.py) | [Direct minimization](notebook/results/slack-direct-checks.txt) |

The first three rows run by default. With Z3 installed, use `--z3` for the first four. The full run includes the alternative grid.

## Random mappings and rooted forests

From this directory, use Python 3.10 or later with assertions enabled. The [audit](notebook/checks/audit_random_forest.py) uses the standard library.

~~~sh
python3 -B replay.py --forest
~~~

The [recorded output](notebook/results/random-forest-audit.txt) covers 181 weight tables and 4,049,676 grid cells. These finite checks test identities and bounds in [Notes 603–604](notebook/603-606/). The analytic reduction and its limiting argument still require independent review.

The same command also runs the [basin-size audit](notebook/checks/audit_basin_sizes.py). It enumerates 427,904 directed maps and compares the resulting counts with the formulas in [Note 609](notebook/607-614/609-basin-sizes.md). Another 45 tables check the formulas alone. The [output](notebook/results/basin-sizes-audit.txt) covers finite identities. The Gaussian inequalities need separate review.

Two more standard-library checks accompany the [critical scale drafts](notebook/615-629/). The same command runs both.

| Check | Scope | Record |
| --- | --- | --- |
| [Grouped counts](notebook/checks/audit_critical_groups.py) | 238,040 directed maps and 395,825 full grid cells | [Counts](notebook/results/critical-groups-audit.txt) |
| [Resampling](notebook/checks/audit_critical_witness.py) | 339,726 ordered samples, 495 direction checks and 760 parameter checks | [Counts](notebook/results/critical-witness-audit.txt) |

The last script checks small cases. It does not enumerate the full grid in [Note 629](notebook/615-629/629-finite-grid.md) or certify the limiting arguments.

The [barrier variation check](notebook/checks/audit_bridge_variation.py) also runs with this command. Its [output](notebook/results/bridge-variation-audit.txt) covers 263,424 comparisons of maxima, 317,952 perturbed tables and 12,645 ordered triples. These are discrete tests for [630–635](notebook/630-635/). They leave the Brownian and limiting arguments to analytic review.

The [score check](notebook/checks/audit_direction_score.py) for [636–649](notebook/636-649/) runs in the same group. Its [output](notebook/results/score-audit.txt) includes exact Hermite products, 26,355 interval checks and 216,000 insertion comparisons. A separate floating-point check compares formulas for one group. The probability bounds and limits need analytic review.

The [atom check](notebook/checks/audit_atom_increment.py) for [650–652](notebook/650-652/) also runs here. Its [output](notebook/results/atom-increment-audit.txt) covers 3,900 rational comparisons and 67,680 discrete decisions.

For [653–670](notebook/653-670/), the same command runs the [second variation checks](notebook/checks/audit_margin_variation.py). The [output](notebook/results/margin-variation-audit.txt) includes 60,750 jump comparisons, 65,536 last-prefix decisions and 24 floating-point comparisons. See [670](notebook/653-670/670-variation-checks.md) for the formulas and limitations.

The [interval checks](notebook/checks/audit_cut_moments.py) for [676–689](notebook/676-689/) also run with this command. The [log](notebook/results/cut-moment-audit.txt) covers the inverse map, jump insertion, an algebraic cancellation and 117 floating-point comparisons. [Note 689](notebook/676-689/689-cut-moment-checks.md) documents the quadrature error and the limits of these checks.

The [finite model checks](notebook/checks/audit_finite_directions.py) cover the reward, prefix identities, two-test acceptance and a numerical comparison of two ways to compute a correlation derivative. See the [log](notebook/results/finite-directions-audit.txt) and [scope](notebook/705-717/README.md).

The [projection checks](notebook/checks/audit_projection_cost.py) test prefix comparisons, boundary integrals and the first derivative of the normalization step. See the [log](notebook/results/projection-cost-audit.txt) and [scope](notebook/718-725/README.md).

The [sphere checks](notebook/checks/audit_sphere.py) compare two Gaussian integral formulas and test counts for the grouping and mass estimates. See the [log](notebook/results/sphere-audit.txt) and [scope](notebook/726-736/README.md).

The [coupling checks](notebook/checks/audit_transfer.py) test subset changes, shifts in Gaussian tails and radial thresholds. See the [log](notebook/results/transfer-audit.txt) and [scope](notebook/737-743/README.md).

The [insertion](notebook/checks/audit_forced.py) and [mixed derivative](notebook/checks/audit_star_mixed.py) checks run with the same command. See the [scope](notebook/744-761/README.md) and both logs for [insertion](notebook/results/forced-audit.txt) and [derivatives](notebook/results/star-mixed-audit.txt).

The [subset check](notebook/checks/audit_star_subsets.py) also compares the two Gaussian integrals in the [extension](notebook/762-769/769-star-extension.md). See the [log](notebook/results/star-subsets-audit.txt).

The [mass and coupling check](notebook/checks/audit_root_weights.py) uses the same command. Its [log](notebook/results/root-weights-audit.txt) covers the finite identities in the [unequal weight extension](notebook/770-777/README.md).

The [group check](notebook/checks/audit_group_product.py) runs with the same command. Its [log](notebook/results/group-product-audit.txt) compares the [expansion over groups](notebook/778-787/README.md) with direct sorting on integer grids.

The [bridge edge check](notebook/checks/audit_bridge_edges.py) uses the same command. It checks constants, kernel values, thresholds and regressions for the [tree criteria](notebook/788-797/README.md). See the [log](notebook/results/bridge-edges-audit.txt).

The [triangle check](notebook/checks/audit_triangle_cutoff.py) uses the same command to enclose 13 [group thresholds](notebook/798-804/802-triangle-masses.md). The [log](notebook/results/triangle-cutoff-audit.txt) also records a negative local integral.

The [sign check](notebook/checks/audit_equal_signs.py) uses this command for the [equal negative correlation bounds](notebook/805-817/README.md). Its [log](notebook/results/equal-signs-audit.txt) reports finite moment and interval comparisons.

The [triple check](notebook/checks/audit_pooled_triples.py) uses the same command for [unequal correlations](notebook/818-824/README.md). Its [log](notebook/results/pooled-triples-audit.txt) covers the swap identities, selected constants and discrete examples of the conditional shares.

The [group check](notebook/checks/audit_fixed_blocks.py) uses the same command for [weak correlations within bounded groups](notebook/825-832/README.md). Its [log](notebook/results/fixed-blocks-audit.txt) records finite checks of boundary counts, permutations and swaps.

The same command checks the [conditional example](notebook/833-836/README.md). Its [program](notebook/checks/audit_conditional_obstruction.py) uses exact fractions for the correlation matrix and error estimates. See the [output](notebook/results/conditional-obstruction-audit.txt).

For [dependent pairs](notebook/837-846/README.md), the [integer and fraction checks](notebook/checks/audit_shared_contrasts.py) compare decisions, mixed moments, ordered partitions, graph coefficients and selected constants. The [output](notebook/results/shared-contrasts-audit.txt) is part of the same run.

The [operator norm draft](notebook/847-852/README.md) includes [exact checks](notebook/checks/audit_weighted_operator.py) for ordered integrals and closed walks. See the [output](notebook/results/weighted-operator-audit.txt) from the same command.

For the [two criteria for unequal weights](notebook/853-861/README.md), the [exact checks](notebook/checks/audit_signed_spectrum.py) include signed Hermite moments, submatrix sampling and 48,000 outside configurations. The same command compares this [record](notebook/results/signed-spectrum-audit.txt).

The [spectral radius draft](notebook/862-868/README.md) adds [exact checks](notebook/checks/audit_star_threshold.py) for moments of forced thresholds, marked paths and pivotal intervals. The same command compares the [record](notebook/results/star-threshold-audit.txt).

The [all-level radius](notebook/869-873/README.md) uses [exact checks](notebook/checks/audit_normalized_threshold.py) of paths without repeated indices, a complementary threshold recursion and normalized integrals. See the [record](notebook/results/normalized-threshold-audit.txt) from the same command.

The [two operator norm bounds](notebook/874-881/README.md) use [exact checks](notebook/checks/audit_disjoint_moments.py) of double paths, joint moments and edge markings. See the [record](notebook/results/disjoint-moments-audit.txt) from the same command.

The [signed spectral bound](notebook/882-888/README.md) adds [series](notebook/checks/audit_signed_series.py) and [hitting time](notebook/checks/audit_hit_times.py) checks. The same command compares the [series output](notebook/results/signed-series-audit.txt) and [mapping output](notebook/results/hit-times-audit.txt).

For the [uniform radius](notebook/889-896/README.md), the same command runs the [three-color checks](notebook/checks/audit_three_colors.py) and compares the [output](notebook/results/three-colors-audit.txt). These tests cover threshold partitions, colored maps, cycle probabilities and selected moments.

The [conditional triple bound](notebook/897-903/README.md) uses the same command for [finite checks](notebook/checks/audit_triple_ratio.py) of the identities, derivatives and the 5% example. See the [output](notebook/results/triple-ratio-audit.txt).

## Gaussian triples and correlations between groups

For the [mass derivatives](notebook/904-909/README.md), use Python 3.10 or later with python-flint 0.9.0. Run in the project directory.

~~~sh
python3 -B replay.py --triple-trace
~~~

The [program](notebook/checks/check_triple_trace.py) takes two routes through the derivatives in 24 cases and checks 144 directed bounds. See the [comparison](notebook/904-909/908-trace-checks.md) and [results](notebook/results/triple-trace-checks.txt).

The same command also checks [Notes 910–917](notebook/910-917/README.md). The [curvature example](notebook/checks/check_negative_curvature.py) has [interval bounds](notebook/results/negative-curvature-checks.txt) on three derivatives and a lower bound on acceptance. The [singular triple script](notebook/checks/audit_singular_star.py) uses rational arithmetic to check the level cutoff and the constants. It checks the rescaling map on 24,623 finite inputs. See the [log](notebook/results/singular-star-audit.txt).

For [Notes 918–923](notebook/918-923/README.md), the [fourth script](notebook/checks/check_negative_extension.py) covers three regions, bounds the same endpoint integrals by two methods, verifies constants, and tests the two choices of pair on 20,566 finite inputs. See the [log](notebook/results/negative-extension-checks.txt). The density comparison and the general change of variables require the written arguments.

For [Notes 924–929](notebook/924-929/README.md), the [fifth script](notebook/checks/check_forced_increments.py) checks constants using both 128-bit Arb and rational arithmetic. It enumerates 59,729 inputs for the deletion argument. See the [elementary bounds](notebook/924-929/928-increment-checks.md) and [output](notebook/results/forced-increments-checks.txt).

For [Notes 930–935](notebook/930-935/README.md), the [sixth script](notebook/checks/check_unequal_window.py) bounds the window and the Gaussian tail factors. It enumerates 239,721 finite inputs to the threshold rule. See [arithmetic details](notebook/930-935/934-larger-neighbors.md) and the [output](notebook/results/unequal-window-checks.txt).

For [Notes 936–941](notebook/936-941/README.md), the [seventh script](notebook/checks/check_negative_cube.py) verifies two tables of lower bounds and compares the gain and loss on 219 intervals. Two subdivisions bound the same loss integral. See the [derivation](notebook/936-941/939-cube-checks.md) and [log](notebook/results/negative-cube-checks.txt).

For [Notes 942–948](notebook/942-948/README.md), the [eighth script](notebook/checks/audit_block_spectrum.py) checks Hermite coefficients by expanding a generating function, enumerates 62,500 mixed differences and verifies five dense examples. See the [details](notebook/942-948/947-dense-singular.md) and [output](notebook/results/block-spectrum-audit.txt). The reference margin also uses the seventh script.

For [Notes 949–954](notebook/949-954/README.md), the [ninth script](notebook/checks/check_equal_spectrum.py) checks the independent margin, the geometric series and the four error bounds with 144-bit Arb. The sum is checked before rounding. See the [table](notebook/949-954/953-equal-comparison.md) and [log](notebook/results/equal-spectrum-checks.txt).

For [Notes 955–960](notebook/955-960/README.md), the [tenth script](notebook/checks/check_positive_triples.py) checks three gain bounds, two subdivisions of the loss integrals and the resulting margin. It uses 128-bit Arb and rational arithmetic. See the [proof](notebook/955-960/958-mixed-sign-margin.md) and [log](notebook/results/positive-triples-checks.txt).

For [Notes 961–967](notebook/961-967/README.md), the [eleventh script](notebook/checks/check_full_cube.py) checks the endpoint constants with 144-bit Arb. It checks the parameter range twice, once with Arb and once with rational bounds after tabulating eight gain bounds for each sign. See the [subdivision rules](notebook/961-967/965-sorted-cube.md) and [output](notebook/results/full-cube-checks.txt).

For [Notes 968–974](notebook/968-974/README.md), the [twelfth script](notebook/checks/check_large_triples.py) checks the loss bounds and five cases for triples whose largest absolute correlation lies between 0.5 and 0.995. The integrals use two lower sums with 120 and 193 panels. See the [bounds](notebook/968-974/972-large-checks.md) and [output](notebook/results/large-triples-checks.txt).

[Note 975](notebook/975/975-angular-audit.md) checks six tests directly by angular integration. The [thirteenth script](notebook/checks/audit_polar_pair.py) uses 128-bit Arb and two angular subdivisions. See the [output](notebook/results/polar-pair-checks.txt).

For [Notes 976–982](notebook/976-982/README.md), the [fourteenth script](notebook/checks/check_near_copy.py) checks 64 local states, 202,997 configurations of ranks and the constants in the comparison for highly correlated pairs. See the [output](notebook/results/near-copy-checks.txt). The result also uses the earlier checks for [Notes 961–967](notebook/961-967/README.md) and [Notes 968–974](notebook/968-974/README.md).

For [Notes 983–990](notebook/983-990/README.md), the [fifteenth script](notebook/checks/check_bounded_groups.py) compares weighted selection rules on 30,101 cells and uses an interval calculation at nine levels for the limiting constant. See the [output](notebook/results/bounded-groups-checks.txt). The asymptotic proof is analytic.

For [Notes 991–995](notebook/991-995/README.md), the [sixteenth script](notebook/checks/check_limit_shares.py) checks 88,641 cells for the moment recursion and 63,680 integrals on 13,600 rays. See the [output](notebook/results/limit-shares-checks.txt).

For [Notes 996–1003](notebook/996-1003/README.md), the [seventeenth script](notebook/checks/check_graph_expansion.py) checks the connected-set expansion on all 1,024 labeled graphs on five vertices, the support conditions and weighted replacements. See the [output](notebook/results/graph-expansion-checks.txt).

For [Notes 1004–1006](notebook/1004-1006/README.md), the [eighteenth script](notebook/checks/check_deletion_average.py) uses 448-bit Arb to check a proposed deletion inequality by an identity and by sorting. Both examples satisfy Simes strictly. See the [output](notebook/results/deletion-average-checks.txt).

For [Notes 1007–1009](notebook/1007-1009/README.md), the [nineteenth script](notebook/checks/check_all_deletions.py) computes the effect of every single deletion using symmetry, integer counts and 384-bit Arb. It checks the count formula on 37,349 cells by sorting. See the [output](notebook/results/all-deletions-checks.txt).

For [Notes 1010–1015](notebook/1010-1015/README.md), the [twentieth script](notebook/checks/check_deletion_limit.py) checks three polynomial identities and compares the series and integral at four parameter values with 144-bit Arb. See the [output](notebook/results/deletion-limit-checks.txt).

For [Notes 1016–1022](notebook/1016-1022/README.md), the [twenty-first script](notebook/checks/check_sharp_degree.py) checks polynomial identities and encloses each of 20 values by both a series and an integral with 160-bit Arb. See the [output](notebook/results/sharp-degree-checks.txt).

For [Notes 1023–1028](notebook/1023-1028/README.md), the [twenty-second script](notebook/checks/check_row_power.py) uses exact rational comparisons for the fourth and fifth powers and 448-bit Arb enclosures of ten finite examples. See the [output](notebook/results/row-power-checks.txt).

For [Notes 1029–1034](notebook/1029-1034/README.md), the [twenty-third script](notebook/checks/check_pair_exchange.py) checks the finite two-test identity across 485 mass configurations by exact counting. See the [output](notebook/results/pair-exchange-checks.txt).

For [Notes 1035–1039](notebook/1035-1039/README.md), the [twenty-fourth script](notebook/checks/check_joint_rates.py) checks 957 moment cases by exact arithmetic and 16 Laplace transform series using 160-bit Arb. See the [output](notebook/results/joint-rates-checks.txt).

For [Notes 1040–1045](notebook/1040-1045/README.md), the [twenty-fifth script](notebook/checks/check_critical_kernel.py) uses a direct integral and an independent series with 192-bit Arb to enclose the crossover on the critical line. See the [output](notebook/results/critical-kernel-checks.txt).

## Two pairs with a shared direction

Run the two checks for [Notes 1224–1229](notebook/1224-1229/README.md) from statistics/gaussian-simes. Use Python 3.10+, python-flint 0.9.0 and NumPy with signed 64-bit integer products (tested with 2.2.6). Allow several minutes with six workers. Set SIME_WORKERS=1 for a single process worker. The earlier spectral, low and high level checks are separate.

~~~sh
python3 -B replay.py --shared-pairs
~~~

| Check | Output |
| --- | --- |
| [Single-pair integrals and interpolation](notebook/checks/check_shared_pairs.py) | [Levels](notebook/results/shared-pairs.txt) |
| [Labels, Hermite moments and the singular example](notebook/checks/audit_shared_pairs.py) | [Enclosures](notebook/results/shared-pairs-audit.txt) |

## Spectral intervals

Run the three checks for [Notes 1217–1223](notebook/1217-1223/README.md) from statistics/gaussian-simes. They use the dependencies and interval routines in the two-group section below. For four tests the low end also uses [Note 1060](notebook/1046-1062/1060-four-low.md) and its separate checks.

~~~sh
python3 -B replay.py --radial-dense
~~~

| Check | Output |
| --- | --- |
| [Projected coefficients](notebook/checks/check_radial_dense.py) · [C++](notebook/checks/radial_dense.cpp) | [Intervals](notebook/results/radial-dense-checks.txt) |
| [Gaussian pairings and bins](notebook/checks/audit_radial_dense.py) | [Comparisons](notebook/results/radial-dense-audit.txt) |
| [Small levels](notebook/checks/check_radial_small.py) | [Four ranges](notebook/results/radial-small-checks.txt) |

## Two groups of Gaussian tests

Run the five checks for [Notes 1209–1216](notebook/1209-1216/README.md) from statistics/gaussian-simes with Python 3.10+, python-flint 0.9.0, GNU C++17, signed 128-bit integers and fork support. The grouped-limit argument in Note 1215 is analytic.

~~~sh
python3 -B replay.py --split-transfer
~~~

| Check | Output |
| --- | --- |
| [Two angles](notebook/checks/check_pair_two_angles.py) · [C++](notebook/checks/pair_two_angles.cpp) | [Intervals](notebook/results/pair-two-angles-checks.txt) |
| [Angular coefficients](notebook/checks/audit_pair_two_angles.py) | [Comparisons](notebook/results/pair-two-angles-audit.txt) |
| [Small levels](notebook/checks/check_small_bipartite.py) | [Three ranges](notebook/results/small-bipartite-checks.txt) |
| [Five and six tests](notebook/checks/check_blocks.py) · [C++](notebook/checks/block_spectrum.cpp) | [Intervals](notebook/results/block-spectrum-checks.txt) |
| [Direct bin sums](notebook/checks/audit_split_transfer.py) | [Comparisons](notebook/results/split-transfer-audit.txt) |

## Nearly equal singular values

For [Notes 1206–1208](notebook/1206-1208/README.md), use the same dependencies as the two-pair check below on a system supporting fork. Run from statistics/gaussian-simes.

~~~sh
python3 -B replay.py --pair-rotations
~~~

| Check | Output |
| --- | --- |
| [Rotation formula](notebook/checks/check_pair_rotations.py) · [C++](notebook/checks/pair_rotations.cpp) | [Interval bounds](notebook/results/pair-rotation-checks.txt) |
| [Coefficient comparisons](notebook/checks/audit_pair_rotations.py) | [Finite checks](notebook/results/pair-rotation-audit.txt) |

## Two pairs of Gaussian tests

[Notes 1196–1205](notebook/1196-1205/README.md) use Python 3.10 or later, python-flint 0.9.0 and a GNU C++17 compiler supporting signed 128-bit integers. Run from statistics/gaussian-simes. The integer recurrences build in a temporary directory. Two longer checks use up to six workers by default. Set SIME_WORKERS=1 to run them serially. Allow several minutes or more.

~~~sh
python3 -B replay.py --rank-one-pairs
~~~

| Check | Output |
| --- | --- |
| [Rank-one interior](notebook/checks/check_rank_one_pairs.py) | [Short certificate](notebook/results/rank-one-pairs-checks.txt) |
| [Boundary](notebook/checks/check_pair_extension.py) | [Four-edge integral](notebook/results/pair-extension-checks.txt) |
| [Repeated leaf](notebook/checks/check_pair_merge.py) | [Merge](notebook/results/pair-merge-checks.txt) |
| [Two singular values](notebook/checks/check_pair_spectrum.py) | [Norm bound](notebook/results/pair-spectrum-checks.txt) |
| [Cross-checks](notebook/checks/audit_pair_extension.py) | [Finite checks](notebook/results/pair-extension-audit.txt) |

[Verification notes](notebook/1196-1205/1204-pairs-review.md) explain the analytic dependencies and the checks that reuse parts of earlier implementations. Independent review is pending.

## Three independent tests and any fourth direction

[Notes 1188–1195](notebook/1188-1195/README.md) use Python 3.10 or later, python-flint 0.9.0 and a GNU C++17 compiler supporting signed 128-bit integers. Run in statistics/gaussian-simes. The [C++ recurrence](notebook/checks/star_bernstein.cpp) builds in a temporary directory. The boundary check defaults to at most six workers. To limit it to one, set SIME_WORKERS=1. Allow several minutes.

~~~sh
python3 -B replay.py --star-series
~~~

| Check | Output |
| --- | --- |
| [Bernstein coefficients](notebook/checks/check_star_bernstein.py) | [Fixed cutoff](notebook/results/star-bernstein-checks.txt) |
| [Single-edge comparison](notebook/checks/check_star_bridge.py) | [Boundary cover](notebook/results/star-bridge-checks.txt) |
| [Merging](notebook/checks/check_star_merge.py) | [Angles and double mass](notebook/results/star-merge-checks.txt) |
| [Cross-checks](notebook/checks/audit_star_bridge.py) | [Tables and recurrence](notebook/results/star-bridge-audit.txt) |

[Scope of verification](notebook/1188-1195/1194-star-review.md) lists the finite checks, a correction to an exploratory bound and earlier dependencies. The mathematical arguments await independent review.

## Three tests and their standardized sum

[Notes 1178–1187](notebook/1178-1187/README.md) include five programs. Run in statistics/gaussian-simes with Python 3.10 or later, python-flint 0.9.0 and a C++17 compiler supporting __int128. The first command checks the new estimates. The next three revisit earlier results used in the drafts.

~~~sh
python3 -B replay.py --entry-strips
python3 -B replay.py --three-all
python3 -B replay.py --four-low
python3 -B replay.py --four-high
~~~

| Check | Output |
| --- | --- |
| [Integer cover](notebook/checks/check_entry_strips.cpp) | [Parameter boxes](notebook/results/entry-strips-checks.txt) |
| [Interval audit](notebook/checks/audit_entry_strips.py) | [Second cover](notebook/results/entry-strips-audit.txt) |
| [Finite insertion](notebook/checks/check_finite_insertion.py) | [Constants and threshold cases](notebook/results/finite-insertion-checks.txt) |
| [Four tests](notebook/checks/check_sum_four.py) | [Clipped volumes, high levels and group constants](notebook/results/sum-four-checks.txt) |
| [Quadrature](notebook/checks/audit_sum_four.py) | [Separate middle calculation](notebook/results/sum-four-audit.txt) |

The last two methods share the perturbation estimate and the Arb library. The explicit group tolerances use the stronger bound from clipped volumes. The analytic reductions still need independent review.

## Adding one correlated test

[Notes 1172–1177](notebook/1172-1177/README.md) use an [integer certificate](notebook/checks/check_shift_curvature.py), a [separate interval proof](notebook/checks/audit_shift_curvature.py) and [16 algebra checks](notebook/shift-curvature.smt2). Use Python 3.10 or later, python-flint 0.9.0 and Z3 on the executable path in statistics/gaussian-simes. The first command runs the integer certificate alone with the standard library.

~~~sh
python3 -I -B notebook/checks/check_shift_curvature.py
python3 -B replay.py --shift-curvature
~~~

[Integer output](notebook/results/shift-curvature-checks.txt) · [Arb output](notebook/results/shift-curvature-audit.txt) · [Z3 output](notebook/results/shift-curvature-algebra.txt)

The programs cover the bounded part of the interval estimate and selected algebra. The analytic steps and earlier dependencies await independent review.

## Unequal weights outside concentrated groups

[Notes 1157–1171](notebook/1157-1171/README.md) include [28 real-algebra checks](notebook/unequal-exceptions.smt2) and [exact finite tests](notebook/checks/check_unequal_exceptions.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.

~~~sh
python3 -B replay.py --unequal-exceptions
~~~

[Z3 output](notebook/results/unequal-exceptions-checks.txt) · [Grid output](notebook/results/unequal-exceptions-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.

## A fixed number of exceptions

[Notes 1143–1156](notebook/1143-1156/README.md) include [24 real-algebra checks](notebook/fixed-exceptions.smt2) and [exact finite tests](notebook/checks/check_fixed_exceptions.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.

~~~sh
python3 -B replay.py --fixed-exceptions
~~~

[Z3 output](notebook/results/fixed-exceptions-checks.txt) · [Grid output](notebook/results/fixed-exceptions-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.

## Two concentrated groups under one condition

[Notes 1133–1142](notebook/1133-1142/README.md) include [24 real-algebra checks](notebook/shared-strips.smt2) and [exact finite tests](notebook/checks/check_shared_strips.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.

~~~sh
python3 -B replay.py --shared-strips
~~~

[Z3 output](notebook/results/shared-strips-checks.txt) · [Grid output](notebook/results/shared-strips-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.

## Two groups of arbitrary weights

[Notes 1123–1132](notebook/1123-1132/README.md) include [24 real-algebra checks](notebook/light-groups.smt2) and [exact finite tests](notebook/checks/check_light_groups.py). Use Python 3.10 or later and Z3 on the executable path in statistics/gaussian-simes.

~~~sh
python3 -B replay.py --light-groups
~~~

[Z3 output](notebook/results/light-groups-checks.txt) · [Grid output](notebook/results/light-groups-grid.txt)

The checks cover selected steps. The probability arguments and limiting estimates still need independent review.

## Two concentrated groups at every level

[Notes 1116–1122](notebook/1116-1122/README.md) include [14 polynomial implications](notebook/upper-groups.smt2) and [their output](notebook/results/upper-groups-checks.txt). In statistics/gaussian-simes use Python 3.10 or later with Z3 on the executable path.

~~~sh
python3 -B replay.py --upper-groups
~~~

The algebra checks do not verify the asymptotic or probability arguments. Those drafts still need independent review.

## Near one line at all levels

[Notes 1108–1115](notebook/1108-1115/README.md) use rational scalar checks, 16 Z3 queries and 240 tests of the moving intervals. From statistics/gaussian-simes, use Python 3.10 or later with Z3 on the executable path.

~~~sh
python3 -B replay.py --upper-strips
~~~

The two Python checks use only the standard library. The Z3 file was tested with versions 4.13.4 and 4.8.12. The analytic proof still needs independent review.

## Concentrated groups at small levels

[Notes 1098–1107](notebook/1098-1107/README.md) include [21 real-algebra checks](notebook/radial-crossings.smt2) and [their output](notebook/results/radial-crossings-checks.txt). In statistics/gaussian-simes use Python 3.10 or later with Z3 on the executable path.

~~~sh
python3 -B replay.py --radial-crossings
~~~

The queries negate selected polynomial implications. Z3 4.13.4 and 4.8.12 both returned unsat for all 21. The probability comparisons and limiting arguments still need independent review.

## Two groups with arbitrary cross-correlations

[Notes 1093–1097](notebook/1093-1097/README.md) use two checks of the same 52 parameter choices. In statistics/gaussian-simes, use Python 3.10 or later and python-flint 0.9.0 for the first command. The second command runs the rational audit alone using the standard library.

~~~sh
python3 -B replay.py --group-means
python3 -I -B notebook/checks/audit_group_means.py
~~~

The checks cover entire level intervals. The analytic arguments in these notes still need independent review.

## Two groups with weak cross-correlations

For [Notes 1088–1092](notebook/1088-1092/README.md), run the following from statistics/gaussian-simes with Python 3.10 or later. Only standard-library rational arithmetic is needed.

~~~sh
python3 -B replay.py --weak-bridge
~~~

This checks scalar bounds and the six-test example. The comparison of Gaussian probabilities remains an analytic proof draft.

## Moving reference coordinates

[Notes 1082–1087](notebook/1082-1087/README.md) allow arbitrarily many groups of unbounded size under correlation and weight conditions. Use Python 3.10+ and python-flint 0.9.0 from statistics/gaussian-simes.

~~~sh
python3 -B replay.py --reference-shift
~~~

This checks the 31 parameter choices in Note 1084 and additional constants used in Notes 1085–1086. The runner compares the two main weight tables with the stated ranges. The probabilistic arguments still require mathematical review.

## Independent groups

[Notes 1074–1081](notebook/1074-1081/README.md) include three programs. Run from statistics/gaussian-simes using Python 3.10+ with python-flint 0.9.0. The second command uses the standard library alone for the rank table.

~~~sh
python3 -B replay.py --independent-groups
python3 -I -B notebook/checks/check_ray_ranks.py
~~~

Two programs check the 48 rank bounds by different integrations. A third checks the 22 size bounds. The runner also checks both tables and the four examples in Note 1081 against program output. The asymptotic result in Note 1080 uses an analytic argument.

## Bounds for any number of tests

[Notes 1063–1073](notebook/1063-1073/README.md) include four programs. With python-flint 0.9.0 and Python 3.10 or later, run the first command from statistics/gaussian-simes. The second command checks only the 5% row with a 0.48 lower bound on absolute correlations. It uses the standard library alone.

~~~sh
python3 -B replay.py --first-level
python3 -I -B notebook/checks/check_first_integer.py
~~~

The runner also compares the two tables with the computed parameters, including the auxiliary constants in Note 1067. Both arithmetic methods leave the mathematical reductions to independent review.

## Four tests at levels up to 5%

[Notes 1046–1062](notebook/1046-1062/proof.md) include eight [checks and logs](notebook/1046-1062/1061-four-review.md). Use Python 3.10 or later with assertions enabled. From statistics/gaussian-simes in a Python environment, run the following commands.

~~~sh
python3 -m pip install python-flint==0.9.0
python3 -B replay.py --four-low
~~~

The direct check repeats the two-direction estimates with fresh subdivisions and evaluates Gaussian tails without the integer tables. Both versions rely on the same analytic reductions, which still await independent review.

## Projection and correlation graphs

Use Python 3.10 or later and python-flint 0.9.0. Run from this directory with assertions enabled.

~~~sh
python3 -B replay.py --projection-graph
~~~

| Arithmetic | Output |
| --- | --- |
| [Arb at 120 bits](notebook/checks/check_projection_graph.py) | [Endpoint and rank comparisons](notebook/results/projection-graph-checks.txt) |
| [Integer intervals](notebook/checks/audit_projection_graph.py) | [103 quantiles](notebook/results/projection-graph-audit.txt) |

The second program can also run alone with the standard library. Both check the finite comparisons in the [geometric proof](notebook/583-591/proof.md). The reduction to lower-dimensional Simes inequalities is conditional.

~~~sh
python3 -I -S -B notebook/checks/audit_projection_graph.py
~~~

## Four tests near level one

Use Python 3.10 or later, python-flint 0.9.0 and a C++17 compiler with pthread support. Run from this directory with assertions enabled.

~~~sh
python3 -B replay.py --four-high
~~~

The command replays both three-test middle-range checks below, then runs [the new check](notebook/checks/check_four_high.py) against [the recorded output](notebook/results/four-high-checks.txt). The final check uses 120-bit Arb arithmetic for the pair integrals and constants and enumerates threshold labels. See [the proof](notebook/577-582/proof.md) for the use of all three outputs and the dependence on the three-test theorem at level $3/4$.

## Three tests at every level

From this directory, use Python 3.10 or later, python-flint 0.9.0 and a C++17 compiler supporting the pthread flag. Keep assertions enabled.

~~~sh
python3 -B replay.py --three-all
~~~

The command compares six outputs, three from [the lower range](notebook/559-566/), the two below from [the middle range](notebook/573-576/) and one from [the upper range](notebook/567-572/). The angular check builds a temporary executable and tables and runs six threads.

| Middle range | Output |
| --- | --- |
| [Merging](notebook/checks/check_three_merge.py) | [Rectangles](notebook/results/three-merge-checks.txt) |
| [Tables and checks](notebook/checks/check_three_angles.py) · [Angular integrals](notebook/checks/audit_three_angles.cpp) | [Angle bands](notebook/results/three-angle-checks.txt) |

See the [argument](notebook/573-576/proof.md) and [arithmetic details](notebook/573-576/576-angle-audit.md). The computations rely on the mathematical reductions. Independent review is pending.

## Three tests and the last three ranks

Use Python 3.10 or later with python-flint 0.9.0 and assertions enabled. From this directory run

~~~sh
python3 -B replay.py --upper-three
~~~

| Check | Result |
| --- | --- |
| [Three tests](notebook/checks/check_three_high.py) | [Bin identities and bounds](notebook/results/three-high-level-checks.txt) |
| [Last three ranks](notebook/checks/check_last_three.py) | [Counts and bounds](notebook/results/last-three-checks.txt) |

The [proof](notebook/567-572/proof.md) uses analytic arguments for arbitrary test counts and references the comparison in [Note 553](notebook/553-558/553-joint-tail.md). The two programs verify its finite comparisons.

## Three tests up to 5%

Use Python 3.10 or later with python-flint 0.9.0 and assertions enabled. From this directory run the [Notes 559–566](notebook/559-566/) checks with

~~~sh
python3 -B replay.py --three-low
~~~

| Check | Result |
| --- | --- |
| [Angular bounds](notebook/checks/check_three_inner.py) | [Ordered cover](notebook/results/three-inner-checks.txt) |
| [Density and regression](notebook/checks/check_three_outer.py) | [Interval cover](notebook/results/three-outer-checks.txt) |
| [Coefficients, constants and cross-checks](notebook/checks/check_three_audit.py) | [Local results](notebook/results/three-audit-checks.txt) |
| [Separate non-Gaussian examples](notebook/checks/check_box_obstruction.py) | [Exact arithmetic](notebook/results/box-obstruction-checks.txt) |

The first three programs accompany the [proof](notebook/559-566/proof.md). The fourth is separate. The complete argument still requires independent review.

## Initial selections and deletions

Run the [Notes 553–558](notebook/553-558/) checks from this directory with Python 3.10 or later, python-flint and Z3.

~~~sh
python3 -B replay.py --pruning
~~~

| Check | Result |
| --- | --- |
| [Finite trees](notebook/checks/check_pruning_tree.py) | [Exact counts](notebook/results/pruning-tree-checks.txt) |
| [Three-test bounds](notebook/checks/check_pruning_bounds.py) | [Arb intervals](notebook/results/pruning-bounds-checks.txt) |
| [Perturbed examples](notebook/checks/check_pruning_examples.py) | [Trees for six parameter groups](notebook/results/pruning-examples-checks.txt) |
| [Local identities and bounds](notebook/pruning.smt2) | [9 × unsat](notebook/results/pruning-algebra.txt) |

The finite checks verify the listed identities and constants. They leave the Gaussian comparison and its application to arbitrary trees for independent review.

## Three lines with gaps from 54° to 66°

Run the [Notes 548–552](notebook/548-552/) checks in the project directory using Python 3.10 or later, python-flint and Z3.

~~~sh
python3 -B replay.py --angle-window
~~~

| Check | Result |
| --- | --- |
| [Uniform constants](notebook/checks/check_angle_window.py) | [Arb bounds](notebook/results/angle-window-checks.txt) |
| [Integrals and second derivatives](notebook/checks/check_angle_integrals.py) | [Eight examples](notebook/results/angle-integral-checks.txt) |
| [Local polynomial identities and inequalities](notebook/angle-window.smt2) | [13 × unsat](notebook/results/angle-window-algebra.txt) |

The constants enter the proof. The central differences are diagnostics. The programs leave the probability arguments, derivatives, limits and maximum principle for independent review.

## Three equiangular lines

Run the [Notes 545–547](notebook/545-547/) checks in the project directory with Python 3.10 or later, python-flint and Z3.

~~~sh
python3 -B replay.py --three-lines
~~~

| Check | Result |
| --- | --- |
| [Conditional and radial integrals](notebook/checks/check_three_lines.py) | [Intervals](notebook/results/three-lines-checks.txt) |
| [Local algebra](notebook/three-lines.smt2) | [13 × unsat](notebook/results/three-lines-algebra.txt) |

The ten examples and the 5% perturbation bound supplement the analytic argument. The programs do not verify the global maximum argument or the limit at either endpoint.

## Joint changes of mass and direction

Run the [Notes 536–544](notebook/536-544/) checks in the project directory with Python 3.10 or later, python-flint and Z3.

~~~sh
python3 -B replay.py --mixed-curvature
~~~

| Check | Result |
| --- | --- |
| [Three lines](notebook/checks/check_planar_curvature.py) | [Boundary and derivatives](notebook/results/planar-curvature-checks.txt) |
| [Three dimensions](notebook/checks/check_ridge_variation.py) | [Density and boundary](notebook/results/ridge-variation-checks.txt) |
| [Identities and signs](notebook/mixed-curvature.smt2) | [12 × unsat](notebook/results/mixed-curvature-algebra.txt) |

The programs check two specific configurations and local algebra. They do not certify the regularity and extremum arguments or the full moving-boundary calculation.

## A finite worst case at fixed rank

For [Notes 529–535](notebook/529-535/) run the following in the project directory with Python 3.10 or later, python-flint and Z3.

~~~sh
python3 -B replay.py --finite-extremizer
~~~

| Check | Result |
| --- | --- |
| [Counts, derivatives and bounds](notebook/checks/check_finite_extremizer.py) | [Integer and interval checks](notebook/results/finite-extremizer-checks.txt) |
| [Real algebra](notebook/finite-extremizer.smt2) | [10 × unsat](notebook/results/finite-extremizer-algebra.txt) |

The checks compare two formulas for the diagonal derivative at eight levels and verify the five conditional integer bounds at 5%. They do not certify the arguments about integration, extrema or limits.

## Random representatives under arbitrary correlations

For [Notes 521–528](notebook/521-528/) use Python 3.10 or later with python-flint and Z3. The checks include 46,656 finite tables, all 4,095 nonempty subsets of one grid, rational projection identities, 17 algebraic implications and 33 interval comparisons.

~~~sh
python3 -B replay.py --joint-return
~~~

| Check | Result |
| --- | --- |
| [Finite tables and projections](notebook/checks/check_joint_return.py) | [Results](notebook/results/joint-return-checks.txt) |
| [Real algebra](notebook/joint-return.smt2) | [17 × unsat](notebook/results/joint-return-algebra.txt) |
| [Coefficient 1](notebook/checks/check_endpoint_coefficient.py) | [Intervals](notebook/results/endpoint-coefficient-checks.txt) |

The scripts do not verify the full Gaussian integrations or limits. To check the revised rectangle in Note 520, also run the next command.

## When representatives disagree

For [Notes 512–520](notebook/512-520/) use Python 3.10 or later with python-flint and Z3. The finite checks cover 20 interval comparisons, 3,375 scores, 17,131 box comparisons, 32 disagreement identities and 13 algebraic implications.

~~~sh
python3 -B replay.py --pick-gap
~~~

| Check | Result |
| --- | --- |
| [Intervals and finite tables](notebook/checks/check_pick_gap.py) | [Results](notebook/results/pick-gap-checks.txt) |
| [Real algebra](notebook/pick-gap.smt2) | [13 × unsat](notebook/results/pick-gap-algebra.txt) |

The scripts do not verify the probability estimates, integrations or limits. Note 519 is analytic.

## Nearly repeated tests

For [Notes 498–511](notebook/498-511/), use Python 3.10 or later with python-flint and Z3. The checks concern specific steps in Notes 498–508. They cover eight one-dimensional loss intervals, 540 dilations, 78 singular Gram matrices and 2,541 finite selection comparisons.

~~~sh
python3 -B replay.py --cluster-transfer
~~~

| Check | Result |
| --- | --- |
| [Interval and rational arithmetic](notebook/checks/check_cluster_transfer.py) | [Results](notebook/results/cluster-transfer-checks.txt) |
| [Real algebra](notebook/cluster-transfer.smt2) | [14 × unsat](notebook/results/cluster-transfer-algebra.txt) |

The probability estimates, passage to the limits and random representative argument require separate review.

## Early and late crossings

For [Notes 489–497](notebook/489-497/), use Python 3.10 or later with python-flint and Z3. The script checks 1,080 Gaussian section comparisons, 72 Gram matrices, 432 noise margins, 19,900 exact probability calculations, 65,536 paired score comparisons and 192 radial tail comparisons.

~~~sh
python3 -B replay.py --spectral-limit
~~~

| Check | Result |
| --- | --- |
| [Intervals and rational arithmetic](notebook/checks/check_spectral_limit.py) | [Results](notebook/results/spectral-limit-checks.txt) |
| [Real algebra](notebook/spectral-limit.smt2) | [17 × unsat](notebook/results/spectral-limit-algebra.txt) |

The convergence of the Gaussian processes at fixed thresholds, the replacement of late crossings and the strict inequalities require separate mathematical review.

## Mean squared correlation

For [Notes 478–488](notebook/478-488/), use Python 3.10 or later with python-flint and Z3. The script checks 64 Gram matrices and pairs of Jacobians, 5,000 positive records, 59,049 tables with possible omissions, 128 exponent choices and 38 finite instances of the formulas in Note 488.

~~~sh
python3 -B replay.py --late-crossings
~~~

| Check | Result |
| --- | --- |
| [Rational and interval arithmetic](notebook/checks/check_late_crossings.py) | [Results](notebook/results/late-crossings-checks.txt) |
| [Local algebra](notebook/late-crossings.smt2) | [16 × unsat](notebook/results/late-crossings-algebra.txt) |

The checks cover selected identities and inequalities. Selection at a random crossing, the Gaussian integral comparisons, and uniformity of the limits still need mathematical review.

## Shared Gaussian inputs

For [Notes 466–477](notebook/466-477/), use Python 3.10 or later with python-flint and Z3. The script checks 564 pairs of Gaussian integrals, 960 slope inequalities, 3,400 projections, 19,683 record configurations, 128 exponent choices and 280 covariance derivative identities. It also checks the constants in the 5% example and 625 cases of independent repetitions.

~~~sh
python3 -B replay.py --rare-union
~~~

| Check | Output |
| --- | --- |
| [Intervals and rational arithmetic](notebook/checks/check_rare_union.py) | [Results](notebook/results/rare-union-checks.txt) |
| [Local algebra](notebook/rare-union.smt2) | [20 × unsat](notebook/results/rare-union-algebra.txt) |

## Crossing at different times

For [Notes 459–465](notebook/459-465/), use Python 3.10 or later with python-flint and Z3. The script brackets a cutoff for six independent models and checks 800 density derivatives, 9,870 phase counts, 7,776 conditional products, 1,875 exact survival identities and 157,464 ordered pairs. Z3 checks 17 polynomial implications.

~~~sh
python3 -B replay.py --cutoffs
~~~

| Check | Output |
| --- | --- |
| [Intervals and exact counts](notebook/checks/check_simultaneous_cutoffs.py) | [Results](notebook/results/simultaneous-cutoffs-checks.txt) |
| [Local algebra](notebook/simultaneous-cutoffs.smt2) | [17 × unsat](notebook/results/simultaneous-cutoffs-algebra.txt) |

## Several correlation scales

For [Notes 448–458](notebook/448-458/), use Python 3.10 or later with python-flint and Z3. The checks cover 961 exponent choices, 102,400 score configurations, 21,870 discrete stopping payments, 1,404 pairs of kernel evaluations, 665,500 ordered pairs in small models, 3,584 retention cases and 22 local algebraic implications.

~~~sh
python3 -B replay.py --variable
~~~

| Check | Output |
| --- | --- |
| [Intervals and exact counts](notebook/checks/check_variable_neighbours.py) | [Results](notebook/results/variable-neighbours-checks.txt) |
| [Local algebra](notebook/variable-neighbours.smt2) | [22 × unsat](notebook/results/variable-neighbours-algebra.txt) |

## Overlapping neighbourhoods

For [Notes 439–447](notebook/439-447/), use Python 3.10 or later with python-flint and Z3. The checks cover 6,185 conditional probabilities for three tests, 720 evaluations of the Gaussian kernel identity, 122,880 projection bounds, 387,828 edge classifications and 21 local algebraic implications.

~~~sh
python3 -B replay.py --neighbours
~~~

| Check | Output |
| --- | --- |
| [Intervals and exact counts](notebook/checks/check_neighbour_times.py) | [Results](notebook/results/neighbour-times-checks.txt) |
| [Local algebra](notebook/neighbour-times.smt2) | [21 × unsat](notebook/results/neighbour-times-algebra.txt) |

## Unequal weights

For [Notes 428–438](notebook/428-438/), use Python 3.10 or later and Z3. The scripts check selected steps in 428–436, including 51,230 schedules, 219,258 pair bounds, 59,049 record arrays, 26,334 fractional stops, 9,330 backward replacements and 23 local algebraic implications.

~~~sh
python3 -B replay.py --clocks
~~~

| Check | Output |
| --- | --- |
| [Exact counts](notebook/checks/check_weight_clocks.py) | [Results](notebook/results/weight-clocks-checks.txt) |
| [Local algebra](notebook/weight-clocks.smt2) | [23 × unsat](notebook/results/weight-clocks-algebra.txt) |

## Nearly identical tests

For [Notes 417–427](notebook/417-427/), use Python 3.10 or later, python-flint 0.9.0 and Z3. The scripts check 208,012 count vectors for a paired example, 254,253 graphs with point states, 95,650 exact insertion integrals, 30,409 interval bounds on chain distances and 22 local algebraic implications.

~~~sh
python3 -B replay.py --partners
~~~

| Check | Output |
| --- | --- |
| [Paired example](notebook/checks/check_pair_limit.py) | [Results](notebook/results/pair-limit-checks.txt) |
| [Counting and intervals](notebook/checks/check_near_partners.py) | [Results](notebook/results/near-partners-checks.txt) |
| [Local algebra](notebook/near-partners.smt2) | [22 × unsat](notebook/results/near-partners-algebra.txt) |

## Gaussian groups

For [Notes 406–416](notebook/406-416/), run the following command from the project directory with Python 3.10 or later, python-flint 0.9.0 and Z3. The two scripts cover selected steps in 406–415. They check 87,380 cyclic count vectors, 2,080 Poisson coefficients, 11,260 pairs of matchings, 393,732 pairs of polynomial graphs, 90 conditional probability bounds, intervals for a limiting curve and 24 algebraic implications.

~~~sh
python3 -B replay.py --transition
~~~

| Check | Output |
| --- | --- |
| [Counting and intervals](notebook/checks/check_block_transition.py) | [Results](notebook/results/block-transition-checks.txt) |
| [Local algebra](notebook/block-transition.smt2) | [24 × unsat](notebook/results/block-transition-algebra.txt) |

The [plot](notebook/406-416/block-transition.svg) uses ordinary floating-point arithmetic for display. The intervals in Note 415 come from the separate Arb check. To regenerate the graphic, run the [plotting script](notebook/checks/plot_block_transition.py).

~~~sh
python3 -B notebook/checks/plot_block_transition.py > notebook/406-416/block-transition.svg
~~~

## First crossings

[Notes 398–405](notebook/398-405/) use Python 3.10 or later, python-flint 0.9.0 and Z3. Run the command below from the project directory. Checks cover 20,832 rational comparisons, 27,328 polynomials, seven interval calculations, 98,304 finite prefix comparisons and 24 local algebraic implications.

~~~sh
python3 -B replay.py --retained
~~~

| Check | Output |
| --- | --- |
| [Finite examples](notebook/checks/check_retained.py) | [Results](notebook/results/retained-checks.txt) |
| [Local algebra](notebook/retained.smt2) | [24 × unsat](notebook/results/retained-algebra.txt) |

## Relative error

[Notes 390–397](notebook/390-397/) use Python 3.10 or later, python-flint 0.9.0 and Z3 for the two archived checks. They cover 36 polynomial tests of Gaussian integration by parts, finite comparisons, a singular example and 24 local algebraic implications.

~~~sh
python3 -B replay.py --energy
~~~

| Check | Output |
| --- | --- |
| [Moments, averaging and pairs](notebook/checks/check_count_energy.py) | [Results](notebook/results/count-energy-checks.txt) |
| [Local algebra](notebook/count-energy.smt2) | [24 × unsat](notebook/results/count-energy-algebra.txt) |

Two additional scripts run separately. The [power comparison](notebook/checks/check_power_max.py) uses integers and fractions. The [quadrature check](notebook/checks/check_energy_direct.py) uses NumPy and SciPy with a tolerance of $2\times10^{-7}$.

~~~sh
python3 -B notebook/checks/check_power_max.py
python3 -B notebook/checks/check_energy_direct.py
~~~

## Groups on different scales

[Notes 383–389](notebook/383-389/) use Python 3.10 or later, python-flint 0.9.0 and Z3 for local checks. From the project directory, run the command below to check 73,728 paths, 18,423 product identities, finite moments, interval enclosures and 24 algebraic implications.

~~~sh
python3 -B replay.py --groups
~~~

| Check | Output |
| --- | --- |
| [Enumeration and intervals](notebook/checks/check_group_stopping.py) | [Results](notebook/results/group-stopping-checks.txt) |
| [Local algebra](notebook/group-stopping.smt2) | [24 × unsat](notebook/results/group-stopping-algebra.txt) |

## Many tests from few Gaussian variables

[Notes 377–382](notebook/377-382/) use Python 3.10 or later, python-flint 0.9.0 and Z3 for local checks. Run in the project directory. The code checks 65,534 relative sign vectors, second moments at five dimensions, and 24 algebraic implications.

~~~sh
python3 -B replay.py --quadratic
~~~

| Check | Output |
| --- | --- |
| [Relative signs and interval integration](notebook/checks/check_quadratic_tail.py) | [Enclosures](notebook/results/quadratic-tail-checks.txt) |
| [Local algebra](notebook/quadratic-tail.smt2) | [24 × unsat](notebook/results/quadratic-tail-algebra.txt) |

Optional [direct integration](notebook/checks/check_cube_direct.py) uses SciPy and compares the same five dimension choices with the interval midpoints to an absolute tolerance of $10^{-8}$. This floating-point check runs separately.

~~~sh
python3 -B notebook/checks/check_cube_direct.py
~~~

## A correlation bound independent of dimension

[Notes 370–376](notebook/370-376/) use Python 3.9 or later and Z3 for local checks. These cover 19,525 Poisson count profiles, a finite-rank identity, eight finite-field examples and 24 algebraic implications.

~~~sh
python3 -B replay.py --poisson
~~~

| Check | Output |
| --- | --- |
| [Integer and rational checks](notebook/checks/check_poisson_gain.py) | [Counts](notebook/results/poisson-gain-checks.txt) |
| [Local algebra](notebook/poisson-gain.smt2) | [24 × unsat](notebook/results/poisson-gain-algebra.txt) |

## A count of correlated pairs

[Notes 362–369](notebook/362-369/) use Python’s standard library and Z3. The checks cover 125,466 bin profiles, finite sampling and stopping identities, and 24 algebraic implications.

~~~sh
python3 -B replay.py --residual
~~~

| Check | Output |
| --- | --- |
| [Integer and rational checks](notebook/checks/check_residual_ranks.py) | [Counts](notebook/results/residual-ranks-checks.txt) |
| [Local algebra](notebook/residual-ranks.smt2) | [24 × unsat](notebook/results/residual-ranks-algebra.txt) |

## A bounded exponential average

[Notes 355–361](notebook/355-361/) use the Python standard library and Z3. The checks cover finite score paths, regression identities, rank caps and 24 algebraic implications.

~~~sh
python3 -B replay.py --transfer
~~~

| Check | Output |
| --- | --- |
| [Integer and rational checks](notebook/checks/check_terminal_transfer.py) | [Counts](notebook/results/terminal-transfer-checks.txt) |
| [Local algebra](notebook/terminal-transfer.smt2) | [24 × unsat](notebook/results/terminal-transfer-algebra.txt) |

## An average over pairs

[Notes 340–354](notebook/340-354/) use Python 3.10 or later and Z3. The checks cover finite grids, pair contributions, Gram matrices, graphs and 38 algebraic implications.

~~~sh
python3 -B replay.py --flat
~~~

| Check | Output |
| --- | --- |
| [Integer checks](notebook/checks/check_flat_density.py) | [Counts](notebook/results/flat-density-checks.txt) |
| [Local algebra](notebook/flat-density.smt2) | [22 × unsat](notebook/results/flat-density-algebra.txt) |
| [Capped ranks and Gram matrices](notebook/checks/check_capped_boundary.py) | [Counts](notebook/results/capped-boundary-checks.txt) |
| [Additional algebra](notebook/capped-boundary.smt2) | [16 × unsat](notebook/results/capped-boundary-algebra.txt) |

## Weak and mixed correlations

[Notes 331–339](notebook/331-339/) use python-flint 0.9.0 and Z3. These checks cover the scalar estimates, finite examples and 31 algebraic implications.

~~~sh
python3 -B replay.py --slices
~~~

| Check | Output |
| --- | --- |
| [Bounds and examples](notebook/checks/certify_window.py) | [Intervals and counts](notebook/results/window-checks.txt) |
| [Local algebra](notebook/window.smt2) | [31 × unsat](notebook/results/window-algebra.txt) |

## Conditions on the correlation matrix

[Notes 325–330](notebook/325-330/) use python-flint 0.9.0 and Z3. The checks include the finite example and 17,493 exact cyclic inner products.

~~~sh
python3 -B replay.py --horizon
~~~

| Check | Output |
| --- | --- |
| [Bounds and examples](notebook/checks/certify_horizon.py) | [Intervals and counts](notebook/results/horizon-checks.txt) |
| [Local algebra](notebook/horizon.smt2) | [20 × unsat](notebook/results/horizon-algebra.txt) |

## Within-group correlations

[Notes 319–324](notebook/319-324/) use python-flint 0.9.0 and Z3. The finite examples use exact counts and scalar bounds.

~~~sh
python3 -B replay.py --close
~~~

| Check | Output |
| --- | --- |
| [Constants and example](notebook/checks/certify_close_times.py) | [Intervals](notebook/results/close-times-checks.txt) |
| [Local algebra](notebook/close-times.smt2) | [22 × unsat](notebook/results/close-times-algebra.txt) |

## Comparing thresholds

[Notes 313–318](notebook/313-318/) use python-flint 0.9.0 and Z3. The checks cover scalar bounds and 12 algebraic steps.

~~~sh
python3 -B replay.py --shift
~~~

| Check | Output |
| --- | --- |
| [Scalar bounds](notebook/checks/certify_shift.py) | [Intervals](notebook/results/shift-checks.txt) |
| [Local algebra](notebook/shift.smt2) | [12 × unsat](notebook/results/shift-algebra.txt) |

## Two common factors

[Notes 310–312](notebook/310-312/) use python-flint 0.9.0 and Z3. Run from the project directory to check the bounds and the 13 printed rows.

~~~sh
python3 -B replay.py --factors
~~~

| Check | Output |
| --- | --- |
| [Interval bounds](notebook/checks/certify_two_factors.py) | [13 cases](notebook/results/two-factors-checks.txt) |
| [Local algebra](notebook/two-factors.smt2) | [10 × unsat](notebook/results/two-factors-algebra.txt) |

For a finer check, set the working precision to 256 bits and call the same bounds on a different grid. This produces new upper bounds, so compare them with 0.05.

~~~sh
python3 -B notebook/checks/certify_two_factors.py --fine
~~~

## Dense dependence

[Notes 305–309](notebook/305-309/) use python-flint 0.9.0 and Z3. These checks cover local algebra and a finite grid of scalar functions.

~~~sh
python3 -B replay.py --dense
~~~

| Check | Output |
| --- | --- |
| [Tangent extension](notebook/checks/audit_tangent.py) | [Intervals](notebook/results/tangent-checks.txt) |
| [Scalar implications](notebook/tangent.smt2) | [10 × unsat](notebook/results/tangent-algebra.txt) |

## Growing row sums

[Notes 292–296](notebook/292-296/), [297–300](notebook/297-300/), and [301–304](notebook/301-304/) use Python 3 and Z3. The first check below also covers earlier steps used in this argument.

~~~sh
python3 -B replay.py --rows
~~~

| Check | Output |
| --- | --- |
| [Shares and jumps](notebook/checks/audit_energy.py) | [Earlier checks](notebook/results/energy-checks.txt) |
| [Merging and moving a partner](notebook/checks/audit_moving_partner.py) | [Finite cases](notebook/results/moving-partner-checks.txt) |
| [Selected inequalities](notebook/moving-partner.smt2) | [12 × unsat](notebook/results/moving-partner-algebra.txt) |
| [Weighted tuples](notebook/checks/audit_compatible_tuples.py) | [Graphs and exponents](notebook/results/compatible-tuples-checks.txt) |
| [Changing levels](notebook/compatible-tuples.smt2) | [9 × unsat](notebook/results/compatible-tuples-algebra.txt) |
| [Weighted draws](notebook/checks/audit_active_neighbors.py) | [Finite checks](notebook/results/active-neighbors-checks.txt) |
| [Local counts](notebook/active-neighbors.smt2) | [10 × unsat](notebook/results/active-neighbors-algebra.txt) |

## Growing dimension

[Notes 288–291](notebook/288-291/) use Python 3 and Z3. In the project directory, run the following command.

~~~sh
python3 -B replay.py --growth
~~~

| Check | Output |
| --- | --- |
| [Capped thresholds, ordering and graphs](notebook/checks/audit_growing_degree.py) | [Finite cases](notebook/results/growing-degree-checks.txt) |
| [Selected inequalities](notebook/growing-degree.smt2) | [12 × unsat](notebook/results/growing-degree-algebra.txt) |

## Singular and nearly repeated tests

[Notes 283–287](notebook/283-287/) use Python 3 and Z3. Run in the project directory.

~~~sh
python3 -B replay.py --singular
~~~

| Check | Output |
| --- | --- |
| [Pivotal sets](notebook/checks/audit_pivotal_sets.py) | [Finite cases](notebook/results/pivotal-sets-checks.txt) |
| [Cone and exponent algebra](notebook/singular-components.smt2) | [12 × unsat](notebook/results/singular-components-checks.txt) |
| [Group replacements](notebook/checks/audit_row_only.py) | [Event comparisons](notebook/results/row-only-checks.txt) |
| [Local inequalities](notebook/row-blocks.smt2) | [10 × unsat](notebook/results/row-blocks-checks.txt) |

## Repeated tests

For [Notes 277–282](notebook/277-282/), use Python 3.10 or later in the project directory. Both checks use only the standard library.

~~~sh
python3 -B replay.py --queries
~~~

| Check | Output |
| --- | --- |
| [Derivatives](notebook/checks/audit_query_derivatives.py) | [Exact integrals](notebook/results/query-derivatives-checks.txt) |
| [Insertions](notebook/checks/audit_query_geometry.py) | [Finite cases](notebook/results/query-geometry-checks.txt) |

The tests cover finite identities and parameter choices. The Gaussian integral estimates still need review.

## A finite example at 5%

In the project directory, use Python 3.10 or later and python-flint 0.9.0 for [Note 276](notebook/268-276/276-five-percent.md). The full set of six checks for [Notes 268–276](notebook/268-276/) also uses Z3. The environment setup below installs both packages.

~~~sh
python3 -B replay.py --example
python3 -B replay.py --windows
~~~

| Check | Output |
| --- | --- |
| [5% example](notebook/checks/certify_window_example.py) | [Probability intervals](notebook/results/window-example-checks.txt) |
| [Weights](notebook/checks/audit_window_bounds.py) | [Rational bounds](notebook/results/window-bounds-checks.txt) |
| [Active sets](notebook/checks/audit_window_sets.py) | [484,736 selections](notebook/results/window-sets-checks.txt) |
| [Graphs](notebook/checks/audit_window_graphs.py) | [Graphs and thresholds](notebook/results/window-graphs-checks.txt) |
| [Threshold algebra](notebook/window-lemmas.smt2) | [12 × unsat](notebook/results/window-lemmas-checks.txt) |
| [Overlap algebra](notebook/overlap-lemmas.smt2) | [12 × unsat](notebook/results/overlap-lemmas-checks.txt) |

## Two passes

To check [Notes 262–267](notebook/262-267/), run the command below from the project directory with Python 3, Z3 on the command path and a C++17 compiler supporting the 128-bit integer extension. See the environment setup below if needed.

~~~sh
python3 -B replay.py --two-pass
~~~

| Check | Output |
| --- | --- |
| [Scalar bounds](notebook/checks/audit_two_pass_bounds.py) | [Rational bounds](notebook/results/two-pass-bounds-checks.txt) |
| [Sets](notebook/checks/audit_two_pass_sets.py) | [1,038,336 cases](notebook/results/two-pass-sets-checks.txt) |
| [Triples](notebook/checks/audit_two_pass_triples.cpp) | [Seven edge patterns](notebook/results/two-pass-triples-checks.txt) |
| [External neighbors](notebook/checks/audit_two_pass_external.cpp) | [Seven cases](notebook/results/two-pass-external-checks.txt) |
| [Logarithms](notebook/checks/audit_two_pass_logs.py) | [Two tables](notebook/results/two-pass-logs-checks.txt) |
| [Real algebra](notebook/two-pass-lemmas.smt2) | [16 × unsat](notebook/results/two-pass-lemmas-checks.txt) |

## Extended checks

Continue in the project directory. The reference run used Linux, CPython 3.10.12, GCC 11.4.0 and Z3 4.13.4.

~~~sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -B replay.py --supplement
python3 -B replay.py --separated
python3 -B replay.py --anchor
python3 -B replay.py --neighborhood
python3 -B replay.py --all
~~~

The option `--supplement` runs five checks for [Note 238](notebook/238-eleven-twelfths.md). The full run includes them.

| Supplement | Output |
| --- | --- |
| [Scalar bounds](notebook/checks/audit_eleven_twelfths_bounds.py) | [Intervals](notebook/results/eleven-twelfths-bounds-checks.txt) |
| [Triples](notebook/checks/audit_eleven_twelfths_triples.cpp) | [22,776,783 + 1,962 boxes](notebook/results/eleven-twelfths-triples-checks.txt) |
| [Shared neighbors](notebook/checks/audit_joint_direct.py) | [Direct computation](notebook/results/joint-direct-checks.txt) |
| [Projections](notebook/checks/audit_joint_sets.py) | [Finite cases](notebook/results/joint-sets-checks.txt) |
| [Real algebra](notebook/tensor-pair.smt2) | [5 × unsat](notebook/results/tensor-pair-checks.txt) |

Use `--separated` for [Note 243](notebook/243-separated.md) and [Note 246](notebook/246-group-range.md). The four outputs are part of the full run.

| Local shares | Output |
| --- | --- |
| [Rational bounds](notebook/checks/audit_local_star_bounds.py) | [Margins](notebook/results/local-star-bounds-checks.txt) |
| [Real algebra](notebook/local-star.smt2) | [10 × unsat](notebook/results/local-star-checks.txt) |
| [Sample decomposition](notebook/checks/audit_local_star_sets.py) | [Finite cases](notebook/results/local-star-sets-checks.txt) |
| [Group comparisons](notebook/checks/audit_group_shares.py) | [Finite cases and scalar bounds](notebook/results/group-shares-checks.txt) |

Use `--anchor` for [Notes 251–255](notebook/251-255/). The checks cover selected exponents, set comparisons and real algebra.

| Groups | Output |
| --- | --- |
| [Rational bounds](notebook/checks/audit_anchor_gap.py) | [Exponents](notebook/results/anchor-gap-checks.txt) |
| [Subset comparisons](notebook/checks/audit_anchor_sets.py) | [108,555 cases](notebook/results/anchor-sets-checks.txt) |
| [Real algebra](notebook/anchor-lemmas.smt2) | [12 × unsat](notebook/results/anchor-lemmas-checks.txt) |

Use `--neighborhood` for [Notes 256–261](notebook/256-261/). Only Python 3 and Z3 are needed for these three checks.

| Local weight | Output |
| --- | --- |
| [Rational comparisons](notebook/checks/audit_neighborhood_bounds.py) | [Margins](notebook/results/neighborhood-bounds-checks.txt) |
| [Finite checks](notebook/checks/audit_neighborhood_sets.py) | [759,808 threshold cases](notebook/results/neighborhood-sets-checks.txt) |
| [Real algebra](notebook/neighborhood-lemmas.smt2) | [14 × unsat](notebook/results/neighborhood-lemmas-checks.txt) |

[The runner](replay.py) compares 273 outputs, including historical versions. A mismatch prints the differences and returns a nonzero exit code. The analytic argument still needs independent review.
