"""Arb interval check on a three-mass triangle using all 512 cells."""
from flint import ctx, arb
from functools import lru_cache
from itertools import product, combinations

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 256
zero, one = arb(0), arb(1)
norm = (2*arb.pi()).sqrt()
root = arb(2).sqrt()
bits = (1, 2, 4)
weights = (5, 7, 85)
mass = [sum(t for b, t in zip(bits, weights) if m & b) for m in range(8)]
assert mass == [0, 5, 7, 12, 85, 90, 92, 97]
z = [None]+[root*(1-arb(q)/100).erfinv() for q in mass[1:]]+[zero]
a, b = arb(51)/100, arb(86)/100
R = ((one, -a, zero), (-a, one, -b), (zero, -b, one))
det = one-a*a-b*b
assert det > 0 and (det-arb(3)/10000).contains(0)


def Phi(x):
    return (-x/root).erfc()/2


def phi(x):
    return (-x*x/2).exp()/norm


@lru_cache(None)
def edge(i, j, u, v, band):
    # Signed density at Z_j = +/- z[v] given Z_i = z[u], with p_k in band.
    if v in (0, 8):
        return zero, zero
    k = 3-i-j
    r, p, q = R[i][j], R[i][k], R[j][k]
    s2 = 1-r*r
    sd, noise = s2.sqrt(), (det/s2).sqrt()
    def at(w):
        mu = ((p-r*q)*z[u]+(q-r*p)*w)/s2
        def cdf(h):
            if h == 0:
                return zero
            if h == 8:
                return one
            return Phi((-z[h]-mu)/noise)+Phi((-z[h]+mu)/noise)
        return phi((w-r*z[u])/sd)/sd*(cdf(band+1)-cdf(band))
    return at(-z[v]), at(z[v])


@lru_cache(None)
def single(i, u, cell):
    value = zero
    for j in range(3):
        if i == j:
            continue
        def boundary(h):
            minus, plus = edge(i, j, u, h, cell[3-i-j])
            return plus-minus
        value += R[i][j]*(boundary(cell[j]+1)-boundary(cell[j]))
    return -value/(2*phi(z[u]))


def second(direction):
    assert sum(direction) == 0
    def speed(m):
        return sum(t for d, t in zip(bits, direction) if d & m)
    def ends(j):
        return [(u, s*speed(u)) for u, s in [(j, -1), (j+1, 1)] if 1 <= u < 7]
    value = zero
    for cell in product(range(8), repeat=3):
        if not any(all(cell[i] < h for i in range(3) if bits[i] & h)
                   for h in range(1, 8)):
            continue
        for i in range(3):
            for u, sign in ((cell[i], -1), (cell[i]+1, 1)):
                if 1 <= u < 7:
                    value += sign*speed(u)**2*single(i, u, cell)
        for i, j in combinations(range(3), 2):
            for u, du in ends(cell[i]):
                for v, dv in ends(cell[j]):
                    density = sum(edge(i, j, u, v, cell[3-i-j]))/(2*phi(z[v]))
                    value += 2*du*dv*density
    return value


def corr(i, j):
    # Differentiate the covariance in the direction e_i e_j^T + e_j e_i^T.
    value = zero
    for cell in product(range(8), repeat=3):
        if not any(all(cell[h] < k for h in range(3) if bits[h] & k)
                   for k in range(1, 8)):
            continue
        for u, a1 in [(cell[i], -1), (cell[i]+1, 1)]:
            if not 1 <= u <= 7:
                continue
            for v, a2 in [(cell[j], -1), (cell[j]+1, 1)]:
                if not 1 <= v <= 7:
                    continue
                minus, plus = edge(i, j, u, v, cell[3-i-j])
                value += a1*a2*2*phi(z[u])*(plus-minus)
    return value


def main():
    d12, d13, d23 = [second(q) for q in ((1, -1, 0), (1, 0, -1), (0, 1, -1))]
    for i, v in enumerate([d12, d13, d23]):
        print('Second derivative ('+['12','13','23'][i]+'):', v.str(14))
    coeffs = [(d12+d13-d23)/2, (d12+d23-d13)/2, (d13+d23-d12)/2]
    for q, n in zip(coeffs, (1, 2, 3)):
        print('Coefficient', n, q.str(14))
        upper = [-10621, -18118, -747][n-1]
        assert arb(upper-1)/10**6 < q < arb(upper)/10**6 < -arb(1)/2000
    for i, j in combinations(range(3), 2):
        change = corr(i, j)
        print('Correlation derivative', (i+1,j+1), change.str(14))
        upper = {(0, 1): -81, (0, 2): -70, (1, 2): -126}[i, j]
        assert arb(upper-1)/1000 < change < arb(upper)/1000
    def G(x):
        return (x/root).erfc()
    noise = det.sqrt()
    assert G(arb(2)) < arb(5)/100
    assert G(arb(4)/100) < arb(97)/100
    assert G(arb(12)/100) < arb(92)/100
    assert G(2*a+b*4/100+4*noise) > arb(12)/100
    assert G(a*4/100+b*12/100+4*noise) > arb(7)/100
    l, h = arb(105)/1000, arb(12)/100
    assert G(h) > arb(90)/100 and G(l) < arb(92)/100
    assert G(arb(2)/10) > arb(12)/100
    assert G(b*h-a*18/100+noise) > arb(97)/100
    assert G(a*2/10-b*l+noise) > arb(97)/100
    lower = (arb(3)/100*(1-G(arb(4))) +
             (h-l)*phi(h)*(arb(2)/100)*phi(arb(2)/10)*(1-G(one)))
    print('Lower bound on acceptance:', lower.str(14))
    assert lower > arb(3002)/100000
    v = second((2, 1, -3))
    diff = v-4*coeffs[0]-coeffs[1]-9*coeffs[2]
    assert diff.contains(0) and abs(diff) < arb(10)**-55


if __name__ == '__main__':
    main()
