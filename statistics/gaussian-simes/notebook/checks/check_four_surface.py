"""One-dimensional bounds from Gaussian perimeters.
Run with Python 3.10+ and python-flint 0.9.0, assertions enabled.
"""
from functools import lru_cache

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 120
one = A(1)
a, b = A(195)/100, A(223)/100
levels = (b,A(206)/100,a)
gap = A(305)/1000
r0, c = A(13)/40, A(34)/100


def lam(x):
    return (2/A.pi()).sqrt()*(-x*x/2).exp()/(x/A(2).sqrt()).erfc()


def constants():
    for k,l in enumerate(levels,2):
        assert (l/A(2).sqrt()).erfc() > A(k)/80
    assert A(2).log()/lam(a) < gap
    assert c < r0/(1-r0*r0).sqrt()
    assert ((b*b-2*(A(3)/5).log()).sqrt()-b) < A(23)/100
    assert A(23)/100+gap < A(54)/100
    assert A(23)/100/lam(b) < A(1)/10
    assert c/30/(1+one/10) > one/100
    assert a*a*A(85)/100*A(185)/100 > 5
    assert sum(k*(A(k).log()+(k-2)*(A(7)/6).log()) for k in range(2,5))/2 < 7
    assert A(54)**2/20000 < A(15)/100
    assert (A(435)/100/(1-(A(85)/100)**2)).exp() > 700
    print("Normal thresholds and analytic interval from 0.85 to 1 passed.")


@lru_cache(None)
def points(n):
    result = []
    for i in range(n):
        x,y = A(i)/n,A(i+1)/n
        L = -y.log()
        low = tuple(l*((lam(l)**2+2*L).sqrt()-lam(l)) for l in levels)
        d = (b*b-2*x.log()).sqrt()-b if i else None
        cost = []
        for k in range(2,5):
            w = (1/x-k/2).min(A(k)/12).max(0) if i else A(k)/12
            v = (1/x).min(k)-1 if i else A(k-1)
            cost.append((v,(k-2)*w))
        result.append((d,low,(1/y-1).min(one/6),cost))
    return result


def lower(r,R,n,speed):
    gain = A(0)
    loss = A(0)
    var = 1-R*R
    rate = R/var.sqrt()
    for d,low,weight,cost in points(n):
        if d is not None:
            H = r*(b*b+low[0])/(1+r)-(R*d)**2/(2*var)
            J = b*b/2-(R*d+gap-(1-R)*b).max(0)**2/(2*var)
            gain += speed*weight*H.min(J).exp()/(1+d/lam(b))
        for k,(l,m,(u,v)) in enumerate(zip(levels,low,cost),2):
            loss += (k*(rate*u+speed*v)/2)*(-(l*l+m)*r/(1-r)).exp()
    return (gain-loss)/n


def verify(n):
    todo = [(r0,A(85)/100,0)]
    depth = leaves = 0
    while todo:
        u,v,k = todo.pop()
        if lower(u,v,n,c) > A(3)/1000:
            leaves += 1
            depth = max(depth,k)
        elif k>=12:
            raise ArithmeticError((n,u,v,lower(u,v,n,c)))
        else:
            w=(u+v)/2
            todo.extend([(u,w,k+1),(w,v,k+1)])
    print("Grid",n,"leaves",leaves,"depth",depth,"lower bound 0.003")


if __name__ == "__main__":
    constants()
    verify(256)
    verify(321)
