"""Validated probability and pair deficit for the 1001-test example.

The quadrature remainder and the p-value partition are proved in Note 276.
The nodes are used as exact dyadic midpoints. All moment errors through
degree 39 are thus verified even without exactness of Gaussian quadrature.
"""
from fractions import Fraction as F
from flint import arb, ctx

ctx.prec = 200
alpha = F(1,20)
s = alpha/1001
t = 500*s
two = arb(2).sqrt()
five = arb(5).sqrt()
normalizer = (2*arb.pi()).sqrt()
degree = 40


def ball(q):
    q = F(q)
    return arb(q.numerator)/q.denominator


def z(q):
    return two * ball(q).erfcinv()


def phi(x):
    return (-x*x/2).exp()/normalizer


def tail(mu,b):
    return (((b-mu)/two).erfc()+((b+mu)/two).erfc())/2


def nodes(n):
    rule = []
    for i in range(n):
        a,b = arb.legendre_p_root(n,i,weight=True)
        a,b = a.mid(),b.mid()
        assert -1<a and a<1 and 0<b
        rule.append((a,b))
    for j in range(degree):
        true = F(0) if j % 2 else F(2,j+1)
        estimate = sum(w*(x**j) for x,w in rule)
        assert abs(estimate-ball(true)) < ball('1e-45')
    return rule


def grid(a,b,panels,rule):
    r = (b-a)/(2*panels)
    assert r>0 and r<ball('0.25')
    result = []
    for i in range(panels):
        center = a+(2*i+1)*r
        for x,w in rule:
            y = center+r*x
            result.append((y,2*r*w*phi(y)))
    return result


def probability(n):
    rule = nodes(n)
    p = [F(1),alpha,2*t,t+s,t]
    bounds = [arb(0),z(alpha),z(2*t),z(t+s),z(t)]
    assert bounds[-1] < 3
    cells = [grid(bounds[i],bounds[i+1],4 if i==0 else 1,rule) for i in range(4)]
    thresholds = {q:3*z(q) for q in (alpha,t+s,s)}
    gain = arb(0)
    for i in range(4):
        for j in range(i+1):
            if max(p[i],p[j]) <= 2*t:
                continue
            q = alpha if max(p[i],p[j])<=alpha else (t+s if min(p[i],p[j])<=t+s else s)
            b = thresholds[q]
            block = arb(0)
            for x,wx in cells[i]:
                for y,wy in cells[j]:
                    block += wx*wy*(tail(2*(x+y),b)+tail(2*(x-y),b))/2
            gain += block*(1 if i==j else 2)
    inc = arb(0)
    for i in range(4):
        q = t+s if p[i] <= t+s else s
        for x,wx in cells[i]:
            inc += wx*tail(2*x/five,thresholds[q]/five)
    pad = arb(0,'1e-18')
    gain += pad
    inc += pad
    prob = ball(2*t)+gain
    gap = ball(s)-gain
    pair = 2*(ball(s)-inc)
    ratio = pair/gap
    return {'F':prob,'gap':gap,'D2':pair,'D2/gap':ratio}


def report(name,x):
    # Fixed decimal endpoints, independently checked before printing.
    digits = 12 if name=='D2/gap' else 16
    a = int((x*(10**digits)).mid().floor().unique_fmpz())
    lo,hi = F(a-1,10**digits),F(a+2,10**digits)
    assert ball(lo)<x and x<ball(hi)
    def decimal(q):
        n = int(q*10**digits)
        return str(n//10**digits)+'.'+str(n%10**digits).zfill(digits)
    print(decimal(lo),'<',name,'<',decimal(hi))


if __name__=='__main__':
    print('level',alpha,'two large weights',t/alpha,'one light weight',s/alpha)
    print('nodes per panel 20 and 24, verified moments 0..39')
    rows = [probability(n) for n in (20,24)]
    for key in rows[0]:
        assert rows[0][key].overlaps(rows[1][key])
        report(key,rows[0][key].union(rows[1][key]))
    # An elementary upper bound for the full rejection probability and
    # a lower bound for the sum of pair deficits, independent of quadrature.
    a,b,c = z(t),z(t+s),z(s)
    def Phi(x):
        return (-x/two).erfc()/2
    fail = Phi((6*a-4*c)/two)
    extra = tail(2*a/five,3*b/five)
    upper_gain = fail+2*extra+2*ball(alpha)
    lower_pair = 2*(Phi((2*c-3*a)/five)-extra)
    assert upper_gain < ball('0.5') and lower_pair > 1
    assert rows[0]['gap'] > ball(s)*(1-upper_gain)
    assert rows[0]['D2'] > ball(s)*lower_pair
    print('analytic checks: gap > s/2, D2 > s')
