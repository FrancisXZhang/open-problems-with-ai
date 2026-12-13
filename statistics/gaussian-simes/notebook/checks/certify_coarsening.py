"""Ball checks for the close group diameter conditions (note 18).
The improved planar test partitions the entire t interval. No optimizer is assumed.
"""
from certify_angular import arb,pi,rt,G,radial,sqrt2pi
from fractions import Fraction
def compute(d,alpha,w,testdeg=None,n=512):
    def ball(q):return arb(q.numerator)/q.denominator
    x=rt*(1-ball(alpha)).erfinv()
    D=arb(d-1).sqrt()
    S,f=radial(d,x)
    h=f*G(x)/(S*sqrt2pi*(-x*x/2).exp())
    if not 0<h<1:raise ArithmeticError(h)
    v=h*ball(w)
    deg=arb(180)/pi
    delta=deg*(((D**2-2*(1-v).log()).sqrt()/x).atan()-(D/x).atan())
    print('d',d,'alpha',alpha,'mass',w,'base degrees',delta.str(13),flush=True)
    if testdeg is None:return
    if d!=2 or not x*x>2:raise ArithmeticError('conditions')
    angle=ball(testdeg)/deg
    # On each [l,r] the right side of the target inequality decreases.
    # The exponential left side decreases as well; use its right end versus
    # the other side's left end, skipping cells whose RHS is already negative.
    smallest=arb(1)
    for j in range(n):
        l,r=arb(j)/n,arb(j+1)/n
        right=1-v*(1+(l/x)**2)
        if right<0:continue
        s=(r/x).atan()+angle
        if not s<pi/2:raise ArithmeticError('angle')
        left=((r*r-(x*s.tan())**2)/2).exp()
        if not left>right:raise ArithmeticError(j,left,right)
        smallest=smallest.min(left-right)
    print('PASS stronger planar degrees',testdeg,'cells',n,'min gap in checked cells',
          smallest.str(9),flush=True)
if __name__=='__main__':
    for w,deg in [(Fraction(1),32),(Fraction(1,2),Fraction(59,5)),(Fraction(1,3),Fraction(77,10)),(Fraction(1,10),Fraction(239,100))]:
        compute(2,Fraction(1,20),w,Fraction(deg),4096)
    for d in [3,4,5,6,10]:
        compute(d,Fraction(1,20),Fraction(1,2))
