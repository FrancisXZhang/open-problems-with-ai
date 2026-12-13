"""Bounds for the cost of the ordered ramp argument (python-flint 0.9.0).
A tangent line at an interior point of a convex objective bounds its minimum
from below. Any feasible trial point bounds it from above.
"""
from flint import arb,ctx
from fractions import Fraction
import sys
ctx.prec=144
rt=arb(2).sqrt()
nh=rt/arb.pi().sqrt()
def G(x):
    return (x/rt).erfc()
def density(x):
    return nh*(-x**2/2).exp()

def cost(z,k,l):
    a=z-l
    b=z+(k-1)*l
    ga,gb=G(a),G(b)
    da,db=density(a),density(b)
    # expectation normalized by the interval length
    Q=(da-a*ga-db+b*gb)/(k*l)
    dQ=(z*(ga-gb)-da+db)/(k*l**2)
    return Q,dQ
def candidate(k,t):
    if k<=2:
        return arb(k)
    z=rt*(1-k*t).erfinv()
    _,top=cost(z,k,z)
    if top<0:
        return cost(z,k,z)[0]/t
    lo=arb(0);hi=arb(1)
    for i in range(62):
        mid=(lo+hi)/2
        l=z*mid
        q,d=cost(z,k,l)
        if d>0:hi=mid
        elif d<0:lo=mid
        else:break
    # Derivative need not have a known sign. |l-l_opt|<=z always.
    return q.union(q-abs(d)*z)/t

def compute(m,x):
    t=arb(x.numerator)/(x.denominator*m)
    vals=[candidate(k,t) for k in range(1,m+1)]
    best=vals[0]
    for v in vals[1:]:
        best=best.max(v)
    possible=[k for k,v in enumerate(vals,1) if v.overlaps(best)]
    assert best<arb(1).exp()
    print('m',m,'level',x,'cost / t',best,'possible k',possible,
          'bound',best*(t*m),flush=True)
    return best
if __name__=='__main__':
    if len(sys.argv)>1:
        compute(int(sys.argv[1]),Fraction(sys.argv[2]))
    else:
        for m in (2,3,4,5,10,20,50,100,200,1000):
            compute(m,Fraction(1,20))
