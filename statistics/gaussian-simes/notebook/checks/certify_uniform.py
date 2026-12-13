"""Point checks for the dimension-free strong-correlation sufficient condition in note 20.
Only exact rational inputs and Arb (python-flint 0.9.0) arithmetic. The level interval
and unrestricted numbers of Gaussian coordinates are handled analytically.
"""
from fractions import Fraction
from flint import arb,ctx
ctx.prec=240
rt=arb(2).sqrt()
norm=1/(2*arb.pi()).sqrt()
ln2=arb(2).log()
def ball(q):
    u=Fraction(q)
    return arb(u.numerator)/u.denominator
def G(x):
    return (x/rt).erfc()
def check(c0,alpha0,beta0,tau0):
    c,alpha,beta,tau=map(ball,(c0,alpha0,beta0,tau0))
    a=rt*(1-alpha).erfinv()
    b=rt*(1-alpha*beta).erfinv()
    s=(1-c*c).sqrt()
    r=c.sqrt()
    kappa=(1/r-1)*ln2
    lam=c/(1-c)
    X=(b+s*tau)/c
    A=a*a/2
    gamma=(A*s*s).min(1-(-A*s*s/(c*c)).exp())
    loss=G(X)*(gamma/2-G(tau)/(1-beta))
    error=(16*ln2*norm/(r*a))*(1+(1+1/(2*a*a))/lam+1/(2*(a*lam)**2))*(-(a*a-kappa)/(1-c)).exp()
    cond=[c>ball('1/2'),c<1,alpha>0,alpha<1,beta>0,beta<1,tau>0,
          tau*norm*(-tau*tau/2).exp()>G(tau),
          a*a>2,(b+s*tau)/a < 2*c*c/(1-c),
          loss>error,error>0]
    if not all(cond):raise ArithmeticError(c0,alpha0,cond,loss,error)
    print('c',c0,'alpha0',alpha0,'beta',beta0,'tau',tau0,'same margin',
          loss.str(13),'mixed',error.str(13),'ratio',(loss/error).str(9),flush=True)
if __name__=='__main__':
    for row in [('0.85','0.15','0.72','2.36'),('0.8','0.1','0.63','1.95'),
                ('0.75','0.05','0.54','1.56'),('0.7','0.01','0.44','1.26'),
                ('0.65','0.001','0.42','1.2'),('0.6','1e-6','0.43','1.2'),
                ('0.55','1e-20','0.44','1.2')]:
        check(*row)
