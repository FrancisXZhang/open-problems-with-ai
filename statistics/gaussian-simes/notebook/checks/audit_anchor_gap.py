"""Exact scalar checks for Notes 251 to 255. No Gaussian integration is tested."""
from fractions import Fraction as Q
from math import isqrt


def enclose_sqrt(x):
    n = 10**9
    p = isqrt((x.numerator*n*n)//x.denominator)
    lo, hi = Q(p, n), Q(p+1, n)
    assert 0 <= lo and lo*lo <= x < hi*hi
    return lo, hi


def check(label, lo, x, y, hi):
    assert Q(lo) < x <= y < Q(hi), (label, x, y)
    print(label, 'in', (lo, hi))


def block_examples():
    # Rigorous checks of lambda - e_h - 2h on a cover by closed intervals.
    for h, nu, k, top, tau, p in [
        (Q(1, 100), Q(1), Q(1, 4), Q(9, 10), Q(1, 10), Q('0.57')),
        (Q(1, 10), Q(2), Q(1, 3), Q(3, 5), Q(1, 25), Q('0.295'))]:
        _, a = enclose_sqrt(1+h)
        b, _ = enclose_sqrt(1+nu)
        def upper_e(x):
            return max(0, a-x*b)**2/(1-x*x)

        def lam(x):
            return (1-x)/(1+x)

        assert 0 < h < min(nu, Q('0.42')) and k <= top < 1
        assert upper_e(k)+tau < p < min(lam(k)-2*h, (1+nu)/3)
        count = 512
        step = (top-k)/count
        margin = min(lam(k+(i+1)*step)-upper_e(k+i*step)-2*h
                     for i in range(count))
        assert margin > Q('0.03')
        print('block h', h, 'nu', nu, 'p', p, 'intervals', count,
              'uniform gap > 3/100')


def main():
    g, b, r, t = map(Q, ('.937', '.65194', '.115', '.17254'))
    assert Q(14, 15) < g and 9*g*g < 8
    assert 0 < b < g < 1 and 0 < r*r < t < 1
    U = 1+g
    low, high = enclose_sqrt(U)
    assert 1-r*high > 0 and low > r

    def center_pair(z):
        return 1+(z-r)**2/(1-r*r)-b

    ll = 2*U/(1+t)-2*b
    c = 1+2*(1-r)**2/(1+t-2*r*r)
    raw = c+g-2*b
    extra = 1+g-b+(1-r)/(1+r)
    check('center and light', '2.000027', center_pair(low), center_pair(high), '2.000028')
    check('two lights', '2.000058', ll, ll, '2.000059')
    check('raw triple sum lower bound exponent', '1.999897', raw, raw, '1.999898')
    check('extra mass upper bound exponent', '2.07878', extra, extra, '2.07879')
    assert 2*(1+g-b) > Q('2.57')
    # One example of the dimension-free criterion and one with an entropy bound.
    for k, nu, tau, power in [
        (Q(1, 4), Q(1), Q(1, 10), Q(2, 3)),
        (Q(1, 10), Q(1, 4), Q(1, 10), Q(1))]:
        a, _ = enclose_sqrt(1+nu)
        ell = max(0, 1-k*a)**2/(1-k*k)
        assert ell + tau < power and ell < (1-k)/(1+k)
    print('Both example exponent comparisons passed.')
    block_examples()


if __name__ == '__main__':
    main()
