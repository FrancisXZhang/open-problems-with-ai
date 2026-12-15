"""Finite checks for rows with a gap in their absolute correlations.
Use with check_first_level.py, Python 3.10+ and python-flint 0.9.0.
"""
from flint import arb as A, ctx
import check_first_level as first
from check_first_level import one,tail,phi,hazard,normal

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec=152
first.mu=A('0.405')
a,c,e=A('1.9599'),A('0.70'),A('0.01')
B,U=A('3.08'),A('2.40')
T,z,L=A('6.70'),A('2.242'),A('4.8')
sigma=(1-c*c).sqrt()
eta=(1-c)/sigma
v=c/sigma
k=hazard(a)*sigma
K=2*normal*v*k/hazard(k)
kap=(eta*B)**2/2
R=(c*T-z)/sigma
r=(c*L-a)/sigma
p=a*a/2-kap
V=1+(T*T-a*a)/2+(T/a).log()
Y=(T*L-a*a)/2


def constants():
    assert 2*tail(a)>one/20 and tail(z)<tail(a)/2
    assert z>a and T>L>a
    assert U>a and B>U and U*U*(1-eta*eta)>a*hazard(a)
    assert hazard(a)>4*one/5 and a*(hazard(a)-a)>74*one/100
    assert R>r>0 and r*r>3-2*r/R+2*kap
    assert a*a/(eta*eta)>(eta*B)**2+1
    gain=phi(a)/(2*c*a*v)*(-c*a*a/(1-c)).exp()
    far=phi(R)/(R*R*v)*(T+1/T+1/(R*v))*100/49
    assert gain<one/200000
    assert far<143*one/10**5,far
    print("Strong term below 0.000005 and distant tail below 0.00143.")


def gains(n,m):
    J=first.short(a,c,B,eta,sigma,K,n,m)
    step=(B-U)/n
    total=A(0)
    for i in range(n):
        u=U+step*i
        f=(1-e)*tail(eta*(u+step))-tail(u)/tail(a)
        if f>0:
            assert f<one/2
            total+=phi(first.root*(1-2*f).erfinv())
    H=K/(2*normal)*step*total
    assert min(J,H)>A('0.01935'),(J,H)
    print("Grids",n,m,"both positive coefficients above 0.01935")


def bound(d):
    rate=p-d*T*L
    assert rate>0 and d*T<a
    h=A(63)/100
    b=h*V+Y
    g=h*Y
    # Derivative after dividing by the exponential.
    u=b-rate*V
    if u>0:
        w=2*g-rate*b
        x=(w+(w*w+4*g*rate*u).sqrt())/(2*g*rate)
    else:
        assert u<=0
        x=A(0)
    return 2*tail(a)/c*(d*(1+T*T)-rate*x).exp()*(V+Y*x)*(1+h*x)


def budgets():
    for radius,budget in [("0.001","0.01"),("0.005","0.0085"),
                          ("0.01","0.0065"),("0.015","0.005"),
                          ("0.02","0.003"),("0.025","0.0013"),
                          ("0.03","0.00024")]:
        d,eps=A(radius),A(budget)
        W=(1-2*e)*(1-(sigma+c*d)**2).sqrt()/sigma
        cost=(bound(d)+bound(A(0)))/2
        margin=W*(A("0.01935")-one/200000)-A("0.00143")-eps*cost
        assert margin>one/100000,(radius,cost,W,margin)
        print(radius,budget,"lower margin in millionths",
              int((margin*10**6).lower().floor().unique_fmpz()))


if __name__=="__main__":
    constants()
    gains(800,600)
    gains(1121,803)
    budgets()
