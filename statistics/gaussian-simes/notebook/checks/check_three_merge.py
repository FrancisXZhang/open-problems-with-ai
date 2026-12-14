"""Enclose two pointwise merging inequalities for three equally weighted tests."""
from flint import arb, ctx
from functools import lru_cache

assert __debug__
ctx.prec = 90
ZERO, ONE = arb(0), arb(1)
HALF_PI, SHIFT = arb.pi()/2, ONE/5
ROOT_TWO = arb(2).sqrt()
G0 = (2/arb.pi()).sqrt()

@lru_cache(None)
def thresholds(i):
    return [None] + [ROOT_TWO * (arb(i*k)/600000).erfcinv() for k in (1, 2, 3)]

@lru_cache(None)
def secant(i, shifted=False):
    angle = arb(i)/100000 + (SHIFT if shifted else ZERO)
    if angle >= HALF_PI:
        return None
    assert angle < HALF_PI
    return 1/angle.cos()

def chi(z, sec):
    if sec is None or z is None:
        return ZERO
    x = z*sec
    return (x/ROOT_TWO).erfc() + G0*x*(-x*x/2).exp()

def verify(k):
    counts = [0]*3
    todo = [(10000, 180000, 0, 157080)]
    while todo:
        lo, hi, begin, end = todo.pop()
        small, large = thresholds(hi), thresholds(lo)
        sec = secant(begin)
        if sec is None or (sec*sec-1)*small[k+2]**2 >= 2:
            counts[0] += 1
            continue
        residual = 2*chi(small[k+1], sec) - chi(large[k+2], secant(end))
        if residual < chi(large[k], secant(end)):
            counts[1] += 1
        elif residual < chi(large[k+2], secant(end, True)):
            counts[2] += 1
        elif hi-lo > end-begin:
            mid = (lo+hi)//2
            assert lo < mid < hi
            todo.extend([(lo, mid, begin, end), (mid, hi, begin, end)])
        else:
            mid = (begin+end)//2
            assert begin < mid < end, (lo, hi, begin, end)
            todo.extend([(lo, hi, begin, mid), (lo, hi, mid, end)])
    print('k =', k, 'convexity, drop both, keep both:', *counts)

if __name__ == '__main__':
    assert arb(157080)/100000 > HALF_PI
    for k in (0, 1):
        verify(k)
