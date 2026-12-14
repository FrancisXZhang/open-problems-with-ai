"""Arb enclosures for the constants in Notes 555 and 556."""
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 192
pi = arb.pi()
root = arb(2).sqrt()


def z(p):
    return root * (1-p).erfinv()


def G(x):
    return (x/root).erfc()


def g(x):
    return (2/pi).sqrt() * (-x*x/2).exp()


def check(name, x, lo, hi):
    assert arb(lo) < x < arb(hi), (name, x)
    print(f"{lo} < {name} < {hi}")


def planar():
    s = (pi*2/9).sin()
    m = s*z(arb(3)/10)-z(arb(6)/10)-z(arb(9)/10)
    slope = 1/g(arb(0))-s/(3*g(z(arb(3)/10)))
    check("40-degree margin at 0.9",m,"0.01614","0.01615")
    check("lower bound on planar derivative",slope,"0.79","0.80")


def almost():
    level = arb(9)/10
    wlo, whi = arb(3)/10, arb(37)/100
    ell, eps = arb(4)/5, arb(2)/100
    lo,hi = arb(39)/100, arb(7)/10
    assert 80-2 == 2*39  # exact endpoint in hundredths
    assert (1+eps)**2 < 2*ell**2 and ell**2-1+(ell-eps)**2 > 0
    assert 1-(ell-eps)**2/2 < hi
    a,b,u,v = z(level),z(level*(1-whi)),z(whi),z(level*whi)
    margin = ell*v-b-a
    slope = 1/g(arb(0))-ell*whi/g(v)
    loss = G(margin/eps)
    check("residual margin at 0.9",margin,"0.07633","0.07634")
    check("lower bound on residual derivative",slope,"0.660","0.661")
    check("upper bound on loss divided by 1-alpha",loss,"0.000135","0.000136")
    small,large = (x*x/(2*(1-x*x)) for x in (lo,hi))
    H = u*u*(1-a*a/(1-hi*hi))-a*a-b*b
    check("H",H,"0.435","0.436")
    gain = level*wlo*wlo*wlo/(1-wlo)*(-large*(a*a+b*b)).exp()*(1-(-small*H).exp())
    check("lower bound on gain divided by 1-alpha",gain,"0.001126","0.001127")
    assert 3*(gain-loss) > arb("0.0029")
    rho = -arb(49994)/100000
    assert 1-rho>0 and 1+2*rho>0 and 3+6*rho<eps**2
    print("All three margins sum to more than 0.0029 times 1-alpha.")
    print("The equicorrelation example is positive definite and meets the residual bound.")


if __name__=="__main__":
    planar()
    almost()
