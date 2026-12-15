"""Merge a near-duplicate and check both models with the double mass."""
from check_star_bernstein import (A,ctx,need,column,unit,V,product,Counter,Rat)
from functools import lru_cache
ctx.prec=128
B=123000
end=1430000


@lru_cache(None)
def cuts(alpha):
    return tuple(A(2).sqrt()*(1-A(i*alpha)/(4*unit)).erfinv() for i in (1,2,3,4))


@lru_cache(None)
def radial(alpha,angle):
    if angle>=1570797:
        return (A(0),)*5
    c=(A(angle)/unit).cos()
    def tail(z):
        t=(z/c)**2/2
        return (1+t)*(-t).exp()
    return (A(0),)+tuple(tail(z) for z in cuts(alpha))


def merge():
    need(2*A(1570797)/unit>A.pi())
    need((A(B)/unit).cos()**2<A(985)/1000)
    need((A(end)/unit).cos()<A(15)/100)
    need(A(2)*3*(-A(2)).exp()<1)
    for a,b in zip(cuts(unit),cuts(unit)[1:]):
        need(a*a-b*b>A(1)/10)
    need(cuts(50000)[0]<A(5)/2)
    byrank=[]
    for i in range(1,4):
        stack=[(50000,999900,0,end,0)]
        done=Counter()
        while stack:
            a,b,l,r,t=stack.pop()
            low=radial(a,r)
            high=2*radial(b,l)[i]
            if high <low[i+1]+low[i-1] or high<low[i+1]+radial(a,r+B)[i+1]:
                done[t]+=1
                continue
            need(b-a>1 or r-l>1,a,b,l,r)
            if b-a>=r-l:
                k=(a+b)//2
                stack.extend(((a,k,l,r,t+1),(k,b,l,r,t+1)))
            else:
                k=(l+r)//2
                stack.extend(((a,b,l,k,t+1),(a,b,k,r,t+1)))
        byrank.append((sum(done.values()),max(done)))
    print("angular boxes and maximum depth for each rank",byrank,flush=True)


def gamma(s):
    d=0
    for m in product((0,1),repeat=3):
        i,j,k=tuple(x+y for x,y in zip(s,m))
        if all(x<=p for p,x in enumerate(sorted((i,i,j,k)))):
            d+=(-1)**sum(m)
    return d


terms=[(s,gamma(s)) for s in product(range(4),repeat=3) if gamma(s)]


def triple(l,r):
    q=Rat(3,200)
    n=8
    cols=[column(l,r,j,n)[0] for j in (4,3,2,1)]
    v=list(zip(*cols))
    w=Rat(1)
    total=Rat(0)
    for h in range(1,n+1):
        w=w*(2*h-1)/(2*h)
        least=100*V**3
        for i in range(h//2+1):
            val=0
            for (x,y,z),sgn in terms:
                val+=min(sgn*a*b*c for a in v[h][x] for b in v[i][y] for c in v[h-i][z])
            least=min(least,val)
        bound=w*least/V**3
        total+=bound if h==1 else min(0,bound)*q**(h-1)
    return total-sum(abs(t) for _,t in terms)*q**n/(1-q)


def duplicate():
    stack=[(50000,999900,0)]
    result=Counter()
    minimum=1
    while stack:
        a,b,h=stack.pop()
        w=triple(a,b)
        if w>0:
            result[h]+=1
            minimum=min(minimum,w)
        else:
            need(b-a>1,a,b)
            m=(a+b)//2
            stack.extend(((a,m,h+1),(m,b,h+1)))
    print('double mass terms',len(terms),'intervals',sum(result.values()),'maximum depth',max(result))
    print('lower bound after division by squared projection in trillionths',minimum*10**12//1)


if __name__=='__main__':
    merge()
    duplicate()
