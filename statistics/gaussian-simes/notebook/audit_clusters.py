"""Finite event checks for notes 73--76, all integer comparisons or fractions."""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import lcm


@lru_cache(None)
def rules(w):
    return [(c,sum(w[i] for i in c))
            for k in range(1,len(w)+1) for c in combinations(range(len(w)),k)]


def win(w,p,h=0):
    return max([h]+[h+d for c,d in rules(w) if all(p[i]<=h+d for i in c)])


def signed():
    checks=pos=restricted=0
    for w in [(1,1,1,1,1),(2,1,1,2,1),(1,2,2,1,1)]:
        T=sum(w[:3])
        N=sum(w)+1
        scale=lcm(*range(1,N))
        for pv in product(range(1,N+1),repeat=5):
            W=win(w[3:],pv[3:],T)
            m=win(w,pv)
            assert m<=W
            if W==T:
                assert m==win(w[:3],pv[:3])
                restricted+=1
            for neg in [(1,),(2,),(1,2)]:
                pv0=tuple(N if j in neg else x for j,x in enumerate(pv))
                r=win(w,pv0)
                assert r<=m
                old=scale//m if pv[0]<=m else 0
                new=scale//r if pv[0]<=r else 0
                if old>new:
                    assert pv[0]<=m and any(pv[k]<=m for k in neg)
                    assert pv[0]<=W and min(pv[k] for k in neg)<=W
                    pos+=1
                checks+=1
    assert pos and restricted
    print("74. Signed comparisons",checks,"positive excess witnesses",pos,"outside cannot join",restricted)


def affine():
    # Uniform discrete p of the focal variable. Remaining inside p monotone in this p.
    N=5
    maps=list(combinations_with_replacement(range(1,N+1),N))
    tot=equal=strict=0
    for w in [(1,1,1,1),(2,1,1,1),(1,2,1,1)]:
        scale=lcm(*range(1,N+1))
        for x,y in product(maps,repeat=2):
            for outside in (1,3,N):
                accum=0
                prev=N+1
                for k in range(1,N+1):
                    p=(k,x[k-1],y[k-1],outside)
                    r=win(w,p)
                    assert r<=prev
                    prev=r
                    if k<=r:
                        accum+=scale//r
                assert accum<=scale
                tot+=1
                equal+=int(accum==scale)
                strict+=int(accum<scale)
    print("74. Monotone conditional paths",tot,"equal",equal,"strict",strict)


def pairing():
    H=9
    checks=success=0
    for blocks in ((2,2,2),(3,2,1)):
        n=sum(blocks)
        w=(1,)*n
        for p in product(range(1,H+1),repeat=n):
            starts=[sum(blocks[:i]) for i in range(len(blocks))]
            ps=[p[a:a+b] for a,b in zip(starts,blocks)]
            if max(max(x)-min(x) for x in ps)>1: continue
            m=win(w,p)
            c=win(blocks,tuple(max(x) for x in ps))
            assert m==c
            checks+=1
            success+=int(m>0)
    print("76. Whole-group rule",checks,"accepted null",checks-success,"rejected null",success)


def reflection():
    # Coefficients (p,q) represent p I + q 11^T on each n by n block.
    ntests=0
    for n in list(range(5,101))+[10**6,10**18]:
        def mul(a,b):
            x,y=a
            u,v=b
            return x*u,x*v+y*u+n*y*v
        t=Q(1,n)
        A=(1-t,t)
        O=(1,-2*t)
        assert mul(O,O)==(1,0)
        B=mul(A,O)
        assert mul(B,O)==A
        r=1-4*t+2*t*t
        assert sum(B)==r and B[1]==-3*t+2*t*t
        energy=(n-1)*t*t+r*r+(n-1)*B[1]**2
        assert energy==1+2*(n-1)*t*t
        P=mul(A,(1,-t))
        assert sum(P)==(1-t)**2 and P[1]/sum(P)==-Q(1,n-1)
        ntests+=1
    print("75. Covariance and projection identities",ntests,"sizes")


if __name__=="__main__":
    signed()
    affine()
    pairing()
    reflection()
