"""Four tests, a double leaf and one other independent leaf with a common neighbor."""
from check_star_bernstein import (need,column,unit,V,Counter,Rat)
from check_star_merge import terms


def triple(l,r):
    q=Rat(1,20)
    n=8
    cols=[column(l,r,j,n)[0] for j in (4,3,2,1)]
    v=list(zip(*cols))
    w=Rat(1)
    total=Rat(0)
    for h in range(1,n+1):
        w=w*(2*h-1)/(2*h)
        least=100*V**3
        for i in range(h+1):
            val=0
            for (x,y,z),sgn in terms:
                val+=min(sgn*a*b*c for a in v[i][x] for b in v[h-i][y] for c in v[h][z])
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
    duplicate()
