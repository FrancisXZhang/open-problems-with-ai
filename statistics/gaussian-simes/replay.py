"""Compare selected deterministic checks against the stored UTF-8 logs."""
import argparse
import difflib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

BOOK = Path(__file__).resolve().parent / 'notebook'
CORE = [
    ('audit_slack_bounds.py', 'slack-bounds-checks.txt'),
    ('audit_slack_triples.cpp', 'slack-triples-checks.txt'),
    ('audit_slack_logs.py', 'slack-logs-checks.txt'),
]
REVISION3 = [
    ('audit_nine_tenths_bounds.py', 'nine-tenths-bounds-checks.txt'),
    ('audit_nine_tenths_triples.cpp', 'nine-tenths-triples-checks.txt'),
    ('audit_spoke_direct.py', 'spoke-direct-checks.txt'),
]
EXTRA = [
    ('audit_slack_direct.py', 'slack-direct-checks.txt'),
    ('audit_four_fifths_bounds.py', 'four-fifths-bounds-checks.txt'),
    ('audit_four_fifths_triples.py', 'four-fifths-triples-checks.txt'),
    ('audit_four_fifths_sets.py', 'four-fifths-sets-checks.txt'),
    ('audit_growing_order.py', 'growing-order-checks.txt'),
    ('audit_halfplus_triples.py', 'halfplus-triples-checks.txt'),
    ('audit_halfplus.py', 'halfplus-checks.txt'),
    ('audit_selective_triples.py', 'selective-triples-checks.txt'),
    ('audit_global_triples.py', 'global-triples-checks.txt'),
    ('audit_cluster_range.py', 'cluster-range-checks.txt'),
    ('audit_neighbor_range.py', 'neighbor-range-checks.txt'),
    ('audit_polynomial_range.py', 'polynomial-range-checks.txt'),
    ('certify_cone.py', 'cone-checks.txt'),
    ('check_planar_order.py', 'planar-order-checks.txt'),
    ('check_uniform_bound.py', 'uniform-bound-checks.txt'),
    ('check_moving_tilt.py', 'moving-tilt-checks.txt'),
]
SUPPLEMENT = [
    ('audit_eleven_twelfths_bounds.py', 'eleven-twelfths-bounds-checks.txt'),
    ('audit_eleven_twelfths_triples.cpp', 'eleven-twelfths-triples-checks.txt'),
    ('audit_joint_direct.py', 'joint-direct-checks.txt'),
    ('audit_joint_sets.py', 'joint-sets-checks.txt'),
    ('tensor-pair.smt2', 'tensor-pair-checks.txt'),
]
SEPARATED = [
    ('audit_local_star_bounds.py', 'local-star-bounds-checks.txt'),
    ('local-star.smt2', 'local-star-checks.txt'),
    ('audit_local_star_sets.py', 'local-star-sets-checks.txt'),
    ('audit_group_shares.py', 'group-shares-checks.txt'),
]
ANCHOR = [
    ('audit_anchor_gap.py', 'anchor-gap-checks.txt'),
    ('audit_anchor_sets.py', 'anchor-sets-checks.txt'),
    ('anchor-lemmas.smt2', 'anchor-lemmas-checks.txt'),
]
NEIGHBORHOOD = [
    ('audit_neighborhood_bounds.py', 'neighborhood-bounds-checks.txt'),
    ('audit_neighborhood_sets.py', 'neighborhood-sets-checks.txt'),
    ('neighborhood-lemmas.smt2', 'neighborhood-lemmas-checks.txt'),
]
TWO_PASS = [
    ('audit_two_pass_bounds.py', 'two-pass-bounds-checks.txt'),
    ('audit_two_pass_sets.py', 'two-pass-sets-checks.txt'),
    ('audit_two_pass_triples.cpp', 'two-pass-triples-checks.txt'),
    ('audit_two_pass_external.cpp', 'two-pass-external-checks.txt'),
    ('audit_two_pass_logs.py', 'two-pass-logs-checks.txt'),
    ('two-pass-lemmas.smt2', 'two-pass-lemmas-checks.txt'),
]
WINDOWS = [
    ('certify_window_example.py', 'window-example-checks.txt'),
    ('audit_window_bounds.py', 'window-bounds-checks.txt'),
    ('audit_window_sets.py', 'window-sets-checks.txt'),
    ('audit_window_graphs.py', 'window-graphs-checks.txt'),
    ('window-lemmas.smt2', 'window-lemmas-checks.txt'),
    ('overlap-lemmas.smt2', 'overlap-lemmas-checks.txt'),
]
QUERIES = [
    ('audit_query_derivatives.py', 'query-derivatives-checks.txt'),
    ('audit_query_geometry.py', 'query-geometry-checks.txt'),
]
FOREST = [
    ('audit_random_forest.py', 'random-forest-audit.txt'),
    ('audit_basin_sizes.py', 'basin-sizes-audit.txt'),
    ('audit_critical_groups.py', 'critical-groups-audit.txt'),
    ('audit_critical_witness.py', 'critical-witness-audit.txt'),
    ('audit_bridge_variation.py', 'bridge-variation-audit.txt'),
    ('audit_direction_score.py', 'score-audit.txt'),
    ('audit_atom_increment.py', 'atom-increment-audit.txt'),
    ('audit_margin_variation.py', 'margin-variation-audit.txt'),
    ('audit_cut_moments.py', 'cut-moment-audit.txt'),
    ('audit_finite_directions.py', 'finite-directions-audit.txt'),
    ('audit_projection_cost.py', 'projection-cost-audit.txt'),
    ('audit_sphere.py', 'sphere-audit.txt'),
    ('audit_transfer.py', 'transfer-audit.txt'),
    ('audit_forced.py', 'forced-audit.txt'),
    ('audit_star_mixed.py', 'star-mixed-audit.txt'),
    ('audit_star_subsets.py', 'star-subsets-audit.txt'),
    ('audit_root_weights.py', 'root-weights-audit.txt'),
    ('audit_group_product.py', 'group-product-audit.txt'),
    ('audit_bridge_edges.py', 'bridge-edges-audit.txt'),
    ('audit_triangle_cutoff.py', 'triangle-cutoff-audit.txt'),
    ('audit_equal_signs.py', 'equal-signs-audit.txt'),
    ('audit_pooled_triples.py', 'pooled-triples-audit.txt'),
    ('audit_fixed_blocks.py', 'fixed-blocks-audit.txt'),
    ('audit_conditional_obstruction.py', 'conditional-obstruction-audit.txt'),
    ('audit_shared_contrasts.py', 'shared-contrasts-audit.txt'),
    ('audit_weighted_operator.py', 'weighted-operator-audit.txt'),
    ('audit_signed_spectrum.py', 'signed-spectrum-audit.txt'),
    ('audit_star_threshold.py', 'star-threshold-audit.txt'),
    ('audit_normalized_threshold.py', 'normalized-threshold-audit.txt'),
    ('audit_disjoint_moments.py', 'disjoint-moments-audit.txt'),
    ('audit_signed_series.py', 'signed-series-audit.txt'),
    ('audit_hit_times.py', 'hit-times-audit.txt'),
    ('audit_three_colors.py', 'three-colors-audit.txt'),
    ('audit_triple_ratio.py', 'triple-ratio-audit.txt'),
]
PROJECTION_GRAPH = [
    ('check_projection_graph.py', 'projection-graph-checks.txt'),
    ('audit_projection_graph.py', 'projection-graph-audit.txt'),
]
PLANAR = [
    ('check_flat_ends.py', 'flat-ends.txt'),
    ('check_flat_mesh.py', 'flat-mesh.txt'),
]
CONTRAST = [('check_second_contrast.py', 'second-contrast.txt')]

