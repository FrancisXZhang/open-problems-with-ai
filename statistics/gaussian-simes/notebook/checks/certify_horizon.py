"""Notes 325-330. Outward bounds, exact integer correlations, no large arrays."""
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Assertions required")

ctx.prec = 256


def n(k):
    return arb(k)/100


def G(x):
    return (x/arb(2).sqrt()).erfc()


def phi(x):
    return (-x*x/2).exp()/(2*arb.pi()).sqrt()


def show(label, x, digits=8):
    m = int((x*10**digits).floor().unique_fmpz())
    assert arb(m)/10**digits < x < arb(m+1)/10**digits
    print(f"{label} in ({m}, {m+1}) / 10^{digits}")


one = arb(1)
T = n(560)
assert (-1-one/(2*T*T)).exp()/(1+1/(T*T)) > one/3
assert (phi(n(130))-phi(arb(4)))/3 > n(4)
posterior = (1-(-one).exp())*n(70)*phi(arb(2))
assert posterior > n(2)
assert 1+one/n(350) < n(130)
assert 2*n(75)*T-1 > 4
assert 1+one/T**2+one/(8*T**3) < 2
show("325 posterior lower bound", posterior)

# 326, case A. Recheck 313-315 with h=19.9.
sigma = n(40).sqrt()
b = n(60).sqrt()
assert sigma*T > n(350) and (1-b)*T > sigma
assert (b-n(34))*T > sigma
assert n(1990)-1-n(5) > 18 and n(1890)/(n(1890)-n(5)) < n(101)
m0 = one+n(14)/10
assert m0/n(1989) < n(51)/10
cost = (m0.log()*3/8+n(3980).log()*5/8).exp()/n(1989)
assert cost < n(51)
assert 2*m0/n(1990) < n(20)
assert n(90)*n(240)*(n(20)-n(51)/10)-n(10)*n(101) > n(18)
assert T+sigma/800 < n(570)
charge = n(24)/10*n(30)**2/36*(-arb(12)).exp()
assert charge > 3*one/10**10
assert (-arb(100)/3).exp()/10 < one/10**12
assert 100*charge-one/10**12 > one/10**8
assert n(4)/10*n(60)*sigma/8-one/10**12 > one/10**8
show("326 earlier cost", cost)
show("326 early gain x 10^10", charge*10**10)
assert n(4)/10/12/8 > 4*one/10**5
assert one/8**6 < one/10**5
print("326: both sets of finite horizon constants passed")

# 327, raw matrix. Bound the worst case for all permitted extensions.
h = arb(20)
S = n(1840)
x = n(340)
r = n(60)
d = n(5)/10
w = n(24)
tau = n(580)/10**100
omega = arb(5)/10**100
eta = one/(16*10**8*S*S)
q = h*G(S)
gap = (r-d)*(S*S-2).sqrt()-x-(2*(1-eta.log())).sqrt()
cutoff = q*eta**2*n(40)/(2*h/eta**2).log()
assert eta > n(180)/10**12 and 8*eta > n(140)/10**11
assert omega < eta/one.exp()
assert G(x) < n(68)/1000 and G(x) < w/(16*h) and gap > n(29)/10
assert eta*q > n(480)/10**86 and omega < eta*q
assert omega+tau/(d*d) < w/2
assert cutoff > n(620)/10**100 and tau < cutoff
assert (one/4-2*one/10**100)/(1+omega) > w
for label, val in [("eta x 10^12", eta*10**12), ("G(3.4)", G(x)),
                   ("partner gap", gap), ("eta q x 10^86", eta*q*10**86),
                   ("tau cutoff x 10^100", cutoff*10**100)]:
    show("327 "+label, val)

# 328-330. Rational inequalities use integer arithmetic where possible.
assert n(10)*(1+(1-n(50)**2)*(1+n(50))/(2*n(50))) < n(50)**2
assert n(270)*n(180).sqrt() > 2+arb(2).sqrt()
assert n(90)*n(180).sqrt() > 1/arb(2).sqrt()
assert 4+89 < 6*108
assert (n(95)**2+2*n(45)**2)*14**2 > 3*72
assert 120*3*n(30) > 32*(1+2)
assert n(50)+(1-n(90)**2)*n(60) < n(90)**2
assert n(60) > n(50)*(1+n(90))/(2*n(90))
count = 0
for k in range(2, 104, 2):
    for g in [4*k+1, 4*k+4, 5*k+1]:
        a = [1]*k+[-1]*k+[0]*(g-2*k)
        for lag in range(g//2+1):
            raw = sum(a[j]*a[(j+lag) % g] for j in range(2*k))
            rhs = 2*k-3*lag if lag <= k else min(0, lag-2*k)
            assert raw == rhs
            if lag <= k//40:
                assert 80*raw >= 77*2*k
            if lag == k//2:
                assert 4*raw == 2*k
            count += 1
print("328-330: scalar bounds and", count, "integer cyclic inner products passed")
