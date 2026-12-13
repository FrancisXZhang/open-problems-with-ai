"""Outward bounds for Notes 313-318. Each decimal comes from an integer ratio."""
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Assertions required")

ctx.prec = 192


def n(k):
    return arb(k) / 100


def show(label, x, digits=8):
    m = int((x * 10**digits).floor().unique_fmpz())
    assert arb(m) / 10**digits < x < arb(m+1) / 10**digits
    print(f"{label} in ({m}, {m+1}) / 10^{digits}")


def G(x):
    return (x / arb(2).sqrt()).erfc()


b = n(60).sqrt()
sigma = n(40).sqrt()
p0 = 1 / (2*arb.pi()).sqrt()
a = n(195)
lam = n(90)
T = n(560)
g = n(34)
q = arb(2)/3
assert n(774)/10 < b < n(775)/10
assert G(a) > n(5)
assert p0 < n(40)
assert p0*b**6/sigma**3 < n(35)
assert p0*b**4/sigma**3 < n(57)
assert p0*b**7/sigma**3 < n(27)
f = (-a*a/3).exp()/a**3
assert n(35)*f < n(14)/10 and n(2)*f < n(1)
assert n(40)*f < n(5) and 19/(19-n(40)*f) < n(101)
assert arb(1014)/1000 / n(1999) < n(51)/10
assert n(57) + n(40)*(q+3/a**2)*arb(1014)/18000 < n(62)
assert n(27)*(1+arb(1)/16)*(q+arb(4)/16) + n(40)*(q+arb(3)/16)*arb(1014)/18000 < n(30)
assert n(40)*(q+3/a**2)/18 < n(4)
print("Scalar bounds passed")
show("G(1.95)", G(a))

# On each scalar band y >= x, y <= t, the weighted derivative of the
# original (unextended) tail is at least the value used in (5) of Note 313.
k = b*p0/(2*sigma)*(1-(-2*b*a/sigma**2).exp())
assert k > n(24)
show("Derivative prefactor", k)
assert arb(1) / a < 2*b-1
assert n(155)/4 < 2*b-1 and n(30) < 2*b-1
assert n(51)/10 < n(54)*G(n(165))
assert n(51)/10 < n(72)*G(n(180))


def band(x, y, cap, w, t, c, target):
    weight = (((1-cap).log()*(x/y)).exp()-(1-cap))/cap
    assert weight > w
    assert 1 <= x < y <= t
    exponent = (t*t/3-n(125)*(n(775)*t/10-x)**2
                -n(25)+n(9675)*x/(100*t)-n(1125)/(10*t*t))
    ratio = n(24)*w*t*t/c*exponent.exp()
    assert ratio > target
    show(f"Band ratio at t={float(t):g}, x={float(x):g}", ratio)


for t in (a, arb(4)):
    band(arb(1), n(165), n(54), n(30), t, n(62), n(105))
for t in (arb(4), T):
    band(n(155), n(180), n(72), n(7), t, n(30), n(340))
band(n(30)*T, g*T, n(80), n(5), T, n(30), n(340))
assert arb(1)/3 > n(125)*(n(775)/10-n(30))**2
print("All three bands passed")

# For h=20 the centered score is negative and increasing at the origin.
fc = G(T/sigma)/G(T)
delta = n(40)*(-T**2/3).exp()/T**3
ell_rate = delta*(q*T+3/T)/(19-delta)
assert fc < delta/19
assert ell_rate*(1-fc) > (T/sigma**2+1/T)*fc
show("F_5.6(0)", fc, 16)
show("delta_5.6 / 19", delta/19, 16)

# Shift exponents and the charge at the earlier threshold.
p = arb(5)/8
bound = g/lam**2 * (1-b*g/2 + 1/(T**2*(1-b*g))) / (1-b/2)
assert bound < p
show("Amplification exponent", bound)
assert (lam-b*g)*T > a
assert (arb(1014)/1000)**(1-p) < n(101)
cost = (arb(40).log()*p).exp()*n(101)/n(1999)
assert cost < n(51)
show("Conditional probability cost", cost)
assert n(51)+2*n(14) < n(80)
assert (n(340)-1)*(n(14)-n(51)/10) > n(18)
assert n(101)+n(18) < n(120)
assert lam*T > 4
ratio = lam*(-(1-lam**2)*T**2/3).exp()
show("Ratio after time change", ratio)
assert ratio < n(13) and n(120)*n(13) < n(18)
print("Shift and integral bounds passed")

# Note 318. Each displayed endpoint is the worst one by monotonicity.
x = arb(3)
assert arb(100).log()*2 > x**2
assert 2*p0/(2*b+1/(2*b*x*x)) > n(40)
assert arb(4)/1000*((n(270)-arb(23)/15)*x*x).exp() > x**4
assert (n(150)**2)/(2*n(35)) > n(310)
assert 2*(1-n(40)*x*x).exp() < arb(1)/4
assert arb(25)+2/x**2 < n(510)**2
assert 2*p0/(n(510)+1/(5*x*x)) > n(15)
assert 3*(n(30)*x*x-1).exp() > x
assert n(10)*((n(1020)-arb(53)/6)*x*x-q).exp() > (n(510)*x)**3
assert (n(80)*x*x).exp()/8 > 14*x*x
assert n(80)*(n(60)*x*x).exp()**(-1) < arb(1)/4
print("Finite weighted inequalities at x >= 3 passed")
