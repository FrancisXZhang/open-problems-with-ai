"""Finite constants when a small part of each row can be arbitrary.
Use alongside check_first_level.py with python-flint 0.9.0.
"""
from flint import arb as A, ctx
import check_first_level as first
from check_first_level import one,tail,phi,hazard,normal

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec=144

a=A('1.9599')
c=A('.70')
d=A('.04')
e=one/10**6
B=A('3.2')
U=A('2.4')
T=A('7.1')
z=A('2.25')
sigma=(1-c*c).sqrt()
v=c/sigma
eta=(1-c)/sigma
kap=(eta*B)**2/2
lam=hazard(a)
k=lam*(1-d*d).sqrt()
K=2*normal*d*k/hazard(k)
A0=(c*T-z)/sigma
first.mu=A(235)/1000


def base():
    assert 2*tail(a)>one/20 and tail(z)<tail(a)/2
    assert lam>one*4/5 and U>a and B>U
    assert U*U*(1-eta**2)>a*lam
    assert (1-2*e)*(1-(c*d+sigma)**2).sqrt()/sigma>9*one/10
    assert d*T<a
    print("Thresholds, hazard and row dispersion passed.")


def gains(n,m):
    J=first.short(a,c,B,eta,sigma,K,n,m)
    assert J>23*one/10000,J
    step=(B-U)/n
    acc=A(0)
    for i in range(n):
        u=U+i*step
        l=(1-e)*tail(eta*(u+step))-tail(u)/tail(a)
        if l>0:
            assert l<one/2
            acc+=phi(first.root*(1-2*l).erfinv())
    H=K/(2*normal)*step*acc
    assert H>125*one/10**5,H
    print("Grids",n,m,"J > 0.00230 and T* > 0.00125")


def losses(n):
    strong=phi(a)*sigma/(2*d*a*c)*(-c*a*a/(1-c)).exp()
    mid=phi(a)/(2*d*d*a)
    assert strong<one/20000 and mid<10
    assert 1-e-one/2>49*one/100
    assert A0>0
    far=phi(A0)/(A0*A0*v)*(T+1/T+1/(A0*v))*100/49
    assert far<32*one/10**5,far
    step=(T-a)/n
    near=(d*T*lam).exp()
    for i in range(1,n+1):
        h=hazard(a+i*step)
        near+=step*h*(d*T*h).exp()
    near*=2*phi(a)/(a*d)
    assert near<180,near
    print("Grid",n,"strong < 0.00005, middle < 10, near < 180, far < 0.00032")


def finish():
    p=a*a/2-kap
    assert p>0
    assert A0*A0/2-kap>3*one/2
    assert (one/2+c/(1-c))*a*a-kap>5*one/2
    for n,bound in [(5,22),(7,64)]:
        x=n/(2*p)
        assert x>1 and x**(A(n)/2)*(p*(1-x)).exp()<one*bound/10
    for j,bound in [(230,64),(125,22)]:
        left=A(j)/10**5-one/20000-(32*one/10**5+e*180*bound/10)*10/9
        assert left>39*one/10**5,left
    assert 2*e/(1-2*e)<3*e
    assert 39*one/10**5-3*e*10*64/10>19*one/10**5
    print("Combined margin exceeds 0.00019 before rescaling.")


if __name__=="__main__":
    base()
    gains(240,160)
    gains(379,257)
    losses(360)
    losses(521)
    finish()
