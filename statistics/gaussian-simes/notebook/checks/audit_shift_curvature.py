"""A second interval proof for the compact part of Note 1172.
Uses python-flint and variables (a,m) instead of (a-m,m).
"""
from fractions import Fraction as Q
from flint import arb as A, ctx


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


ctx.prec = 112
root_two = A(2).sqrt()
norm = (A(2)*A.pi()).sqrt()


def density(x):
    return (-(x*x)/2).exp()/norm


def bound(a, m):
    x, u = a-m, a+m
    probability = ((x/root_two).erf()+(u/root_two).erf())/2
    g, h = density(x), density(u)
    first = m*probability + h-g
    second = m*first + probability-a*(g+h)
    curvature = a*(g+h) - a*a*(x*g+u*h)
    return 10*curvature + 5*probability + 4*second


def main():
    # Dyadic boxes in [1,16] x [0,12]. Discard boxes disjoint
    # from the diagonal strip 0<=a-m<=4 by integer comparisons.
    todo = [(i,j,1) for i in range(1,16) for j in range(12)]
    passed = skipped = depth = 0
    while todo:
        i,j,d = todo.pop()
        if i+1 < j or i-j-1 > 4*d:
            skipped += 1
            continue
        a = A(2*i+1,1)/(2*d)
        m = A(2*j+1,1)/(2*d)
        if bound(a,m) > 0:
            passed += 1
            depth = max(depth,d)
        else:
            require(d < 1 << 14, i, j, d)
            todo.extend((2*i+h,2*j+k,2*d) for h in (0,1) for k in (0,1))
    print("precision in bits",ctx.prec)
    print("verified boxes",passed,"outside strip",skipped,"finest denominator",depth)
    # One deliberately overstrong inequality has negative margin.
    a, m = A(2), A(0)
    require(bound(a,m) - 5*(a/root_two).erf() < 0)
    print("dropping the probability term fails at a=2 and m=0")
    # A rational bound for atanh(r)/r at r^2=4/5 in Note 1174.
    u = Q(4,5)
    k = 10
    upper = sum(u**j/(2*j+1) for j in range(k)) + u**k/((1-u)*(2*k+1))
    require(upper < Q(5,3))
    print("atanh ratio upper bound",upper)
    print("OK")


if __name__ == "__main__":
    main()
