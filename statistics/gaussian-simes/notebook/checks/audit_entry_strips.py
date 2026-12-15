"""Independent ball-arithmetic tables and integer cover for the strip estimate.

Requires python-flint 0.9.0. Does not call the C++ program or read its output.
The two orientations are counted separately. All constants are rational.
"""
from flint import arb, ctx
from functools import lru_cache
from itertools import product
from math import isqrt
from collections import Counter

ctx.prec = 104
N = 1 << 14
rt = arb(2).sqrt()
hh = [0]
for j in range(1, 6*N+1):
    cell = ((arb(j)/N/rt).erf()*N).floor().unique_fmpz()
    if cell is None:
        raise ArithmeticError(j)
    hh.append(int(cell))


def low(n, s):
    # floor lower bound on N*B(n/s), B=2 Phi-1 for nonnegative argument
    if n == 0:
        return 0
    if s == 0:
        return N
    return hh[min(6*N, N*n//s)]


def high(n, s):
    if not s:
        return N
    j = (n*N+s-1)//s
    return hh[j]+1 if j < 6*N else N


@lru_cache(None)
def z(p, q, upper):
    # N times two-sided absolute quantile at p/q
    val = rt*(1-arb(p)/q).erfinv()*N
    if p == q:
        return 0
    k = val.floor().unique_fmpz()
    if k is None:
        raise ArithmeticError((p, q))
    return int(k)+int(upper)


def sqrt_hi(w):
    return isqrt(max(0, w))+1


def pieces(lo, hi):
    return ((lo, (lo+hi)//2), ((lo+hi)//2, hi))


def sum_band(u0,u1,v0,v1,tmin,tmax,a,gap,ends,q):
    # u is the coefficient of the conditioned central coordinate.
    # For the truncated input use the simple bound on its density
    # instead of an evaluation of a second normal CDF.
    base = sqrt_hi(N*N-v0*v0)
    cut = (u1*a+N-1)//N

    def probability(t):
        if t < 0:
            loss = high(-t, tmin)
            if u0*gap:
                loss = min(loss, 1+(-t*4*N*N)//(5*u0*gap))
            return -loss
        gauss = low(t, base)
        x = low(t+cut,tmax)
        x += low(t-cut,tmax) if t >= cut else -high(cut-t,tmin)
        return max(gauss,x//2)
    ans = 0
    for y in ends:
        shift = (v1*y+N-1)//N
        if u0==tmin==0 and shift>=q:
            continue
        ans += max(0,probability(q-shift)+probability(q+shift))
    return ans


@lru_cache(None)
def endpoints(T0,strip):
    # Uniform p-value bins. Each strip has mass T/3.
    return [z(T0*(strip*12-i),36*N,True) for i in range(1,13)]


def compare(T,d,u,v):
    t0,t1=T
    lo,hi=d
    u0,u1=u
    v0,v1=v
    a = z(t0,N,True)
    q = (lo*z(t1,3*N,False)//N, lo*z(2*t1,3*N,False)//N)
    tmin = isqrt(max(0,N*N-u1*u1-v1*v1))
    tmax = sqrt_hi(N*N-u0*u0-v0*v0)
    e = N-t1
    sm = 0
    for p,threshold in zip((3,2),q):
        ends = endpoints(t0,p)
        for x0,x1,y0,y1 in ((u0,u1,v0,v1),(v0,v1,u0,u1)):
            sm += sum_band(x0,x1,y0,y1,tmin,tmax,a,e,ends,threshold)
    # Lower bound is (72*e*low(q[0],N)+t0*sm)/(72*N^2)
    numer = 72*e*low(q[0],N)+t0*sm
    return 25*(N*N+hi*hi)**2*numer > 54*hi*hi*N*N*72*N*N


def main():
    # Subdivide in different initial boxes. Discard no admissible face.
    acc = Counter()
    discard = 0
    def blocks(a,b,num):
        return [(a+(b-a)*i//num,a+(b-a)*(i+1)//num) for i in range(num)]
    axes = blocks(0,N,5)
    todo = [(T,d,u,v,0) for T,d,u,v in product(
        blocks(N//4,N,7),blocks(N//10,N,10),axes,axes)]
    while todo:
        T,d,u,v,depth=todo.pop()
        if u[0]>v[1] or u[0]**2+v[0]**2>N**2:
            discard += 1
            continue
        if compare(T,d,u,v):
            acc[depth] += 1
            continue
        if depth>=9:
            raise ArithmeticError((T,d,u,v,depth))
        todo.extend((*child,depth+1) for child in product(
            pieces(*T),pieces(*d),pieces(*u),pieces(*v)))
    print("Arb precision",ctx.prec,"integer scale",N,"strips split into 12 bins")
    print("discharged by depth",sorted(acc.items()))
    print("verified",sum(acc.values()),"excluded by order or norm",discard)
    print("OK")


if __name__=='__main__':
    main()
