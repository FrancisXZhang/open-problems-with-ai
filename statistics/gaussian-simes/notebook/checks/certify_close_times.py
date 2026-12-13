"""Outward endpoint bounds for Notes 319-324. No simulation or matrix allocation."""
from fractions import Fraction
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Assertions required")

ctx.prec = 320


def n(k):
    return arb(k) / 100


def show(label, x, digits=8):
    m = int((x * 10**digits).floor().unique_fmpz())
    assert arb(m) / 10**digits < x < arb(m+1) / 10**digits
    print(f"{label} in ({m}, {m+1}) / 10^{digits}")


def G(x):
    return (x / arb(2).sqrt()).erfc()


# 319. Worst endpoints and the lower bound for the gain on a slice.
p0 = 1/(2*arb.pi()).sqrt()
t0 = arb(8)*arb(32).log()/3
assert t0 > 9 and t0*n(175) > 16
assert n(39) < p0 < n(40)
assert (-9*arb(1)).exp()/64 < n(1)
assert 3/n(299) < n(101)
assert n(50)*(1+n(4)/10)/n(299)*(arb(16)/9+arb(3)/16) < n(34)
assert n(75)*p0/2*(1-(-n(75)*36).exp()) > n(14)
assert 1-n(50)*(n(150)+arb(1)/36)-arb(1)/64 > 0
assert arb(5).log()/4 > n(40)
assert n(40)*n(14)*9*64 > 32
show("Minimum sigma^2 a^2", n(175)*t0)
print("319: derivative and log-concave slice endpoints passed")

# 320. Initial interval, Markov bounds, and transfer.
cost = (1+n(4)/10)/n(399)
assert cost < n(26) and cost*4 < n(101)
assert (1+arb(1)/36)/8 < n(13)
assert n(101)*(-n(750)).exp() < n(80)
assert 1+n(4)/10+p0*n(101)/4 < n(112)
assert n(112)/((1-n(13)/4)*n(399)) < n(80)
assert (1+n(4)/10)/(n(80)*4) < n(32)
assert n(80)-n(32) > n(47)
show("Maximum baseline probability bound", cost)
print("320: both starting conditions and shift cost passed")

# 321. All x-dependent endpoints below are worst at x=6 by monotonicity.
x = arb(6)
r = arb(7)/18
assert arb(2).log()-n(50) > n(19)
assert n(19)*4*x**2 > 5
assert 2*p0/(2+1/(2*x*x)) > n(38)
assert n(2)*n(38) > n(7)/10
assert n(7)/10*((1-r)*x*x).exp() > x**4
assert n(250)**2/(2*n(75)) > 4
assert 2*(1-x*x).exp() < arb(1)/8
assert 49+2/x**2 < n(710)**2
assert 2*p0/(n(710)+1/(7*x*x)) > n(10)
assert n(40)*(n(50)*x*x-1).exp() > x
assert n(20)*((20-49*r-n(50))*x*x-2*r).exp() > (n(710)*x)**3
assert (x*x).exp()/8 > 25*x*x
assert 4*(-n(150)*x*x).exp() < arb(5)/8
print("321: early ranks, late ranks, and strict slack passed")

# 322. Use exact integers for model sizes and ratios wherever possible.
g = 10**64
m = 2*(100*g)**132
assert m == 2*10**8712 and m % (2*g) == 0
assert Fraction(2, m) == (Fraction(5, 100)/(5*g))**132
b = n(90)
a = (8*(8/(1-b)).log()/(3*(1-b))).sqrt()
x0 = (2*arb(20*g).log()).sqrt()
cap = G(a)**2/x0**4
norm = b*b/(g-1)+arb(2)/m
assert n(81) < 10**64 * norm < n(82)
assert x0 > a and norm < arb(1)/10**63 and cap > arb(1)/10**60
show("a at b=0.90", a)
show("x0 at g=10^64", x0)
show("10^64 (D+L)", 10**64*norm)
show("10^60 G(a)^2/x0^4", 10**60*cap)
assert -arb(1)/4+arb(3)/14 < 0
print("322: explicit singular model at levels 0.05 to 0.25 passed")

# 323. Uniform constants for kappa in (0, 1/2].
assert (arb(1)/32)**2 < n(1)
assert n(50)/2+n(50)*(1+n(4)/10)/n(99)*(arb(16)/9+arb(3)/16) < 2
assert n(50)*n(1)/n(99)*(2*r+3/x**2) < 1
assert arb(8).log() > 2
assert n(14)*9*64/4 > 20
assert n(4)/10+p0*n(101)/4 < n(12)
print("323: variable level and convex combination constants passed")

# 324. The two rank estimates for h near 1 and the fixed 99% example.
assert G(x) < n(40)
assert x*x/(8*n(40)) > 10
assert n(10)*(n(50)*x*x-1).exp() > x
g = 10**180
m = 2*(100*g)**132
k = n(1)
b = n(90)
a = (8*(8/((1-b)*k*k)).log()/(3*(1-b))).sqrt()
x0 = (2*arb(5*g).log()).sqrt()
cap = k*k*G(a)**2/x0**4
norm = b*b/(g-1)+arb(2)/m
assert m == 2*10**24024 and m % (2*g) == 0
assert Fraction(2, m) == (Fraction(5, 100)/(5*g))**132
assert x0 > a and norm < arb(1)/10**179 and cap > arb(1)/10**174
assert n(80) < 10**180 * norm < n(82)
show("a at b=0.90 and kappa=0.01", a)
show("x0 at g=10^180", x0)
show("log10 of spectral cutoff", cap.log()/arb(10).log())
print("324: explicit singular model at levels 0.05 to 0.99 passed")
