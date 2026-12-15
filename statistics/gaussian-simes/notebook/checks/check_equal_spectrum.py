"""Arb endpoint bounds for 1e-4 between equal-weight triples."""
from fractions import Fraction as F
from math import factorial, prod

from flint import arb as A, ctx
if not __debug__:
    raise RuntimeError('Enable assertions.')

ctx.prec = 144
one = A(1)
e = one.exp()
root = A(2).sqrt()


def G(z):
    return (z/root).erfc()


def reference():
    a = A(39)/20
    assert (G(a/A(3).sqrt())+G(a*A(3).sqrt()))/2 < one/7
    assert F(44,1000)-F(273,9000) == F(41,3000)
    assert A(2)/3*A(41)/3000*A(80)**(-A(9)/50) > one/250
    assert 2-A(5)/80*(e*e-1) > A(16)/10
    assert 1+(-A(24)/10).exp()/(A(22)/10*(1-(-A(16)/10).exp())) < (A(21)/20)**2
    print('Pair probability < 1/7, margin >= 1/250 of scale, moment multiplier 2.1.')


def final_bounds():
    alpha = one/20
    eps = one/10000
    x = 128*eps
    h = A(63)/10*alpha
    p = A(15)/16
    assert (3-2*16*eps)/(1-16*eps)**2 < 4
    assert A(8)/6*3*A(3).sqrt() < 7
    for k,cap in [(3,16),(4,25)]:
        j = A(k-2)
        D = A(81)*k*(k-1)/128*(1+j/4).exp()*(2/j)**(j/4)/A(factorial(k-2)).sqrt()
        assert D < cap
    assert 2*A(5)/3*(2*e)**(one/4)*(A(5)/2)**(A(3)/4)*(A(27)/32).exp() < 24
    assert 24*x*h**p < one/8
    print('Low-support series, D3 < 16, D4 < 25, high-support ratio < 1/8.')
    base = alpha**(A(91)/50)/250
    parts = [
        1536*eps**2*(2*h)**(2*p),
        14*16**3*eps**3*(3*h)**(3*p),
        32*(3*h)**(3*p)*x**4/(1-x),
        A(8)/7*100*(4*h)**(4*p)*A(4)**(-A(3)/8)*x**4/(1-x)
    ]
    caps = [377,3,44,257]
    for term,limit in zip(parts,caps):
        assert term/base < A(limit)/1000
    assert sum(caps) == 681 and sum(parts)/base < A(68)/100
    print('Relative errors below 0.377, 0.003, 0.044, 0.257. Sum below 0.68.')


def finite():
    for j in range(1,26):
        count = prod(range(1,16*j,2))
        assert count**2 <= factorial(16*j) <= 16**(16*j)*factorial(j)**16
    # Contract the three quadratic factors for a padded 2 x 2 x 2 triangle.
    blocks = (((1,-2),(3,1)), ((-1,4),(0,-2)), ((1,1),(1,3)))
    from itertools import product
    data = {}
    for i,j,k,l,m,n in product((0,1), repeat=6):
        d = (i+n,j+k,l+m)  # ones among the two coordinates in each block
        term = blocks[0][i][j]*blocks[1][k][l]*blocks[2][m][n]
        data.setdefault(d,[]).append(term)
    assert max(map(len,data.values())) == 8
    sq = sum(sum(row)**2*prod(factorial(t)*factorial(2-t) for t in d)
             for d,row in data.items())
    norms = prod(sum(x*x for row in C for x in row) for C in blocks)
    assert 0 < sq <= 64*norms
    print('16th moment counts j=1,...,25. Triangle squared coefficients and product:',sq,norms)


if __name__ == '__main__':
    reference()
    final_bounds()
    finite()
