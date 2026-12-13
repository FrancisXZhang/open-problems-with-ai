"""Finite, exact checks of parts of 59 and 60. No normal quadrature or limit assertions."""
from fractions import Fraction as Q
from itertools import product

def subsets(n):
    return [tuple(i for i in range(n) if mask & (1<<i)) for mask in range(1,1<<n)]

def group(t, added, h, N):
    n=len(t)
    all_t=t+added
    I=subsets(n)
    M=subsets(len(all_t))
    w={u:sum(all_t[i] for i in u) for u in M}
    s=sum(added)
    assert sum(all_t)<N
    nch=nnew=upper=lower=single=0
    for p in product(range(1,N+1),repeat=n):
        if any(max(p[i] for i in u)<=w[u] for u in I):
            continue
        q=[]
        for i in range(h):
            # Force i to zero. Check the maximal set without assuming uniqueness.
            eligible=[u for u in I if i in u and all(p[k]<=w[u] for k in u if k!=i)]
            best=max(eligible,key=w.get)
            union=set().union(*eligible)
            assert set(best)==union
            q.append(w[best])
            assert p[i]>q[-1]
            for u in I:
                if i not in u:
                    continue
                inside=all(p[k]<=w[u] for k in u if k!=i)
                outside=all(max(p[k] for k in a)>w[u]+w[a] for a in I if set(a).isdisjoint(u))
                assert (inside and outside)==(u==best)
        eligible=[u for u in M if any(k>=n for k in u)
                  and all(p[k]<=w[u] for k in u if k<n)]
        for z in product(range(1,N+1),repeat=len(added)):
            nch+=1
            active=[u for u in eligible if all(z[k-n]<=w[u] for k in u if k>=n)]
            full=bool(active)
            nnew+=int(full)
            def band(shift):
                return any(p[i]-q[i]<=sum(a for a,b in zip(added,z) if b<=q[i]+shift) for i in range(h))
            lo,up=band(0),band(s)
            assert not lo or full
            lower+=lo
            upper+=up
            for u in active:
                old=tuple(k for k in u if k<n)
                if not old or old[0]>=h:
                    continue
                near=[k for k in old if p[k]>w[old]]
                assert near and all(p[k]<=w[old]+s for k in near)
                if len(near)==1 and near[0]<h:
                    assert up
                    single+=1
                elif any(k>=h for k in near):
                    big=tuple(k for k in old if k<h)
                    assert any(w[big]<p[k]<=w[big]+sum(t[h:])+s for k in big)
    return nch,nnew,lower,upper,single

def limits():
    count=0
    # Limit mass 0 for C. Once S is fixed, the members of C in M must be exactly
    # the ones passing q. Check the internal failure and exterior comparison.
    for t in [(2,3,0,0),(1,1,0,0),(2,1,1,0)]:
        n=len(t)
        I=subsets(n)
        h=t.index(0)
        w={u:sum(t[i] for i in u) for u in I}
        for p in product(range(1,7),repeat=n):
            for i in range(h):
                for u in I:
                    if i not in u:continue
                    def checks(s,ind):
                        rest=[k for k in s if k!=i]
                        return (all(p[k]<=w[s] for k in rest)
                             and all(max(p[k] for k in b)>w[b] for b in ind if set(b).issubset(rest))
                             and all(max(p[k] for k in b)>w[b]+w[s] for b in ind if set(b).isdisjoint(s)))
                    core=tuple(k for k in u if k<h)
                    match=all((k in u)==(p[k]<=w[u]) for k in range(h,n))
                    assert checks(u,I)==(checks(core,subsets(h)) and match)
                    count+=1
    print("zero-mass partitions",count)

def constants():
    count=0
    for j in range(1,201):
        u=Q(j,600)
        cap=Q(3,2)*(1+u)/(1+3*u)
        # Squared ratio bound for k, and the logarithmic loss bounds.
        assert (1+3*u)**2-(1+u)**2*(1+9*u/4)==(7*u+14*u*u-9*u**3)/4>=0
        assert cap/(1-u)<=Q(3,2)
        assert cap*cap*u<1 and cap*cap/(1-cap*cap*u)<=Q(9,4)
        for l in range(21):
            v=(1-3*u)*l/40
            for c in [Q(1),Q(5,4),Q(2),Q(7)]:
                assert c*(c+1-v)/((c+1)*(c-v))==1+v/((c+1)*(c-v))<=cap
                count+=1
    print("rational bounds on scaling constants",count)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions are needed.")
    rows=[group(*args) for args in [
        ((1,1,1),(1,1),2,7),((2,1,1),(1,2),2,8),
        ((2,2,1),(2,1),2,9),((2,1,1),(1,1),1,8),((2,1,1),(1,),3,8)]]
    print("baseline acceptance cases, new rejections, lower band, upper band, single witnesses")
    print(*map(sum,zip(*rows)))
    limits()
    constants()
