"""Finite graph and inclusion-exclusion tests for Notes 272, 274 and 275."""
from itertools import combinations, product
from math import floor, isqrt
from fractions import Fraction as F


def subsets(mask):
    s = mask
    while s:
        yield s
        s = (s-1) & mask


def graphs():
    totals = [0,0,0,0]
    for n in range(2,6):
        full = (1<<n)-1
        pairs = list(combinations(range(n),2))
        for g in range(1<<len(pairs)):
            adj = [0]*n
            for index,(i,j) in enumerate(pairs):
                if g>>index & 1:
                    adj[i] |= 1<<j
                    adj[j] |= 1<<i
            totals[0] += 1
            for primary in range(full+1):
                w = 0
                for part in (primary,full ^ primary):
                    for i in range(n):
                        if (part>>i & 1) and not adj[i]&w:
                            w |= 1<<i
                for i in range(n):
                    if w>>i&1:
                        assert not w&adj[i]
                    elif primary>>i&1:
                        assert w&primary&adj[i]
                    else:
                        assert w&adj[i]
                totals[1] += 1
            # Direct edges from smaller to larger vertex number to model
            # strict weight order. Verify the star expansion on all outcomes.
            stars = {}
            for i in range(n):
                out = adj[i] & ~((1<<(i+1))-1)
                for t in subsets(out):
                    a = t | 1<<i
                    assert a not in stars
                    stars[a] = (-1)**(t.bit_count()+1)
            for state in range(full+1):
                direct = sum(bool((state>>i & 1) and ((adj[i]&state)>>(i+1)))
                             for i in range(n))
                signed = sum(v for a,v in stars.items() if a & state == a)
                assert signed == direct
                totals[2] += 1
            # For every connected graph with at least two edges, check
            # agreement of the nonempty supports along all adjacent edges.
            reach=1
            for _ in range(n):
                for i in range(n):
                    if reach>>i&1:
                        reach |= adj[i]
            if reach == full and n>=3:
                common = full
                for bit,(i,j) in enumerate(pairs):
                    if g>>bit&1:
                        common &= (1<<i)|(1<<j)
                assert common.bit_count() <= 1
                if common:
                    h = common.bit_length()-1
                    assert adj[h] == full ^ common and g.bit_count()==n-1
                    totals[3]+=1
    print('graphs, primary choices, union comparisons, connected stars',*totals)


def threshold():
    cnt=[0,0,0,0]
    for w in ((1,2,5),(1,2,4,8),(1,1,1,1),(1,5,5,6,9)):
        n=len(w)
        full=(1<<n)-1
        sums=[sum(w[i] for i in range(n) if mask>>i&1) for mask in range(full+1)]
        grids=[sorted({v,v+1,n*v,n*v+1,sum(w),sum(w)+1}) for v in w]
        for p in product(*grids):
            success=[False]*(full+1)
            active=[False]*(full+1)
            for mask in range(1,full+1):
                active[mask]=all(p[i]<=sums[mask] for i in range(n) if mask>>i&1)
                success[mask]=active[mask] or any(success[mask^(1<<i)]
                                                    for i in range(n) if mask>>i&1)
            value=sum((-1)**(n-mask.bit_count()) for mask in range(1,full+1)
                      if success[mask])
            cnt[0]+=1
            if p[0]>w[0] and value:
                assert any(active[m|1] and not success[m] and
                           any(sums[m]<p[i]<=sums[m]+w[0] for i in range(1,n)
                               if m>>i&1) for m in subsets(full^1))
                cnt[1]+=1
            if p[0]<=w[0]:
                val2=sum((-1)**(n-1-m.bit_count()) for m in subsets(full^1)
                         if success[m])
                assert value == -val2
                cnt[2]+=1
                if all(p[i]<=w[i] or p[i]>n*w[i] for i in range(1,n)):
                    assert value==(-1)**(n-1)*int(all(p[i]<=w[i] for i in range(n)))
                    cnt[3]+=1
    assert all(cnt)
    print('threshold cases, short interval, active center, leaves away from intervals',*cnt)


def choices(L,gamma,H):
    # Replace sqrt(H) by an upper integer and use smaller g.
    e=min(F(1),2-gamma)/8
    eps=e/(8*(1+L))
    g=e*eps/(8*(2+isqrt(H)+1))
    M=8*L+10
    K=1+floor(max(2*((M+1)/g)**2,2*(M+1)/e,2+4*H*(1+L)))
    D=1+floor((M+1+L*K)/e)
    J=1+floor((2*(M+1+L*K)/g)**2)
    k0=2*J+D
    delta=min(eps/(8*k0),1/(2*(1+L)*K*K))
    assert g*g*K/2>(M+1)**2 and e*K/2>M+1 and K>2+4*H*(1+L)
    assert e*D>M+1+L*K and g*g*J/4>(M+1+L*K)**2
    assert k0*delta<=eps/8 and (1+L)*K*K*delta<=F(1,2)
    assert K<=k0 and delta*(2+4*(1+L))<1
    return K,k0


if __name__=='__main__':
    graphs()
    threshold()
    count=0
    for L,g,H in product((1,2,3,10),(0,1,15,18,19),(1,2,5,100)):
        choices(F(L),F(g,10),H)
        count+=1
    print('parameter samples',count)
    print('one conservative K and k0 for L=gamma=3/2 and H=1',
          *choices(F(3,2),F(3,2),1))
