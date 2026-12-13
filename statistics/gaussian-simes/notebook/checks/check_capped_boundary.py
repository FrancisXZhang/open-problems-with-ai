"""Integer checks for Notes 350, 351, and 353. No Gaussian integration."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import factorial, prod


def grids():
    # One representative per permutation orbit. Bins are numbered 1 to m,
    # with m+1 for the p values above alpha. Loop over all ordered i,j.
    total = vectors = pairs = strict = 0
    for m in range(2, 8):
        for cell in combinations_with_replacement(range(1, m+2), m):
            mult = factorial(m) // prod(factorial(n) for n in Counter(cell).values())
            counts = [sum(b <= k for b in cell) for k in range(m+1)]
            for cap in range(2, m+1):
                total += mult
                vectors += 1
                rank = max(k for k in range(cap+1) if counts[k] >= k)
                selected = 0
                for i, x in enumerate(cell):
                    qi = max(k for k in range(1, cap+1)
                             if counts[k] - (x <= k) >= k-1)
                    assert (x <= qi) == (x <= rank)
                    if x <= qi:
                        selected += 1
                        assert qi == rank
                    for j, y in enumerate(cell):
                        if i == j:
                            continue
                        n = [counts[k] - (x <= k) - (y <= k) for k in range(cap+1)]
                        u = max(k for k in range(1, cap+1) if n[k] >= k-1)
                        w = max(k for k in range(2, cap+1) if n[k] >= k-2)
                        assert 1 <= u <= w <= cap
                        assert u == cap or w > u
                        assert qi == (w if y <= w else u)
                        pairs += 1
                assert selected >= rank
                assert selected == rank or rank == cap
                if selected > rank:
                    strict += mult
    assert strict > 0
    print("351:", vectors, "sorted grids with cap,", total, "ordered grids,",
          pairs, "ordered pair checks on sorted grids,", strict, "strict by multiplicity")


def gram():
    # Each sign vector starts with +1 since changing its sign leaves Y invariant.
    # With L=dimension, Y is the absolute inner product before normalization.
    tested = 0
    for dim in range(2, 6):
        vectors = [(1,) + x for x in product((-1, 1), repeat=dim-1)]
        square = [[sum(x*y for x, y in zip(u, v))**2 for u in vectors]
                  for v in vectors]
        for size in range(2, 7):
            for labels in combinations_with_replacement(range(len(vectors)), size):
                rows = [[square[i][j] for j in labels] for i in labels]
                w = [sum(row) for row in rows]
                v = sum(w)
                b = sum(x*x for x in w)
                eighth = sum(x**4 for row in rows for x in row)
                # Raise (1) to power 6. Both denominators are size**18.
                assert b**6 <= eighth*v**8
                three = sum(x*sum(z*y for z, y in zip(row, w))
                            for x, row in zip(w, rows))
                assert b*b <= v*three
                tested += 1
    print("350:", tested, "sign-vector Gram multisets with repetitions")


def matching():
    # Count ordered disjoint edge lists. The minimum edge count after
    # deleting 2*(d-1) vertices suffices for this check, even at small n.
    graphs = checks = 0
    for n in range(2, 7):
        full = (1 << n)-1
        edges = [(1 << i) + (1 << j) for i, j in combinations(range(n), 2)]
        masks = [sum(1 << j for j, e in enumerate(edges) if s & e == e)
                 for s in range(1 << n)]
        for g in range(1 << len(edges)):
            graphs += 1
            states = {full: 1}
            for d in range(1, n//2+1):
                lower = min((g & mask).bit_count() for s, mask in enumerate(masks)
                            if s.bit_count() == n - 2*(d-1))
                upcoming = Counter()
                for free, count in states.items():
                    choices = masks[free] & g
                    while choices:
                        bit = choices & -choices
                        upcoming[free ^ edges[bit.bit_length()-1]] += count
                        choices -= bit
                assert sum(upcoming.values()) >= lower**d
                states = upcoming
                checks += 1
    print("353:", graphs, "labelled simple graphs,", checks, "matching bounds")


if __name__ == "__main__":
    grids()
    gram()
    matching()