SHARED_PAIRS = [
    ('check_shared_pairs.py', 'shared-pairs.txt'),
    ('audit_shared_pairs.py', 'shared-pairs-audit.txt'),
]

RADIAL_DENSE = [
    ('check_radial_dense.py', 'radial-dense-checks.txt'),
    ('audit_radial_dense.py', 'radial-dense-audit.txt'),
    ('check_radial_small.py', 'radial-small-checks.txt'),
]
SPLIT_TRANSFER = [
    ('check_pair_two_angles.py', 'pair-two-angles-checks.txt'),
    ('audit_pair_two_angles.py', 'pair-two-angles-audit.txt'),
    ('check_small_bipartite.py', 'small-bipartite-checks.txt'),
    ('check_blocks.py', 'block-spectrum-checks.txt'),
    ('audit_split_transfer.py', 'split-transfer-audit.txt'),
]
PAIR_ROTATIONS = [
    ('check_pair_rotations.py', 'pair-rotation-checks.txt'),
    ('audit_pair_rotations.py', 'pair-rotation-audit.txt'),
]
RANK_ONE_PAIRS = [
    ('check_rank_one_pairs.py', 'rank-one-pairs-checks.txt'),
    ('check_pair_extension.py', 'pair-extension-checks.txt'),
    ('check_pair_merge.py', 'pair-merge-checks.txt'),
    ('check_pair_spectrum.py', 'pair-spectrum-checks.txt'),
    ('audit_pair_extension.py', 'pair-extension-audit.txt'),
]
STAR_SERIES = [
    ('check_star_bernstein.py', 'star-bernstein-checks.txt'),
    ('check_star_bridge.py', 'star-bridge-checks.txt'),
    ('check_star_merge.py', 'star-merge-checks.txt'),
    ('audit_star_bridge.py', 'star-bridge-audit.txt'),
]
ENTRY_STRIPS = [
    ('check_entry_strips.cpp', 'entry-strips-checks.txt'),
    ('audit_entry_strips.py', 'entry-strips-audit.txt'),
    ('check_finite_insertion.py', 'finite-insertion-checks.txt'),
    ('check_sum_four.py', 'sum-four-checks.txt'),
    ('audit_sum_four.py', 'sum-four-audit.txt'),
]
SHIFT_CURVATURE = [
    ('shift-curvature.smt2', 'shift-curvature-algebra.txt'),
    ('check_shift_curvature.py', 'shift-curvature-checks.txt'),
    ('audit_shift_curvature.py', 'shift-curvature-audit.txt'),
]
UNEQUAL_EXCEPTIONS = [
    ('unequal-exceptions.smt2', 'unequal-exceptions-checks.txt'),
    ('check_unequal_exceptions.py', 'unequal-exceptions-grid.txt'),
]
FIXED_EXCEPTIONS = [
    ('fixed-exceptions.smt2', 'fixed-exceptions-checks.txt'),
    ('check_fixed_exceptions.py', 'fixed-exceptions-grid.txt'),
]
SHARED_STRIPS = [
    ('shared-strips.smt2', 'shared-strips-checks.txt'),
    ('check_shared_strips.py', 'shared-strips-grid.txt'),
]
LIGHT_GROUPS = [
    ('light-groups.smt2', 'light-groups-checks.txt'),
    ('check_light_groups.py', 'light-groups-grid.txt'),
]
UPPER_GROUPS = [
    ('upper-groups.smt2', 'upper-groups-checks.txt'),
]
UPPER_STRIPS = [
    ('check_upper_strips.py', 'upper-strips-checks.txt'),
    ('upper-strips.smt2', 'upper-strips-algebra.txt'),
    ('audit_upper_moving.py', 'upper-moving-audit.txt'),
]
RADIAL_CROSSINGS = [
    ('radial-crossings.smt2', 'radial-crossings-checks.txt'),
]
GROUP_MEANS = [
    ('check_group_means.py', 'group-means-checks.txt'),
    ('audit_group_means.py', 'group-means-audit.txt'),
]
WEAK_BRIDGE = [
    ('check_weak_bridge.py', 'weak-bridge-checks.txt'),
]
REFERENCE_SHIFT = [
    ('check_coherent_groups.py', 'coherent-groups-checks.txt'),
]
INDEPENDENT_GROUPS = [
    ('check_ray_ranks.py', 'ray-ranks-checks.txt'),
    ('check_ray_integrals.py', 'ray-integrals-checks.txt'),
    ('check_group_sizes.py', 'group-sizes-checks.txt'),
]
FIRST_LEVEL = [
    ('check_first_level.py', 'first-level-checks.txt'),
    ('check_first_integer.py', 'first-integer-checks.txt'),
    ('check_sparse_exceptions.py', 'sparse-exceptions-checks.txt'),
    ('check_row_gaps.py', 'row-gaps-checks.txt'),
]
FOUR_LOW = [
    ('check_four_triangles.py', 'four-triangles-checks.txt'),
    ('check_four_surface.py', 'four-surface-checks.txt'),
    ('check_four_maximum.py', 'four-maximum-checks.txt'),
    ('check_four_core.py', 'four-core-checks.txt'),
    ('check_four_slab.py', 'four-slab-checks.txt'),
    ('check_four_close.py', 'four-close-checks.txt'),
    ('check_four_weighted.py', 'four-weighted-checks.txt'),
    ('check_four_direct.py', 'four-direct-checks.txt'),
]
FOUR_HIGH = [
    ('check_four_high.py', 'four-high-checks.txt'),
]
THREE_MIDDLE = [
    ('check_three_merge.py', 'three-merge-checks.txt'),
    ('check_three_angles.py', 'three-angle-checks.txt'),
]
UPPER_THREE = [
    ('check_three_high.py', 'three-high-level-checks.txt'),
    ('check_last_three.py', 'last-three-checks.txt'),
]
THREE_LOW = [
    ('check_three_inner.py', 'three-inner-checks.txt'),
    ('check_three_outer.py', 'three-outer-checks.txt'),
    ('check_three_audit.py', 'three-audit-checks.txt'),
    ('check_box_obstruction.py', 'box-obstruction-checks.txt'),
]
PRUNING = [
    ('check_pruning_tree.py', 'pruning-tree-checks.txt'),
    ('check_pruning_bounds.py', 'pruning-bounds-checks.txt'),
    ('check_pruning_examples.py', 'pruning-examples-checks.txt'),
    ('pruning.smt2', 'pruning-algebra.txt'),
]
ANGLE_WINDOW = [
    ('check_angle_window.py', 'angle-window-checks.txt'),
    ('check_angle_integrals.py', 'angle-integral-checks.txt'),
    ('angle-window.smt2', 'angle-window-algebra.txt'),
]
THREE_LINES = [
    ('check_three_lines.py', 'three-lines-checks.txt'),
    ('three-lines.smt2', 'three-lines-algebra.txt'),
]
TRIPLE_TRACE = [
    ('check_triple_trace.py', 'triple-trace-checks.txt'),
    ('check_negative_curvature.py', 'negative-curvature-checks.txt'),
    ('audit_singular_star.py', 'singular-star-audit.txt'),
    ('check_negative_extension.py', 'negative-extension-checks.txt'),
    ('check_forced_increments.py', 'forced-increments-checks.txt'),
    ('check_unequal_window.py', 'unequal-window-checks.txt'),
    ('check_negative_cube.py', 'negative-cube-checks.txt'),
    ('audit_block_spectrum.py', 'block-spectrum-audit.txt'),
    ('check_equal_spectrum.py', 'equal-spectrum-checks.txt'),
    ('check_positive_triples.py', 'positive-triples-checks.txt'),
    ('check_full_cube.py', 'full-cube-checks.txt'),
    ('check_large_triples.py', 'large-triples-checks.txt'),
    ('audit_polar_pair.py', 'polar-pair-checks.txt'),
    ('check_near_copy.py', 'near-copy-checks.txt'),
    ('check_bounded_groups.py', 'bounded-groups-checks.txt'),
    ('check_limit_shares.py', 'limit-shares-checks.txt'),
    ('check_graph_expansion.py', 'graph-expansion-checks.txt'),
    ('check_deletion_average.py', 'deletion-average-checks.txt'),
    ('check_all_deletions.py', 'all-deletions-checks.txt'),
    ('check_deletion_limit.py', 'deletion-limit-checks.txt'),
    ('check_sharp_degree.py', 'sharp-degree-checks.txt'),
    ('check_row_power.py', 'row-power-checks.txt'),
    ('check_pair_exchange.py', 'pair-exchange-checks.txt'),
    ('check_joint_rates.py', 'joint-rates-checks.txt'),
    ('check_critical_kernel.py', 'critical-kernel-checks.txt'),
]
MIXED_CURVATURE = [
    ('check_planar_curvature.py', 'planar-curvature-checks.txt'),
    ('check_ridge_variation.py', 'ridge-variation-checks.txt'),
    ('mixed-curvature.smt2', 'mixed-curvature-algebra.txt'),
]
FINITE_EXTREMIZER = [
    ('check_finite_extremizer.py', 'finite-extremizer-checks.txt'),
    ('finite-extremizer.smt2', 'finite-extremizer-algebra.txt'),
]
JOINT_RETURN = [
    ('check_joint_return.py', 'joint-return-checks.txt'),
    ('joint-return.smt2', 'joint-return-algebra.txt'),
    ('check_endpoint_coefficient.py', 'endpoint-coefficient-checks.txt'),
]
PICK_GAP = [
    ('check_pick_gap.py', 'pick-gap-checks.txt'),
    ('pick-gap.smt2', 'pick-gap-algebra.txt'),
]
CLUSTER_TRANSFER = [
    ('check_cluster_transfer.py', 'cluster-transfer-checks.txt'),
    ('cluster-transfer.smt2', 'cluster-transfer-algebra.txt'),
]
SPECTRAL_LIMIT = [
    ('check_spectral_limit.py', 'spectral-limit-checks.txt'),
    ('spectral-limit.smt2', 'spectral-limit-algebra.txt'),
]
LATE_CROSSINGS = [
    ('check_late_crossings.py', 'late-crossings-checks.txt'),
    ('late-crossings.smt2', 'late-crossings-algebra.txt'),
]
RARE_UNION = [
    ('check_rare_union.py', 'rare-union-checks.txt'),
    ('rare-union.smt2', 'rare-union-algebra.txt'),
]
CUTOFFS = [
    ('check_simultaneous_cutoffs.py', 'simultaneous-cutoffs-checks.txt'),
    ('simultaneous-cutoffs.smt2', 'simultaneous-cutoffs-algebra.txt'),
]
VARIABLE = [
    ('check_variable_neighbours.py', 'variable-neighbours-checks.txt'),
    ('variable-neighbours.smt2', 'variable-neighbours-algebra.txt'),
]
NEIGHBOURS = [
    ('check_neighbour_times.py', 'neighbour-times-checks.txt'),
    ('neighbour-times.smt2', 'neighbour-times-algebra.txt'),
]
CLOCKS = [
    ('check_weight_clocks.py', 'weight-clocks-checks.txt'),
    ('weight-clocks.smt2', 'weight-clocks-algebra.txt'),
]
PARTNERS = [
    ('check_pair_limit.py', 'pair-limit-checks.txt'),
    ('check_near_partners.py', 'near-partners-checks.txt'),
    ('near-partners.smt2', 'near-partners-algebra.txt'),
]
TRANSITION = [
    ('check_block_transition.py', 'block-transition-checks.txt'),
    ('block-transition.smt2', 'block-transition-algebra.txt'),
]
RETAINED = [
    ('check_retained.py', 'retained-checks.txt'),
    ('retained.smt2', 'retained-algebra.txt'),
]
ENERGY = [
    ('check_count_energy.py', 'count-energy-checks.txt'),
    ('count-energy.smt2', 'count-energy-algebra.txt'),
]
GROUPS = [
    ('check_group_stopping.py', 'group-stopping-checks.txt'),
    ('group-stopping.smt2', 'group-stopping-algebra.txt'),
]
QUADRATIC = [
    ('check_quadratic_tail.py', 'quadratic-tail-checks.txt'),
    ('quadratic-tail.smt2', 'quadratic-tail-algebra.txt'),
]
POISSON = [
    ('check_poisson_gain.py', 'poisson-gain-checks.txt'),
    ('poisson-gain.smt2', 'poisson-gain-algebra.txt'),
]
RESIDUAL = [
    ('check_residual_ranks.py', 'residual-ranks-checks.txt'),
    ('residual-ranks.smt2', 'residual-ranks-algebra.txt'),
]
TRANSFER = [
    ('check_terminal_transfer.py', 'terminal-transfer-checks.txt'),
    ('terminal-transfer.smt2', 'terminal-transfer-algebra.txt'),
]
FLAT = [
    ('check_flat_density.py', 'flat-density-checks.txt'),
    ('flat-density.smt2', 'flat-density-algebra.txt'),
    ('check_capped_boundary.py', 'capped-boundary-checks.txt'),
    ('capped-boundary.smt2', 'capped-boundary-algebra.txt'),
]
SLICES = [
    ('certify_window.py', 'window-checks.txt'),
    ('window.smt2', 'window-algebra.txt'),
]
HORIZON = [
    ('certify_horizon.py', 'horizon-checks.txt'),
    ('horizon.smt2', 'horizon-algebra.txt'),
]
CLOSE = [
    ('certify_close_times.py', 'close-times-checks.txt'),
    ('close-times.smt2', 'close-times-algebra.txt'),
]
SHIFT = [
    ('certify_shift.py', 'shift-checks.txt'),
    ('shift.smt2', 'shift-algebra.txt'),
]
FACTORS = [
    ('certify_two_factors.py', 'two-factors-checks.txt'),
    ('two-factors.smt2', 'two-factors-algebra.txt'),
]
DENSE = [
    ('audit_tangent.py', 'tangent-checks.txt'),
    ('tangent.smt2', 'tangent-algebra.txt'),
]
ROWS = [
    ('audit_energy.py', 'energy-checks.txt'),
    ('audit_moving_partner.py', 'moving-partner-checks.txt'),
    ('moving-partner.smt2', 'moving-partner-algebra.txt'),
    ('audit_compatible_tuples.py', 'compatible-tuples-checks.txt'),
    ('compatible-tuples.smt2', 'compatible-tuples-algebra.txt'),
    ('audit_active_neighbors.py', 'active-neighbors-checks.txt'),
    ('active-neighbors.smt2', 'active-neighbors-algebra.txt'),
]
GROWTH = [
    ('audit_growing_degree.py', 'growing-degree-checks.txt'),
    ('growing-degree.smt2', 'growing-degree-algebra.txt'),
]
SINGULAR = [
    ('audit_pivotal_sets.py', 'pivotal-sets-checks.txt'),
    ('singular-components.smt2', 'singular-components-checks.txt'),
    ('audit_row_only.py', 'row-only-checks.txt'),
    ('row-blocks.smt2', 'row-blocks-checks.txt'),
]
FORMAL = [
    ('slack-lemmas.smt2', 'slack-lemmas-checks.txt'),
    ('nine-tenths-lemmas.smt2', 'nine-tenths-lemmas-checks.txt'),
    ('outsider-degree.smt2', 'outsider-degree-checks.txt'),
    ('four-fifths-lemmas.smt2', 'four-fifths-lemmas-checks.txt'),
    ('halfplus-lemmas.smt2', 'halfplus-lemmas-checks.txt'),
]

