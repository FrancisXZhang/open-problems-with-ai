"""Arb and acb checks for the three-line bound and dimension-free transfer.
The proof for all weights is analytic. This script checks specific cases.
"""
from flint import arb, acb, ctx
from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 160
pi = arb.pi()
root = arb(2).sqrt()
sigma = arb(3).sqrt()/2
norm = (2*pi).sqrt()


def z(t):
    return root * (1-t).erfinv()


def G(t):
    return (t/root).erfc()


def minimum(x,y):
    if x < y:
        return x
    assert y < x
    return y


def part(a,b,u):
    # Probability of acceptance with a specified smallest and largest coordinate.
    # All integrands below are entire. The argument tested by acb.integral
    # never enters a comparison or a branch choice.
    assert 0 < a < b < u
    d = u-b
    def integral(l,h,intercept,slope):
        def f(x,analytic):
            return (-x*x/2).exp()/norm*(G(3*x/(2*sigma))-G((intercept+slope*x)/sigma))
        val = acb.integral(f,l,h)
        assert val.imag.contains(0) and val.real.rad() < arb("1e-32")
        return val.real
    half = arb(1)/2
    if d>a:
        return integral(0,a,b,half)
    assert d<a
    return integral(0,d,b,half) + integral(d,minimum(a,u/2),u,-half)


def sample(den,weights,num=1):
    al = arb(num)/den
    w = [arb(n)/sum(weights) for n in weights]
    a = z(al)
    f = 1-sum(part(a,z(al*(1-w[i])),z(al*w[j])) for i,j in permutations(range(3),2))
    gap = 2*sigma*al**2*(1-(-4*a*a/3).exp())*w[0]*w[1]*w[2]
    assert 0 < f < al-gap < al
    lo = int((f*10**9).floor().unique_fmpz())
    assert lo < f*10**9 < lo+1
    print(f"alpha={num}/{den}, weights proportional to {weights}: {lo} < 10^9 F < {lo+1}")


def radial(a,b,u):
    # By symmetry use a single 30-degree sector for equal group thresholds.
    # If z>=sqrt(2), |d/dtheta exp(-z^2 sec^2(theta)/2)|
    # is at most sup_r r^3 exp(-r^2/2)/a, including the continuous extension.
    assert a > root
    N = 4096
    L = arb(3).sqrt()**3*(-arb(3)/2).exp()/a
    total = arb(0)
    for k in range(N):
        t = (2*k+1)*pi/(12*N)
        r = minimum(u/t.cos(),minimum(b/(pi/3-t).cos(),a/(pi/3+t).cos()))
        total += (-r*r/2).exp()
    return total/N, L*pi/(12*N)


def perturbation():
    al, q = arb(1)/20, arb(1)/2000
    delta = arb(45)/10000
    h = delta*27/5
    a,b,u = z(al)-h,z(al*(arb(2)/3+q))-h,z(al*(arb(1)/3+q))-h
    assert 0<a<b<u
    f = 1-6*part(a,b,u)
    bad = G(h/delta)/q
    L = z(al*q)
    B = z(al/3)
    rho0 = 1-delta*delta/2
    beta = rho0-B/L
    assert L>1 and beta>0
    small = al*(1+1/(L*L))*delta**2/(2*beta**2)*(-(L*beta/delta)**2/2).exp()
    assert 0<small<arb("1e-100")
    mid,err = radial(a,b,u)
    assert abs(f-mid)<err
    for name, v in (("relaxed",f),("bad-weight",bad),("sum",f+bad+small)):
        lo = int((v*10**9).floor().unique_fmpz())
        assert lo < v*10**9 < lo+1
        print(f"{name}: {lo} < 10^9 value < {lo+1}")
    assert mid+err+bad+small < arb("0.0499")
    assert f+bad+small < arb("0.0499")
    print("Both the radial midpoint bound and the conditional integral give F < 0.0499.")


if __name__ == "__main__":
    for level in (2,20,200):
        for w in [(1,1,1),(1,2,7),(1,19,80)]:
            sample(level,w)
    sample(1000,(991,1,8),991)
    perturbation()
