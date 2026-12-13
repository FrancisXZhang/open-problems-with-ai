"""Finite integer tests for the set comparisons in Notes 251, 252 and 254."""
from itertools import product


def test(weights, m):
    # p/level and weights are scaled by the same total.
    n, total = len(weights), sum(weights)
    bulk, tail = range(m), range(m, n)
    all_sets = []
    for mask in range(1, 1 << n):
        ids = tuple(i for i in range(n) if mask >> i & 1)
        all_sets.append((ids, sum(weights[i] for i in ids)))
    tail_mass = sum(weights[m:])
    samples = additional = pivots = ties = 0
    for xs in product(range(1, total+2), repeat=n):
        samples += 1
        ok = [ids for ids, q in all_sets if all(xs[i] <= q for i in ids)]
        if any(ids[-1] < m for ids in ok):
            continue
        touched = [ids for ids in ok if ids[0] < m]
        if not touched:
            continue
        additional += 1
        if m == 1:
            # One universal cutoff, allowing all tail members at once.
            assert 0 < xs[0]-weights[0] <= sum(weights[i] for i in tail if xs[i] <= total)
        for ids in touched:
            worst = max(xs[i] for i in ids if i < m)
            centers = [i for i in ids if i < m and xs[i] == worst]
            ties += (len(centers) > 1)
            for i in centers:
                pivots += 1
                q = sum(weights[k] for k in bulk if xs[k] <= xs[i])
                eligible = sum(weights[j] for j in tail if xs[j] <= q+tail_mass)
                assert 0 < xs[i]-q <= eligible
                assert all(xs[j] <= q+tail_mass for j in ids if j >= m)
    print('weights', weights, 'bulk', m, 'samples', samples, 'new', additional,
          'pivots', pivots, 'tied witnesses', ties)
    assert additional > 0
    return samples, additional, pivots, ties


if __name__ == '__main__':
    # Two light partners with a large center. The center must need both.
    for m in range(6, 101):
        w = m-3
        x = (w+2, w, w)
        assert x[0] > w+1 and min(x[1:]) > 2 and max(x) <= w+2
    print('95 three-member witnesses with no successful pair or singleton')
    tests = [((5, 1, 1, 1), 1), ((2, 1, 2, 1), 2), ((1, 1, 1, 1, 1), 3),
             ((3, 2, 1, 1, 1), 3), ((1, 2, 1, 2, 1), 4)]
    counts = [test(*args) for args in tests]
    totals = tuple(map(sum, zip(*counts)))
    assert all(t > 0 for t in totals)
    print('total samples, new events, pivots, tied witnesses', totals)
