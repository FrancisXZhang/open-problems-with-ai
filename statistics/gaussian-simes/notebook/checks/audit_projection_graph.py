"""Alternative arithmetic for Notes 587, 589 and 590. Python standard library."""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt

if not __debug__:
    raise SystemExit("Enable assertions for the arithmetic audit.")

# Unbounded integer endpoints, with one unit equal to 10**(-24).
S = 10**24


class I:
    def __init__(self, a, b=None):
        self.a, self.b = (a*S, a*S) if b is None else (a, b)
        assert isinstance(self.a, int) and isinstance(self.b, int) and self.a <= self.b

    def __neg__(self):
        return I(-self.b, -self.a)

    def __add__(self, y):
        y = box(y)
        return I(self.a+y.a, self.b+y.b)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return (-self) + y

    def __mul__(self, y):
        y = box(y)
        p = [x*t for x in (self.a, self.b) for t in (y.a, y.b)]
        return I(min(p)//S, -((-max(p))//S))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        assert y.a > 0
        return self*I(S*S//y.b, -((-S*S)//y.a))

    def __rtruediv__(self, x):
        return box(x)/self

    def root(self):
        assert self.a >= 0
        return I(isqrt(self.a*S), isqrt(self.b*S)+1)

    def __lt__(self, other):
        return self.b < box(other).a

    def __gt__(self, other):
        return self.a > box(other).b


def box(x):
    return x if isinstance(x, I) else I(x)


def sq(x):
    return x*x


def small(x, y):
    return I(min(x.a, y.a), min(x.b, y.b))


def atan_inv(n):
    s = Q(0)
    for k in range(23):
        s += Q((-1)**k, (2*k+1)*n**(2*k+1))
    lo = s-Q(1, 47*n**47)
    return I(int(S*lo), int(S*s)+1)


pi = 16*atan_inv(5)-4*atan_inv(239)
g0 = (2/pi).root()


def tail(x):
    # Integrate the alternating expansion of exp(-u^2/2), 0 <= x <= 2.
    term = total = x
    half = sq(x)/2
    for k in range(1, 33):
        term = term*half*(2*k-1)/(k*(2*k+1))
        prev = total
        total = total-term if k % 2 else total+term
    return 1-g0*I(prev.a, total.b)


@lru_cache(None)
def z(q):
    lo, hi = 0, 2*S
    # Test exact rational comparisons with bounds for the normal tail.
    for _ in range(45):
        p = (lo+hi)//2
        y = tail(I(p, p))
        if y.a*q.denominator > S*q.numerator:
            lo = p
        else:
            assert y.b*q.denominator < S*q.numerator
            hi = p
    # Confirm both endpoints directly, including the starting bracket.
    assert tail(I(lo, lo)).a*q.denominator > S*q.numerator
    assert tail(I(hi, hi)).b*q.denominator < S*q.numerator
    return I(lo, hi)


def check():
    root2 = I(2).root()
    assert sq(z(Q(1, 19))) > 2
    assert 1000*2*sq(z(Q(3, 19))) > 1062*sq(z(Q(1, 19)))
    assert 1000*17*sq(z(Q(1, 2))) > 2058*sq(z(Q(1, 19)))
    assert 20000*sq(z(Q(3, 16))) > 10013*sq(z(Q(1, 16)))
    assert all((l-1)*sq(z(Q(l, 17))) > sq(z(Q(1, 17))) for l in range(3, 9))
    possible = []
    comparisons = 0
    for n in range(6, 19):
        b = z(Q(1, n))
        c = [None]+[z(Q(j, n))/b for j in range(1, n)]
        p, q, t = c[2:5]
        if n <= 15:
            R = small(t, 1/I(3).root())
            E = small(I(1), 2*sq(q)/(1-sq(R)))
            if n == 9:
                assert sq(q)*(1-sq(t)) > sq(t)
                E = small(E, 2*sq(q)*(1+sq(t)))
            assert 2*sq(q) < E < sq(p)+sq(q)
            a = (E/2).root()-q
            d = a*root2
            assert 1-sq(R) > sq(q) and R*p+d < q
            if 9 <= n <= 12:
                assert d < c[n-2] and a*p < c[n-1]
                assert d < I(n-6).root()*c[n-1]
            else:
                assert d < c[n-1]
        for D in range(4, n//2+1):
            R = small(c[D+1], 1/I(D).root())
            s = (1-sq(R)).root()
            for k in range(D-1, 1, -1):
                T = c[k+1]
                if k*sq(T) > 1:
                    continue
                assert k*sq(T) < 1
                possible.append((n, D, k))
                for j in range(k-1, 1, -1):
                    comparisons += 1
                    if j == k-1 and s*c[j+1] > T:
                        continue
                    assert j*sq(c[j+1])+(k-j)*sq(T) > 1
                l = D-1-k
                excess = T*(small(1/s, ((l+1)/(l+k*sq(T))).root())-1)
                assert excess > 0
                assert T/s + excess < c[k]
                assert 2*sq(excess) < sq(c[n-1])
                assert R*p + root2*excess < c[D]
                assert 2*sq(T) < (1-sq(p))*sq(1+s)
    assert len(possible) == 46 and comparisons == 55
    print(f"Integer interval audit passed for {z.cache_info().currsize} normal quantiles.")
    print("Both endpoint bounds, all degree-three shifts, 46 candidate ranks and 55 rank pairs passed.")


if __name__ == "__main__":
    check()
