"""Exact finite checks of subset, ordering and graph claims in Notes 288-291."""
from fractions import Fraction as F
from itertools import combinations, product


def capped():
    """Enumerate all subsets independently of the sorted prefix computation."""
    checked = switched = excess = tails = 0
    for weights in ((1, 1, 1, 1), (2, 3, 2, 4), (1, 4, 2, 3, 1)):
        n = len(weights)
        for b in (2, 3):
            local = tuple(range(1, b))
            rest = tuple(range(1, n))
            caps = sorted({sum(weights[:b]), sum(weights) - 1, sum(weights)})
            for h in caps:
                for p in product((1, 2, 4, 6, 9, 13), repeat=n-1):
                    def compare(indices):
                        forced = 0
                        already = False
                        large = False
                        for k in range(len(indices)+1):
                            for subset in combinations(indices, k):
                                mx = max((p[j-1] for j in subset), default=0)
                                total = sum(weights[j] for j in subset)
                                if subset and mx <= min(total, h):
                                    already = True
                                if mx <= min(total + weights[0], h):
                                    forced = max(forced, min(total + weights[0], h))
                                if total + weights[0] > h and mx <= total + weights[0]:
                                    large = True
                        available = [j for j in indices if p[j-1] <= h]
                        order = sorted(available, key=lambda j: (p[j-1], j))
                        total = weights[0]
                        prefix = min(h, total)
                        for j in order:
                            total += weights[j]
                            if p[j-1] <= min(h, total):
                                prefix = min(h, total)
                        assert forced == prefix
                        return forced, already, large
                    global_v, glob, large = compare(rest)
                    local_v, loc, _ = compare(local)
                    def direct(indices, v):
                        for k in range(1, len(indices)+1):
                            for subset in combinations(indices, k):
                                mx = max(v if j == 0 else p[j-1] for j in subset)
                                if mx <= min(h, sum(weights[j] for j in subset)):
                                    return True
                        return False
                    for i in (1, 3, 5, 9, 13):
                        f = glob or i <= global_v
                        g = loc or i <= local_v
                        assert f == direct(range(n), i) and g == direct(range(b), i)
                        # Check the complementary part of the radial truncation.
                        full = any(max((i,) + tuple(p[j-1] for j in s))
                                   <= weights[0] + sum(weights[j] for j in s)
                                   for k in range(n) for s in combinations(rest, k))
                        if full and not f:
                            assert large
                            tails += 1
                        for j in (2, 4, 6, 9, 12):
                            checked += 1
                            F1 = glob or j <= global_v
                            G1 = loc or j <= local_v
                            if F1 != f:
                                switched += 1
                                assert (i <= global_v) != (j <= global_v)
                            if (F1 - f) != (G1 - g):
                                excess += 1
                                assert min(p[b-1:]) <= h
                                assert any((i <= v) != (j <= v) for v in (global_v, local_v))
    assert min(switched, excess, tails) > 0
    print("capped comparisons, global changes, nonlocal differences, tail cases",
          checked, switched, excess, tails)


def orders():
    # Exact intersections of |a x + b|. Include identical and opposite lines.
    pool = ((1, 0), (-1, 0), (1, 1), (1, -1), (0, 1), (0, 0), (0, 2))
    total = tie_points = coincident = reversed_lines = 0
    for lines in product(pool, repeat=4):
        cuts = {F(-2), F(2)}
        for (a,b), (c,d) in combinations(lines, 2):
            coincident += (a,b) == (c,d)
            reversed_lines += (a,b) == (-c,-d) and (a,b) != (0,0)
            for sign in (-1, 1):
                if a != sign*c:
                    x = F(sign*d-b, a-sign*c)
                    if -2 <= x <= 2:
                        cuts.add(x)
        seq = sorted(cuts)
        assert len(seq) <= 2 + 4*3
        def order(x):
            values = [abs(a*x+b) for a,b in lines]
            return tuple(sorted(range(4), key=lambda j: (-values[j], j)))
        for l, r in zip(seq, seq[1:]):
            left = order((3*l+r)/4)
            assert left == order((l+r)/2) == order((l+3*r)/4)
            total += 1
        for x in seq:
            values = [abs(a*x+b) for a,b in lines]
            tie_points += len(set(values)) < len(lines)
            perm = order(x)
            for u in set(values):
                chosen = {j for j in range(4) if values[j] >= u}
                assert chosen == set(perm[:len(chosen)])
    assert min(tie_points, coincident, reversed_lines) > 0
    print("open ordering cells, ties, identical pairs, opposite nonzero pairs",
          total, tie_points, coincident, reversed_lines)


def graphs():
    # The vertices are a possible maximal successful set. Labels 0,1,2,3
    # mean weak, intermediate, aligned strong and reversed strong.
    count = mixed = outside = isolated = attached = 0
    for n, labels in ((4, range(4)), (5, range(3))):
        all_i = range(n)
        edges = list(combinations(all_i, 2))
        tuples = [set(v) for k in range(3, n+1) for v in combinations(all_i, k)]
        for values in product(labels, repeat=len(edges)):
            count += 1
            if not any(values) or all(v == 2 for v in values):
                continue
            r = [[0]*n for _ in all_i]
            for (i,j), a in zip(edges, values):
                r[i][j] = r[j][i] = a
            def triple(i,j,k):
                q = [r[i][j], r[i][k], r[j][k]]
                return max(q)>0 and any(u != 2 for u in q)
            assert any(triple(*v) for v in combinations(all_i, 3))
            mixed += 1
            for V in tuples:
                if any(r[i][j] for i,j in combinations(V,2)):
                    continue
                S = set(all_i) - V
                Js = [j for j in S if any(r[i][j] for i in V)]
                if not Js:
                    assert any(r[i][j] for i,j in combinations(S,2))
                    outside += 1
                    continue
                for j in Js:
                    i = max(V, key=lambda a:r[j][a])
                    near = [k for k in V-{i} if r[j][k]]
                    far = V-{i}-set(near)
                    assert all(not r[k][a] for k in far for a in V|{j} if k != a)
                    if near:
                        assert all(triple(i,j,k) and r[i][j] >= max(r[i][k],r[j][k])
                                   for k in near)
                        attached += 1
                    else:
                        isolated += 1
    assert min(outside, isolated, attached)>0
    print("labelled graphs, mixed graphs, separate pairs, one attachment, many",
          count, mixed, outside, isolated, attached)


if __name__ == "__main__":
    capped()
    orders()
    graphs()
