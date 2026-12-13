"""Arb certificate of the sufficient bounds in note 52. Tested with python-flint 0.9.0."""
from fractions import Fraction as Q
from flint import arb,ctx
ctx.prec=160

def ball(x):
    q=Q(x)
    return arb(q.numerator)/q.denominator
def z(t):
    return arb(2).sqrt()*(1-ball(t)).erfinv()
def phi_cdf(x):
    return (-x/arb(2).sqrt()).erfc()/2

def certify(t1,t2,s,r1sq,r2sq):
    t1,t2,s,u,v=map(Q,(t1,t2,s,r1sq,r2sq))
    assert min(t1,t2,s)>0 and t1+t2+s<1 and min(u,v)>=0 and u+v<=1 and max(u,v)<1
    t=t1+t2
    a=t+s
    m=min(1-a,Q(1,2))
    delta=z(t)-z(a)
    B=ball((2-t)*(1-m))
    hit=[]
    for r2,x in [(u,t1),(v,t2)]:
        r=ball(r2).sqrt()
        sig=(1-ball(r2)).sqrt()
        h=r*(z(x)-z(a))-(z(x+s)-z(a))
        other=r*delta
        if h<other:
            h=other
        elif not h>other:
            raise ArithmeticError("undetermined ordering of the two error bounds")
        B+=h/((2*arb.pi()).sqrt()*sig)
        if r2:hit.append(phi_cdf((z(x)-r*z(s))/sig))
    assert hit
    B+=hit[0]  # first term bounds the minimum from above
    print('masses',t1,t2,s,'squared correlations',u,v)
    print('bound on increment / s',B.str(20),'lower bound on gap',(ball(s)*(1-B)).str(19))
    return B

def family():
    """Uniform envelope over masses and correlations in note 52 section 4."""
    alpha=Q(1,20)
    s=Q(1,10000)
    w=Q(1,5)
    x=(alpha-s)*w
    y=(alpha-s)*(1-w)
    lo=ball('9/10')
    hi=ball('97/100')
    lim2=(1-lo**2).sqrt()
    a=z(alpha)
    first=ball((2-(alpha-s))*Q(1,2))
    bound=first
    for r in (hi,lim2):
        h1=r*(z(alpha-s)-a)
        h2=r*(z(y)-a)-(z(y+s)-a)
        if not h2<h1:raise ArithmeticError("unclear maximum")
        bound+=h1/((2*arb.pi()).sqrt()*(1-r*r).sqrt())
    bound+=phi_cdf((z(x)-lo*z(s))/(1-lo*lo).sqrt())
    print('family at alpha 1/20', 'increment / s <=',bound.str(22))
    if not bound<ball('0.994'):raise ArithmeticError("insufficient envelope")

if __name__=='__main__':
    for pars in [('3/10','3/10','1/100','1/2','1/2'),
                 ('3/10','3/10','1/200','1/2','1/2'),
                 ('3/10','3/10','1/200','49/100','49/100'),
                 ('1/5','1/2','1/200','16/25','9/25'),
                 ('499/20000','499/20000','1/10000','81/100','19/100')]:
        b=certify(*pars)
        if not b<1:raise ArithmeticError("inconclusive bound")
        if pars[0]=="499/20000" and not b<ball("0.98"):raise ArithmeticError("5% test")
    family()
