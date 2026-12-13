"""Exact finite checks of the sample comparisons for the first pass."""
from itertools import combinations, product
from collections import Counter
from math import lcm


def cases(w, extra, steps):
    n = len(w)
    assert n >= 3 and 0 <= extra < min(w) and w[0] >= w[1] >= max(w[2:])
    q = sum(w)
    pairs = list(combinations(range(n), 2))
    vertices = range(n)
    # All vertices pass at the full threshold. An arbitrary successful
    # sample can be restricted to its maximal successful set.
    scales = tuple(sum(w[i] for i in vertices if mask >> i & 1)
                   + extra*(mask.bit_count() >= 2) for mask in range(1 << n))
    den = lcm(*scales[1:], q)
    inv = [den//z if z else 0 for z in scales]
    graphs = []
    for bad in product((0, 1), repeat=len(pairs)):
        edges = tuple(t for t, v in enumerate(bad) if v)
        local = [(1 << n)-1]*n
        for t in edges:
            i, j = pairs[t]
            local[i] ^= 1 << j
            local[j] ^= 1 << i
        graphs.append((edges, local))
    stats = Counter()
    for p in product(steps, repeat=n):
        assert max(p) <= q+extra
        hit = tuple(i for i in vertices if p[i] <= w[i])
        works = [all(p[i] <= s for i in vertices if mask >> i & 1)
                 for mask, s in enumerate(scales)]
        # Compute unions of successful subsets without using sorting.
        best = [m if v else 0 for m, v in enumerate(works)]
        for i in vertices:
            for m in range(1 << n):
                if m >> i & 1:
                    best[m] |= best[m ^ (1 << i)]
        assert all(works[m] for m in best)
        def pair(t):
            i, j = pairs[t]
            both = int(max(p[i],p[j]) <= w[i]+w[j]+extra)
            return int(both or i in hit or j in hit)-int(i in hit)-int(j in hit)
        corr = list(map(pair, range(len(pairs))))
        for bad, loc in graphs:
            use = [best[loc[i]] if best[loc[i]] >> i & 1 else 0 for i in vertices]
            L = sum(w[i]*inv[use[i]] for i in vertices)
            H = den-L-den*sum(corr[t] for t in bad)
            b0 = [t for t in bad if corr[t] == -1]
            if b0 and len(hit) >= 3:
                # A triangle of singletons bearing a bad edge.
                mark = sum(all(i in hit for i in tri) and
                           any(set(pairs[t]) <= set(tri) for t in b0)
                           for tri in combinations(vertices,3))
                assert H <= 4*den*mark
                tag = 'three singles'
            elif b0:
                assert len(hit) == 2 and len(b0) == 1
                bound = 0
                for i in hit:
                    assert use[i] >> i & 1
                    mass = sum(w[k] for k in vertices if k not in hit and use[i] >> k & 1)
                    assert scales[use[i]]-w[i] <= 2*mass
                    bound += 2*mass*inv[use[i]]
                assert H <= bound
                tag = 'two singles'
            elif 0 in bad and 4*w[0] >= q:
                if corr[0] == 1:
                    assert H <= 0
                    tag = 'paid pair'
                elif hit and hit[0] in (0,1):
                    i = hit[0]
                    mass = sum(w[k] for k in range(2,n) if use[i] >> k & 1)
                    assert H <= 2*mass*inv[use[i]]
                    tag = 'large single'
                else:
                    gap=max(p[0],p[1])-w[0]-w[1]-extra
                    assert 0 < gap <= sum(w[2:]) and H <= den
                    tag = 'large pair failed'
            else:
                missing = [i for i in vertices if not use[i]]
                assert H <= extra*(den//q)+sum(w[i]*(den//q) for i in missing)
                for i in missing:
                    outside = sum(w[j] for j in vertices if not (loc[i] >> j & 1))
                    assert outside and q+extra-scales[loc[i]] <= 2*outside
                    for j in vertices:
                        if loc[i] >> j & 1:continue
                        if 4*w[0] < q:
                            assert 2*(q-w[i]-w[j]) >= q
                        else:
                            k = 0 if 0 not in (i,j) else 1
                            assert k not in (i,j) and min(w[i],w[j],w[k]) == min(w[i],w[j])
                tag = 'spread' if 4*w[0] < q else 'good leaders'
            stats[tag] += 1
            if H>0:
                stats['positive '+tag] += 1
    print('weights',w,'extra',extra,'samples',len(graphs)*len(steps)**n)
    return stats


if __name__ == '__main__':
    total = Counter()
    for w in ((15, 4, 2), (8, 6, 4), (14, 7, 3, 2), (2, 2, 2, 2, 2)):
        for extra in (0,1):
            steps = sorted({1, w[1]+1, sum(w)+extra}) if len(w)==5 else sorted({
                1,w[1],w[1]+1,w[0],w[0]+1,w[0]+w[1]+extra,w[0]+w[1]+extra+1,sum(w)+extra})
            total.update(cases(w,extra,steps))
    for k in sorted(total):
        print(k,total[k])
    assert total['positive two singles'] and total['positive spread']
    print('all samples',sum(v for k,v in total.items() if not k.startswith('positive')))
