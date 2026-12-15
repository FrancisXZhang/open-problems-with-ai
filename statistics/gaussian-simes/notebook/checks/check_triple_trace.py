"""Arb checks for Notes 904-907. No numerical differentiation or quadrature."""
from functools import lru_cache
from itertools import combinations, permutations, product
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 256
zero, one = arb(0), arb(1)
root = arb(2).sqrt()
norm = (2*arb.pi()).sqrt()
bits = (1, 2, 4)
pairs = list(combinations(range(3), 2))


def Phi(x):
    return (-(x/root)).erfc()/2


def phi(x):
    return (-x*x/2).exp()/norm


def reject(p):
    # The seven nonempty subset masks are also threshold ranks.
    return any(all(p[i] < m for i in range(3) if m & bits[i])
               for m in range(1, 8))


def velocity(mask):
    return [int(bool(mask & bits[i]))-int(bool(mask & bits[j])) for i, j in pairs]


vel = {h: velocity(h) for h in range(1, 8)}
cells = [p for p in product(range(8), repeat=3) if reject(p)]


def run(num, den, units, scale):
    r = arb(num)/den
    s = (1-r*r).sqrt()
    c = r/(1-r)
    k = ((1+r)*(1-2*r)/(1-r)).sqrt()
    mass = [sum(units[i] for i in range(3) if bits[i] & m) for m in range(8)]
    assert all(i < j for i, j in zip(mass, mass[1:]+[scale]))
    z = [None]+[root*(1-arb(m)/scale).erfinv() for m in mass[1:]]+[zero]
    g = [None]+[2*phi(x) for x in z[1:]]

    # Conditional density at the second boundary given the first, with
    # the third p-value in a specified band. Sum, then negative minus positive.
    @lru_cache(None)
    def edge(a, b, j):
        if b in (0, 8):
            return zero, zero
        def density(sign):
            mu = -c*(z[a]+sign*z[b])
            def tail(h):
                if h == 0:
                    return zero
                if h == 8:
                    return one
                return Phi((-z[h]-mu)/k)+Phi((-z[h]+mu)/k)
            return phi((sign*z[b]+r*z[a])/s)/s*(tail(j+1)-tail(j))
        minus, plus = density(-1), density(1)
        return minus+plus, minus-plus

    @lru_cache(None)
    def single(a, j, l):
        # Differentiate a translated bivariate rectangle in the first p-value.
        def jump(i, h):
            return edge(a, i+1, h)[1]-edge(a, i, h)[1]
        return -r*(jump(j, l)+jump(l, j))/g[a]

    def ends(j):
        return [(i, sign) for i, sign in ((j, -1), (j+1, 1)) if 1 <= i < 7]

    # First evaluation: move the endpoints of all rejecting cells.
    total = zero
    for p in cells:
        for i in range(3):
            j, l = [p[h] for h in range(3) if h != i]
            for a, sign in ends(p[i]):
                total += sign*sum(t*t for t in vel[a])*single(a, j, l)/2
        for i, j in pairs:
            for a, sa in ends(p[i]):
                for b, sb in ends(p[j]):
                    cross = sum(u*v for u, v in zip(vel[a], vel[b]))
                    total += sa*sb*cross*edge(a, b, p[3-i-j])[0]/g[b]

    # Independent evaluation of the six directed terms. Use central intervals
    # given two signed observations, without partitioning the third p-value.
    def central(lo, hi, mu):
        def box(x):
            return Phi((x-mu)/k)-Phi((-x-mu)/k)
        return box(hi)-box(lo)

    def signed(x, y, lo, hi, add=False):
        result = zero
        for sign in (-1, 1):
            mu = -c*(x+sign*y)
            part = phi((sign*y+r*x)/s)/s*central(lo, hi, mu)
            result += part if add else -sign*part
        return result

    def normg(x):
        return 2*phi(x)

    w = z[7]
    def A(x, y):
        return signed(x, y, zero, w, True)/normg(y)

    def L(x, y):
        return r*signed(x, y, zero, w)/normg(x)

    def N(x, lo, hi):
        return r*signed(x, w, lo, hi)/normg(x)

    direct = zero
    for i, j in permutations(bits, 2):
        x, y = z[i], z[i+j]
        value = (A(y, y)-L(y, y)+N(y, y, x)+L(x, y)+L(y, x)
                 -A(x, y)+N(x, w, y))
        b = r*(r*y*y/(1-r*r)).tanh()
        a0 = (phi((1-r)*y/s)+phi((1+r)*y/s))/s/normg(y)
        factor = central(zero, w, c*(x+y))
        assert value > arb(5)/9*factor*a0*b
        assert value > 0
        direct += value
    assert total > 0 and direct > 0
    assert (total-direct).contains(0)
    assert abs(total-direct) < arb(10)**-55
    return total


def main():
    count = 0
    for num, den in [(1, 4), (1, 3), (3, 8), (2, 5), (9, 20), (49, 100)]:
        for units, scale in [((1, 2, 4), 140), ((2, 3, 6), 22),
                             ((1, 2, 95), 100), ((1, 16, 19), 42)]:
            result = run(num, den, units, scale)
            count += 1
            if (num, den) == (2, 5):
                print('r=2/5, masses', units, '/', scale, 'trace', result.str(16))
    print('Rejecting cells per configuration:', len(cells), 'of 512')
    print('Positive trace comparisons:', count, 'directed bounds:', 6*count)
    print('Every trace difference encloses zero inside (-1e-55,1e-55).')


if __name__ == '__main__':
    main()
