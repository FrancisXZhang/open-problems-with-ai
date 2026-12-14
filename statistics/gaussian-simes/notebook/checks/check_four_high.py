"""Interval checks for removing one group from four two-sided Gaussian tests."""
from itertools import product
from fractions import Fraction
from flint import arb, ctx
from check_three_angles import jobs, D

if not __debug__:
    raise SystemExit("Run with assertions enabled.")
ctx.prec = 120
Q = arb
one, pi, root2 = Q(1), Q.pi(), Q(2).sqrt()
g0 = (2/pi).sqrt()


def g(x):
    return g0*(-x*x/2).exp()


def G(x):
    return (x/root2).erfc()


def Phi(x):
    return 1-G(x)/2


def z(u):
    return root2*u.erfcinv()


def inside(x):
    return 1-G(x)


b, c, d = [z(Q(i)/4) for i in (3, 2, 1)]


def two_bounds():
    # D_r and T_r at masses 1/4,1/4 and 1/4,1/2, from the folded pair.
    def params(i, j):
        # Coincident thresholds have a zero difference at every angle.
        return (i+j)**2/8, Q(0) if i is j else (i-j)**2/8

    par = [params(i, j) for i, j in [(c, c), (c, d), (b, b), (b, c), (b, d)]]
    n = 10000
    assert Q('0.01').sin() < Q('0.01') and Q('1.37').cos() < Q('.20')
    h = one/n
    total_D = total_T = Q(0)
    s0, c0 = Q(0), one
    for k in range(13700):
        t = (k+1)*h/2
        s1, c1 = t.sin()**2, t.cos()**2
        def exp_term(a, b):
            if b == 0:
                return (-a/c1).exp().union((-a/c0).exp())
            top = (-a/c0-b/s1).exp()
            if k == 0:
                return Q(0).union(top)
            return (-a/c1-b/s0).exp().union(top)
        def diff(a, b):
            return exp_term(a, b)-exp_term(b, a)
        cc, cd, bb, bc, bd = [diff(a, b) for a, b in par]
        tmp_D = total_D+(cc-2*cd)*h
        tmp_T = total_T+(bb-bc-bd)*h
        if k >= 100:
            assert total_D.union(tmp_D) > Q('.0025')*pi, k
            assert total_T.union(tmp_T) > Q('.0025')*pi, k
        total_D, total_T = tmp_D, tmp_T
        s0, c0 = s1, c1
    print("Pair deficits D,T > 1/400 on [0.20,sqrt(0.9999)] (13700 angular steps).")


def triple_bounds():
    # Weak residual triples use Note 562, section 1.
    e = Q(2)/5
    A, B = Q(2)/3, one/3
    T = A**(1+e)*(A**e-B**e)/(1-B**e)
    assert T > Q('.328') and T > Q(3)/7*(1-T)
    # Full validity of each row is checked by the three-angle program.
    rows = [(i, j, a, b) for i, j, a, b in jobs() if 4*a <= 3*D <= 4*b]
    assert rows == [(1024, 4096, 74666379, 75810400),
                    (4096, 5632, 74789783, 75409392),
                    (5632, 6656, 74813000, 75008569)]
    assert pi/16 < Q('.2') and (13*pi/32).cos() < Q('.3')
    assert rows[0][0] == 1024 and rows[-1][1] == 6656
    assert all(r[1] == s[0] for r, s in zip(rows, rows[1:]))
    for i, j, a, hi in rows:
        assert Fraction(3, 4)-Fraction(a, D) >= Fraction(187, 100000)
    print("Three-test level 3/4 lies at least 0.00187 above each left endpoint.")


def merge_and_spectrum():
    # Angular cutoff for a four-test pair, including integer multiplicities.
    alpha = Q('.9999')
    assert z(alpha) < Q('.00013') and g0 < Q('.8')
    assert (2/(pi*one.exp())).sqrt() < Q('.485')
    assert alpha/(4*g0) > Q('.30')
    assert (-alpha/(4*Q('.485'))).exp() < Q('.61')
    def H4(r):
        return (1+r*r/2)*(-r*r/2).exp()
    assert H4(Q(3)) < H4(Q(3)*Q('.61'))/4
    assert Q('.10').sin() > Q('.099')
    # Spectral condition for any group sizes when all correlations <= .1.
    v = z(alpha/2)/Q('.7').sqrt()
    assert Q('1.3')/Q('.7')-1 < G(v)/(v*g(v))
    print("Angular merger, weak correlations and four-test quantiles passed.")


