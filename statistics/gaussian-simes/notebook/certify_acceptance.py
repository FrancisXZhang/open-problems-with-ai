"""Interval proof of a pointwise failure in note 31. Requires python-flint 0.9.0."""
from fractions import Fraction as Q
from flint import arb, ctx
ctx.prec = 256
def ball(t):
    t=Q(t)
    return arb(t.numerator)/t.denominator
root_two=arb(2).sqrt()
def G(y):
    return (y/root_two).erfc()
def quantile(t):
    return root_two*(1-t).erfinv()
def smaller(x,y):
    if x<y:return x
    if x>y:return y
    raise ArithmeticError("Indeterminate ordering")
def larger(x,y):
    return -smaller(-x,-y)
def require(ok):
    if not ok:raise ArithmeticError("Failed certification")
a=ball('0.1')
x=ball('0.099')
alpha=G(a)
r=[ball('0.05'),ball('94.64556')]
w=[Q('0.02'),Q('0.97999999')]
u=[(1+s*s).sqrt() for s in r]
def share(sign):
    def cutoff(j,q):
        return quantile(alpha*ball(q))*u[j]-sign*r[j]*x
    single=smaller(cutoff(0,w[0]),cutoff(1,w[1]))
    both=larger(cutoff(0,sum(w)),cutoff(1,sum(w)))
    F=G(smaller(single,both))
    C=[G(a*u[j]-sign*r[j]*x) for j in range(2)]
    require(larger(*C)>F)
    j=0 if C[0]>C[1] else 1
    upper=1-C[j]
    middle=(C[j]-larger(F,C[1-j]))/ball(1-w[j])
    bottom=larger(arb(0),C[1-j]-F)/ball(1-sum(w))
    ans=upper+middle+bottom
    print('sign',sign,'C2',C[0].str(16),'C3',C[1].str(16),'F',F.str(16))
    print('conditional share',ans.str(20))
    return ans
if __name__=='__main__':
    print('alpha',alpha.str(18))
    ans=(share(1)+share(-1))/2
    print('paired conditional share',ans.str(20))
    require(ans<ball('0.9995'))
