"""Check numerical constants in notes 146 and 147 with Arb (python-flint)."""
from flint import ctx,arb as A
from fractions import Fraction

ctx.prec=192
def n(x):
    f=Fraction(str(x))
    return A(f.numerator)/f.denominator

def G(x):
    return (x/A(2).sqrt()).erfc()

def require(tag, ok):
    if not ok:
        raise ArithmeticError(tag)
    print(tag,'passed')

pi=A.pi()
L=(2/pi).sqrt()
J=L*A('0.5').exp()
E=lambda x:n(x).exp()
print('bits',ctx.prec)
# Numerical base cases for notes with analytic continuation in d.
require('146 d=2 sphere density',2/pi >= L*A(2).sqrt()/2)
require('146 cap d=2',n(.05)*2/pi/(1-n(.9)**2).sqrt()>E(-3))
require('146 cap d>=3',1-n(.95)**2>n(.31)**2 and n(.05)>E(-4.5) and n(.31)>E(-1.5))
require('146 low',E(-.875)<n(.5))
eta=A(1)/128
require('146 shell',L*eta/2*(-eta**2/2).exp()>A(1)/400)
require('146 large projection',2*(-A(8191)/1024).exp()+(-2*(10-eta**2)).exp()<n(.5))
require('146 shell angular',8/pi>2 and 4/pi>1 and E(10)>400)
require('146 middle small radius',E(2*(10-.25))/(400**2)>1024)
require('146 middle large radius',L*E(-.125)/2>A(1)/3 and L/(2*n(6.25)+2).sqrt()>E(-1.75) and 15-A(16).log()>12)
require('146 middle interval',n(.95)-A(10)/11>n(.04) and 2/pi>n(.6) and 1-n(.95)**2>n(.3)**2)
require('146 middle final',E(16.64)>9*800*A(2).sqrt() and n(.3)*E(8.32)>3*A('1.5').sqrt())
require('147 low',E(-1.5625)<A(1)/3-n(.1))
require('147 high range',(1-L/5)/(pi*L)>n(.335) and 1/(pi*L)<n(.4))
require('147 high short',(1-L*n(.02)*pi)/(pi*L)>n(.375) and n(.75)*E(-.08)*n(.375)>pi*L*n(.1))
require('147 high medium',n(.335)/(2+n(.335)**2)>pi*L/20)
require('147 high long',1-(-2*n(.335)**2).exp()>L/5)
require('147 middle r',G(n(.2))<(-n(.58)**2/2).exp() and G(n(2.5))>E(-4.5))
require('147 near axis',L/A(11).sqrt()>n(.1)+n(.4)/pi)
require('147 second zone',n(.2)*(J*(-n(.3).tan()**2).exp()-2/pi)>n(.1))
require('147 third zone',n(.3).sin()-n(.6)/pi>n(.1) and n(.2).cos()-1+n(.4)/pi>n(.1))
f=lambda r: 1-(n(1.1)-n(.4)/pi)*(-r*r/2).exp()-L*r/5
require('147 last zone',1-n(1.1)*G(n(.2))>0 and f(n(.58))>0 and f(A(3))>0 and (n(1.1)-n(.4)/pi)*n(.58)*(-n(.58)**2/2).exp()>L/5)