def check_factor_table(output):
    """Compare Note 312 with the actual outward bounds, including all endpoints."""
    rows = []
    group = 0
    for line in output.splitlines():
        fields = line.split()
        if line.startswith('B='):
            group += 1
            high = int(fields[0][2:].split('/')[0])
        elif fields and fields[0].endswith('/100') and fields[0][0].isdigit():
            low = int(fields[0].split('/')[0])
            size, bound = int(fields[1]), int(fields[-1])
            if not 0 < bound < 5_000_000:
                raise SystemExit('The two-factor upper bound must be below 5%.')
            rows.append(f"| {'I'*group} | 0.{low:02} | 0.{high:02} | {size:,} | 0.{bound:08} |")
    source = (BOOK / '310-312' / '312-two-factors.md').read_text(encoding='utf-8')
    actual = [line for line in source.splitlines() if line.startswith('| I') and line.count('|') == 6]
    if len(rows) != 13 or rows != actual:
        raise SystemExit('The table in Note 312 differs from the certified values.')
    print('PASS Note 312 table (13 rows)')


def check_level_table(filename, output, columns, size):
    from fractions import Fraction
    source = (BOOK / '1063-1073' / filename).read_text(encoding='utf-8')
    lines = [s for s in source.splitlines() if s.startswith('|')]
    table = [tuple(map(Fraction, line.strip('|').replace('*', '').split('|')))
             for line in lines[2:]]
    computed = [tuple(map(Fraction, line.split()[:columns]))
                for line in output.splitlines() if line.startswith(('.', '0.'))]
    if len(table) != size or table != computed:
        raise SystemExit(f'The numerical parameters in {filename} differ from the checked values.')
    print(f'PASS {filename} ({size} rows)')


