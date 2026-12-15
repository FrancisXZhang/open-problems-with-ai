"""Audit of the (2,1,1) triple with maximum absolute correlation at most 0.6.
Put this file alongside check_four_surface.py. Use python-flint 0.9.0.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import isqrt
from flint import arb as A, ctx
from check_four_surface import a,b,levels,lam

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec=128
one=A(1)
rt=A(2).sqrt()


def tail(x):
    return (x/rt).erfc()/2


def constants():
    h=one/10
    den=(1-h)**2*(1-2*h*h/(1-h))
    U=A(1162)/2000*h*(-a*a*h/(1-h)).exp()/den/(1-h*h).sqrt()
    gap=a-2*h*(a+A(305)/1000)-h/(1-h)*A(88)/100
    C=1-tail(gap)-tail(a)
    assert a*a*h<(1-h)**2
    for x,y in [(1,1),(1,2),(2,1)]:
        k=x+y
        log=(A(k)/x).log()
        gain=x*k*C*(log-(A(k)/x-1)/8)
        loss=x*U*(k*log+4*(A(4)/x).log())
        assert gain>1 and loss<A(43)/100
    assert 1+2*A(2).log()/(a*a)<2
    assert 4*(2*A.pi()).sqrt()**(-1)*(-one/2).exp()*6/5<A(1162)/1000
    assert lam(a)/a<A(6)/5
    assert A(2).log()/lam(a)<A(305)/1000
    assert lam(a)>A(23)/10
    r=one/2
    B=r/(2*(1-r*r).sqrt())*(r*a*a/(1+r)).exp()*(1-(-2*r*a*a/(1-r*r)).exp())
    assert a*r/(1+r)>1/a
    assert (a*a+2*A(8).log()).sqrt()-a < A(88)/100
    assert B/(A(36)/100*a*a)*(-A(36)/100*(A(88)/100)**2/(2*A(64)/100)).exp()>one/2
    print("Small correlations and the extension up to 0.60 passed.")


def ball(q):
    return A(q.numerator)/q.denominator


def primitive(x,k,i):
    return ball(x)*k/i if x<=F(i,k) else 1+(ball(x)*k/i).log()


@lru_cache(None)
def pieces(k,i,fine):
    grid={F(0),F(1)}
    for j in range(1,14):
        for v in range(fine):
            grid.add(F(fine+v,fine*(2**j)))
    grid=sorted(grid)
    l=levels[k-2]
    out=[]
    for x,y in zip(grid,grid[1:]):
        w=primitive(y,k,i)-primitive(x,k,i)-ball(y-x)
        D=(l*l-2*ball(x).log()).sqrt()-l if x else None
        out.append((x>=F(1,8),D,w))
    return out


@lru_cache(None)
def side(i,j,n,x,y,fine):
    r,R,u=A(i)/n,A(i+1)/n,A(j)/n
    out=A(0)
    for k in (x+y,4):
        l=levels[k-2]
        if k==4:
            v,w=1-R,1+r
        else:
            v,w=1+r,1-R
        base=a+(A(4)/k).log()/(A(23)/10)
        coeff=R/(2*(1-R*R).sqrt()*a*a)*(-l*l*r/(1-r)).exp()
        gain=loss=A(0)
        for ok,D,F0 in pieces(k,x,fine):
            T=one
            if D is not None and 2*j <= (n+i if k<4 else n-i-1):
                g=a-u*(((2*base+D)/v)**2+(D/w)**2).sqrt()
                if g>0:
                    T=(tail(g)+tail(a)).min(one)
            loss+=T*F0
            if k<4 and ok:
                gain+=(1-T)*F0
        c=one if 2*(i+1)<=n else one/2
        out+=x*k*(c*r*r*gain-coeff*loss)
    return out


def edge(i,j,k,n,x,y,fine):
    u=isqrt(((j+1)**2+(k+1)**2-1)//2)+1
    return side(i,u,n,x,y,fine)+side(i,u,n,y,x,fine)


def cover(fine):
    # i is the edge joining the two light labels, j and k touch the double.
    todo=[(i,j,k,10) for i in range(6) for j in range(6)
          for k in range(j+1) if max(i,j)>0]
    volume=F(0)
    leaves=depth=0
    while todo:
        i,j,k,n=todo.pop()
        z=(edge(i,j,k,n,1,1,fine)+edge(j,i,k,n,1,2,fine)
           +edge(k,i,j,n,1,2,fine))
        if z>one/10000:
            volume+=F(1 if j==k else 2,n**3)
            leaves+=1
            depth=max(n,depth)
        elif n>=640:
            raise ArithmeticError((i,j,k,n,z))
        else:
            for di,dj,dk in product(range(2),repeat=3):
                if 2*j+dj>=2*k+dk:
                    todo.append((2*i+di,2*j+dj,2*k+dk,2*n))
    assert volume==F(6,10)**3-F(1,10)**3
    print("Dyadic subdivisions",fine,"leaves",leaves,"largest denominator",depth,
          "volume",volume,"lower bound 0.0001")


if __name__=="__main__":
    constants()
    cover(3)
    cover(5)
