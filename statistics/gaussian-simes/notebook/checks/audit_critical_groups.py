"""Exact enumeration for the grouped law in 615 and its finite forest version.

Mass of a single test is p/q. Keep individual copies distinct in the
enumeration. Only the formula and the reduced test use group counts.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, prod

if not __debug__:
    raise SystemExit("Assertions are required.")


def enumerate_maps(k, n, p, q):
    # The first n labels are new. A path reaching itself is a cycle.
    roots = [i for i, size in enumerate(k, 1) for _ in range(size)] + [0]
    m = n + sum(k)
    all_counts, forest = Counter(), Counter()
    gap = q - m*p
    for mapping in product(range(m+1), repeat=n):
        cells = [0]*(1+len(k))
        cycle = False
        for j in range(n):
            seen = set()
            while j < n and j not in seen:
                seen.add(j)
                j = mapping[j]
            if j < n:
                cycle = True
                cells[0] += 1
            else:
                cells[roots[j-n]] += 1
        unused = mapping.count(m)
        weight = p**(n-unused)*gap**unused
        all_counts[tuple(cells)] += weight
        if not cycle:
            forest[tuple(cells)] += weight
    assert sum(all_counts.values()) == q**n
    assert sum(forest.values())*q == (q-n*p)*q**n
    return all_counts, forest


def compositions(n, d):
    if d == 1:
        yield (n,)
        return
    for a in range(n+1):
        for tail in compositions(n-a, d-1):
            yield (a,) + tail


def law(k, n, p, q):
    gap = q-(n+sum(k))*p
    for cells in compositions(n, len(k)+1):
        y = gap+cells[0]*p
        sizes = tuple(a+b for a, b in zip(k, cells[1:]))
        weights = tuple(p*a for a in sizes)
        ways = factorial(n)//prod(factorial(x) for x in cells)
        count = ways*y**cells[0]*prod(v**j for v, j in zip(weights, cells[1:]))
        count *= Fraction(prod(k), prod(sizes))
        yield cells, weights, y, count, count*gap/y


def check_grid(k, n, p, q, rows):
    # The possible thresholds are grid endpoints. Uniform p-values in a
    # cell (j-1,j]/q give the same decision as the right endpoint j/q.
    grid = range(1, q+1)
    inputs = 0
    full_cells = 0
    for data in product(grid, repeat=len(k)):
        copies = tuple(u for u, a in zip(data, k) for _ in range(a))
        inputs += 1
        direct = 0
        for noise in product(grid, repeat=n):
            full_cells += 1
            direct += all(u > j*p for j, u in enumerate(sorted(copies+noise), 1))
        reduced = Fraction(0)
        for _, weights, y, _, trees in rows:
            # Use all subsets, independent of the sorting calculation.
            def good(mask):
                members = [i for i in range(len(k)) if mask & (1 << i)]
                return max(data[i] for i in members) > sum(weights[i] for i in members)
            if all(good(mask) for mask in range(1, 1 << len(k))):
                reduced += trees
        assert direct == reduced, (k, n, p, q, data, direct, reduced)
    return inputs, full_cells


def check_table(k, n, p, q):
    assert q > (sum(k)+n)*p
    observed, acyclic = enumerate_maps(k, n, p, q)
    rows = list(law(k, n, p, q))
    assert len(observed) == len(rows)
    for cells, weights, y, count, trees in rows:
        assert observed[cells] == count and acyclic[cells] == trees
        assert sum(weights)+y == q
    # Check first moments and cross-moment bounds under the forest law.
    denom = sum(acyclic.values())
    initial = (q-(sum(k)+n)*p,) + tuple(p*x for x in k)
    for i, a in enumerate(initial):
        mean = sum(t*((y,)+v)[i] for _, v, y, _, t in rows)/(denom*q)
        assert mean == Fraction(a, q-n*p)
        for j in range(i):
            cross = sum(t*((y,)+v)[i]*((y,)+v)[j]
                        for _, v, y, _, t in rows)/(denom*q*q)
            assert cross <= Fraction(a*initial[j], (q-n*p)**2)
    samples = check_grid(k, n, p, q, rows) if q**(n+len(k)) <= 40000 else (0, 0)
    return len(rows), samples


if __name__ == "__main__":
    tables = maps = cells = inputs = grid_cells = grid_tables = 0
    for k in [(1,), (2,), (1, 1), (2, 1), (2, 2), (1, 3),
              (1, 1, 1), (2, 1, 2), (1, 2, 3), (2, 2, 2), (1, 1, 1, 1)]:
        for n in range(5):
            m = sum(k)+n
            for p, q in sorted({(1, m+1), (2, 2*m+3), (m*m, m**3+1)}):
                cells_here, (fixed, full) = check_table(k, n, p, q)
                tables += 1
                maps += (m+1)**n
                cells += cells_here
                inputs += fixed
                grid_cells += full
                grid_tables += int(full > 0)
    print(f"Tables: {tables}. Directed maps: {maps}. Grouped cells: {cells}.")
    print(f"Grid tables: {grid_tables}. Fixed inputs: {inputs}. Full cells: {grid_cells}.")
    print("Grouped masses, forest counts, moments and integrated decisions matched.")
