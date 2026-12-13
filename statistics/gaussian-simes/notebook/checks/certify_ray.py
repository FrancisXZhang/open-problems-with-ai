"""Rigorous finite upper bounds for the two estimates in note 15.
python-flint 0.9.0, 176 bits. Each quadrature cell has full interval coverage.
"""
from flint import arb,ctx
from fractions import Fraction
ctx.prec=176
rt=arb(2).sqrt()

def normal_tail(x):
    return (x/rt).erfc()

def chi_tail(d,x):
    return (x*x/2).gamma_upper(arb(d)/2,regularized=1)

def upper_rank(d,alpha,eta,n):
    a=rt*(1-alpha).erfinv()
    c=eta*a
    r=(a*a+c*c).sqrt()
    if not a>1 or not 0<c<a or not d>=2:raise ArithmeticError('preconditions')
    # C rises with v, but the truncated normal mass falls. Enclose both
    # independently on each interval. Integrate the chi mass exactly.
    prev=arb(1)
    prev_normal=1-normal_tail(r)/alpha
    prev_C=arb(1)
    total=arb(0)
    for j in range(1,n+1):
        w=c*j/n
        u=eta*j/n
        right=chi_tail(d-1,w)
        normal=1-normal_tail((r*r-w*w).sqrt())/alpha if j<n else arb(0)
        C=(1+u*u)/(1-u*u)
        mass=prev-right
        if not mass>0:raise ArithmeticError(('cell',d,j))
        total+=mass*(prev_C*normal).union(C*prev_normal)
        prev,prev_C,prev_normal=right,C,normal
    return chi_tail(d,r)/alpha+total

def upper_log(m,alpha):
    lo,hi=arb(1),arb(128)
    for _ in range(128):
        mid=(lo+hi)/2
        if normal_tail(mid)>alpha:lo=mid
        elif normal_tail(mid)<alpha:hi=mid
        else:break
    if not normal_tail(lo)>alpha>normal_tail(hi):raise ArithmeticError('tail')
    a=lo.union(hi)
    if not a>1:raise ArithmeticError('preconditions')
    # In (1), use eta=1/2, the log bound for B, and the union bound for p.
    return 1+2*(2*arb(m).log()+2)/((1-arb(1)/4)*a*a)+(1+arb(m).log())*m*normal_tail(a/2)

if __name__=='__main__':
    n=8192
    print('Rank bounds with',n,'cells')
    for d,q,eta in [(2,20,872),(3,20,925),(2,1000,872),(3,1000,925),
                    (4,1000,958),(2,10**10,872),(4,10**10,958),(6,10**10,989)]:
        val=upper_rank(d,arb(1)/q,arb(eta)/1000,n)
        if not 1<val<arb(1).exp():raise ArithmeticError(val)
        print('rank',d,'alpha',Fraction(1,q),'eta',Fraction(eta,1000),
              'RHS/alpha',val.str(10),'RHS',(val/q).str(10),flush=True)
    print('Bounds using only m, alpha and eta=1/2')
    for m,p in [(100,100),(10**6,200),(10**20,1000)]:
        val=upper_log(m,arb(1)/10**p)
        print('m',m,'alpha 10^-'+str(p),'RHS/alpha',val.str(14))
