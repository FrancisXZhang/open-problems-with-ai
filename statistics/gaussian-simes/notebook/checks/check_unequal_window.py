"""Bounds and finite threshold tests for a triple of unequal correlations."""
from fractions import Fraction as F
from itertools import product, permutations

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 128
root = A(2).sqrt()


def G(x):
    return (x/root).erfc()


def phi(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()


def bounds():
    a = A(39)/20
    assert G(a) > A(1)/20
    assert G(a*root)/G(a) < A(12)/100
    X = (a*a+2*A(5).log()).sqrt()
    assert (a*a+2*A(10).log()).sqrt() < 3*a/2
    assert X-a < A(7)/10
    assert X+1/X < A(156)/100*a
    assert 1+F(7,10)/F(39,20) < F(34,25) < 2/F(7,9)-1
    assert F(34,25) < F(5,3)
    assert A(7)/10*3/A(8).sqrt() < A(3)/4
    assert 45*a/16 > 9/(4*root)
    assert 45*a*a/32-9*a/(4*root)-A(9)/16 > A(25)/16
    assert 1-G(a*(A(3)/2).sqrt()/2)/2-G(A(5)/4)/2-(-3*a*a/4).exp() > A(71)/100
    gain = A(71)/100/A(8).sqrt()*(A(4)/5)/(A(156)/100)*phi(a/root)/(a*G(a))
    assert gain > A(19)/100
    C = 1/(1-F(9,2)/20)
    assert C == F(40,31)
    assert F(19,100)*(1-C/9)-F(12,100)*C == F(221,27900)
    assert F(19,100)*(1-F(4,27))-F(12,100)*F(4,3) == F(1,540)
    assert F(1,20)*(F(9,2)+F(6,12)) == F(1,4)
    for n in range(1,11):
        count = sum(B.bit_count() for B in range(1,1 << n,2))
        assert F(1+count,2) == F(1,2)+(n+1)*F(2)**(n-3)
    print("Larger groups: coefficient 1/540, counting identity for n = 1,...,10.")
    print("Loss per edge < 0.06 per unit, gain factor > 0.19 on the window.")
    print("Outside multiplier 40/31, share margin coefficient 221/27900.")


def examples():
    # The smaller root is negative. The larger root is (2*sqrt(10)-2)/9.
    r,s = F(1,3),F(2,3)
    assert (1-r*r)*(1-s*s) == F(40,81) and r*s == F(2,9)
    b = (2*A(10).sqrt()-2)/9
    assert A(1)/3 < b < A(2)/3
    r,s,b = F(1,5),F(2,5),F(1,2)
    assert 1-r*r-s*s-b*b-2*r*s*b == F(47,100)
    print("Examples: the first determinant is zero, the second is 47/100.")


def threshold(weights,p):
    # Enumerate all subsets. The first p-value is the one forced to zero.
    masses = [0]
    for mask in range(1,1 << len(p)):
        ids = [a for a in range(len(p)) if mask & (1 << a)]
        mass = sum(weights[a] for a in ids)
        if all(p[a] <= mass for a in ids):
            masses.append(mass)
    return max(masses)


def finite():
    count = tie = missed = 0
    for block,other,grid in [
        ((1,2,3),(2,1),range(11)),
        ((1,1,20),(2,3),(0,1,2,3,4,5,7,20,21,23,24,25,26,27,28))
    ]:
        for i,j,k in sorted(set(permutations(block))):
            for outside in product(grid,repeat=len(other)):
                def Q(mass):
                    return threshold((mass,)+other,(0,)+outside)
                u,vj,vk,d = [Q(q) for q in (i,i+j,i+k,i+j+k)]
                if 10*vj < d:
                    assert 9*j < d-vj
                    missed += 1
                for pj,pk in product(grid,repeat=2):
                    U = vk if pk <= vk else u
                    W = d if pk <= d else vj
                    assert u <= U < W <= d
                    if pk > d:
                        assert U == u
                    target = W if pj <= W else U
                    assert threshold((i,j,k)+other,(0,pj,pk)+outside) == target
                    count += 1
                    tie += int(pj == W or pk in (d,vk))
    assert missed and tie
    print("Finite inputs, inputs on a boundary, outside cases below d/10:",count,tie,missed)


if __name__ == "__main__":
    bounds()
    examples()
    finite()