def check_independent_tables(program, output):
    from fractions import Fraction
    import re

    def read(name):
        s = (BOOK / '1074-1081' / name).read_text(encoding='utf-8')
        lines = [line for line in s.split('\n\n') if line.startswith('|')][0]
        return [[v.strip() for v in line.strip('|').split('|')]
                for line in lines.splitlines()]

    def number(s):
        if s == '—':
            return 0
        match = re.fullmatch(r'\$(?:(\d+)\\cdot)?10\^\{(\d+)\}\$', s)
        if match:
            return int(match[1] or 1)*10**int(match[2])
        return Fraction(s)

    guide = read('1081-independent-guide.md')[2:]
    if len(guide) != 4 or any(len(r) != 3 for r in guide):
        raise SystemExit('Expected four examples in Note 1081.')
    if program == 'check_group_sizes.py':
        table = read('1079-group-sizes.md')[2:]
        values = [[number(x) for x in row] for row in table]
        actual = [[Fraction(x) for x in row.split()[:3]]
                  for row in output.splitlines() if row.startswith('.')]
        if len(values) != 22 or values != actual:
            raise SystemExit('Sizes or constants in Note 1079 differ from the checked values.')
        sample = {c: d for c, d, _ in actual}
        col = 2
    else:
        table = read('1076-group-ranks.md')
        levels = [int(x.removesuffix('%')) for x in table[0][1:]]
        if len(table) != 14 or levels != [5, 10, 20, 50, 75, 90, 95]:
            raise SystemExit('Unexpected levels or row count in Note 1076.')
        values = [(1000*number(row[0]), pct, number(x)) for row in table[2:]
                  for pct, x in zip(levels, row[1:], strict=True) if x != '—']
        actual = [tuple(map(int, row.split()[:3])) for row in output.splitlines()
                  if re.match(r'^\s*\d+\s+\d+\s+\d+\s+', row)]
        if len(values) != 48 or values != actual:
            raise SystemExit('Ranks in Note 1076 differ from the checked values.')
        sample = {Fraction(c, 1000): n for c, pct, n in actual if pct == 5}
        col = 1
    if any(sample.get(number(row[0])) != number(row[col]) for row in guide):
        raise SystemExit('Note 1081 differs from the checked values.')
    print(f'PASS independent group tables ({len(actual)} entries and four examples)')


