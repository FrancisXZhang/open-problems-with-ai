"""Exact rational check of the two mass regions in note 89. No external packages."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter

@lru_cache(None)
def root(x):
    # Bracket x^(1/5) exactly using dyadic rationals, including x=0 and 1.
    scale=2**32
    left,right=0,scale
    while right-left>1:
        k=(left+right)//2
        if k**5*x.denominator<=x.numerator*scale**5:
            left=k
        else:
            right=k
    lo,hi=Q(left,scale),Q(right,scale)
    assert lo**5<=x<=hi**5
    return lo,hi

def S(z,y):
    return sum(z**k*y**(4-k) for k in range(5))

def lower(y,Y,z,Z):
    # H(a,b) = b^2 / S(1,a/b) / [1-a + (1-a+b)b^5/S(b,1)]
    # for y<=a<=Y, z<=b<=Z and a<=b. The last ratio b^5/S(b,1)
    # increases because its reciprocal is a sum of negative powers.
    return z**2/S(1,min(1,Y/z))/(1-y+(1-y+Z)*Z**5/S(Z,1))

def certify(lo,hi,left,right,depth,counts):
    # w in [lo,hi], v in [left,right], v <= (1-w)/2.
    if 2*left+lo>1:
        counts["outside"]+=1
        return
    y,Y=root(lo)[0],root(hi)[1]
    z,Z=root(lo+left)[0],root(min(1,hi+right))[1]
    a,A=root(1-right)[0],root(1-left)[1]
    if 9*lower(y,Y,z,Z)*lower(y,Y,a,A)>1:
        counts["passed"]+=1
        counts["max_depth"]=max(counts["max_depth"],depth)
        return
    if depth>=28:
        raise ArithmeticError((lo,hi,left,right))
    if hi-lo>=right-left:
        mid=(hi+lo)/2
        certify(lo,mid,left,right,depth+1,counts)
        certify(mid,hi,left,right,depth+1,counts)
    else:
        mid=(left+right)/2
        certify(lo,hi,left,mid,depth+1,counts)
        certify(lo,hi,mid,right,depth+1,counts)

if __name__=="__main__":
    for box in [(Q(1,10),Q(1),Q(0),Q(1,2)),(Q(0),Q(1,10),Q(1,10),Q(1,2))]:
        counts=Counter()
        certify(*box,0,counts)
        print("9 H1 H2 > 1 on",tuple(map(str,box)),dict(counts))
