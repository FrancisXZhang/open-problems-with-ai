"""Exact finite consistency checks for 41--44. No Gaussian or limit claims."""
from itertools import product
from functools import lru_cache
from collections import Counter
from fractions import Fraction

def members(u,n):
    return tuple(i for i in range(n) if (u>>i)&1)

def nonempty(u):
    v=u
    while v:
        yield v
        v=(v-1)&u

@lru_cache(None)
def chains(u):
    return [(u,)] + [c+(u,) for v in nonempty(u) if v!=u for c in chains(v)]

def exact(n=4,N=4):
    masks=range(1<<n)
    indices=[members(u,n) for u in masks]
    subsets=[[0]+list(nonempty(u)) for u in masks]
    C={u:chains(u) for u in masks if u}
    signs=[[(-1)**(len(indices[u])-len(indices[v])) for v in subsets[u]] for u in masks]
    sizes=Counter()
    cases=paired=changed=0
    for t in product(range(N+1), repeat=n):
        if sum(t)>N:continue
        mass=[sum(t[i] for i in ix) for ix in indices]
        zero=sum(1<<i for i,x in enumerate(t) if not x)
        s=t[0]
        for p in product(range(1,N+1),repeat=n):
            cases+=1
            largest=[max((p[i] for i in ix),default=N+1) for ix in indices]
            win=[a<=b for a,b in zip(largest,mass)]
            wins=[a<=b+s for a,b in zip(largest,mass)]
            a=[int(any(win[v] for v in us)) for us in subsets]
            offset=[int(any(wins[v] for v in us)) for us in subsets]
            def coeff(u,f):
                return sum(f[v]*d for v,d in zip(subsets[u],signs[u]))
            total=0
            for u in masks[1:]:
                # Sum successful chains directly, without the subset transform.
                bc=pc=0
                for c in C[u]:
                    if all(win[v] for v in c):
                        sig=(-1)**(len(c)-1)
                        bc+=sig
                        if c[0]==1:pc+=sig
                assert bc==coeff(u,a)
                if zero&u:assert bc==0
                if u&1 and u>1:
                    assert pc==-win[1]*coeff(u-1,offset)
                    total+=pc
                    lc=bc-pc
                    if not s:assert lc==0
                    if (u-1)&zero:
                        for i in indices[(u-1)&zero]:
                            paired+=1
                            if lc!=0:
                                assert p[0]<=s and p[i]<=s
                                sizes[lc]+=1
                        if sum(t)<N and t[1]>0:
                            raised=[int(any(largest[v]<=mass[v]+s+(N-sum(t) if v&2 else 0) for v in us)) for us in subsets]
                            lc2=win[1]*coeff(u-1,raised)
                            if lc2!=lc:
                                changed+=1
                                assert all(p[i]<=s for i in indices[((u-1)&zero)|1])
                                assert any(v&2 and mass[v]+s<largest[v]<=mass[v]+s+N-sum(t) for v in subsets[u-1])
            assert total==-win[1]*offset[(1<<n)-2]
            if sum(t)==N:assert a[-1] and offset[(1<<n)-2]
    print('grid',N,'dimensions',n,'including zero masses and ties:',cases)
    print('paired zero faces',paired,'nonzero L on those faces',dict(sizes),'changed on completion',changed)

def mixed(n=5):
    N=(1<<n)-1
    tested=nonfirst=extra=0
    for C in chains(N):
        first=[next(v for v in C if v&(1<<i)) for i in range(n)]
        if C[0]!=1:
            nonfirst+=1
            assert all(v&(N-1) for v in first)
        # monotone symbolic labels represent the masses x_i of the first sets.
        # For each derivative find all possible denominators, including repetitions.
        choices=[[k for k in range(n) if first[k]&(1<<i)] for i in range(n)]
        for denoms in product(*choices):
            tested+=1
            assert all(first[k]&first[i]==first[i] for i,k in enumerate(denoms))
            for k in choices[1]:
                assert first[k]&2
                extra+=1
    print('chains',len(chains(N)),'non-first',nonfirst,'denominator assignments',tested,'extra h derivative',extra)

def independence(N=5):
    # Compare to a second expression for the recursion, using a discrete prefix
    # with rational masses. Sum over all new uniform coordinates exactly.
    from audit_independent import reject
    prefix={(1,3):3,(4,5):2,(3,5):6,(5,2):7,(1,2):1}
    den=sum(prefix.values())
    def D(t):
        k=len(t)-2
        numer=sum(w*reject(p+q,t) for p,w in prefix.items() for q in product(range(1,N+1),repeat=k))
        return Fraction(sum(t),N)-Fraction(numer,den*N**k)
    count=0
    for t in product(range(1,N+1),repeat=4):
        if sum(t)>N:continue
        def recurse(t):
            if len(t)==2:return D(t)
            out=(1-Fraction(sum(t),N))*recurse(t[:-1])
            for i,w in enumerate(t[:-1]):
                out+=Fraction(w,N)*recurse(t[:i]+(w+t[-1],)+t[i+1:-1])
            return out
        assert recurse(t)==D(t)
        count+=1
    print('two insertions on arbitrary discrete prefix, grid',N,':',count)
if __name__=='__main__':
    exact()
    mixed()
    independence(9)
