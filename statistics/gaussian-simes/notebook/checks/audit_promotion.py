"""Exact finite audits of the event combinatorics in 45--50. Standard library."""
from itertools import product
from fractions import Fraction as Q

def submasks(u):
    v=u
    while v:
        yield v
        v=(v-1)&u
def bits(u):
    while u:
        v=u&(-u)
        yield v
        u-=v

def promotion(t,old,N):
    n=len(t)
    H=(1<<old)-1
    B=(1<<n)-1-H
    allm=range(1<<n)
    sub=[tuple(submasks(u)) for u in allm]
    members=[tuple(bits(u)) for u in allm]
    mass=[sum(t[l.bit_length()-1] for l in members[u]) for u in allm]
    V=mass[B]
    assert min(t[:old])>V
    tested=upper=lower=multi=nonzero=0
    for p in product(range(1,N+1),repeat=n):
        high=[max((p[l.bit_length()-1] for l in members[u]),default=N+1) for u in allm]
        ok=[high[u]<=mass[u] for u in allm]
        reject=[any(ok[w] for w in sub[u]) for u in allm]
        tested+=1
        if reject[H]:continue
        used=any(ok[w] and (w&H) for w in sub[H|B])
        hit=0
        for S in sub[H]:
            q=mass[S]
            d=high[S]-q
            if not 0<d<=V:continue
            for l in members[S]:
                if high[l]!=high[S]:continue
                inside=S^l
                valid=not reject[inside] and all(high[w]>q+mass[w] for w in sub[H^S])
                if valid and all(high[i]<=q+V for i in members[inside]):
                    if d<=sum(mass[k] for k in members[B] if high[k]<=q+V):
                        hit+=1
                if valid and all(high[i]<=q for i in members[inside]):
                    for k in members[B]:
                        if d<=mass[k] and high[k]<=q:
                            assert reject[H|k] and ok[S|k]
                            lower+=1
                            if not reject[k]:nonzero+=1
        if used:
            assert hit
            upper+=1
            if hit>1:multi+=1
        # Any minimal successful subset of B has an old member in the claimed band.
        if reject[B] and not any(ok[u] for u in members[B]):
            for S in sub[B]:
                if not ok[S] or any(ok[T] for T in sub[S] if S!=T):continue
                j=min(members[S],key=lambda u:mass[u])
                assert mass[S]-mass[j]<high[S^j]<=mass[S]
    return tested,upper,lower,multi,nonzero

def boundary_partition(n=4,N=6):
    # Check the disjoint allocation of the two boundary events with unchanged residual
    # coordinates if there are no changes near the comparison levels.
    H=(1<<n)-1
    sub=[tuple(submasks(u)) for u in range(1<<n)]
    mem=[tuple(bits(u)) for u in range(1<<n)]
    tested=both=exceptional=0
    for t in product(range(1,N),repeat=n):
        if sum(t)>N:continue
        mass=[sum(t[l.bit_length()-1] for l in mem[u]) for u in range(1<<n)]
        # symmetry in all indices: fix deleted i=1 and pivot l=2
        i,l=1,2
        for a in product(range(1,N+1),repeat=n-1):
            p=a[:1]+(0,)+a[1:]
            high=[max((p[j.bit_length()-1] for j in mem[u]),default=N+1)
                  for u in range(1<<n)]
            def E(X,S):
                q=mass[S]
                return all(high[j]<=q for j in mem[S^l]) and all(high[T]>mass[T] for T in sub[S^l]) and all(high[T]>q+mass[T] for T in sub[X^S])
            for S in sub[H^i]:
                if not l&S:continue
                tested+=1
                e0,e1,e2=E(H^i,S),E(H,S),E(H,S|i)
                assert not e1 or (e0 and high[i]>mass[S|i])
                assert not e2 or high[i]<=mass[S|i]
                if e1 and e2:both+=1
                if e2 and not e0:
                    assert any(mass[S]<high[j]<=mass[S|i] for j in mem[S^l])
                    exceptional+=1
    assert both==0
    return tested,both,exceptional

def polynomial():
    # Lattice checks of inequalities used in the exponent and loss comparisons.
    count=0
    for k in range(101):
        r=Q(k,101)
        f=(1-r)/(1+r)
        assert 3/(1+2*r)>2/(1+r)
        assert (3/(1+2*r)-1)/f>=Q(4,3)
        for l in range(1,101):
            a=Q(l,100)
            assert max(a-r,0)**2/(1-r*r)<=a*a*f
            assert max(a-r,0)/(1-r*r)<=a/(1+r)
            if r and a<1:assert max(a-r,0)**2/(1-r*r)<a*a*f
            count+=1
    return count

if __name__=='__main__':
    print('states, upper witnesses, lower witnesses, multiple upper witnesses, lower outside new singleton')
    for t,h,N in [((3,3,4,1,1),3,13),((3,5,2,1),3,12),((4,4,1,2),2,12)]:
        print(t,promotion(t,h,N),flush=True)
    print('boundary assignments, collisions, inside-threshold exceptions',boundary_partition())
    print('rational exponent comparisons',polynomial())
