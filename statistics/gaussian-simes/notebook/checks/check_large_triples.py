"""Bounds for Gaussian triples with largest absolute correlation 1/2 to 199/200."""
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 144
one = A(1)
a = A(39)/20
half = one/2
two = A(2)
p0 = A(675)/1000
target = one/32
cap = A(262)/1000


def tail(t):
    return (t/two.sqrt()).erfc()/2


def energy(r):
    return (r/(2*(1-r*r).sqrt()*a*a)
            * (a*a*r/(1+r)).exp()*(1-(-2*a*a*r/(1-r*r)).exp()))


def boost(r):
    return (A(3)/2)**(5*r/(3*(1+r)))


def delta(p):
    return (a*a-2*p.log()).sqrt()-a


def psi(r,R,x):
    return ((a*r/(1+r)-1/a)*x-R*R*x*x/(2*(1-R*R))).min(A(0)).exp()


def losses():
    def cost(u):
        return A(264)/1000*u/(1+2*u).sqrt()*(-a*a*u).exp()
    v = a*a-1
    w = 2/(v+(v*v+8*a*a).sqrt())
    assert w < A(48)/52 and cost(w) < A(21)/1000
    assert cost(one) < A(35)/10000
    assert 2*(A(216)/100*(A(35)/10000+A(21)/1000)
              +A(371)/100*A(21)/1000) < cap
    r,k = A(98)/100,A(65)/100
    assert r*k-((1-r*r)*(1-k*k)).sqrt() > A(48)/100
    assert 2*(A(216)/100*(cost(A(98)/2)+cost(A(65)/35))
              +A(371)/100*cost(A(48)/52)) < A(34)/1000
    assert delta(A(2)/3) < one/5
    assert boost(half) > A(5)/4
    assert a*a/3 > 1 and A(9)/50 < A(1)/3 < A(5)/9
    assert one/32 > A(0) and (a*a/18)/25/(A(20)**(A(9)/50)) > one/250
    assert 2*(one/4)**2/4 == target
    print("Loss bounds passed. Total below 0.262, or 0.034 in the last large-edge case.")


def first():
    # r from .5 to .65 with both orientations at the middle threshold.
    for i in range(50,65):
        r,R = A(i)/100,A(i+1)/100
        gap = a-R*(a+delta(one/12))
        assert gap > 0
        C = 1-tail(a)-tail(gap)
        gain = 2*p0*(2*two.log()-one/4)*C*energy(r)*boost(r)*psi(r,R,delta(one/8))
        assert gain > cap+target,(i,gain)
    print("Middle threshold, both orientations. 15 intervals passed.")


def intervals(lo,hi,n):
    for i in range(lo,hi):
        yield A(i)/n,A(i+1)/n


def check(r,R,m,grid,mode):
    # Each row uses the left endpoint for the upper bound on x-l.
    # Use the right endpoint for the lower bounds on W(p)/p.
    # Dropped panels contribute zero to the lower bound on gains.
    sig = (1-R*R).sqrt()
    total = A(0)
    if mode == 'positive':
        tau = ((1-R)*(1+2*R)/(1+R)).sqrt()
        prob = A(2)/3 * 2*tail(one/(10*tau))
    elif mode == 'small':
        base = a-A(65)/100*(a+one/5)
    for j,x,wy,wz in grid:
        if mode in ('pair','large') and 3*(j+1)>2*m:
            break
        kernel = psi(r,R,x)
        if mode == 'small':
            gap = base.min(a-x/sig)
            if not (gap > 0):
                continue
            term = wy*boost(r)*(1-tail(gap)-tail(a))
        elif mode == 'positive':
            term = (wy*A(5)/4).min(wz)*prob
        else:
            term = (wy*A(5)/4).min(wz)
        total += term*kernel
    return total*p0*energy(r)/m


def cover(m):
    grid = []
    for j in range(1,m):
        y = A(m)/(j+1)-1
        grid.append((j,delta(A(j)/m),two.min(2*y),(A(3)/2).min(3*y)))
    for mode,start,stop,loss in [
            ('pair',650,980,cap),('large',980,995,A(34)/1000),
            ('small',980,995,cap),('positive',500,995,A(0))]:
        stack = list(intervals(start,stop,1000))
        count = 0
        smallest = one
        while stack:
            r,R = stack.pop()
            gain = check(r,R,m,grid,mode)
            if gain > loss+target:
                count += 1
                smallest = smallest.min(gain-loss)
            else:
                assert R-r > one/1000000,(mode,m,r,R,gain)
                u = (r+R)/2
                stack.extend([(r,u),(u,R)])
        assert smallest > A(32)/1000
        print(mode,"panels",m,"correlation intervals",count,"net coefficient above 0.032")


if __name__ == "__main__":
    losses()
    first()
    for m in (120,193):
        cover(m)