def check_group_means(output):
    from fractions import Fraction as F
    src = BOOK / '1093-1097'
    source = (src / '1094-two-means.md').read_text(encoding='utf-8')
    rows = [[s.strip() for s in line.strip('|').split('|')]
            for line in source.splitlines() if line.startswith('|')]
    table = [list(map(F, row)) for row in rows[2:]]
    computed = [list(map(F, s.split()[:6])) for s in output.splitlines() if s.startswith('.')]
    if len(table) != 13 or table != computed or rows[0][2:] != ['$1/2$', '$1/3$', '$1/4$', '$1/10$']:
        raise SystemExit('Check the headings and the 52 bounds in Note 1094.')
    guide = (src / '1097-means-guide.md').read_text(encoding='utf-8')
    cases = [s for s in guide.splitlines() if s.startswith('| $')]
    if cases != [r'| $\ge 1/3$ | $0.99998$ | $0.01\le\alpha\le0.95$ |',
                 r'| $1/2$ | $0.99989$ | $\alpha=0.05$ |']:
        raise SystemExit('Check the examples in Note 1097.')
    left = F('.01')
    for lo, hi, half, third, *_ in table:
        if lo <= left < hi and third >= 20:
            left = hi
    if left < F('.95') or not any(lo <= F('.05') <= hi and half >= 110
                                  for lo, hi, half, *_ in table):
        raise SystemExit('The examples in Note 1097 do not follow from the table.')
    print('PASS Note 1094 (52 bounds) and both examples in Note 1097')


def check_weight_tables(output):
    from fractions import Fraction as F
    import re

    def read(name, index=0):
        text = (BOOK / '1082-1087' / name).read_text(encoding='utf-8')
        block = [b for b in text.split('\n\n') if b.startswith('|')][index]
        return [[s.strip() for s in line.strip('|').split('|')]
                for line in block.splitlines()[2:]]

    def value(s):
        match = re.fullmatch(r'\$10\^\{(\d+)\}\$', s)
        return 10**int(match[1]) if match else F(s.strip('$'))

    table = [[value(s) for s in row] for row in read('1084-weight-table.md')]
    actual = [[F(s) for s in line.split()[:6]] for line in output.splitlines()
              if line.startswith('.')]
    if len(table) != 31 or table != actual:
        raise SystemExit('The bounds in Note 1084 differ from the checked values.')
    main = '1086-unbounded-groups.md'
    base = [[value(s) for s in row] for row in read(main, 1)]
    suffix = [[F(1, 4), 18, 360], [F(1, 5), 200, 180]]
    anchors = [[c, m, u, b] for level, c, n, m, u, b in actual
               if level == F(1, 20) and n == m and m in (45, 550)]
    if len(anchors) != 2 or base != [a+t for a, t in zip(anchors, suffix)]:
        raise SystemExit('The two choices of constants in Note 1086 have changed.')
    conditions = [
        ['0.87', r'$1/(1.3 k)\le g_D\le 1.3/k$'],
        ['0.90', r'$1/(14 k)\le g_D\le 14/k$'],
        ['0.90', r'$k^{-2}\le g_D\le k^{-7/10}$'],
    ]
    if read(main) != conditions or read('1087-reference-guide.md') != conditions:
        raise SystemExit('Check the group weights in Notes 1086 and 1087.')
    print('PASS 31 numerical bounds, two parameter choices and three group weight ranges')


