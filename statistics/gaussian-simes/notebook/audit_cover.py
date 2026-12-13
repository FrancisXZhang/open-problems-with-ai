"""Exact finite checks for notes 68--70. No random numbers, no continuous approximation."""
from itertools import combinations, product
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache


def subsets(n):
    return [s for j in range(1,n+1) for s in combinations(range(n),j)]


@lru_cache(None)
def rules(w):
    return [(s,sum(w[i] for i in s)) for s in subsets(len(w))]


def test(w,p):
    return int(any(max(p[i] for i in s)<=v for s,v in rules(w)))


def forced(w,p,t):
    return max([t]+[t+v for s,v in rules(w) if max(p[i] for i in s)<=v+t])


def leaf_elimination():
    # Units 1/N. An independent uniform has ceil(N*p) exactly uniform on 1..N.
    N=10
    npaths=nsubset=nfixed=nsums=0
    for c,b in [(2,1),(2,2),(3,2),(2,3)]:
        for w in product((1,2),repeat=c+b):
            if sum(w)>=N: continue
            paths={w:1}
            for step in range(b):
                nxt=defaultdict(int)
                for v,cnt in paths.items():
                    nxt[v[:-1]]+=cnt*(N-sum(v))
                    for j,x in enumerate(v[:-1]):
                        r=list(v[:-1])
                        r[j]+=v[-1]
                        nxt[tuple(r)]+=cnt*x
                paths=dict(nxt)
            npaths+=len(paths)
            assert sum(paths.values())*N==(N-sum(w[c:]))*N**b
            assert sum(sum(v)*cnt for v,cnt in paths.items())==sum(w[:c])*N**b
            for j in range(c):
                assert sum(v[j]*cnt for v,cnt in paths.items())==w[j]*N**b
            nsums+=c+2
            accept=[p for p in product(range(1,N+1),repeat=b) if not test(w[c:],p)]
            for s in subsets(c):
                hist=[0]*(N+1)
                for v,cnt in paths.items():
                    hist[sum(v[i] for i in s)]+=cnt
                exact=[0]*(N+1)
                for p in accept:
                    exact[forced(w[c:],p,sum(w[i] for i in s))]+=1
                assert exact==hist
                nsubset+=1
            # Compare the full response to the recursion on nonconstant core p values.
            for x in product((1,3,5,7,N),repeat=c):
                actual=N**b-len(accept)
                for p in accept:
                    actual+=any(max(x[i] for i in s)<=forced(w[c:],p,t)
                                for s,t in rules(w[:c]))
                from_rule=N**b-sum(paths.values())+sum(cnt*test(v,x) for v,cnt in paths.items())
                assert actual==from_rule
                nfixed+=1
    print("69. Elimination distributions",npaths,"mass vectors,",nsums,
          "mass checks,",nsubset,"subset histograms,",nfixed,"fixed core responses")


def check_centered():
    # For any function on the mixed true/independent samples, compute every coefficient.
    count=0
    for n in range(1,11):
        whole=(1<<n)-1
        for limit in (2,3):
            weights=[0]*(1<<n)
            for size in range(min(n,limit)+1):
                for inds in combinations(range(n),size):
                    rest=0 if size<limit else whole ^ ((1<<(inds[-1]+1))-1)
                    for a in range(1<<size):
                        actual=rest+sum(1<<j for k,j in enumerate(inds) if (a>>k)&1)
                        weights[actual]+=(-1)**(size-a.bit_count())
            assert weights==[0]*whole+[1]
            count+=len(weights)
    print("68. Centered expansion coefficients for two stopping orders",count)


def check_cluster():
    N=11
    conf=extra=gain=pair=triple=0
    for w in [(1,2,1,1,2),(2,1,2,2,1),(1,1,1,2,2),(2,2,2,1,2)]:
        group=range(3)
        mass=sum(w[:3])
        core=4
        T=sum(w[:core])
        levels=range(1,T+1)
        for p in product((*levels,N),repeat=len(w)):
            W=forced(w[core:],p[core:],T)
            old=test(w,p)
            if sum(x<=sum(w) for x in p)<3:
                singles=[int(x<=y) for x,y in zip(p,w)]
                approx=sum(singles)
                for i,j in combinations(range(len(w)),2):
                    approx+=test((w[i],w[j]),(p[i],p[j]))-singles[i]-singles[j]
                assert old==approx
                pair+=1
            if old:
                witness=next((s,v) for s,v in rules(w) if max(p[i] for i in s)<=v)
            for a in group:
                conf+=1
                new=test((mass,*w[3:]),(p[a],*p[3:]))
                if old and not new:
                    s,v=witness
                    taken=set(group).intersection(s)
                    assert 0<len(taken)<3
                    assert min(p[i] for i in taken)<=v and p[a]>v+min(w)
                    assert v+min(w)<=W
                    extra+=1
                if (p[a]<=mass and max(p[:3])>mass and min(p[:3])>mass-min(w)
                    and p[3]>T and W==T):
                    assert not old and new
                    gain+=1
            if sum(x<=sum(w) for x in p)>=3:
                triple+=1
    assert gain and extra and triple
    print("69--70. Cluster configurations",conf,"original-only witnesses",extra,
          "merged-only sufficient events",gain,"at most two active",pair)


def exponent_checks():
    e=Q(1,200)
    assert 6*e<Q(1,6)
    assert Q(98,100)**2-Q(1,2)>Q(35,100)
    assert (1-e)>Q(99,100)**2
    assert Q(3)*(1-e)/Q(102,100)-3*e>Q(22,10)
    assert Q(2)*(1-e)/Q(101,100)+Q(35,100)-2*e>Q(22,10)
    assert Q(1,10)+Q(198,100)*(1-e)-2*e>2
    assert Q(7,100)**2>Q(1,1000)
    assert Q(2,3)-Q(1,2)==Q(1,6)
    print("68--70. Eight rational comparisons passed")


if __name__=="__main__":
    check_centered()
    exponent_checks()
    leaf_elimination()
    check_cluster()
