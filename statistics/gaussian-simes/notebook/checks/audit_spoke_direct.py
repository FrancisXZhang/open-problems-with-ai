"""Second check of the scalar star inequality. Direct minima with rational interval bounds."""
from fractions import Fraction as Q
from math import isqrt, floor

U=Q(19,10)
G=U-1
D=Q(1,200000)
F=10**9
N=6000

def d_under(x,r):
    a=Q(isqrt(floor(x*F*F))+1,F)
    b=Q(isqrt(floor(U*F*F)),F)
    return x-max(0,a-r*b)**2/(1-r*r)

def rows(v):
    for i in range(91*N//100):
        r,R=Q(i,N),Q(i+1,N)
        u=max(Q(4,5),1-R*v)
        h=2*u-u*u-2*R*u*v-1
        zmin=max(0,d_under(1+r*r,r)-R*R)
        a=d_under(1,r)
        b=d_under(U,r)
        c=U*r*r/(1+r*r)
        # Multiply real inequalities by N*F. Round every lower bound down.
        yield tuple(floor(y*N*F) for y in (zmin,h,h+a,h+min(c,G/3),h+min(a+G/3,b)))

def check(v,orders):
    boxes=list(rows(v))
    best={k:100*N*F for k in orders}
    for j in range(1,9*N//10+1):
        z=j*F
        m=n=100*N*F
        for p,a,b,c,d in boxes:
            if p>z: continue
            x=a if a+z>=b else b-z
            y=c if c+z>=d else d-z
            if x<m: m=x
            if y<n: n=y
        for k in orders:
            h=max(0,floor((2*v-v*v)*N*F)+m+(k-1)*n)
            val=(j-1)*F+h+floor(((k-2)*(1-G)-G-(k*(k-1)+2*k+4*(k-1))*D)*N*F)
            best[k]=min(best[k],val)
    for k,value in best.items():
        assert value>=N*F//250
        print('order',k,'v',v,'floor in millionths',value*10**6//(N*F),flush=True)

if __name__=='__main__':
    print('direct check, z intervals',9*N//10,'r intervals',91*N//100)
    check(Q(14,25),[3])
    check(Q(12,25),[4])
    check(Q(19,50),range(5,12))
