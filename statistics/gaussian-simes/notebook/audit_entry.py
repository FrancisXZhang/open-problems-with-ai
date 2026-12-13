"""Exact checks of finite set decompositions in notes 52 and 53. Standard library only."""
from fractions import Fraction as Q
from itertools import product

def reject(p,t):
    return any(x<=sum(a for z,a in zip(p,t) if z<=x) for x in p)

def entry(N=10):
    total=cases=0
    for t,x,y in product(range(1,N),repeat=3):
        a=t+x+y
        if a>=N: continue
        for p,q,r in product(range(1,N+1),repeat=3):
            total+=1
            full=reject((p,q,r),(t,x,y))
            old=reject((p,q),(t,x))
            if full and not old and r>y:
                cases+=1
                if max(p,q)<=a:
                    assert t+x<max(p,q)<=a and p>t and q>x and r<=a
                else:
                    assert (q>a and t<p<=t+y and r<=t+y) or (p>a and x<q<=x+y and r<=x+y)
            if not y<=x<=t:continue
            merged=reject((p,q),(t,x+y))
            if full and not merged:
                assert (q>x+y and r<=y) or (t<p<=t+y and q>t+x+y and r<=t+y)
            if p>t+x+y and x<q<=x+y and r>x+y:
                assert merged and not full
    print('3-item configurations',total,'new rejection without new singleton',cases)

def allocation(N=8):
    # The two original p values of the small items may change arbitrarily
    # in the coupling, provided they are flagged when leaving a band.
    total=charged=0
    for x in range(1,N):
        for y in range(1,x+1):
            for t in range(x,N-x-y):
                a=t+x+y
                for d in range(1,y+1):
                    for q,r,Q1,R1 in product(range(1,N+1),repeat=4):
                        total+=1
                        lower=not reject((q,r),(x,y)) and reject((t+d,q,r),(t,x,y))
                        upper=not reject((Q1,R1),(x,y)) and reject((t+x+d,Q1,R1),(t,x,y))
                        if upper:assert max(Q1,R1)<=a
                        B2=x<q<=t+x
                        B3=y<r<=t+y
                        # If the upper event holds, the conditional argument in 53
                        # bounds jumps out of the two lower bands. The indicator
                        # here checks only the allocation of that exceptional term.
                        lost=upper and not (B2 and B3)
                        if lower and upper and not lost:
                            charged+=1
                            assert B2 and B3
                        assert int(lower)+int(upper)<=int(B2)+int(B3)+int(lost)+int(t+x<q<=a)
    print('coupled band configurations',total,'both contributions charged',charged)
def limit():
    tested=0
    for i in range(1,33):
        v=Q(i,32)
        for j in range(1,257):
            k=Q(j,64)
            L=max(1,v/k,(1+v)/max(1,k))
            gap=1+v/k-L
            assert gap>=0 and (gap==0)==(k==1)
            if k<1:assert gap==min(Q(1),v*(1/k-1))
            if k>=1:assert gap==min(v/k,1-1/k)
            tested+=1
    print('rational length identities',tested)
if __name__=='__main__':
    entry()
    allocation()
    limit()
