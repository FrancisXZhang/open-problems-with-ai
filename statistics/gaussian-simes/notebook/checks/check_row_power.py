"""Finite witnesses for the two row-power regimes in Notes 1025-1027."""
from flint import arb as A, ctx, fmpq
from math import comb
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
ctx.prec=448


def coefficient(m,h,t,limit):
    # Two representatives of mass h*t and m-2*h independent unit tests.
    N=m-2*h

    @lru_cache(None)
    def mu(i):
        x=i*t
        z=A(2).sqrt()*x.erfcinv()
        return (2/A.pi()).sqrt()*z*(-z*z/2).exp()/x

    ans=mass=A(0)
    for n in range(min(limit,N)+1):
        W=2*h+n
        outer=(1-m*t)*comb(N,n)*(1-W*t)**(N-n-1)
        for k in range(n+1):
            U=h+k
            V=W-U
            prob=outer*comb(n,k)*(t*U)**k*(t*V)**(n-k)*h/V
            mass+=prob
            ans+=prob*h*t*t*W*mu(W)*(mu(U)-mu(W))
    if N<=limit:
        assert mass.contains(1)
    assert mass>1-1/A(10**58)
    tail=(1-mass).upper()
    assert tail>=0
    return ans+A(0,(tail*h*t*mu(h)).upper())


def finite(m,h):
    # h=1 uses p=4,H=1. h=2 uses p=5,H=1 and a small independent noise.
    t=1/A(20*m)
    a=A(2).sqrt()*t.erfcinv()
    r=t**8
    s=A(2).sqrt()*t**20 if h==2 else A(0)
    v=1-s*s
    # Compare the near-unit row sums in rational arithmetic.
    rho=fmpq(1,(20*m)**8)
    assert 0<rho**4<1
    if h==2:
        z=1-2*rho**5
        assert 0<z<1
        assert z**5*(1+2*rho**5)<1
        assert z**4*(1+2*rho**4)>1
        assert v.overlaps(A(z))
    corr=(h*(h-1)*v**2*s*(2-s*s).sqrt()
          +h*h*(v*r)**2*(1-(v*r)**2).sqrt())
    assert corr>0
    c=coefficient(m,h,t,120)
    err=2*r**4+4*h*m*s
    gap=c*r*r+A(0,err.upper())
    assert gap>0
    return gap/(t*t*a*a*corr)


if __name__ == "__main__":
    print("Arb precision",ctx.prec)
    print("alpha=1/20, H=1. Series cutoff at 120 selected unit tests.")
    for k in [4,8,16,32,64]:
        u,v=[finite(2**k,h) for h in (1,2)]
        print(f"m=2^{k}")
        for p,x in [(4,u),(5,v)]:
            l=int((x*10**8).lower().floor().unique_fmpz())
            r=int((x*10**8).upper().ceil().unique_fmpz())
            assert 0<l<x*10**8<r
            print(f"  p={p}: normalized gap times 10^8 between {l} and {r}")
        if k>=8:
            assert v<u
    print("All finite power and gap checks passed.")
    print("Best possible asymptotic coefficients require the analytic argument.")
