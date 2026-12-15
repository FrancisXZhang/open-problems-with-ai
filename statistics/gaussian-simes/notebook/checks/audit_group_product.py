"""Finite integer checks of the group expansion, mapping and pivotal bands.

Grid distributions are deliberately non-Gaussian. No sign claim is tested.
Run with Python 3.10+ and assertions enabled.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod


def subsets(n):
    return [tuple(i for i in range(n) if (k >> i) & 1) for k in range(1 << n)]


def marginal(table, keep):
    out = Counter()
    for p, c in table.items():
        out[tuple(p[j] for j in keep)] += c
    return out


def group(d, leaves, merge):
    # Old coordinates are independent. The center has a uniform marginal.
    # The two-leaf version includes interactions invisible to either pair.
    ran = range(1, d+1)
    raw = Counter()
    for x in product(ran, repeat=leaves):
        if leaves == 1:
            y = (x[0], x[0], d+1-x[0], 1+(x[0]+1) % d)
        else:
            assert leaves == 2
            y = (x[0], d+1-x[1], 1+sum(x) % d, 1+(x[0]+2*x[1]+1) % d)
        for v in y:
            raw[x+(v,)] += d**leaves
    total = sum(raw.values())
    assert set(marginal(raw, (leaves,)).values()) == {total//d}
    assert set(marginal(raw, range(leaves)).values()) == {total//d**leaves}
    full = list(product(ran, repeat=leaves+1))
    sets = subsets(leaves)
    switch = {}
    for h in sets:
        # Replace each disabled coordinate by a fresh independent variable.
        j = h+(leaves,)
        reduced = marginal(raw, j)
        count = d**(leaves-len(h))
        assert all(c % count == 0 for c in reduced.values())
        switch[h] = {p: reduced[tuple(p[i] for i in j)]//count for p in full}
    base = switch[()]
    if merge:
        base = {p: (total//d**leaves if p[-1] == p[0] else 0) for p in full}
    reconstruct = Counter(base)
    delta = {}
    for k in sets[1:]:
        diff = Counter()
        for p in full:
            val = sum((-1)**(len(k)-len(h))*switch[h][p]
                      for h in sets if set(h) <= set(k))
            if merge and k == (0,):
                val += switch[()][p]-base[p]
            diff[p] = val
        reconstruct.update(diff)
        j = k+(leaves,)
        signed = marginal(diff, j)
        for p in full:
            assert diff[p]*d**(leaves-len(k)) == signed[tuple(p[i] for i in j)]
        for i in range(len(j)):
            rest = [a for a in range(len(j)) if a != i]
            assert not any(marginal(signed, rest).values())
        delta[j] = {p: c for p, c in signed.items() if c}
        assert delta[j]
    assert reconstruct == raw
    return raw, {p: c for p, c in base.items() if c}, delta, total


def direct(d, weights, tables, extra):
    # Rejection by sorted p-values. No alternating sums or deletion here.
    numerator = denominator = 0
    for sample in product(*(t.items() for t in tables)):
        p = sum((s[0] for s in sample), ())
        count = prod(s[1] for s in sample)
        for q in product(range(1, d+1), repeat=extra):
            denominator += count
            cumulative = 0
            for v, mass in sorted(zip(p+q, weights)):
                cumulative += mass
                if v <= cumulative:
                    numerator += count
                    break
    return Fraction(numerator, denominator)


def arrows(d, roots, removed):
    # Integers represent masses in units of 1/d.
    r, n = len(roots), len(removed)
    weights = roots+removed+(d-sum(roots)-sum(removed),)
    hist = Counter()
    for edges in product(range(r+n+1), repeat=n):
        masses = list(roots)
        for i, w in enumerate(removed, r):
            seen = set()
            while r <= i < r+n and i not in seen:
                seen.add(i)
                i = edges[i-r]
            if i < r:
                masses[i] += w
        hist[tuple(masses)] += prod(weights[i] for i in edges)
    assert sum(hist.values()) == d**n
    return hist


checks = Counter()


@lru_cache(None)
def templates(mass):
    checks["mass tables"] += 1
    return tuple((j, sum(mass[i] for i in j)) for j in subsets(len(mass)))


@lru_cache(65536)
def difference(mass, p):
    # Find all successful sets, then take the upward closure over subtables.
    sets = templates(mass)
    n = len(p)
    ok = [bool(k) and all(p[i] <= v for i in k) for k, v in sets]
    for i in range(n):
        for mask in range(1 << n):
            if mask & (1 << i):
                ok[mask] |= ok[mask ^ (1 << i)]
    result = sum((-1)**(n-len(j)) for (j, _), yes in zip(sets, ok) if yes)
    checks["mixed differences"] += 1
    if result:
        assert max(p) <= sum(mass)
        for i, h in enumerate(mass):
            checks["pivotal tests"] += 1
            witnesses = [(j, v) for mask, (j, v) in enumerate(sets)
                         if i in j and all(p[t] <= v for t in j)
                         and not ok[mask ^ (1 << i)]]
            assert witnesses
            for j, v in witnesses:
                if len(j) == 1:
                    assert p[i] <= h
                else:
                    assert any(v-h < p[t] <= v and mass[t] <= v-h
                               for t in j if t != i)
                    if h == min(mass):
                        assert v >= 2*h
                assert p[i] <= 2*h or (v > 2*h and len(j) >= 2)
    return result


def audit(d, groups, extra):
    data = [group(d, len(w)-1, merge) for w, merge in groups]
    all_weights = sum((w for w, _ in groups), ())+extra
    level = Fraction(sum(all_weights), d)
    assert level < 1
    prob = {}
    for bits in product(range(2), repeat=len(data)):
        tables = [g[flag] for g, flag in zip(data, bits)]
        prob[bits] = direct(d, all_weights, tables, len(extra))
    assert prob[(1,)*len(data)] == level
    checks["direct laws"] += len(prob)
    expansion = Counter()
    for choice in product(*[((), *g[2]) for g in data]):
        active = tuple(i for i, j in enumerate(choice) if j)
        if not active:
            continue
        roots, outside, measures, denom = (), extra, [], 1
        for (weights, merge), g, j in zip(groups, data, choice):
            if j:
                roots += tuple(weights[i] for i in j)
                outside += tuple(w for i, w in enumerate(weights) if i not in j)
                measures.append(g[2][j])
                denom *= g[3]
            elif merge:
                outside += (weights[0]+weights[-1],)+weights[1:-1]
            else:
                outside += weights
        hist = arrows(d, roots, outside)
        for masses, multiplicity in hist.items():
            signed = 0
            for sample in product(*(t.items() for t in measures)):
                p = sum((s[0] for s in sample), ())
                signed += prod(s[1] for s in sample)*difference(masses, p)
            expansion[active] += ((1-level)*multiplicity*signed /
                                  ((d-sum(masses))*d**len(outside)*denom) * d)
            checks["mapped terms"] += 1
        checks["selected subsets"] += 1
    # Check each group order separately, including the third-order term.
    for active in subsets(len(data))[1:]:
        value = sum((-1)**(len(active)-bits.count(0))*v for bits, v in prob.items()
                    if all(i in active or bit == 1 for i, bit in enumerate(bits)))
        assert expansion[active] == value
        checks["group contrasts"] += 1
        if value and len(active) >= 2:
            checks["nonzero cross terms"] += 1
    assert level+sum(expansion.values()) == prob[(0,)*len(data)]
    checks["full expansions"] += 1


if __name__ == "__main__":
    for a, b in product((False, True), repeat=2):
        audit(8, [((1, 1, 2), a), ((1, 1), b)], (1,))
    audit(9, [((2, 1, 1), True), ((1, 2), False)], (1,))
    audit(8, [((1, 1), True), ((1, 1), False), ((2, 1), True)], ())
    assert checks["nonzero cross terms"] > 0
    for name, n in sorted(checks.items()):
        print(f"{name} = {n}")
    print("Integer-grid identities passed. Analytic estimates require separate review.")
