"""Outward interval comparisons for note 77. Constants are rational inputs."""
from flint import arb as A, ctx
ctx.prec=192

def check(name,x,y):
    x,y=A(x),A(y)
    if not x < y: raise ArithmeticError((name,x,y))
    print(name, x.str(16), "<",y.str(16))

def phi(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()

def G(x):
    return (x/A(2).sqrt()).erfc()

L=A(41)
e=A(1).exp()
q=A(".15")
# n >= 1e18, K <= .4 log n
check("L",L,A(10**18).log())
check("ceil",A(3)/8+1/L,A(".4"))
check("a threshold",A(".05"),(-L/2).exp()*e**41/(3*L.sqrt()))
check("lambda",A(".4")*L*A(".05")*(-L).exp(),G(A(5)))
check("quantile separation",A(".6")*(1+A("1.6")/36),A(2).log())
check("derivative",A(".89"),A(".9")*(1-(-2*A(".9")*36).exp()))
check("small x loss",A(".02"),(1-(-A(".25")).exp())*A(".35")*A(".89")*phi(A(".6")))
check("large x loss",A(".02"),(1-(-A(".2")).exp())*A(".4")*A(".89")*phi(A(0)))
check("large x conversion",1,((A(".5")-A(1)/19)*L).exp()/(A(2).sqrt()*L))
check("large x monotone",1/(2*L),A(".1")-A(1)/19)
r=A("1.5")*e/20
check("forced failures",2*(A(".1")+r*r/(1-r)),A(".4"))
d=7*L*(-L).exp()
check("small covariance",d,A(".005"))
check("density ratio effect",(d*(3+L)).exp(),A("1.01"))
check("q at .05",A("1.01")*e*A(".05")**A(".99"),q)
a=4*(-L).exp()
check("grid density",32*(1+A(1)/25)**2*2*(2*a*L).exp()/(1-a*a).sqrt(),A(80))
check("1.99 exponent",2*a,A(".01"))
check("log 20",A(20).log(),A(3))
check("monotone level",1/L,A(".89"))
check("rank power 1",A(".5")+A(3)/8*q.log(),0)
check("rank power 2",A("1.5")+A("1.5")*q.log(),0)
corr=80*A(".4")**4*L**A("4.5")*(1+3/L)*A(".05")**A(".89")*(-L/2).exp()
tail=2*A(20)**A("1.1")*(q/(1-q)*((A(".5")+3*q.log()/8)*L).exp()
                       +((A("1.5")+3*q.log()/2)*L).exp())/L.sqrt()
check("correlation cost",corr,A(".0035"))
check("rank cost",tail,A(".0003"))
check("sum plus retained margin",corr+tail+A(".002"),A(".006"))
