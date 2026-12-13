"""Arb checks for the tangent continuation in Notes 305-308.

Checks finitely many points. The derivative arguments remain analytic.
"""
from flint import arb, ctx

ctx.prec = 1152
root = arb(2).sqrt()
p0 = 1/(2*arb.pi()).sqrt()
b = 1/root

def phi(x):
    return p0*(-x*x/2).exp()

def G(x):
    return (x/root).erfc()

def interval(v):
    # Stable textual output across precision choices.
    n = int((v*10**16).floor().unique_fmpz())
    assert v > arb(n)/10**16 and v < arb(n+1)/10**16
    return f"({n},{n+1})/10^16"

def audit():
    print("Equal variances, univariate checks at s>=1")
    print("s  D_s  -D'_s/A_s")
    assert G(arb(1)) > arb(1)/4
    signs = count = 0
    for j in range(16,97):
        s = arb(j)/16
        q = root*s
        g = G(s)
        f = G(q)/g
        R = 2*phi(s)/g
        A = 2*root*phi(q)/g-R*f
        over = p0*(2*phi(q)-q*G(q))-g*g/4
        d = over/g
        dp = -root*p0*f + phi(s)+R*d
        assert d > 0 and d < 3*f/10 and A > 0
        assert -dp < 7*A/10 and -dp < p0*f/(root*s*s)
        assert d < p0*f/(root*s)
        if j%16 == 0:
            print(j//16,interval(d),interval(-dp/A))
        for h in (4,20,100):
            scale = (h-1)/(h-1-2*f/5)
            k = (2*A/5)/(h-1-2*f/5)
            assert k < A/5 and R > k
            assert 1+scale*(f-1-d) > 0
            assert scale*(-A-dp-k*(f-1-d)) < 0
            assert 1+scale*(h-f/20-1-d) > h+f/20
            previous = None
            seen_positive = False
            # x/q runs from 0 to 3, with a grid point exactly at the join.
            for i in range(97):
                x = q*i/32
                if i <= 32:
                    left = G(q-x)/2
                    density = phi(q-x)
                else:
                    left = arb(1)/2+p0*(x-q)
                    density = p0
                c = (left+G(q+x)/2)/g
                cs = -root*(density+phi(q+x))/g+R*c
                U = 1+scale*(c-1-d)
                Us = scale*(cs-dp-k*(c-1-d))
                Ux = scale*(density-phi(q+x))/g
                assert U > 0
                if previous is not None:
                    assert Ux > previous
                previous = Ux
                if Us > 0:
                    if not seen_positive:
                        signs += 1
                    seen_positive = True
                else:
                    assert Us < 0 and not seen_positive
                count += 1
            assert seen_positive
    print("checked (s,h,x) points, curves with one sign change on grid",count,signs)

if __name__ == "__main__":
    audit()
