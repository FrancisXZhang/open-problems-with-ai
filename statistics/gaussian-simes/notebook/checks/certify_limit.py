"""Ball enclosures for note 14, including very large m.
m=ceil(1/(20 G(x0))), alpha=1/20. Neither m nor a data vector is allocated.
The rank tail is bounded by the monotonicity argument in note 14.
Uses python-flint 0.9.0. Each tested interval is verified at its endpoints.
"""
from flint import arb,ctx
ctx.prec=288
rt=arb(2).sqrt()
normalizer=(arb(2)/arb.pi()).sqrt()

def G(x):
    if x>1000:
        # Avoid enormous-argument erfc loss of precision. For Mills' ratio,
        # the first omitted term encloses the remainder by integration by parts.
        w=1/x
        r=arb(0)
        u=1/(x*x)
        for j in range(14):
            r+=w
            w*=-(2*j+1)*u
        return density(x)*r.union(r+w)
    return (x/rt).erfc()

def density(x):
    return normalizer*(-x*x/2).exp()

def hazard(x):
    return density(x)/G(x)

def increasing_zero(f,left,right,steps=157):
    """Return a bracket for the zero, even if a trial sign is indeterminate."""
    lo,hi=arb(left).lower(),arb(right).upper()
    if not (f(lo)<0 and f(hi)>0):
        raise ArithmeticError(('start',lo,hi,f(lo),f(hi)))
    for _ in range(steps):
        u=((lo+hi)/2).mid()
        val=f(u)
        if val>0:hi=u
        elif val<0:lo=u
        else:break
    if not (f(lo)<0 and f(hi)>0):
        raise ArithmeticError('bracket')
    return lo.union(hi)

def quantile(t,k,x0):
    return increasing_zero(lambda x:k*t-G(x),x0-2,x0+1)

def score(k,t,x0):
    if k<3:return arb(k)
    z=quantile(t,k,x0)
    def balance(l):
        a,b=z-l,z+(k-1)*l
        return z*(G(a)-G(b))-density(a)+density(b)
    # Strict convexity gives a unique sign change for the positive lengths.
    l=increasing_zero(balance, arb(1)/(8*x0),arb(2)/x0)
    a,b=z-l,z+(k-1)*l
    if not (l>0 and a>0):raise ArithmeticError('not feasible')
    # At the optimum the middle scores have conditional mean 1/k.
    # This formula differs from the tangent-line method of certify_ramps.py.
    return (G(a)+(k-1)*G(b))/(k*t)

def limit(t,k,x0):
    z=quantile(t,k,x0)
    a=increasing_zero(lambda v:hazard(v)-z,x0-3,x0+1)
    return G(a)/(k*t)

def test(x0):
    p=G(arb(x0))
    t=p.union(p/(1+20*p))
    if not t>0:raise ArithmeticError('tail')
    K=8*x0.bit_length()+4
    if not 20*K*p<1:raise ArithmeticError('too few ranks')
    vals=[score(k,t,x0) for k in range(1,K)]
    i=0
    # Find a possible winner, then prove that every competitor is strictly lower.
    for j,v in enumerate(vals):
        if j!=i and v>vals[i]:i=j
    for j,v in enumerate(vals):
        if j!=i and not v<vals[i]:raise ArithmeticError(('overlap',x0,i+1,j+1,v,vals[i]))
    top=vals[i]
    tail=limit(t,K,x0)
    if not tail<top<limit(t,1,x0)<arb(1).exp():raise ArithmeticError(('tail',x0,top,tail))
    x=quantile(t,1,x0)
    L=x.log()
    rank_delta=(i+1)-4*L-(4*L).log()
    next_term=x**4*(top.log()-1+1/(2*x*x))+(4*L).log()
    print('x0',x0,'K',K,'max rank',i+1,'ratio',top.str(22),
          'rank offset',rank_delta.str(9),'next term',next_term.str(10),flush=True)

if __name__=='__main__':
    for x0 in [16,32,128,512,2048,8192,32768,65536]:
        test(x0)
