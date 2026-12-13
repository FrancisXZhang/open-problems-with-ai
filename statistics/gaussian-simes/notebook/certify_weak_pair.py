"""Bound the coefficient of log(m)/m^2 for the centered-normal example at alpha = 1/20."""
from flint import arb,ctx
from math import comb,factorial
from fractions import Fraction as Q

ctx.prec=320


def rat(x):
    return arb(x.numerator)/x.denominator


def conditional(a,l):
    # A=a given L=l, from 105 (3).
    return Q(comb(l-2,a-1)*a**(a-1)*(l-a)**(l-1-a), l**(l-2)*(l-a))


def coefficient(alpha, N):
    total=arb(0)
    mass=arb(0)
    s=rat(alpha)
    for l in range(2,N+1):
        weights=[conditional(a,l) for a in range(1,l)]
        assert sum(weights)==1
        prob=(1-s)*(-l*s).exp()*(s*l)**(l-2)/factorial(l-2)
        mass+=prob
        total+=prob*l*sum(rat(w)*(arb(l)/a).log() for a,w in enumerate(weights,1))
    # For l >= 4, pi_l <= (2 e alpha)^(l-2) <= (6 alpha)^(l-2).
    # The remaining terms are dominated by l^2 (6 alpha)^(l-2).
    r=6*alpha
    ratio=r*Q(N+2,N+1)**2
    assert ratio<1 and N>=4
    tail=rat(Q((N+1)**2)*r**(N-1)/(1-ratio))
    print("residual mass", (1-mass).str(12))
    assert mass<1 and mass+tail>1
    lower=total
    upper=total+tail
    print("alpha",alpha,"terms",N-1,"tail at most",tail.upper().str(8))
    print("B lower",lower.lower().str(35),"upper",upper.upper().str(35))
    print("centered coefficient lower",(2*s*s*lower).lower().str(35),
          "upper",(2*s*s*upper).upper().str(35))
    return 2*s*s*lower,2*s*s*upper


if __name__=="__main__":
    lo,hi=coefficient(Q(1,20),68)
    assert lo>arb("0.00734594991657543296752784199704")
    assert hi<arb("0.00734594991657543296752784199705")
    print("decimal bracket verified")
