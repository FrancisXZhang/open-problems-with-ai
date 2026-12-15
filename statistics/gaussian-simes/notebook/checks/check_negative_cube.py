"""Bounds for independent Gaussian triples with unequal negative correlations."""
from fractions import Fraction as F
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 128
root = A(2).sqrt()
a = A(39)/20
beta = A(9)/50
rho = A(1)/5


def ball(f):
    return A(f.numerator)/f.denominator


def phi(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()


def G(x):
    return (x/root).erfc()


def lower_slice(r0,r1,s0,s1,b0,b1,p):
    lo,hi,l,h,j,k = [A(x)/100 for x in (r0,r1,s0,s1,b0,b1)]
    t2 = (1-lo)/(1+lo)
    gamma = A(max(s1-b0,b1-s0))/100/(1+lo)
    c = (h+hi*k)/(1-hi*hi)
    sd = (1-(l*l+j*j+2*l*j*lo)/(1-lo*lo)).sqrt()
    L = -p.log()
    X = (a*a+2*L).sqrt()
    m = (gamma*gamma*a*a+2*gamma*c*L+c*c*(X-a)**2).sqrt()
    assert m < a
    C = 1-(G((a-m)/sd)+G(a/sd))/2
    factor = lo/(1-lo*lo).sqrt()*(1-(-2*lo*a*a/(1-lo*lo)).exp())
    return factor*phi(t2.sqrt()*a)*C/(G(a)*(X+1/X))


def iq(lo,hi,s):
    # q in [lo,hi], s the lower cutoff of the integration variable.
    p = ball(s)
    if hi <= s:
        return (-p.log()-1+p)/(1-ball(lo))
    h = ball(hi)
    r = A(1) if hi == 1 else -h.log()/(1-h)
    second = r-p/ball(max(lo,s))
    if lo >= s:
        return second
    return second.min((-p.log()-1+p)/(1-ball(lo)))


def gains():
    pgrid = [800,600,400,250,160,100,62,40,25,15,10,6,4]
    for edges,cert in [
        ([20,22,25], [1294,1226,1137,1044,963,885,811,748,685,621,574,518,477]),
        ([25,28,32,36,40,45,50], [2038,1930,1789,1639,1509,1382,1261,1158,1055,950])
    ]:
        slices = []
        values = []
        for n,c in zip(pgrid,cert):
            data = [lower_slice(lo,hi,j,j+15,k,k+15,A(n)/1000)
                    for lo,hi in zip(edges,edges[1:]) for j in [20,35] for k in [20,35]]
            assert all(d > A(c)/10000 for d in data)
            values.append(c)
        values.append(0)
        for n,x,y in zip(pgrid,values,values[1:]):
            assert x > y
            slices.append((F(n,1000),A(x-y)/10000))
        print('r range in hundredths:',edges[0],edges[-1],'coefficients in 1/10000:',values[:-1])
        def calc(lo,hi):
            return sum(c*iq(lo,hi,s) for s,c in slices)
        assert calc(F(0),F(1,250)) > A(33)/100
        hi = F(1)
        count = 0
        while hi > F(1,250):
            lo = max(hi*F(63,64),F(1,250))
            assert calc(lo,hi) > A(106)/1000*ball(lo)**(-beta), (lo,calc(lo,hi))
            count += 1
            hi = lo
        print('Gain: 0.33 near zero, 0.106 q^(-9/50) in',count,'intervals.')


def loss(panels, exact_mass):
    # The density in the x integral decreases. Bound each cell from above.
    sig = (1-rho*rho).sqrt()
    Ga = G(a)
    right = A(12)
    step = (right-a)/panels
    rest = G((a+rho*right)/sig)/(2*Ga)
    rows = []
    p = A(1)
    for j in range(panels):
        x = a+step*j
        lower = G(x+step)/Ga
        weight = step*rho/sig*phi((a+rho*x)/sig)/Ga
        if exact_mass:
            weight = (G((a+rho*x)/sig)-G((a+rho*(x+step))/sig))/(2*Ga)
        rows.append((p,1-lower,weight))
        p = lower

    def upper(q):
        if q == 0:
            return rest+sum(v*w for _,v,w in rows)
        u = ball(q)
        return rest+sum((p/u).min(v/(1-u)).min(A(1))*w for p,v,w in rows)

    total = 2*upper(F(0))
    print('Panels:',panels,'exact cell masses:',exact_mass)
    assert total < A(273)/1000
    hi = F(1)
    count = 0
    while True:
        lo = hi*F(31,32) if hi > F(1,1000) else F(0)
        g = (A(106)/1000*ball(hi)**(-beta)).min(A(33)/100)
        diff = g-2*upper(lo)
        assert diff > A(44)/1000, (lo,hi,diff)
        count += 1
        if not lo:
            break
        hi = lo
    print('2 L(0) < 0.273, gain minus 2 L > 0.044 on',count,'closed intervals.')


def constants():
    assert G(a) > A(1)/20 and 2*A(250).log() < 3*a*a
    assert (G(a/A(8).sqrt())+G(a*A(8).sqrt()))/2 < A(1)/4
    assert 5*a*a/16 > 1
    assert a*a*rho*(1+rho)/(1-rho) > 1
    for r in (F(1,5),F(1,2)):
        assert -19+141*r-120*r**2-100*r**3 > 0
    assert beta*(1+1/(a*a)) < A(7)/30
    assert 1/(1-F(11,4)/20) == F(80,69)
    assert F(44,1000)-F(273,1000)*F(11,69) == F(11,23000)
    print('Constants passed. Outside multiplier 80/69, final coefficient 11/23000.')


if __name__ == '__main__':
    gains()
    loss(2048,False)
    loss(3001,True)
    constants()