def replay(program, log, tmp):
    if program.endswith('.smt2'):
        exe = shutil.which('z3')
        if not exe:
            raise SystemExit('Missing z3. Activate the project environment.')
    elif program.endswith('.cpp'):
        compiler = shutil.which(os.environ.get('CXX', 'c++'))
        if not compiler:
            raise SystemExit('Missing C++17 compiler. Set CXX to the compiler executable.')
        exe = str(Path(tmp).resolve() / 'triples')
        subprocess.run([compiler, '-std=c++17', '-O2', str(BOOK / 'checks' / program), '-o', exe], check=True)
    else:
        exe = sys.executable
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1')
    run = subprocess.run([exe] if program.endswith('.cpp') else [exe, program], cwd=BOOK if program.endswith('.smt2') else BOOK / 'checks', env=env, check=True,
                         text=True, encoding='utf-8', stdout=subprocess.PIPE)
    if program in ('check_ray_ranks.py', 'check_ray_integrals.py', 'check_group_sizes.py'):
        check_independent_tables(program, run.stdout)
    if program == 'check_group_means.py':
        check_group_means(run.stdout)
    if program == 'check_coherent_groups.py':
        check_weight_tables(run.stdout)
    if program == 'check_first_level.py':
        check_level_table('1067-first-level-table.md', run.stdout, 5, 17)
    if program == 'check_row_gaps.py':
        check_level_table('1071-separated-rows.md', run.stdout, 2, 7)
    if program == 'certify_two_factors.py':
        check_factor_table(run.stdout)
    expected = (BOOK / 'results' / log).read_text(encoding='utf-8')
    if run.stdout != expected:
        delta = difflib.unified_diff(expected.splitlines(True), run.stdout.splitlines(True),
                                     fromfile=log, tofile=program)
        sys.stderr.writelines(delta)
        raise SystemExit('Output differs. Inspect the diff before relying on this result.')
    if program.endswith('.smt2'):
        queries = (BOOK / program).read_text(encoding='utf-8').count('(check-sat)')
        if not queries or run.stdout.splitlines() != ['unsat']*queries:
            raise SystemExit(f'Expected {queries} unsatisfiable formulas.')
    print('PASS', program, flush=True)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--all',action='store_true',help='include Z3 and historical checks')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--paper', action='store_true', help='replay the 17 logs for dimensions three and four')
    group.add_argument('--planar', action='store_true', help='replay the two planar certificates in Note 1231')
    group.add_argument('--contrast', action='store_true', help='verify Note 1230 against the stored pair margins')
    group.add_argument('--forest', action='store_true',
                       help='check random mappings, rooted forests, resampling and rounding')
    group.add_argument('--projection-graph', action='store_true',
                       help='check finite inequalities in the projection argument for correlation graphs')
    group.add_argument('--shared-pairs', action='store_true', help='check the two pairs in Notes 1224-1229')
    group.add_argument('--radial-dense', action='store_true', help='check the spectral intervals in Notes 1217-1223')
    group.add_argument('--split-transfer', action='store_true', help='check two groups of four to six tests in Notes 1209-1216')
    group.add_argument('--pair-rotations', action='store_true', help='check nearly equal singular values in Notes 1206-1208')
    group.add_argument('--rank-one-pairs', action='store_true', help='check two pairs with one or two singular values in Notes 1196-1205')
    group.add_argument('--star-series', action='store_true', help='check four-test stars and near-duplicates in Notes 1188-1195')
    group.add_argument('--entry-strips', action='store_true', help='check insertion estimates, a standardized sum and four groups in Notes 1178-1187')
    group.add_argument('--shift-curvature', action='store_true', help='check shifted normal intervals and selected polynomial implications in Notes 1172-1175')
    group.add_argument('--unequal-exceptions', action='store_true', help='check selected polynomial implications and finite examples in Notes 1157-1170')
    group.add_argument('--fixed-exceptions', action='store_true', help='check selected polynomial implications and finite examples in Notes 1143-1155')
    group.add_argument('--shared-strips', action='store_true', help='check selected polynomial implications and finite examples in Notes 1133-1141')
    group.add_argument('--light-groups', action='store_true', help='check selected polynomial implications and finite examples in Notes 1123-1131')
    group.add_argument('--upper-groups', action='store_true', help='check 14 polynomial implications in Notes 1116-1120 with Z3')
    group.add_argument('--upper-strips', action='store_true', help='run the two rational checks and the Z3 checks in Notes 1108-1115')
    group.add_argument('--radial-crossings', action='store_true', help='check 21 polynomial implications in Notes 1098-1105 with Z3')
    group.add_argument('--group-means', action='store_true', help='verify Note 1094 by intervals and rational arithmetic')
    group.add_argument('--weak-bridge', action='store_true', help='check two groups with weak cross-correlations in Notes 1088-1092')
    group.add_argument('--reference-shift', action='store_true', help='check group weights and the tables in Notes 1084, 1086 and 1087')
    group.add_argument('--independent-groups', action='store_true', help='check independent groups and the tables in Notes 1076, 1079 and 1081')
    group.add_argument('--first-level', action='store_true', help='run four programs and compare the tables in Notes 1067 and 1071')
    group.add_argument('--four-low', action='store_true', help='run the eight checks for Notes 1046–1062')
    group.add_argument('--four-high', action='store_true',
                       help='run three checks for four equal tests at levels from 0.9999 up to 1')
    group.add_argument('--three-all', action='store_true',
                       help='run the six checks for three equally weighted tests at all levels')
    group.add_argument('--upper-three',action='store_true',help='run two checks for Notes 567–572')
    group.add_argument('--three-low',action='store_true',help='run four local checks for Notes 559–566')
    group.add_argument('--pruning',action='store_true',help='run four local checks for Notes 553–558')
    group.add_argument('--angle-window',action='store_true',help='run three local checks for Notes 548–552')
    group.add_argument('--three-lines',action='store_true',help='run two local checks for Notes 545–547')
    group.add_argument('--triple-trace',action='store_true',help='run the twenty-five checks for Notes 904–1045')
    group.add_argument('--mixed-curvature',action='store_true',help='run three local checks for Notes 536–544')
    group.add_argument('--finite-extremizer',action='store_true',help='run two local checks for Notes 530–535')
    group.add_argument('--joint-return',action='store_true',help='run the three local checks for Notes 521–527')
    group.add_argument('--pick-gap',action='store_true',help='run the two local checks for Notes 512–518 and 520')
    group.add_argument('--cluster-transfer',action='store_true',help='run the two local checks for Notes 498–508')
    group.add_argument('--spectral-limit',action='store_true',help='run the two local checks for Notes 489–497')
    group.add_argument('--late-crossings',action='store_true',help='run the two local checks for Notes 478–488')
    group.add_argument('--rare-union',action='store_true',help='run the two local checks for Notes 466–477')
    group.add_argument('--cutoffs',action='store_true',help='run the two local checks for Notes 459–465')
    group.add_argument('--variable',action='store_true',help='run the two local checks for Notes 448–458')
    group.add_argument('--neighbours',action='store_true',help='run the two local checks for Notes 439–447')
    group.add_argument('--clocks',action='store_true',help='run the two local checks for Notes 428–436')
    group.add_argument('--partners',action='store_true',help='run the three local checks for Notes 417–427')
    group.add_argument('--transition',action='store_true',help='run the two local checks for Notes 406–415')
    group.add_argument('--retained',action='store_true',help='run the two local checks for Notes 398–405')
    group.add_argument('--energy',action='store_true',help='run the two local checks for Notes 390–397')
    group.add_argument('--groups',action='store_true',help='run the two local checks for Notes 383–389')
    group.add_argument('--quadratic',action='store_true',help='run the two local checks for Notes 377–382')
    group.add_argument('--poisson',action='store_true',help='run the two local checks for Notes 370–376')
    group.add_argument('--residual',action='store_true',help='run the two local checks for Notes 362–369')
    group.add_argument('--transfer',action='store_true',help='run the two local checks for Notes 355–361')
    group.add_argument('--flat',action='store_true',help='run the four local checks for Notes 340–354')
    group.add_argument('--slices',action='store_true',help='run the two local checks for Notes 331–339')
    group.add_argument('--horizon',action='store_true',help='run the two local checks for Notes 325–330')
    group.add_argument('--close',action='store_true',help='run the two local checks for Notes 319–324')
    group.add_argument('--shift',action='store_true',help='run the two local checks for Notes 313–318')
    group.add_argument('--factors',action='store_true',help='run the two local checks for Notes 310–312')
    group.add_argument('--dense',action='store_true',help='run the two local checks for Notes 305–309')
    group.add_argument('--rows',action='store_true',help='run the seven checks for Notes 292–304 and their prerequisites')
    group.add_argument('--growth',action='store_true',help='run the two checks for Notes 288–291')
    group.add_argument('--singular',action='store_true',help='run the four checks for Notes 283–287')
    group.add_argument('--queries',action='store_true',help='run the two checks for Notes 277–282')
    group.add_argument('--windows',action='store_true',help='run the six checks for Notes 268–276')
    group.add_argument('--example',action='store_true',help='run only the 5 percent example in Note 276')
    group.add_argument('--two-pass',action='store_true',help='run only the six checks for Notes 262–267')
    group.add_argument('--neighborhood',action='store_true',help='run only the three checks for Notes 256–261')
    group.add_argument('--anchor',action='store_true',help='run only the three checks for Notes 251–255')
    group.add_argument('--separated',action='store_true',help='run only the four checks for Notes 240–246')
    group.add_argument('--supplement',action='store_true',help='run only the five checks for Notes 236–238')
    parser.add_argument('--z3',action='store_true',help='include the 14 real-algebra checks for Note 250')
    args=parser.parse_args()
    if (args.supplement or args.separated or args.anchor or args.neighborhood or args.two_pass or args.windows or args.example or args.queries or args.singular or args.growth or args.rows or args.dense or args.factors or args.shift or args.close or args.horizon or args.slices or args.flat or args.transfer or args.residual or args.poisson or args.quadratic or args.groups or args.energy or args.retained or args.transition or args.partners or args.clocks or args.neighbours or args.variable or args.cutoffs or args.rare_union or args.late_crossings or args.spectral_limit or args.cluster_transfer or args.pick_gap or args.joint_return or args.finite_extremizer or args.triple_trace or args.mixed_curvature or args.three_lines or args.angle_window or args.pruning or args.three_low or args.upper_three or args.three_all or args.shared_pairs or args.radial_dense or args.split_transfer or args.pair_rotations or args.rank_one_pairs or args.star_series or args.entry_strips or args.shift_curvature or args.unequal_exceptions or args.fixed_exceptions or args.shared_strips or args.light_groups or args.upper_groups or args.upper_strips or args.radial_crossings or args.group_means or args.weak_bridge or args.reference_shift or args.independent_groups or args.first_level or args.four_low or args.four_high or args.projection_graph or args.forest or args.paper or args.planar or args.contrast) and (args.z3 or args.all):
        parser.error('Use --paper, --planar, --contrast, --forest, --projection-graph, --shared-pairs, --radial-dense, --split-transfer, --pair-rotations, --rank-one-pairs, --star-series, --entry-strips, --shift-curvature, --unequal-exceptions, --fixed-exceptions, --shared-strips, --light-groups, --upper-groups, --upper-strips, --radial-crossings, --group-means, --weak-bridge, --reference-shift, --independent-groups, --first-level, --four-low, --four-high, --three-all, --upper-three, --three-low, --pruning, --angle-window, --three-lines, --triple-trace, --mixed-curvature, --finite-extremizer, --joint-return, --pick-gap, --cluster-transfer, --spectral-limit, --late-crossings, --rare-union, --cutoffs, --variable, --neighbours, --clocks, --partners, --transition, --retained, --energy, --groups, --quadratic, --poisson, --residual, --transfer, --flat, --slices, --horizon, --close, --shift, --factors, --dense, --rows, --growth, --singular, --queries, --windows, --example, --two-pass, --neighborhood, --anchor, --supplement or --separated alone, or --all for the full archive.')
    selected = CORE
    if args.paper:
        selected = THREE_LOW[:3] + THREE_MIDDLE + UPPER_THREE[:1] + FOUR_LOW + FOUR_HIGH + PLANAR
    elif args.planar:
        selected = PLANAR
    elif args.contrast:
        selected = CONTRAST
    elif args.forest:
        selected = FOREST
    elif args.projection_graph:
        selected = PROJECTION_GRAPH
    elif args.shared_pairs:
        selected = SHARED_PAIRS
    elif args.radial_dense:
        selected = RADIAL_DENSE
    elif args.split_transfer:
        selected = SPLIT_TRANSFER
    elif args.pair_rotations:
        selected = PAIR_ROTATIONS
    elif args.rank_one_pairs:
        selected = RANK_ONE_PAIRS
    elif args.star_series:
        selected = STAR_SERIES
    elif args.entry_strips:
        selected = ENTRY_STRIPS
    elif args.shift_curvature:
        selected = SHIFT_CURVATURE
    elif args.unequal_exceptions:
        selected = UNEQUAL_EXCEPTIONS
    elif args.fixed_exceptions:
        selected = FIXED_EXCEPTIONS
    elif args.shared_strips:
        selected = SHARED_STRIPS
    elif args.light_groups:
        selected = LIGHT_GROUPS
    elif args.upper_groups:
        selected = UPPER_GROUPS
    elif args.upper_strips:
        selected = UPPER_STRIPS
    elif args.radial_crossings:
        selected = RADIAL_CROSSINGS
    elif args.group_means:
        selected = GROUP_MEANS
    elif args.weak_bridge:
        selected = WEAK_BRIDGE
    elif args.reference_shift:
        selected = REFERENCE_SHIFT
    elif args.independent_groups:
        selected = INDEPENDENT_GROUPS
    elif args.first_level:
        selected = FIRST_LEVEL
    elif args.four_low:
        selected = FOUR_LOW
    elif args.four_high:
        selected = THREE_MIDDLE + FOUR_HIGH
    elif args.three_all:
        selected = THREE_LOW[:3] + THREE_MIDDLE + UPPER_THREE[:1]
    elif args.upper_three:
        selected = UPPER_THREE
    elif args.three_low:
        selected = THREE_LOW
    elif args.pruning:
        selected = PRUNING
    elif args.angle_window:
        selected = ANGLE_WINDOW
    elif args.three_lines:
        selected = THREE_LINES
    elif args.triple_trace:
        selected = TRIPLE_TRACE
    elif args.mixed_curvature:
        selected = MIXED_CURVATURE
    elif args.finite_extremizer:
        selected = FINITE_EXTREMIZER
    elif args.joint_return:
        selected = JOINT_RETURN
    elif args.pick_gap:
        selected = PICK_GAP
    elif args.cluster_transfer:
        selected = CLUSTER_TRANSFER
    elif args.spectral_limit:
        selected = SPECTRAL_LIMIT
    elif args.late_crossings:
        selected = LATE_CROSSINGS
    elif args.rare_union:
        selected = RARE_UNION
    elif args.cutoffs:
        selected = CUTOFFS
    elif args.variable:
        selected = VARIABLE
    elif args.neighbours:
        selected = NEIGHBOURS
    elif args.clocks:
        selected = CLOCKS
    elif args.partners:
        selected = PARTNERS
    elif args.transition:
        selected = TRANSITION
    elif args.retained:
        selected = RETAINED
    elif args.energy:
        selected = ENERGY
    elif args.groups:
        selected = GROUPS
    elif args.quadratic:
        selected = QUADRATIC
    elif args.poisson:
        selected = POISSON
    elif args.residual:
        selected = RESIDUAL
    elif args.transfer:
        selected = TRANSFER
    elif args.flat:
        selected = FLAT
    elif args.slices:
        selected = SLICES
    elif args.horizon:
        selected = HORIZON
    elif args.close:
        selected = CLOSE
    elif args.shift:
        selected = SHIFT
    elif args.factors:
        selected = FACTORS
    elif args.dense:
        selected = DENSE
    elif args.rows:
        selected = ROWS
    elif args.growth:
        selected = GROWTH
    elif args.singular:
        selected = SINGULAR
    elif args.queries:
        selected = QUERIES
    elif args.windows:
        selected = WINDOWS
    elif args.example:
        selected = WINDOWS[:1]
    elif args.two_pass:
        selected = TWO_PASS
    elif args.neighborhood:
        selected = NEIGHBORHOOD
    elif args.anchor:
        selected = ANCHOR
    elif args.separated:
        selected = SEPARATED
    elif args.supplement:
        selected = SUPPLEMENT
    tasks = selected.copy()
    if args.z3 or args.all:
        tasks.append(FORMAL[0])
    if args.all:
        tasks.extend(FORMAL[1:] + REVISION3 + SUPPLEMENT + SEPARATED + ANCHOR + NEIGHBORHOOD + TWO_PASS + WINDOWS + QUERIES + SINGULAR + GROWTH + ROWS + DENSE + FACTORS + SHIFT + CLOSE + HORIZON + SLICES + FLAT + TRANSFER + RESIDUAL + POISSON + QUADRATIC + GROUPS + ENERGY + RETAINED + TRANSITION + PARTNERS + CLOCKS + NEIGHBOURS + VARIABLE + CUTOFFS + RARE_UNION + LATE_CROSSINGS + SPECTRAL_LIMIT + CLUSTER_TRANSFER + PICK_GAP + JOINT_RETURN + FINITE_EXTREMIZER + MIXED_CURVATURE + TRIPLE_TRACE + THREE_LINES + ANGLE_WINDOW + PRUNING + THREE_LOW + UPPER_THREE + THREE_MIDDLE + FOUR_HIGH + FOUR_LOW + FIRST_LEVEL + INDEPENDENT_GROUPS + REFERENCE_SHIFT + WEAK_BRIDGE + GROUP_MEANS + RADIAL_CROSSINGS + UPPER_STRIPS + UPPER_GROUPS + LIGHT_GROUPS + SHARED_STRIPS + FIXED_EXCEPTIONS + UNEQUAL_EXCEPTIONS + SHIFT_CURVATURE + ENTRY_STRIPS + STAR_SERIES + RANK_ONE_PAIRS + PAIR_ROTATIONS + SPLIT_TRANSFER + RADIAL_DENSE + SHARED_PAIRS + PROJECTION_GRAPH + FOREST + CONTRAST + PLANAR + EXTRA)
    with tempfile.TemporaryDirectory(prefix='simes-') as tmp:
        for item in tasks:
            replay(*item, tmp)
    noun = 'output' if len(tasks) == 1 else 'outputs'
    print(len(tasks), noun, 'matched. The Gaussian argument still requires independent review.')

if __name__ == '__main__':
    main()
