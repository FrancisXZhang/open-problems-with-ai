"""Notes 331-337. Exact exponents, two outward bounds, and finite algebra only."""
from fractions import Fraction as F
from itertools import product
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Run with assertions enabled")
ctx.prec = 256

# 331. Finite check of the deterministic record comparison (2).
checked = 0
for values in product(range(3), repeat=9):
    def p(k, x):
        return values[3*k+x]
    hits = [max(0, p(k, k)-max([0]+[p(j, k) for j in range(k)])) for k in range(3)]
    support = [k for k in range(3) if hits[k]]
    loss = sum(max(0, p(k, k)-p(k, l)) for k, l in zip(support, support[1:]))
    for mask in range(8):
        total = sum(a for k, a in enumerate(hits) if mask & (1 << k))
        assert total <= 2*int(bool(mask))+loss
        checked += 1
print("331 finite record comparisons:", checked)


def G(x):
    return (x/arb(2).sqrt()).erfc()


def show(label, x, decimals):
    s = 10**decimals
    k = int((s*x).floor().unique_fmpz())
    assert arb(k)/s < x < arb(k+1)/s
    print(f"{label} in ({k}, {k+1}) / 10^{decimals}")


# z(t)^2 >= t for t>=10 follows from the Mills lower bound at sqrt(t).
x = arb(10).sqrt()
assert 2*x/(1+x*x)/(2*arb.pi()).sqrt() * arb(5).exp() > 1
assert G(arb(195)/100) > arb(5)/100
show("336 G(1.95)", G(arb(195)/100), 10)

# 332-334. exponents of T = log(m).
rate = F(1, 200)
u = F(3, 5)
noise = F(59, 100)
delta = F(49, 50)
cost = F(1, 10)
assert u-noise == F(1, 100) and u/2 > F(1, 4)
early = cost + 2*u-2
late = cost - 2*noise + 2-2*delta
assert (early, late) == (F(-7, 10), F(-26, 25))
union = early+u+3*rate, late+1+3*rate
assert union == (F(-17, 200), F(-1, 40))
assert delta-1+2*rate == -2*rate
print("332 variance powers:", str(early), str(late))
print("332 grid powers:", *map(str, union))

# 335. Exact entries for the three directions and two simplex blocks.
# Scale T is a free integer for this finite identity test.
def directions(j, k):
    return F(1) if j % 3 == k % 3 else F(-1, 2)


