"""Finite sanity checks of the projection and tangent inequalities, with integer weights."""
from itertools import product,combinations
from math import prod

def support(h):
    cube=list(product((0,1),repeat=h))
    pairs=list(combinations(range(h),2))
    masks=[[(1<<(2*x[i]+x[j])) for i,j in pairs] for x in cube]
    for u in range(1,1<<len(cube)):
        projections=[0]*len(pairs)
        for i,row in enumerate(masks):
            if u>>i&1:
                for j,a in enumerate(row):projections[j]|=a
        assert u.bit_count()**(h-1)<=prod(x.bit_count() for x in projections)
    print(h,'slots nonempty binary families',(1<<len(cube))-1)

def tangent(h):
    n=0
    from itertools import combinations_with_replacement as tuples
    for v in tuples((0,3,65,100,145,185,200),h):
        # s in thousandths. Only pairs of designated slots need pay delta.
        gain=sum(3*x*y*3-10 for x,y in combinations(v,2) if x*y>0)
        for b in (80,100,110,120):
            # Multiply by 6*10^6*(h-1).
            lower=9*(sum(2*h*b*x-x*x for x in v)-h*h*b*b)-10*h*(h-1)
            assert 2*gain>=lower
            n+=1
    print(h,'slots tangent cases',n)

if __name__=='__main__':
    for h in range(2,5):support(h)
    for h in range(2,6):tangent(h)
