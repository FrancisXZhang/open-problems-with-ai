"""Finite checks for Notes 553-555. No Gaussian integration is used.
Use integer mass units. For coordinate i, the grid includes every threshold
of a subset containing i, and one sentinel above the largest threshold.
"""
from itertools import permutations, product
from math import lcm

if not __debug__:
    raise RuntimeError("Enable assertions")


def verify(t):
    n = len(t)
    full = (1 << n)-1
    mass = [sum(t[i] for i in range(n) if mask & (1 << i)) for mask in range(full+1)]
    al = mass[full]
    den = lcm(*mass[1:])
    idx = [[i for i in range(n) if mask & (1 << i)] for mask in range(full+1)]
    grids = [sorted({mass[S] for S in range(1,full+1) if S & (1<<i)} | {al+1})
             for i in range(n)]
    orders = list(permutations(range(n)))
    cells = visited = losses = 0
    for p in product(*grids):
        cells += 1
        # All subsets, independently of the algorithm.
        winners = [S for S in range(1,full+1) if all(p[i]<=mass[S] for i in idx[S])]
        T = 0
        for S in winners:
            T |= S
        assert not T or T in winners
        # Also recover the largest successful prefix by sorting.
        path = best = 0
        for i in sorted(range(n),key=p.__getitem__):
            path |= 1 << i
            if p[i]<=mass[path]:
                best = path
        assert best==T
        initial = sum(1<<i for i in range(n) if p[i]<=al)
        assert T & initial==T
        if T and len(idx[T])>=n-1:
            assert initial==T
        for order in orders:
            visited += 1
            j = order[0]
            tj = t[j]
            # Pointwise telescope along this order, in exact units 1/den.
            U = full
            L = 1<<j
            max_seen = p[j]
            credit = tj*(den//al)*(max_seen<=al)
            changes = 0
            lost = False
            for k in order[1:]:
                q = mass[U]
                if p[k]<=q:
                    if (T & (1<<j)) and not (T & (1<<k)) and not lost:
                        assert L & T == L
                        assert p[k]>mass[T]+t[k]
                        assert any(p[i]>q for i in idx[U] if i!=k)
                        lost = True
                    L |= 1<<k
                    max_seen = max(max_seen,p[k])
                else:
                    U ^= 1<<k
                    r = mass[U]
                    changes += tj*((den//q)*(max_seen<=q)-(den//r)*(max_seen<=r))
                assert T & U == T
            leaf = tj*(den//mass[U])*(max_seen<=mass[U])
            assert U==L
            assert credit-changes==leaf
            true = tj*(den//mass[T]) if T & (1<<j) else 0
            assert true==leaf+(true if lost else 0)
            losses += int(lost)
            if n==3:
                _,k,i = order
                bi,bk = al-t[i],al-t[k]
                rectangle = p[j]<=tj and bi<p[k]<=al and p[i]>al
                assert lost==rectangle
                a1 = (p[k]>al)*((den//al)*(p[j]<=al)-(den//bk)*(p[j]<=bk))
                a2 = (p[k]>al and p[i]>bk)*((den//bk)*(p[j]<=bk)-(den//tj)*(p[j]<=tj))
                a3 = (p[i]>al)*((den//al)*(max(p[j],p[k])<=al)
                                  -(den//bi)*(max(p[j],p[k])<=bi))
                assert credit-true==tj*(a1+a2+a3)-den*rectangle
    return cells,visited,losses


if __name__=="__main__":
    # These are the 13 weak orders. Each coordinate grid for three tests
    # depends only on the relative order of the other two masses.
    orders = sorted({p for p in product((1,2,3),repeat=3)
                     if set(p)==set(range(1,max(p)+1))})
    assert len(orders)==13
    totals = [0,0,0]
    for t in orders:
        totals = [a+b for a,b in zip(totals,verify(t))]
    print("Three tests, 13 weak orders: cells, rooted paths, lost paths",*totals)
    for t in [(1,2,3,4),(1,1,1,1,1)]:
        print("Masses",t,"cells, rooted paths, lost paths",*verify(t))
    print("Subset maximization, sorted prefixes, tree telescopes and three-test rectangles agree.")