def witness():
    # X = max absolute correlation. K bounds other residual correlations
    # in the weak case. The caps restrict the chosen residual observation.
    V = 8*b*c-4*b*b
    M = (8*b*c*(b*b+c*c)-8*b**4)/(3*V)
    a = Q('.00013')
    for row in [
        ('.10', '.20', '.25', '1.156', '.6777', '.00032', '.979'),
        ('.20', '.40', '.30', '1.172', '.688', '.00040', '.916'),
        ('.40', '1', '.30', '1.240', '.731', '.00125', '.25')
    ]:
        lo, hi, K, u, v, gain, sep = map(Q, row)
        assert (1-lo*lo).sqrt()*u+hi*a < d < u
        assert (1-lo*lo).sqrt()*v+hi*a < c < v
        assert hi == one or (1-hi*hi).sqrt() > sep
        p = (u-d)*g(u)
        rect = V/(2*pi)*(-(M+2*(K*u)**2)/(2*(1-K-2*K*K))).exp()
        assert p*rect > gain
        slab = 2*b/(2*pi).sqrt()*(-(b*b/3+(K*u)**2)/(2*(1-K*K))).exp()
        assert p*slab > gain and (v-c)*g(v)*slab > gain
        assert 2*gain > 6*Q('.0001')/sep
    assert Q('.25')-G((b-a)/Q('.25')) > Q('.04')
    assert 2*Q('.04') > 6*Q('.0001')/Q('.099')
    print("Singleton, double and weak triple witnesses and overlap costs passed.")


def near_pair():
    a, lam, goal = Q('.00013'), Q('.84').sqrt(), Q('.00125')
    assert Q('.2').sin() < Q('.2')
    # Attenuated singleton outside the close pair.
    u = Q('1.24')
    mu = Q('.2')*u+Q('.069')
    assert mu < b
    assert (u-d)*g(u)*inside(Q('.069'))*inside((c-mu)/Q('.2')) > goal
    # Attenuated coordinate in the close pair.
    v = Q('.731')
    assert c*Q('.1').tan() < Q('.068')
    assert v+Q('.2')*Q('2.08') < d
    assert Q('.20')*v+Q('.172') < b
    p = (Phi(Q('2.08'))-one/2)*inside(Q('.172'))-(Phi(Q('.068'))-one/2)
    assert (v-c)*g(v)*p > goal
    # Three close directions or a single close pair.
    low, high = Q('.328'), Q('.346')
    assert lam*high+a < b
    assert low*Q('.9996').sqrt()-Q('.02')*Q('.45') > b
    assert high+Q('.02')*Q('.45') < c
    assert (high-low)*g(high)*inside(Q('.45'))**2 > goal
    assert Q('.01') < Q('.2').sin()
    assert (v-c)*g(v)*(Phi(Q('2.08'))-Phi(Q('.068'))) > goal
    print("Near-pair witnesses > 1/800 passed.")


def label_audit():
    # Label l is the number of thresholds missed, capped at 3 for
    # residuals, at 4 for the original tests. Index 0 is the chosen j.
    def rejects(labels):
        return any(x <= k for k, x in enumerate(sorted(labels)))

    count = 0
    for n in (2, 3):
        for labels in product(range(4), repeat=n):
            first, *others = labels
            cases = [
                first == 0 and min(others) >= 2 and (n == 2 or max(others) >= 3),
                first == 1 and sorted(others) == [1]+[3]*(n-2),
                n == 3 and labels == (2, 2, 2),
            ]
            if not any(cases):
                continue
            assert rejects(labels)
            # Other labels cannot decrease and j misses one more threshold.
            for after in product(*(range(l+int(k == 0), 5) for k, l in enumerate(labels))):
                assert not rejects(after+(4,)*(4-n))
                count += 1
    print(f"Checked {count} label transitions including deleted copies.")


if __name__ == "__main__":
    merge_and_spectrum()
    two_bounds()
    triple_bounds()
    witness()
    near_pair()
    label_audit()
