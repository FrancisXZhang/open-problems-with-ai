"""Exact discrete tests of identities in 62 and constants in 61-62."""
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict

def accepted(p,t):
    # Sort and check each distinct last p, expanding the whole tie.
    return not any(v<=sum(a for u,a in zip(p,t) if u<=v) for v in p)

def maxset(p,t,h):
    good=set()
    for mask in range(1,1<<len(t)):
        S=[i for i in range(len(t)) if mask&(1<<i)]
        if max(p[i] for i in S)<=h+sum(t[i] for i in S):
            good.update(S)
    return h+sum(t[i] for i in good),tuple(sorted(good))

def checks(n,t,s,N):
    # Units of mass 1/N. The last entry is the center, t is the current leaf.
    assert sum(n)+t+s<N
    h=t+s
    tot=ncells=endpoints=0
    groups=defaultdict(list)
    sums=defaultdict(int)
    for p in product(range(1,N+1),repeat=len(n)):
        if not accepted(p,n): continue
        U,_=maxset(p,n,t)
        V,_=maxset(p,n,s)
        W,S=maxset(p,n,h)
        assert W>=U+s and W>=V+t
        groups[S].append((p,U,V,W))
        tot+=N-W
        for i,u in enumerate(p):
            for l in range(u,N+1):
                sums[i,l,0]+=U
                sums[i,l,1]+=N-U
        for x,y in product(range(1,N+1),repeat=2):
            ok=accepted((*p,x,y),(*n,t,s))
            assert ok==(int(x>U and y>W)+int(x>W and V<y<=W))
            ncells+=1
    count=N**len(n)
    assert tot==count*(N-sum(n)-h)
    for i in range(len(n)):
        for l in range(N+1):
            assert sums[i,l,0]*N<=2*t*l*count
            assert sums[i,l,1]*N<=l*(N-sum(n)-t)*count
            endpoints+=2
    for S,rows in groups.items():
        w=h+sum(n[j] for j in S)
        assert all(row[3]==w for row in rows)
        for slot in (0,1):
            weighted=[(p,(U,W-V)[slot]) for p,U,V,W in rows]
            m=sum(v for _,v in weighted)
            assert m*h==len(rows)*t*w
            for i in S:
                for u in range(w+1):
                    m1=sum(v for p,v in weighted if p[i]<=u)
                    assert m1*w<=(2-slot)*u*m
                    endpoints+=1
    return ncells,len(groups),endpoints

def arithmetic():
    # exp(1/4)<=4/3, e<3, e^26>2^26. Use rational lower/upper bounds.
    v=Q(9999,10000)
    assert 1-Q(49,100)/v**2>=Q(1,2)
    assert Q(4,3)/v<2 and 4/v**2<5
    assert 58*Q(1,100)+53*Q(1,10)-4>0
    assert Q(10000,384)>26
    assert Q(2*(10000+6),2**26)*(1+Q(1,192))**2<Q(1,64)
    assert Q(79,100)*(Q(7,10)-Q(343,6000))>Q(1,2)
    # (62) crude Mills comparison and Gaussian kernel constants.
    assert Q(1,2)/(Q(63,64))<Q(2,3) # log 2 >=2/3
    assert Q(1,16)/(2*Q(63,64))<Q(2,3)
    assert 1+4*(16+5)<100
    assert 8*2*100*4==6400
    assert Q(1,12800)>Q(1,2**14)
    assert 64*3+80*3<512
    assert Q(1,16384)-Q(512,4096**2)==Q(1,32768)
    assert 4096*40**5==419430400000

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions are needed.")
    cases=[((),2,1,5),((1,),1,1,5),((2,1),1,2,8),((1,1,1),2,1,9),
           ((1,2,1),1,2,8),((1,1,1,1),1,1,8),((2,1,1,2),1,1,9)]
    counts=list(map(sum,zip(*(checks(*args) for args in cases))))
    print("pair acceptance cells, selected-set groups, CDF inequalities",*counts)
    arithmetic()
    print("61 and 62 partial rational checks passed")
    print("No analytic Gaussian inequality is proved by this test.")
