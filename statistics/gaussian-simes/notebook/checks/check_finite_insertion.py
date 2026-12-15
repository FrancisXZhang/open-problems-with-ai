"""Bounds used in Notes 1178-1181. Python 3.10+, python-flint 0.9.0."""
from fractions import Fraction as F
from itertools import product
from flint import arb, ctx

ctx.prec = 128


def require(test, *data):
    if not test:
        raise ArithmeticError(data)


def constants():
    require(F(243, 200)**2 < 3*F(55, 72)**2)
    require(F(27, 125) < F(2, 9))
    require(314159265 < arb.pi()*10**8 < 314159266)
    require(79788456 < (2/arb.pi()).sqrt()*10**8 < 79788457)
    G = lambda x: (x/arb(2).sqrt()).erfc()
    require(G(arb(14)/10) < arb(1)/6)
    require(G(1) < arb(1)/3)
    require(G(arb(7)/10) < arb(1)/2)
    require(F(14,10)**2 + 1 + F(7,10)**2 < 4)
    c = 3 + arb(15)/4*sum((arb(k)/1000).exp() for k in (980,500,245))
    require(c < arb(2398)/100)
    require(G(3) > arb(1)/1200)
    require(G(6)*10**6 < G(3))
    require(F(2398,100*1200)+F(1,10**6) < F(1,50))
    require((3-F(3,2)-F(27,50)) == F(24,25))
    print("normal bounds, constants, and coefficient 24/25 passed")


def masks(n):
    return [tuple(i for i in range(n) if mask >> i & 1)
            for mask in range(1,1 << n)]


def grid(t,s):
    # One representative of each p-value category, including the boundary.
    # Test the enlarged event by enumeration of all four-member subsets.
    n = 3*t+s+1
    cuts = sorted({s,t,2*t,3*t,t+s,2*t+s,3*t+s,n})
    values = sorted({j for i in cuts for j in (i-1,i,i+1) if 0<j<=n})
    old,allsets = masks(3),masks(4)
    def success(p,S,weights):
        return all(p[i] <= sum(weights[j] for j in S) for i in S)
    selected = singles = doubles = 0
    for p in product(values, repeat=3):
        if any(success(p,S,(t,t,t)) for S in old):
            continue
        q = [max(len(S)*t for S in old if i in S and
                 all(p[j]<=len(S)*t for j in S if j!=i)) for i in range(3)]
        for py in values:
            extra = p+(py,)
            new = any(success(extra,S,(t,t,t,s)) for S in allsets)
            critical = any(q[i]<p[i]<=q[i]+s and py<=q[i]+s for i in range(3))
            require(not critical or new,t,s,extra,q)
            if not new or py<=s:
                continue
            selected += 1
            if critical:
                singles += 1
                continue
            found = False
            for i,j,k in ((0,1,2),(1,2,0),(0,2,1)):
                if (2*t<p[i]<=2*t+s and 2*t<p[j]<=2*t+s and p[k]>3*t):
                    found = True
                if (3*t<p[i]<=3*t+s and 3*t<p[j]<=3*t+s and t<p[k]<=3*t+s):
                    found = True
            require(found,t,s,extra,q)
            doubles += 1
    require(singles and doubles and selected==singles+doubles)
    print("old mass",t,"added",s,"non-solo cases",selected,
          "critical",singles,"needing pair allowance",doubles)


if __name__ == "__main__":
    constants()
    for t,s in ((4,1),(4,3),(4,4),(200,1)):
        grid(t,s)
    print("OK")
