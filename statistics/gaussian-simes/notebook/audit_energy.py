"""Exact unit checks of selected steps in 71/72, not of the full proof."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from functools import lru_cache
from collections import Counter

@lru_cache(None)
def rule(w):
    return [(s,sum(w[i] for i in s))
            for n in range(1,len(w)+1) for s in combinations(range(len(w)),n)]

def mass(w,p,h=0):
    return max([h]+[h+v for s,v in rule(w) if all(p[i]<=h+v for i in s)])

def share(w,p):
    v=mass(w,p)
    return Q(w[0],v) if v and p[0]<=v else Q(0)

def pair():
    # Uniform marginals on the integer grid. Compare pointwise in the outside data.
    N=9
    configs=terms=0
    for w in [(2,1,1,1),(1,2,1,2),(2,2,1,2),(1,1,1,1)]:
        for out in product(range(1,N+1),repeat=2):
            U=mass(w[2:],out,w[0])
            W=mass(w[2:],out,w[0]+w[1])
            assert W>=U+w[1]
            for perm in (lambda i:i,lambda i:N+1-i,lambda i:(4*i+1)%N+1):
                values=[(x,perm(x)) for x in range(1,N+1)]
                assert sorted(y for _,y in values)==list(range(1,N+1))
                def J(a,b):
                    return Q(sum(x<=a and y<=b for x,y in values),N)
                loss=Q(w[0],N)-sum(share(w,(x,y,*out)) for x,y in values)/N
                assert loss==w[0]*(J(U,W)/U-J(W,W)/W)
                terms+=N
                configs+=1
    print("71. Ordered share identity", configs, "joint laws with fixed outside data,", terms,"states")

def boundary():
    # On [-4,4]^3 use p(x)=4-|x| in units 1/4. A free coordinate 0,1,2
    # has integer breakpoints. Test a fourth derivative against the step function.
    # Integrate directly over cells, then via absolute thresholds and 8 signs.
    cells=list(range(-4,4))
    def f(x,k,r):
        # derivatives of (16-x^2)^2 x^k. The first derivative also vanishes at endpoints.
        assert r in (0,1)
        return sum(a*(n if r else 1)*x**(n-r)
                   for n,a in [(k,256),(k+2,-32),(k+4,1)] if n>=r)
    sym=0
    w=(1,1,1)
    counts=0
    nz=0
    for outside in (None,1,3,4):
        weights=w if outside is None else w+(1,)
        def cellval(c):
            p=tuple(8-abs(2*x+1) for x in c)
            if outside is not None: p=p+(2*outside,)
            return share(tuple(2*y for y in weights),p)
        data={c:cellval(c) for c in product(cells,repeat=3)}
        jumps={}
        for b in product(range(-3,4),repeat=3):
            jumps[b]=sum((-1)**sum(e)*data[tuple(x-y for x,y in zip(b,e))]
                         for e in product((0,1),repeat=3))
        for b,j in jumps.items():
            for i in range(3):
                other=tuple(-x if k==i else x for k,x in enumerate(b))
                assert jumps[other]==-j
                sym+=1
        for h in (0,1):
            for ks in product(range(3),repeat=3):
                direct=sum(v*prod(f(c[i]+1,ks[i],int(i==h))-f(c[i],ks[i],int(i==h))
                                      for i in range(3)) for c,v in data.items())
                signed=-sum(j*prod(f(b[i],ks[i],int(i==h)) for i in range(3))
                            for b,j in jumps.items())
                assert direct==signed
                counts+=1
                nz+=int(direct!=0)
    assert nz>0
    print("72. Triple jump sign flips",sym,"fourth derivatives",counts,"nonzero",nz)

def patterns():
    # For integer moments to order 12, verify the necessary edge count for Taylor terms.
    tests=0
    for p in range(1,7):
        for l in range(1,2*p+1):
            for cuts in combinations(range(1,2*p),l-1):
                e=[b-a for a,b in zip((0,*cuts),(*cuts,2*p))]
                s=e.count(1)
                assert s>=2*l-2*p
                if l>p:
                    assert 2*l-2*p<=s and (l-p)*2*p==p*(2*l-2*p)
                tests+=1
    # Count completions and compare summation bounds on all ternary graphs with 4 vertices.
    trials=0
    for edges in product((0,1,3),repeat=6):
        a=[[0]*4 for _ in range(4)]
        for (i,j),x in zip(combinations(range(4),2),edges): a[i][j]=a[j][i]=x
        M=max(map(sum,a))
        D=max(sum(x>1 for x in row) for row in a)
        s=sum(x*x for x in edges)
        main=triple=0
        strong=Counter()
        mixed=Counter()
        for i,j,k in product(range(4),repeat=3):
            if len({i,j,k})<3: continue
            x,y,z=a[i][j],a[i][k],a[j][k]
            main+=x*(y+z)
            triple+=x*(y+z)*(x+y+z)
            if max(y,z)<=1: continue
            key=min(tuple(sorted(pair)) for pair in ((i,j),(i,k),(j,k))
                    if a[pair[0]][pair[1]]==max(x,y,z))
            if sum(e>1 for e in (x,y,z))>=2: strong[key]+=1
            else: mixed[key]+=x
        assert main<=4*4*s and triple<=12*M*s
        assert all(v<=12*D for v in strong.values())
        assert all(v<=4*M for v in mixed.values())
        trials+=1
    print("71--72. Moment patterns",tests,"weighted graphs",trials)

def power_checks():
    # omega >= 500 gamma and (1-rho)/6 = 1000 gamma / 6.
    # Every margin below is affine in gamma; division by gamma handles the zero endpoint.
    g=Q(1,1000)
    u=5*g
    margins=[1000*g/6-5*u-5*g,1-5*u-2*g-(1+g)/2,1-6*u-(1+g)/2-g,
             1-8*u-(1+g)/2,500*g-11*u-3*g]
    assert all(x>0 for x in margins)
    assert min(margins)/g>130
    print("72. Lower bounds for five exponent margins divided by gamma",*(x/g for x in margins))

if __name__=="__main__":
    pair()
    boundary()
    patterns()
    power_checks()
