"""Exact independent grid audit of the signed product identity in note 111."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial, prod


def grid_identity(m, alpha, mode):
    t = alpha / m
    indices = range(m+1)
    widths = [t]*m + [1-alpha]
    def center(vec):
        mean = sum(a*b for a,b in zip(vec, widths))
        return [a-mean for a in vec]
    if mode == 'monotone':
        h = center([Q(-i,m) for i in indices])
        g = center([int(i <= m//2) for i in indices])
    else:
        h = center([(-1)**i*3 for i in indices])
        g = center([(i*3+1)%5 for i in indices])
    kernel = [[h[i]*h[j]+g[i]*g[j] for j in indices] for i in indices]
    assert all(sum(x*w for x,w in zip(row,widths)) == 0 for row in kernel)

    @lru_cache(None)
    def density(cells):
        # Expectation of the product of 1 + (h_i X + g_i Y)/sqrt(m).
        # Choose whether the first label is unpaired or pair it with a partner.
        if len(cells) <= 1:
            return Q(1)
        i, rest = cells[0], cells[1:]
        return density(rest) + sum(kernel[i][j]*density(rest[:l]+rest[l+1:])/m
                                   for l,j in enumerate(rest))

    def weight(cells):
        multiplicity = factorial(len(cells)) // prod(factorial(c) for c in Counter(cells).values())
        return multiplicity * t**(len(cells)-cells.count(m)) * (1-alpha)**cells.count(m)

    mass, accept, negative, checked = Q(0), Q(0), 0, 0
    for cells in combinations_with_replacement(indices, m):
        d = density(cells)
        checked += 1
        negative += int(d < 0)
        p = d*weight(cells)
        mass += p
        # zero-indexed bins. A sorted point in bin j has p > j*t.
        if all(i >= rank for rank,i in enumerate(cells,1)):
            accept += p
    assert mass == 1
    @lru_cache(None)
    def normalized(a, l):
        return t*sum(kernel[i][j] for i in range(a) for j in range(l))/a
    rhs = Q(0)
    for cells in combinations_with_replacement(indices, m-2):
        def force(h):
            return h+max([0]+[k for k,i in enumerate(cells,1) if i < k+h])
        a, l = force(1), force(2)
        delta = normalized(a,l)-normalized(l,l)
        if mode == 'monotone':
            assert delta >= 0
        rhs += weight(cells)*density(cells)*delta
    assert accept - (1-alpha) == (m-1)*t*rhs
    return checked, negative


if __name__ == '__main__':
    all_levels = (Q(1,20), Q(2,3), Q(999999,1000000))
    for mode in ('monotone','oscillating'):
        totals = [(grid_identity(m,a,mode)) for m in range(2,8) for a in all_levels]
        print(mode, "identities", len(totals), "full sorted grids", sum(x for x,_ in totals),
              "negative signed densities", sum(x for _,x in totals))
