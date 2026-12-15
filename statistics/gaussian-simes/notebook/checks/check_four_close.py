"""Scaled two-direction bound as one correlation tends to one.
Requires python-flint 0.9.0 and check_four_maximum.py, check_four_surface.py.
"""
from math import isqrt
from flint import arb as A, ctx
import check_four_maximum as cm
from check_four_maximum import S,UNIT,a,b,up,down,ceildiv,probability

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec=128


def constants():
    r=A(95)/100
    assert 1-r*r < (A(313)/1000)**2
    assert A(313)/1000*b<A(7)/10
    assert r*b*(r*b*b/(1+r)).exp()>23
    assert 1/b < r*b/(1+r)
    assert A(313)/1000/(1+r)<A(161)/1000
    assert (A(3)/2).log()/cm.lam(cm.levels[1]) < A(17)/100
    assert A(2).log()/cm.lam(a)<A(305)/1000


def weights(low,n):
    m=(b*low/S).max(A(16)/100)
    out=[]
    for i in range(1,n):
        x,y=A(135)*i/(100*n),A(135)*(i+1)/(100*n)
        factor=(1-(-m*x).exp()).min((-7*y/10).exp())
        w=23*factor*(-y*y/2).exp()
        out.append((ceildiv(135*S*(i+1),100*n),down(w)))
    return out


def verify(hi,tab,pr,data,n):
    todo=[(-161000,600000,0,S)]
    leaves=0
    while todo:
        q,Q,v,V=todo.pop()
        absq=max(0,q,-Q)
        u2=S*S-absq**2-v*v
        U=isqrt(max(0,u2))+1
        t=isqrt(max(0,S*S-max(abs(q),abs(Q))**2-V*V))
        G=Q+ceildiv(hi*V,1950000)
        if u2<=0 or G<0:
            leaves+=1
            continue
        g=max(0,q)
        e=max(0,ceildiv(hi*max(0,Q)-950000*v,S))
        b1=ceildiv(G*2255,1000)
        b2=ceildiv(G*2230,1000)
        g1=g*195//100
        g2=g*206//100
        score=0
        for y,w in data:
            d=ceildiv(V*y,S)
            f=ceildiv(e*y,S)
            total=(probability(b1+d,1950000,t,U,tab)
                   +probability(b2+d,2060000,t,U,tab)
                   +probability(max(b1+f,y-g1),1950000,t,U,tab)
                   +probability(max(b2+f,y-g2),2060000,t,U,tab))
            score+=w*(2*S-total)
        if 135*score>100*n*4*S*(2*max(pr[absq//UNIT:])+180000):
            leaves+=1
            continue
        if max(Q-q,V-v)<=2:
            raise ArithmeticError((hi,q,Q,v,V))
        if Q-q>=V-v:
            k=(q+Q)//2
            todo.extend([(q,k,v,V),(k,Q,v,V)])
        else:
            k=(v+V)//2
            todo.extend([(q,Q,v,k),(q,Q,k,V)])
    return leaves


def run(n,k):
    cm.K=k
    tab=cm.cdf()
    pr=cm.prices()
    cuts=[0,100000,200000,260000,313000]
    out=[verify(hi,tab,pr,weights(lo,n),n) for lo,hi in zip(cuts,cuts[1:])]
    print("Grid",n,"normal tail resolution",k,"leaves",out,"lower bound per label 0.18")


if __name__=="__main__":
    constants()
    run(96,2000)
    run(151,1800)
