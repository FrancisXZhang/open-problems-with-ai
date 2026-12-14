"""Three-dimensional cross-check of Note 543 using Arb interval arithmetic.
One calculation sums actual interfaces. The other integrates differentiated
Gaussian densities on boxes. There is no quadrature or finite differencing.
"""
from flint import arb, ctx
from functools import lru_cache
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 192
zero = arb(0)
one = arb(1)
rho = arb(3)/5
sd = arb(4)/5
root = arb(2).sqrt()
norm = (2*arb.pi()).sqrt()
# The signed normals have correlation rho at angle zero for coordinates 1,2.
# t = (1,2,4)/100, hence subset mask equals 100 times the subset threshold.
# Cell j has j/100 < G(|X|) < (j+1)/100 if j<7, and 7/100 < G(|X|) if j=7.
z = [None] + [root * (1-arb(j)/100).erfinv() for j in range(1,8)] + [zero]
mass = [arb(1)/100]*7 + [arb(93)/100]


def phi(x):
    return (-x*x/2).exp()/norm


def cdf(x):
    return (1+(x/root).erf())/2


def moment_term(j):
    return 2*z[j]*phi(z[j]) if j else zero


d2 = [moment_term(j+1)-moment_term(j) for j in range(8)]


@lru_cache(None)
def yband(i, j):
    # The mass of |X2| in band j conditional on X1 = z[i], and its x derivative.
    x = z[i]
    def inner(k):
        if k == 0:
            return one, zero
        p, q = (z[k]-rho*x)/sd, (-z[k]-rho*x)/sd
        return cdf(p)-cdf(q), (rho/sd)*(phi(q)-phi(p))
    a,b = inner(j)
    c,d = inner(j+1)
    return a-c,b-d


@lru_cache(None)
def flux(i,j):
    # x derivative of the integrated bivariate density on the |X2| band.
    if i in (0,8):
        return zero
    P, dP = yband(i,j)
    return phi(z[i]) * (dP - z[i]*P)


@lru_cache(None)
def odd(i,j):
    # Sum the four joint densities multiplied by the product of the signs.
    if i in (0,8) or j in (0,8):
        return zero
    x, y = z[i], z[j]
    return 2*phi(x)*(phi((y-rho*x)/sd)-phi((-y-rho*x)/sd))/sd


def reject(i,j,k):
    return int(any(all(v < mask for bit,v in enumerate((i,j,k)) if mask & (1 << bit))
                   for mask in range(1,8)))


def boxes():
    val = zero
    count = 0
    for i,j,k in product(range(8),repeat=3):
        if not reject(i,j,k):
            continue
        # -rho * partial_1 partial_2 f + partial_11 partial_33 f.
        mix = odd(i,j)-odd(i+1,j)-odd(i,j+1)+odd(i+1,j+1)
        a = 2*(flux(i,j)-flux(i+1,j))
        val += -rho*mix*mass[k]+a*d2[k]
        count += 1
    print(f"Boxes: {count} rejecting cells out of 512 absolute-value cells")
    return val


def ridges():
    part12 = part13 = zero
    count12 = count13 = 0
    for i,j in product(range(1,8),repeat=2):
        for k in range(8):
            # i-1 is the outside band, i is the inside band at z[i].
            sig12 = (reject(i-1,j,k)+reject(i,j-1,k)
                     -reject(i-1,j-1,k)-reject(i,j,k))
            sig13 = (reject(i-1,k,j)+reject(i,k,j-1)
                     -reject(i-1,k,j-1)-reject(i,k,j))
            if sig12:
                assert i&1 and j&2 and abs(sig12)==1
                part12 += sig12*rho*odd(i,j)*(mass[k]+d2[k])
                count12 += 1
            if sig13:
                assert i&1 and j&4 and abs(sig13)==1
                part13 -= 4*sig13*z[i]*z[j]*phi(z[i])*phi(z[j])*yband(i,k)[0]
                count13 += 1
    print(f"Interfaces in absolute values: {count12} from pair 12, {count13} from pair 13")
    for label,v in [("12",part12), ("13",part13), ("sum", part12+part13)]:
        lo = int((v*10**10).floor().unique_fmpz())
        assert lo < v*10**10 < lo+1
        print(f"{label}: strictly between {lo} and {lo+1} in units of 10^-10")
    return part12+part13


if __name__=="__main__":
    a,b = boxes(),ridges()
    assert a.overlaps(b) and abs(a-b) < arb("1e-42")
    print("The two enclosures overlap and the difference is below 10^-42 in absolute value.")
