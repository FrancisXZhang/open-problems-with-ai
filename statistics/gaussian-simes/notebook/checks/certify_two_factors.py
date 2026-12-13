"""Outward bounds for the two common Gaussian factors in Notes 310-312.

Use python-flint with assertions enabled. The optional --fine flag refines the partitions.
"""
import sys
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Assertions must be enabled")
fine = __name__ == "__main__" and sys.argv[1:] == ["--fine"]
if __name__ == "__main__" and sys.argv[1:] and not fine:
    raise SystemExit("Usage: python3 certify_two_factors.py [--fine]")
ctx.prec = 256 if fine else 160
one = arb(1)
root = arb(2).sqrt()
p0 = 1/(2*arb.pi()).sqrt()
alpha = one/20
R = arb(285)/100


def G(x):
    return (x/root).erfc()


def upper(x, scale=10**8):
    # Return an integer k for which x < k / scale.
    k = int((x * scale).upper().floor().unique_fmpz()) + 1
    assert x < arb(k)/scale
    return k


def positive_side(B):
    # The maximizer of the positive side has x=R, b=sqrt(B).
    s0 = arb(1959)/1000
    assert G(s0) > alpha > G(arb(2))
    assert R > arb(2)*B.sqrt() and R/B.sqrt() < arb(301)/100
    m = arb(0)
    for k in range(1959,3010):
        l, u = arb(k)/1000, arb(k+1)/1000
        v = (l-R*B.sqrt())/(1-B).sqrt()
        m = m.max((-R**2/2).exp()*G(v)/(2*G(u)))
    return m


def large_cost(t, K, rho):
    u = t*rho
    assert 0 < u < 1
    h = K*(u-1-u.log())
    return (-h).exp()/(1-(-h*(rho-1)).exp())/alpha


def hinge(s, sigma, y):
    h = p0*(-y**2/2).exp()
    Q = G(y)/2
    return (s+1/s)*sigma*(h-y*Q) + sigma**2*((1+y**2)*Q-y*h)/2


def ramp_grid(c, M, steps, B, K):
    q = arb(K)/M
    s = root*(one.exp()*alpha*q).erfcinv()
    sigma = (1-c).sqrt()
    assert s > 0 and one.exp()*alpha*q < 1
    neg = hinge(s,sigma,s/sigma)
    a = []
    for k in range(steps+1):
        x = R*k/steps
        b = (x/s).max(c.sqrt()).min(B.sqrt())
        y = (s-b*x)/(1-b**2).sqrt()
        a.append((hinge(s,sigma,y)+neg)/(alpha*q))
    assert all(u<v for u,v in zip(a,a[1:]))
    return a


def cutoff(x):
    return (5*(R-x)/2).min(arb(23)/20)


def geometry(n, D, N, C, t):
    # Use the left endpoint of each angle cell for an upper bound on cosine.
    d = alpha*C/t
    X = [R*j/D for j in range(D+1)]
    U = [(-x*x/2).exp() for x in X]
    ell = [cutoff(x) for x in X]
    assert 0 < U[-1] < d < 1
    start = max(i for i,u in enumerate(U) if u>d)
    for k in range(n):
        c = (arb.pi()*k/(2*n)).cos()
        row = []
        for j in range(1,D+1):
            # Upper round j*c/D to a mesh point, capped at 1.
            i = min(N, upper(arb(j)*c/D,N))
            assert 0<=i<=N and arb(i)/N >= arb(j)*c/D
            a = None
            if j>start:
                b = 1-ell[j]
                a = (b*U[j-1]).max(b*U[j])
                a += d*ell[j-1]*(-X[j-1]**2*(1-c*c)/2).exp()
                a /= alpha
            row.append((i,U[j-1]-U[j],a))
        yield row


def run(low, high, C100, t100, K, rho100, cases, n=160, D=570, N=4000):
    B, C, t, rho = (arb(v)/100 for v in (high, C100, t100, rho100))
    assert 0 < low <= high < 100 and 0 < t < 1 < rho and K > 0
    pos = positive_side(B)
    cost = large_cost(t, K, rho)
    print("B=%d/100 t=%d/100 K=%d rho=%d/100" % (high,t100,K,rho100))
    print("Positive tail", upper(pos), "large ranks / alpha", upper(cost))
    c0 = arb(low)/100
    neg = G(arb(1959)/1000/(1-c0).sqrt())/(2*alpha)
    assert pos+neg<C
    print("c >= %d/100, positive + negative bound < %d / 10^8, C = %d/100" %
          (low, upper(pos+neg), C100))
    grids = [ramp_grid(arb(c)/100, M, N, B, K) for c,M in cases]
    sums = [arb(0) for _ in cases]
    for row in geometry(n, D, N, C, t):
        for h,A in enumerate(grids):
            v = arb(0)
            m = arb(0)
            for i,w,a in row:
                v += A[i]*w
                if a is not None:
                    m = m.max(a+v)
            sums[h] += m
    for (c,M),s in zip(cases,sums):
        assert low <= c <= high and M > K
        J = s/n
        print("  %2d/100 %10d %10d %10d %10d"%(c,M,upper(J),upper(J+cost),upper(alpha*(J+cost))))
        assert J + cost < 1
        if (high,c,M) == (90,80,10000):
            assert J + cost < arb(96)/100

if __name__ == "__main__":
    mesh = dict(n=240, D=855, N=7200) if fine else {}
    print("Strict upper bounds in units of 10^-8. Columns below each header")
    print("  c          M       angular   total/a      total")
    run(70, 90, 130, 65, 125, 102, [
        (85, 5000), (80, 10000), (75, 20000), (70, 50000)], **mesh)
    run(50, 90, 135, 65, 125, 102, [
        (65, 160000), (60, 500000), (55, 2000000), (50, 10000000)], **mesh)
    run(70, 97, 184, 85, 960, 101, [
        (95, 30000), (90, 50000), (85, 100000), (80, 200000), (70, 1000000)], **mesh)
