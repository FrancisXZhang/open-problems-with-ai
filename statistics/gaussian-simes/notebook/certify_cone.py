"""Directed interval checks for explicit numerical inequalities of 178. python-flint."""
from fractions import Fraction
from flint import arb, ctx


def rat(s):
    f = Fraction(s)
    return arb(f.numerator) / f.denominator


def verify(prec):
    ctx.prec = prec
    print("Precision", prec, "bits")
    root2 = arb(2).sqrt()
    norm = (2 * arb.pi()).sqrt()
    phi = lambda t: (-(t*t)/2).exp()/norm
    G = lambda t: (t/root2).erfc()
    z = lambda p: root2 * p.erfcinv()
    R = lambda t: 2*phi(t)/G(t)
    log2 = arb(2).log()
    S, a = rat(".03"), rat(".1")
    c = (1-S*S).sqrt()
    def check(tag, u, sign, v):
        if not isinstance(v, arb):
            v = rat(v)
        if not isinstance(u, arb):
            u = rat(u)
        if not ((sign=="<" and u<v) or (sign==">" and u>v)):
            raise ValueError(tag, u, sign, v)
        print(tag, u.str(16), sign, v.str(16))
    r = c.sqrt()
    kappa = (1/r-1)*log2
    lam = c/(1-c)
    beta, tau = rat(".55"), arb(5)
    b = z(beta*G(a))
    check("angle_deg_lower", S.asin()*180/arb.pi(), ">", "1.719")
    check("angle_deg_upper", S.asin()*180/arb.pi(), "<", "1.7195")
    check("tail_comparison", a*a-kappa, ">", 1-c)
    check("tau_condition", tau*R(tau), ">", 2)
    check("derivative_ratio", (b+S*tau)/a, "<", 2*c*c/(1-c))
    x = (b+S*tau)/c
    ga = a*a*S*S/2
    gb = 1-(-ga/(c*c)).exp()
    for ix, gamma in enumerate((ga, gb)):
        A = G(x)*(gamma/2-G(tau)/(1-beta))
        check("A_"+str(ix), A, ">", "4e-7")
    B = (16*log2*phi(arb(0))/(r*a) *
         (1+(1+1/(2*a*a))/lam+1/(2*a*a*lam*lam)) *
         (-(a*a-kappa)/(1-c)).exp())
    check("B_positive", B, ">", 0)
    check("B", B, "<", "1.5e-8")
    check("min_alpha", G(a), ">", ".92")
    check("g_max", 2/norm, "<", ".8")
    check("local_slope", rat(".8")/rat(".92"), "<", ".87")
    check("density_central", phi(rat(".23")), ">", ".38")
    check("density_side", phi(rat("1.5")), ">", ".12")
    root = rat(".96").sqrt()
    tail = norm*G(rat(".225")*root/S)/(2*root*S*S)
    check("tail_rate", tail, "<", "1e-9")
    check("core_weight", rat(".53")-4*rat(".87")*rat(".13"), ">", ".077")
    core = rat(".55")/rat(".02")*G(rat(".13")*c/S)/(S*S)
    check("core_exception", core, "<", ".5")
    central = rat(".5")+rat(".55")/(2*rat(".077")*c*c)
    check("central_loss", central, "<", "4.2")
    good = 1-rat("1e-9")*S*S-S*S/2-G(rat(".085")*c/S)/rat(".04")
    check("good_event", good, ">", ".87")
    check("good_mass", rat(".96")-4*rat(".87")*rat(".085"), ">", ".664")
    check("ordered_pairs", rat(".664")*(rat(".664")-rat(".55")), ">", ".075")
    check("endpoint", rat(".87")-rat(".8")*rat(".08")/rat(".075"), ">", 0)
    check("average", rat(".87")-rat(".8")*rat(".04")/rat(".075"), ">", ".44")
    check("margin_1", rat(".38")*rat(".44")*rat(".08")-rat("4.2")*rat(".08")*S, ">", ".002")
    check("margin_2", rat(".38")*rat(".44")*2-rat("4.2")*S*S, ">", ".002")
    check("time_1", 1/(4*root2*S), ">", 5)
    check("time_2", rat(".92")/(2*S*S), ">", 5)
    check("time_upper", S/(4*root2), "<", ".01")
    lost = 4*rat(".55")*rat("2.5")**2/(32**2*rat(".07")*c*c)
    check("trajectory_loss", lost, "<", ".2")
    check("last_margin", rat(".57")-64*rat("1e-6")-rat("1e-9")-rat("4.2e-12")*S*S, ">", ".569")
    print("All strict inequalities certified.")


if __name__ == "__main__":
    for bits in (160, 320):
        verify(bits)
