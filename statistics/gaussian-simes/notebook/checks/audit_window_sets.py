"""Finite checks for the classification and chain identities in Notes 268-269.

Mass units are arbitrary positive integers. The y coordinates are p/alpha
in the same units. We use 1/8, 1/6, 1/4 as separate bounds for the light
cut, total fraction and near window. These satisfy the deterministic
requirements. They are not a choice of a Gaussian significance level.
"""
from itertools import product
from collections import Counter


def subsets(mask):
    s = mask
    while True:
        yield s
        if s == 0:
            break
        s = (s-1) & mask


def check(w, grids):
    n = len(w)
    masks = range(1 << n)
    full = (1 << n)-1
    items = [[i for i in range(n) if s >> i & 1] for s in masks]
    mass = [sum(w[i] for i in items[s]) for s in masks]
    cap = mass[full]
    count = Counter()
    for y in product(*grids):
        count['samples'] += 1
        # The numerator in the light mass test changes only at these points.
        breaks = [max(y[i], 8*w[i]) for i in range(n)]
        if any(6*sum(w[i] for i in range(n) if breaks[i] <= q) > q
               for q in breaks if q <= cap):
            count['outside light bound'] += 1
            continue
        highest = [max((y[i] for i in items[s]), default=cap+1) for s in masks]
        direct = [any(highest[t] <= mass[t] for t in subsets(s)) for s in masks]
        forced = sum(1 << i for i in range(n) if y[i] <= 8*w[i])
        possible = sum(1 << i for i in range(n) if y[i] < 16*w[i])
        for add in subsets(possible ^ forced):
            A = forced | add
            if not A:
                assert not any(direct)
                count['empty primary set'] += 1
                continue
            levels = sorted({mass[d] for d in subsets(A) if d})
            near = option = 0
            for i in items[full ^ A]:
                if any(4*abs(y[i]-q) <= q for q in levels):
                    near |= 1 << i
                elif any(2*abs(y[i]-q) < q for q in levels):
                    option |= 1 << i
            for extra in subsets(option):
                N = near | extra
                H = A | N
                W = full ^ H
                low = {q:sum(1 << i for i in items[W] if y[i] < q) for q in levels}
                assert all(6*mass[low[q]] <= q for q in levels)
                assert all((low[p] | low[q]) == low[q] for p,q in zip(levels,levels[1:]))
                count['classifications'] += 1
                if N and any(low.values()):
                    count['near and low'] += 1
                if extra or add:
                    count['optional branch'] += 1
                for ext in subsets(W):
                    eligible = [c for c in subsets(H) if c & A]
                    thresholds = {c:mass[c]+mass[low[mass[c & A]] & ext] for c in eligible}
                    ok = {c for c in eligible if highest[c] <= thresholds[c]}
                    # ends[c] sums alternating signs over all successful
                    # nested chains ending at c, including (c) itself.
                    ends = {}
                    for c in sorted(ok):
                        ends[c] = 1-sum(ends.get(d,0) for d in subsets(c) if d != c)
                        for d in ok:
                            assert c | d in ok
                            if c & d == d:
                                assert thresholds[d] <= thresholds[c]
                    for inner in subsets(H):
                        s = inner | ext
                        projected = any(t in ok for t in subsets(inner))
                        chain = sum(ends.get(t,0) for t in subsets(inner))
                        assert chain == projected == direct[s], (w,y,A,N,s)
                        count['all selections'] += 1
                        if direct[s] and not direct[inner]:
                            count['low items decisive'] += 1
                        if direct[s] and not direct[s ^ (s & N)]:
                            count['near items decisive'] += 1
    print('weights',w)
    for key in sorted(count):
        print(key,count[key])
    return count


def boolean():
    cnt = 0
    for n in range(1,8):
        full = (1 << n)-1
        for t in range(full+1):
            totals = [0]*(n+1)
            for a in range(full+1):
                totals[a.bit_count()] += sum((-1)**((a ^ b).bit_count())
                                            for b in subsets(a) if t & b == t)
            for k in range(n+2):
                assert 1-sum(totals[:k]) == int(t.bit_count() >= k)
                cnt += 1
    print('Boolean monomials and cutoffs',cnt)


if __name__ == '__main__':
    test = [
        ((120,31,7,3,1), ((20,120,121,122,123,150,200),(15,31,149,152,180),
                          (2,40,70,100,121,176),(1,24,33,100,124),(2,10,20,120,180))),
        ((80,80,4,2), ((10,80,81,83,160,164,180),(12,80,83,140,159,161,181),
                       (2,33,50,70,81,163),(1,20,35,65,82,145))),
        ((1,1,1,1), ((1,2,4,8,10,17),)*4),
        ((16,4,1,1), ((1,15,16,17,19,20,22,180),(1,4,17,22,40),
                        (1,9,12,16,21),(1,8,13,20,24)))]
    total = Counter()
    for w,grids in test:
        total += check(w,grids)
    for key in ('near and low','optional branch','low items decisive',
                'near items decisive','empty primary set','outside light bound'):
        assert total[key] > 0,key
    print('all selections',total['all selections'])
    boolean()
