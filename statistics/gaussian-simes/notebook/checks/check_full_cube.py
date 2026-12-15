"""Independent triples with no positive lower bound on the correlations.

Run with Python 3.10+ and python-flint 0.9.0. Only finite inequalities are
checked here. The reduction to these inequalities needs separate review.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 144
one = A(1)
a = A(39)/20
root = A(2).sqrt()


def G(x):
    return (x/root).erfc()


def phi(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()


def constants():
    p = F(1,20)
    first = 3/(1-p)**2
    second = 9*(1+2*p)/(1-p)**4
    assert first < F(3325,1000)
    assert second < F(12155,1000)
    assert F(325,1000)/6 < F(55,1000)
    assert 1-F(55,1000)-2*F(325,1000)/(3*F(39,20)**2) > F(887,1000)
    s = A(365)/100
    assert s.log() > 1
    assert (s.log()-1)*A(3325)/1000 + A(12155)/1000/s < A(432)/100
    # Apply the same second-moment bound at forced mass 2t.
    second2 = 4/(1-p)**2+18*p/(1-p)**3+9*p*(1+2*p)/(1-p)**4
    assert second2 < F(61,10)
    assert A(2).log() < 1
    upper = 2*(A(2).log()-1) + A(61)/20
    assert upper*A(1214)/1000 < A(31)/10
    assert 1+2*(A(3)/2).log()/(a*a) < A(1214)/1000
    assert G(a) > one/20
    assert 2*phi(a)/(a*G(a)) < A(6)/5
    assert 4*phi(one)*6/5 < A(1162)/1000
    assert 1/(a*a) < A(264)/1000
    assert (a*a+2*A(8).log()).sqrt()-a < A(88)/100
    for s,y in [(A(4),132),(A(3)/2,111)]:
        assert (a*a+2*s.log()).sqrt() < A(y)/100*a
    assert 2*A(2).log()-one/4 > A(1136)/1000
    assert A(8).log() > A(7)/4
    assert a*a > A(15)/4 and 2*A(8).log() < A(5)
    # Note 962. Use the small and large w regimes separately.
    X2 = a*a + 2*A(8).log()
    assert X2.sqrt()/(2*a) < A(724)/1000
    assert a*a/X2 > A(477)/1000
    assert F(39,20)**2 > F(19,5)
    for q,goal in [(F(1,2),F(69875,10**6)),
                   (F(724,1000),F(9862712,10**9))]:
        assert F(39,20)**2*q*(1-q)+F(477,1000)*q*q-1 == goal > 0
    assert F(15,4)**2/(5*F(3,4)) == F(15,4)
    assert 3+(F(15,4)-3)*F(1,4) == F(51,16) < F(15,4)
    print("Paired density correction. Threshold ratios and both quadratic endpoints passed.")
    assert (a*a/18)/25/(A(20)**(A(9)/50)) > one/250
    gap = a*(1-A(111)/100*2/3)-A(44)/100
    assert gap > 0 and 1-(G(gap)+G(a))/2 > one/2
    assert F(675,1000)*F(1136,1000)*F(3,4)*F(1,2) > F(1,4)
    for pos in (False,True):
        for j,x in enumerate(LOW[pos],1):
            assert gains(j,8,pos) > A(x)/1000
    print("Normal tails and slopes, threshold ratios and moment checks passed.")


@lru_cache(None)
def gains(h_num,den,pos):
    h = A(h_num)/(2*den)
    extra = A(88)/100*(A(4)/3 if pos else one)
    def C(k):
        gap = a-h*(A(k)/100*a+extra)
        assert gap > 0
        return 1-(G(gap)+G(a))/2
    lo = C(132)*7/8
    hi = C(111)*1136/1000
    assert hi > lo and hi*675/1000 > one/4
    return lo*887/1000+(hi-lo)*675/1000


def cost(r,s,hlo,num,den,weak=False):
    # r and s are lower and upper endpoints for the target correlation.
    # num/den bounds the conditional coefficient after division by h^2.
    cap = A(264)/1000/(hlo*hlo) if hlo > 0 else None
    if den > 0:
        q = A(1162)/1000*num/den
        if cap is not None:
            q = q.min(cap)
    else:
        assert cap is not None
        q = cap
    return A(371 if weak else 216)/100*s/(1-s*s).sqrt()*(-a*a*r/(1-r)).exp()*q


def bound(i,j,k,d,pos):
    u,h = A(i)/(2*d),A(i+1)/(2*d)
    b,c = A(j)/d,A(j+1)/d
    w,x = A(k)/d,A(k+1)/d
    lo,hi = u*b,h*c
    gain = gains(i+1,d,pos)
    if pos:
        def strong(r,s):
            return cost(r,s,u,s,(1-s*s)*(1-s*s-h*h))
        weak = cost(u*lo*w,h*hi*x,u,c,1-h*h-hi*hi,True)
        return gain*(1+b*b)-strong(u,h)-strong(lo,hi)-weak

    def other(r,s):
        return cost(r,s,u,(1+c*s)*(c+s),(1-s*s)*(1-s*s-h*h-hi*hi-2*s*h*hi))
    biggest = cost(u,h,u,c*c,(1-h)*(1-h-2*hi*hi))
    return gain*(1+b*b*(1+w*w))-biggest-other(lo,hi)-other(lo*w,hi*x)



# Use eight lower bounds for each sign. The two rows correspond to h in
# (0,1/16], ..., (7/16,8/16]. They are checked at the right endpoints.
LOW = ((890,871,845,812,770,719,660,595),
       (888,867,837,797,747,687,618,542))


@lru_cache(None)
def exp_upper(t):
    # e^t is at least its degree 10 Taylor polynomial for t >= 0.
    assert t >= 0
    v = F(1)
    for k in range(10,0,-1):
        v = 1+t*v/k
    return 1/v


def rational(i,j,k,d,pos):
    H,K,W = F(i+1,2*d),F(j+1,d),F(k+1,d)
    h,b,w = F(i,2*d),F(j,d),F(k,d)
    g = F(LOW[pos][(8*(i+1)-1)//d],1000)

    def charge(r,s,a1,a2,coef=216):
        # Upper bound for the normalized loss in exact rational arithmetic.
        # sqrt(1+x) <= 1+x/2, applied to x = s^2/(1-s^2).
        scale = F(coef,100)*s*(1+s*s/(2*(1-s*s)))
        c = exp_upper(F(1521,400)*r/(1-r))*scale
        options = []
        if h > 0:
            options.append(F(264,1000)/(h*h))
        if a2 > 0:
            options.append(F(581,500)*a1/a2)
        return c*min(options)

    if pos:
        loss = charge(h,H,H,(1-H*H)*(1-2*H*H))
        loss += charge(h*b,H*K,H*K,(1-(H*K)**2)*(1-(H*K)**2-H*H))
        loss += charge(h*h*b*w,H*H*K*W,K,1-H*H*(1+K*K),371)
        return g*(1+b*b)-loss
    loss = charge(h,H,K*K,(1-H)*(1-H-2*(H*K)**2))
    for r,s in [(h*b,H*K),(h*b*w,H*K*W)]:
        loss += charge(r,s,(1+s*K)*(K+s),(1-s*s)*(1-s*s-H*H*(1+K*K+2*s*K)))
    return g*(1+b*b+(b*w)**2)-loss


def cover(pos,start,method):
    threshold = F(1,4) if method is rational else one/4
    stack = [(i,j,k,start) for i,j,k in product(range(start),repeat=3)]
    count = 0
    volume = F(0)
    deepest = start
    while stack:
        i,j,k,d = stack.pop()
        if method(i,j,k,d,pos) > threshold:
            volume += F(1,d**3)
            count += 1
            deepest = max(deepest,d)
        else:
            assert d < 512,(i,j,k,d,pos)
            stack.extend((2*i+l,2*j+m,2*k+n,2*d) for l,m,n in product(range(2),repeat=3))
    assert volume == 1
    print("Rational" if method is rational else "Arb",
          "positive" if pos else "nonpositive", "start", start,
          "boxes", count, "largest denominator", deepest)


if __name__ == "__main__":
    constants()
    for sign in [False,True]:
        cover(sign,2,bound)
        cover(sign,3,rational)
