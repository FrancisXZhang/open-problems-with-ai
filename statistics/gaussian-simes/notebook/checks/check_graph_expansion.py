"""Integer checks for the connected-set identity and the supports in 996-1001."""
from collections import Counter
from itertools import combinations, product
from math import lcm


if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def bits(x):
    while x:
        bit = x & -x
        yield bit
        x -= bit


def subsets(x):
    y = x
    while True:
        yield y
        if y == 0:
            return
        y = (y-1) & x


def graph(n, edges):
    nb = {1 << i: 1 << i for i in range(n)}
    for i, j in edges:
        nb[1 << i] |= 1 << j
        nb[1 << j] |= 1 << i
    closed = [0] * (1 << n)
    for s in range(1, 1 << n):
        bit = s & -s
        closed[s] = closed[s-bit] | nb[bit]
    return closed


def connected(s, closed):
    seen = s & -s
    while True:
        more = closed[seen] & s
        if more == seen:
            return s == seen
        seen = more


def expansion(closed, cutoff, reverse=False):
    whole = len(closed)-1
    for root in bits(whole):
        todo = [(root, whole ^ root)]
        while todo:
            s, j = todo.pop()
            candidates = j & closed[s]
            if s.bit_count() == cutoff or not candidates:
                yield root, s, j
            else:
                b = (1 << (candidates.bit_length()-1)) if reverse else candidates & -candidates
                todo.append((s, j-b))
                todo.append((s+b, j-b))


def row(root, s, j):
    # The function is zero if the root is absent.
    for a in subsets(s ^ root):
        sign = (-1)**((s ^ root ^ a).bit_count())
        yield root | a | j, sign


def symbolic():
    n = 5
    whole = (1 << n)-1
    edges = list(combinations(range(n), 2))
    systems = 0
    tails = 0
    for mask in range(1 << len(edges)):
        closed = graph(n, (e for i, e in enumerate(edges) if mask & (1 << i)))
        for cutoff in range(3, n+2):
            expected = Counter((root, s) for s in range(1, whole+1)
                               if s.bit_count() < cutoff and connected(s, closed)
                               for root in bits(s))
            for reverse in [False, True]:
                found = Counter()
                coeff = Counter()
                for root, s, j in expansion(closed, cutoff, reverse):
                    assert root & s and not (s & j) and connected(s, closed)
                    if s.bit_count() < cutoff:
                        assert j == whole ^ closed[s]
                        found[root, s] += 1
                    else:
                        assert s.bit_count() == cutoff
                        tails += 1
                    for a, sign in row(root, s, j):
                        coeff[root, a] += sign
                assert found == expected
                assert {key: v for key, v in coeff.items() if v} == {
                    (root, whole): 1 for root in bits(whole)}
                systems += 1
    print("Graphs, cutoffs, orders, expansions, rooted remainders:",
          1 << len(edges), n-1, 2, systems, tails)


def numeric():
    # Five tests, including two in the first cell. p-values are encoded by
    # the first rank at which they pass. Rank 6 means they never pass.
    labels = (1, 1, 2, 4, 8)
    whole = 15
    unit = lcm(*range(1, len(labels)+1))
    variants = [
        ([(0, 1), (1, 2), (2, 3)], 3),
        ([(0, 1), (1, 2), (2, 3), (3, 0)], 4),
        ([(0, 2), (2, 3)], 3),
        (list(combinations(range(4), 2)), 3),
    ]
    plans = []
    for edges, cutoff in variants:
        lists = []
        for root, s, j in expansion(graph(4, edges), cutoff):
            lists.append((root, s, list(row(root, s, j)), s.bit_count() == cutoff))
        plans.append(lists)

    checked = nonzero = tail_count = 0
    for values in product(range(1, 7), repeat=5):
        ordered = sorted(zip(values, labels))
        shares, active = {}, {}
        for mask in range(whole+1):
            data = [(x, cell) for x, cell in ordered if mask & cell]
            k = max((j for j, (x, cell) in enumerate(data, 1) if x <= j), default=0)
            selected = [cell for x, cell in data[:k]]
            active[mask] = sum(set(selected))
            for r in bits(mask):
                shares[r, mask] = selected.count(r)*(unit//k) if k else 0
        direct = unit * int(any(x <= j for j, (x, cell) in enumerate(ordered, 1)))
        for plan in plans:
            total = 0
            for root, s, terms, tail in plan:
                value = sum(sign * shares[root, mask] for mask, sign in terms)
                if value:
                    assert s & active[whole] == s
                    assert s & active[terms[0][0]] == s
                    nonzero += 1
                    tail_count += int(tail)
                total += value
            assert total == direct
            checked += 1
    print("Rank cases times graph plans, nonzero terms, nonzero tails:",
          checked, nonzero, tail_count)


def weighted_thresholds():
    # Three labels have been put aside, including the label being replaced.
    # Determine candidate thresholds from the two remaining labels alone.
    weights = (2, 5, 3, 4, 7)
    levels = (1, 2, 4, 8, 15, 21, 22)
    marked = {0, 1, 2}
    other = {3, 4}

    def largest(p, keep, forced=0):
        ordered = sorted((p[i], i) for i in keep)
        total = best = forced
        chosen = set()
        for j, (x, i) in enumerate(ordered):
            total += weights[i]
            if x <= total:
                best = total
                chosen = {v for _, v in ordered[:j+1]}
        return chosen, best

    cases = changes = 0
    for p in product(levels, repeat=5):
        for i in [0, 1, 2]:
            original = largest(p, marked | other)[0]
            copy = list(p)
            copy[i] = p[(i+1) % 3]
            replaced = largest(copy, marked | other)[0]
            forced = list(p)
            forced[i] = 0
            J, W = largest(forced, marked | other)
            assert i in J
            mass = sum(weights[j] for j in J & marked)
            assert largest(p, other, mass)[1] == W
            assert (original != replaced) == ((p[i] <= W) != (copy[i] <= W))
            changes += int(original != replaced)
            cases += 1
    print("Weighted replacements and changes of selected set:", cases, changes)


def gaussian():
    # Centered moments of a standard normal square and the cross coefficient.
    raw = [1]
    for k in range(1, 5):
        raw.append((2*k-1)*raw[-1])
    second = raw[2]-2*raw[1]+1
    fourth = raw[4]-4*raw[3]+6*raw[2]-4*raw[1]+1
    assert (second, fourth) == (2, 60) and 6*second**2 <= 2*fourth
    # Check the example directly from its integer coefficient vectors.
    for m in range(4, 33):
        vectors = [[int(j == i)-int(j == (i+1) % m) for j in range(m)]
                   for i in range(m)]
        assert all(sum(column) == 0 for column in zip(*vectors))
        for i in range(m):
            dots = [sum(x*y for x, y in zip(vectors[i], v)) for v in vectors]
            assert dots[i] == 2 and sorted(dots) == [-1, -1]+[0]*(m-3)+[2]
    print("Centered moments 2 and 60. Cyclic difference example checked for m = 4..32.")


if __name__ == "__main__":
    symbolic()
    numeric()
    weighted_thresholds()
    gaussian()
    print("Finite checks passed. The analytic argument still requires independent review.")
