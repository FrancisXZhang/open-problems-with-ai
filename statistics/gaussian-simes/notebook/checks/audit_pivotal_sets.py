"""Finite checks for the witnesses and summations in Notes 283 and 284."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb


def witnesses():
    counts = [0]*5
    for t in ((1,2,8), (1,2,4,8), (1,1,1,1), (1,1,4,8,16)):
        k=len(t)
        full=(1<<k)-1
        mass=[sum(t[i] for i in range(k) if s>>i&1) for s in range(full+1)]
        mx=[max((t[i] for i in range(k) if s>>i&1),default=0) for s in range(full+1)]
        # Twice the p-values, including ties and a point above all tests.
        vals=sorted({2,3,5,8,13,2*max(t),2*sum(t),2*sum(t)+1})
        for p in product(vals,repeat=k):
            counts[0]+=1
            hi=[0]*(full+1)
            ok=[False]*(full+1)
            for s in range(1,full+1):
                bit=s&-s
                hi[s]=max(hi[s-bit],p[bit.bit_length()-1])
                ok[s]=hi[s]<=2*mass[s]
            win=ok.copy()
            for i in range(k):
                bit=1<<i
                for s in range(full+1):
                    if s&bit and win[s^bit]:
                        win[s]=True
            B=sum((-1)**(k-s.bit_count()) for s,b in enumerate(win) if b)
            if not B:
                continue
            counts[1]+=1
            lists=[]
            for i,v in enumerate(t):
                bit=1<<i
                options=[bit] if p[i]<=2*v else [
                    s for s in range(1,full+1) if s&bit and ok[s] and not win[s^bit]]
                assert options
                for s in options:
                    counts[2]+=1
                    assert p[i]<=2*k*mx[s]
                    if s!=bit:
                        pivot=[j for j in range(k) if j!=i and s>>j&1
                               and 2*(mass[s]-v)<p[j]<=2*mass[s]]
                        assert pivot
                        if mx[s]>v:
                            assert mass[s]-v>=mx[s]
                lists.append(options)
            for choice in product(*lists):
                counts[3]+=1
                # All t_i are powers of two. Exponents are expressed
                # relative to a common scale, so x_i-y_i is exact.
                x=[v.bit_length() for v in t]
                loss=[mx[s].bit_length()-x[i] for i,s in enumerate(choice)]
                d=max(loss)
                assert min(loss)>=0
                for i,j in combinations(range(k),2):
                    assert loss[i]+loss[j]<=d+max(x)-max(x[i],x[j])
                if d:
                    counts[4]+=1
                    i=loss.index(d)
                    assert p[i]>2*t[i]
                    assert mx[choice[i]]>=2*t[i]
    print("samples, nonzero coefficients, witnesses, choices, positive losses",*counts)


def simple_condition():
    # Sum over one isolated heaviest root, then arbitrary further roots.
    count=0
    for m in range(3,8):
        for weights in product((1,3,11),repeat=m):
            total=sum(weights)
            ratio=F(max(weights),min(weights))
            assert m*max(weights)<=total*ratio
            for v in set(weights):
                assert sum(x*x for x in weights)<=total*ratio*v
                count+=1
    print("root and weight bounds",count)
    cases=0
    for s in range(2,12):
        for m in range(s,401):
            assert comb(m,s)*s**s>=m**s
            cases+=1
    print("factorial comparisons",cases)


def example():
    # Absolute Gram is exactly singular. The common geometric tilt
    # has two different coefficient representations, one for each side.
    r,s=F(4,5),F(3,5)
    a=((1,0),(r,s),(r,-s))
    dot=lambda x,y:sum(i*j for i,j in zip(x,y))
    R=tuple(tuple(dot(x,y) for y in a) for x in a)
    assert R[1][2]==F(7,25) and all(R[i][i]==1 for i in range(3))
    # Divide the tilt by sqrt(2), so its squared length is 25/16.
    edge=(F(0),F(25,32),F(25,32))
    center=(F(5,4),F(0),F(0))
    for v in (edge,center):
        assert tuple(dot(row,v) for row in R)==(F(5,4),1,1)
        assert sum(w*dot(row,v) for row,w in zip(R,v))==F(25,16)
    print("singular Gram off-diagonals",R[0][1],R[0][2],R[1][2])
    print("distinct optimizing representations",2)


if __name__=="__main__":
    witnesses()
    simple_condition()
    example()