pairs = 0
for m in range(6, 97, 6):
    n = m//2
    T = 9
    for j in range(m):
        sums = [0, 0]
        for k in range(m):
            s = 0 if j//n != k//n else 1 if j == k else F(-1, n-1)
            r = (directions(j, k)+(T-1)*s)/T
            assert (r == 1) == (j == k)
            sums[k//n] += r
            pairs += 1
        assert sums == [0, 0]
print("335 exact matrix entries with two block sums checked:", pairs)

# 336-337. Uniform threshold gap and ratios for the pair deficit.
r = arb(545)/1000
z = arb(1)/4
gap = r*(arb(98)/100+z).sqrt() - (arb(1)/250+z).sqrt()
assert gap > (arb(8)/1000).sqrt()
show("336 minimum leading gap", gap, 10)
assert 1-F(98, 100)-2*rate == F(1, 100)
assert F(8, 1000) > rate > F(1, 250)
p = F(55, 100)
assert (1-p)/(1+p) == F(9, 31)
assert (F(1, 3)-F(9, 31))/4 == F(1, 93) > F(2, 250)

# 337. The same formulas work with arbitrary finite repeat counts.
cases = 0
for n in range(2, 44, 2):
    signs = [1]*(n//2)+[-1]*(n//2)
    assert sum(signs) == 0 and sum(x*x for x in signs) == n
    for k in range(1, 9):
        d = 3*(n+10)
        m = n*k+d
        a = F(57, 100)-F(43, 100*(d-1))
        b = -F(57, 200)-F(43, 100*(d-1))
        assert F(55, 100) < a < F(59, 100) and -F(59, 100) < b < 0
        assert 1+(d//3-1)*a+(2*d//3)*b == 0
        # 2*a_g = (x_g, sqrt(3)*y_g). Compute the covariance
        # of the common factors from their shared X coordinates.
        directions2 = [(2, 0), (-1, 1), (-1, -1)]
        for i, (x, y) in enumerate(directions2):
            assert x*x != 3*y*y
            for j, (v, z) in enumerate(directions2):
                irr = sum(sig*(x*z+y*v) for sig in signs)
                rat = sum(x*v+3*sig*sig*y*z for sig in signs)
                assert irr == 0 and F(rat, 4*n) == directions(i, j)
        w = F(n*k, m)
        total = n*k*k*m + n*(n-1)*k*k
        assert F(total, m*m) == w*k + w*w*(1-F(1, n))
        cases += 1
print("337 mixed model identities:", cases, "finite parameter choices")

# 338. Exponent budget for interpolation and saturation.
s = F(1, 10**7)
assert 1024*s/3 < 1 and 1024*s/60 < F(2, 10**6)
assert arb(14).log()+1 < 4 and arb(2).log() > arb(69)/100
assert F(4, 10000)-F(1, 1000) < -F(6, 10**5)
assert F(2, 10**6)-F(69, 100*10000) < -F(6, 10**5)
assert F(5, 10**5) > F(2, 10**5)
assert F(1, 1000)+F(2, 10**5) < rate
assert s/10 - F(1, 400000) < 0
print("338-339: interpolation and saturation exponents passed")

# Evaluate Lagrange coefficients at 0 using the product formula.
points = 0
for n in range(1, 49):
    # use nodes n*z_k = 6n+k
    from math import prod, factorial
    nodes = list(range(6*n, 7*n+1))
    weights = [F(prod(-y for y in nodes if y != x),
                 prod(x-y for y in nodes if y != x)) for x in nodes]
    assert sum(weights) == 1
    assert sum(abs(w) for w in weights) <= F((14*n)**n, factorial(n))
    for j in range(1, n+1):
        assert sum(w*x**j for w, x in zip(weights, nodes)) == 0
        points += 1
print("338 exact interpolation, positive monomial degrees:", points)

# 339. Fourth moment of (G^2-1)/sqrt(2), evaluated by the Gaussian recurrence.
moments = [1]
for j in range(1, 5):
    moments.append((2*j-1)*moments[-1])
assert moments[4]-4*moments[3]+6*moments[2]-4*moments[1]+1 == 4*15
assert moments[2]-2*moments[1]+1 == 2

# A finite ball-arithmetic check of the counting formulas in the example.
# Use T=log m, no m-dimensional matrix is formed.
def compare_averages(n):
    m = n**3
    T = arb(m).log()
    ell = T.log()
    regular = m-n
    sizes = [regular//3 + int(j < regular % 3) for j in range(3)]
    same = sum(x*(x-1) for x in sizes)
    other = regular*(regular-1)-same
    rho = [arb(1), 1/T, 1/(2*T), 1/T.sqrt(), 1/(2*T.sqrt())]
    counts = [n*n+regular, same, other, 2*n*sizes[0], 2*n*sum(sizes[1:])]
    assert sum(counts) == m*m
    A = sum(k*(T*2*r/(1+r)).exp() for k, r in zip(counts, rho))/(m*m)
    v = sum(k*r**2 for k, r in zip(counts, rho))*(T/m)**2
    assert A < 1+arb(2).exp()+arb(n*n)/m+2*n*(2*T.sqrt()).exp()/m
    assert v > arb(regular*(regular-1))/(4*m*m)
    return T, ell, A, v


for n in [8, 10, 11, 17, 51, 124, 2**12, 2**25, 2**96]:
    compare_averages(n)
print("339 fourth moment and example counts: passed (9 sizes)")
