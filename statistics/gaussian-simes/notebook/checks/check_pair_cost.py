"""Derivative loss for a rank-one cross-covariance of two pairs."""
from check_star_bridge import cuts,up,scale
from check_star_bernstein import A,ctx,unit,cap,need
import heapq
from functools import lru_cache
ctx.prec=128
grid=1<<24


def max2(a,b):
    return (a+b+abs(a-b))/2


@lru_cache(100000)
def factor(k,Q):
    x=A(k)/grid
    z=x.sqrt()
    avg=2/((A(grid-k)/grid).sqrt()+(1-x*Q/unit).sqrt())
    return z,avg


def bound_generator(l,r,Q):
    # Intervals for the four z values, from largest to smallest.
    lo,hi=cuts(r),cuts(l)
    a=hi[3]
    delta=1-A(l)/unit
    h=A(unit-Q)/unit
    root=h.sqrt()
    c=(A(Q)/unit).sqrt()
    norm=h/(2*A.pi()*c)
    def average(t):
        x=t/root
        return x*(2-x) if x<1 else A(1)
    def loss(i,j,k,t):
        b,_=factor(i,Q)
        B,F= factor(j,Q)
        d,_=factor(k,Q)
        D,G= factor(t,Q)
        mx=B*D
        mn=b*d
        R=cap(mx,(A(985)/1000).sqrt())
        sigma=(1-R*R).sqrt()
        r0=c*mn
        m=(1-r0*r0)*2
        def opp(x,y):
            return (-(lo[x]**2+lo[y]**2+2*r0*lo[x]*lo[y])/m).exp()
        e2,e3,e4=[(-u*u/(1+R)).exp() for u in lo[1:]]
        small=cap(A(1),sigma*delta*(F+G))
        bad=2*(opp(0,1)+opp(0,2)+opp(1,2))
        off=sum(opp(x,3)*(average(A(4)/5*cap(a*B,hi[x]*D))+
                          average(A(4)/5*cap(a*D,hi[x]*B))) for x in range(3))
        lower=(-a*a/(1-R)).exp()
        diag1=(e2+e3)*small+e4-lower*(1-average(A(4)/5*a*cap(B,D)))
        width=max2(abs(B-d),abs(D-b))
        u=(width*width+2*h*mx*(1-mn)/((1+c)*(1+r0))).sqrt()
        diag2=e4+e2*average(A(2)/5*(hi[1]-lo[2])*u)+e4*average(A(2)/5*(hi[2]-lo[3])*u)
        return norm*mx/sigma*(small*bad+off+cap(diag1,diag2))
    def envelope(x,y,u,v):
        if y<u or x*u*Q>985000*grid**2:
            return None
        x=max(x,u)
        v=min(v,y)
        total=loss(x,y,u,v)+loss(x,y,grid-v,grid-u)+loss(grid-y,grid-x,u,v)+loss(grid-y,grid-x,grid-v,grid-u)
        return up(total)
    return envelope


def cost(l,r,Q,steps):
    envelope=bound_generator(l,r,Q)
    left=grid//2
    root=left,grid,left,grid
    active=[(-envelope(*root),root)]
    for _ in range(steps):
        _,(x,y,u,v)=active[0]
        if max(y-x,v-u)<2:
            break
        heapq.heappop(active)
        if y-x>=v-u:
            m=(x+y)//2
            need(x<m<y)
            children=(x,m,u,v),(m,y,u,v)
        else:
            m=(u+v)//2
            need(u<m<v)
            children=(x,y,u,m),(x,y,m,v)
        for box in children:
            bound=envelope(*box)
            if bound is not None:
                heapq.heappush(active,(-bound,box))
    return -active[0][0]
