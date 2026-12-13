"""Finite exact checks of the radius and the overlap comparisons in Notes 256-260."""
from itertools import product


def radius(v, weights):
    # Both threshold and mass are measured in units of 1/sum(weights).
    return min(t + sum(w for w, x in zip(weights, v) if abs(x) > t)
               for t in [0] + list(map(abs, v)))


def check_radius():
    tests = 0
    for weights in [(1, 2, 3), (1, 1, 1), (4, 1, 2)]:
        n = sum(weights)
        vs = list(product([-n-1, -n, -1, 0, 1, n, n+1], repeat=3))
        radii = {v: radius(v, weights) for v in vs}
        for v in vs:
            t = radii[v]
            assert 0 <= t <= n
            assert sum(w for w, x in zip(weights, v) if abs(x) > t) <= t
            assert sum(w*min(n, abs(x)) for w, x in zip(weights, v)) <= n*t
            assert radius([2*x for x in v], weights) <= 2*t
            for u in vs:
                assert radius([x+y for x, y in zip(u, v)], weights) <= t + radii[u]
                tests += 1
    print('subadditivity checks', tests)


def check_sets(groups, grid):
    # Use integer p/level ratios and weight units, with a 1/20 retained tolerance.
    # Group representatives are the first members. Their weights are much
    # larger than the total weight of the remaining members.
    weights = sum(groups, ())
    whole = tuple(map(sum, groups))
    bulk = range(len(groups))
    indices = [tuple(range(sum(map(len, groups[:i])), sum(map(len, groups[:i+1]))))
               for i in bulk]
    all_ids = range(len(weights))
    reps = tuple(ids[0] for ids in indices)
    masks = [tuple(i for i in bulk if bit >> i & 1) for bit in range(1, 1 << len(groups))]
    full = [(ids, sum(whole[i] for i in ids)) for ids in masks]
    samples = single = multiple = lost = rescued = unsettled = 0

    for xs in product(grid, repeat=len(weights)):
        samples += 1
        def hit(ids):
            return any(xs[i] <= sum(weights[k] for k in ids if xs[k] <= xs[i])
                       for i in ids)
        original = hit(all_ids)
        x = tuple(xs[i] for i in reps)
        merged = any(max(x[i] for i in ids) <= mass for ids, mass in full)
        a = [hit(ids) for ids in indices]
        b = [x[i] <= whole[i] for i in bulk]
        H = int(original)-int(merged)-sum(a)+sum(b)
        lost += sum(y and not z for y, z in zip(b, a))
        overlap = sum(b[i] and not a[i] and
                      any(i not in ids and max(x[j] for j in ids) <= 2*(mass+whole[i])
                          for ids, mass in full) for i in bulk)
        if not original or any(a):
            assert H <= overlap
            continue
        # Compute the maximal successful set independently by deletion.
        chosen = list(all_ids)
        while chosen:
            q = sum(weights[k] for k in chosen)
            left = [k for k in chosen if xs[k] <= q]
            if chosen == left:
                break
            chosen = left
        assert chosen and q == sum(weights[k] for k in all_ids if xs[k] <= q)
        good = {k for i in bulk for k in indices[i]
                if 20*max(xs[k], x[i]) <= 21*min(xs[k], x[i])}
        J = tuple(i for i in bulk if any(k in good and xs[k] <= q for k in indices[i]))
        d = sum(weights[k] for k in all_ids if k not in good)
        Q = sum(whole[i] for i in J)
        assert q <= Q+d
        if J:
            assert all(20*x[i] <= 21*(Q+d) and x[i] <= 2*Q for i in J)
        if len(J) <= 1:
            single += 1
            if J:
                own = sum(weights[k] for k in indices[J[0]] if xs[k] <= q)
                assert own < q
                assert q-own <= d
                rescued += 1
            assert H <= overlap+1
        else:
            multiple += 1
            unsettled += int(not merged)
            assert H <= overlap+int(not merged)
            if not merged:
                pivot = max(J, key=x.__getitem__)
                prefix = sum(whole[i] for i in bulk if x[i] <= x[pivot])
                assert Q <= prefix < x[pivot]
                assert 20*(x[pivot]-prefix) <= Q + 21*d

    print('cases', samples, 'one or fewer retained groups', single,
          'rescued', rescued, 'multiple', multiple, 'multiple with no merged rejection',
          unsettled, 'single group losses', lost)
    return samples, rescued, unsettled, lost


if __name__ == '__main__':
    check_radius()
    result = [
        check_sets(((39, 1), (38, 2), (40,)),
                   (1, 38, 39, 40, 41, 42, 79, 80, 81, 82, 120, 121)),
        check_sets(((29, 1), (49, 1), (20,)),
                   (1, 20, 21, 30, 31, 50, 51, 70, 80, 81, 100, 101)),
        check_sets(((39, 1), (47, 1), (31, 1)),
                   (1, 32, 40, 41, 48, 72, 80, 121)),
    ]
    totals = tuple(map(sum, zip(*result)))
    assert all(t > 0 for t in totals)
    print('total samples, rescues, multi-group differences, single group losses', totals)
