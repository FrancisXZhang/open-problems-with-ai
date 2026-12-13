"""Arb interval checks for finite planar sufficient conditions in note 170."""
from flint import ctx, arb
from fractions import Fraction
ctx.prec=192

def q(text):
    x=Fraction(str(text))
    return arb(x.numerator)/x.denominator

def z(p):
    return arb(2).sqrt()*p.erfcinv()

def check(tag, cond):
    if not cond:
        raise ArithmeticError(tag)

def single(alpha,weight,eta):
    a,c,b=z(alpha),z(alpha*weight),z(alpha*(1-weight))
    diff=b-a-2*eta*c
    speed=((a*a-c*c)/2).exp()-2*eta
    check('weight',weight>q('0.5'))
    check('angles',0<eta and eta<=q('0.5'))
    check('cutoffs',diff>0)
    check('speed',speed>0)
    print(*[v.str(14) for v in (alpha,weight,eta,a,c,b,diff,speed)])
    return a,c,b

print('bits',ctx.prec)
print('alpha_min w_min eta a c b gap speed_margin')
for p,w,e in [
        ('.05','.9','.21'),('.05','.8','.149'),('.05','.7','.11'),
        ('.05','.95','.26'),('.05','.99','.38'),('.01','.9','.13'),
        ('.10','.90','.27'),('.20','.90','.38'),('.50','.90','.47')]:
    single(q(p),q(w),q(e))
check('12 degrees',(arb.pi()/15).sin()<q('.21'))
print('angle of 12 degrees passed')
a_min, a_max = z(q('.5')),z(q('.05'))
D=arb.pi()*8/180
check('first merge bound',(1-1/arb(2).sqrt())*a_min/(a_min*a_min+1).sqrt()>D)
g_max_a=(2/arb.pi()).sqrt()*(-a_max*a_max/2).exp()
check('second merge bound',q('.05')*q('.9')/(2*g_max_a)>D)
print('8 degree group diameter passed at both endpoints')
