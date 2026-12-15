"""Conditional merging and the high-level bound for four planar tests."""
from flint import arb as A, ctx
from functools import lru_cache
ctx.prec=136
unit=10**6
bands=((50000,100000,200000),(100000,250000,220000),(250000,500000,260000),
       (500000,980000,280000),(980000,1000000,260000))


def need(test):
    if not test:
        raise ArithmeticError('verification failed')


@lru_cache(None)
def z2(i,k):
    return 2*(A(i*k)/(unit*4)).erfcinv()**2


@lru_cache(None)
def sec2(t):
    x=A(t)/unit
    if x>A.pi()/2:
        return None
    need(x<A.pi()/2)
    return 1/x.cos()**2


def merge(a,b,v):
    K=v+a+b
    distances=[(p,q,0,1570800,B) for p,q,B in bands]
    counts=[0,0,0]
    while distances:
        p,q,l,r,B=distances.pop()
        u=sec2(l)
        need(u is not None)
        # The difference of squared thresholds decreases with the level.
        gap=z2(q,v+a)-z2(q,K)
        need(gap>0)
        left=(a+b)*(-gap*u/2).exp()-a
        if left<0:
            counts[0]+=1
            continue
        if v and sec2(r) is not None:
            diff=z2(p,v)-z2(p,K)
            if left<b*(-diff*sec2(r)/2).exp():
                counts[1]+=1
                continue
        if sec2(r+B) is not None:
            diff=sec2(r+B)-sec2(r)
            if left<b*(-z2(p,K)*diff/2).exp():
                counts[2]+=1
                continue
        if q-p > r-l:
            j=(p+q)//2
            need(p<j<q)
            distances.extend(((p,j,l,r,B),(j,q,l,r,B)))
        else:
            j=(l+r)//2
            need(l<j<r and sec2(j) is not None)
            distances.extend(((p,q,l,j,B),(p,q,j,r,B)))
    return counts


def high():
    x=A(13)/1000
    need((x/A(2).sqrt()).erf()>A(1)/100)
    for n,angles in ((3,[200,450,700,900,1048]),(4,[200,450,700,786])):
        need(A(angles[-1])/1000 > A.pi()/n)
        vals=[]
        for l,r in zip(angles,angles[1:]):
            need(A(r)/1000<A.pi()/2)
            y=(A(r)/1000).sin()
            gains=[]
            for k in (1,2):
                z=z2(unit,4-k).sqrt()
                t=z2(unit,3-k).sqrt()
                g=t.min((z-x)/y)
                gains.append((g/A(2).sqrt()).erf()-A(k)/4)
            h=2*gains[0].min(gains[1])*(A(l)/1000).sin()/(n*(n-1)//2)
            need(h>A(13)/1000)
            vals.append(int((h*10**6).lower().floor().unique_fmpz()))
        print("High levels, directions",n,"lower bounds per million",*vals)


if __name__=="__main__":
    need(bands[0][0]==unit//20 and bands[-1][1]==unit)
    need(all(l<r and B>=200000 for l,r,B in bands))
    need(all(a[1]==b[0] for a,b in zip(bands,bands[1:])))
    need(A(1570800)/unit>A.pi()/2)
    print("Merge. Included, excluded, other, keep one choice, drop, enlarge")
    for a,b in ((1,1),(1,2),(2,1)):
        for v in range(5-a-b):
            print(a,b,v,*merge(a,b,v))
    high()
    print("PASS")
