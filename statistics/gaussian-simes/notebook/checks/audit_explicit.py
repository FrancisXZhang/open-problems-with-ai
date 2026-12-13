"""Rational arithmetic for note 38. No simulation or floating point."""
from fractions import Fraction as F
def check(cond):
    if not cond:raise ArithmeticError("comparison failed")
def exp_gt(k, c, p=0):
    # e^(k a^2) > c a^p for a>=200.
    s=F(k)*40000
    check(2*s>p)
    acc=term=F(1)
    for i in range(1,125):
        term*=s/i
        acc+=term
    check(acc>c*200**p)
    print('Taylor test passed, exponent',k,'factor',c,'power',p)
def rates():
    e=F('.0014')
    g=F('.051')
    r=F('.24')
    b=F('1.102')
    check(1+2*g==b<F('1.05')**2)
    exp_gt(e,10**10,6)
    exp_gt(F('.0002'),3,1)
    check((F('.5')+F('.0002'))/10<g)
    check(100**2*F(22,7)**2*3**3<3000**2)
    check(F('.1289')==F('2.5')*g+e and F('.0779')==F('1.5')*g+e)
    check(2*F('.1289')+F(2,40000)<1)
    check(1+4*F('1.05')<10 and F(11,4)**10*12<10**10)
    A=F('.5')-g-e
    check(A==F('.4476'))
    check(b*F('.05')/F('3.9')+F('.0002')<F('.015'))
    check(b*F('.76')/F('2.48')+F('.0002')<F('.338'))
    T=F('.26')
    P=F('.1289')
    check(A-P-T-e==F('.0573'))
    check(T-e==F('.2586'))
    check(T-P-F('.0779')-e==F('.0518'))
    exp_gt(F('.0518')-g,12)
    T=F('.055')
    check(A-F('.338')-T-e==F('.0532'))
    check(T-e==F('.0536'))
    check(F('.31')**2<1-F('.95')**2)
    exp_gt(F('.0532')-g,36/F('.31'))
    check(b+F(2,40000)<F('1.06')**2)
    check(3/(1+2*r)>2)
    check(2*512*64+F(64,3)*512<10**10)
    check(F(1,2)>F('2.12')/5)
    check(F('.05')*F(1,3)/2>F('.005'))
    check(F('.005')/(3*4*5)==F(1,12000))
    check(3>b*((1+2*r)/(1+r))**2)
    gap=F('1.5')/(1+2*r)-b/(1+r)-2*g
    check(gap>F('.02')>2*e)
    check(F('.05')*(1+F('1.06'))<1)
    check(F('1.5')/F('1.1')-2*g-F('1.222')>2*e)
    exp_gt(F('.06')-g,2)
    exp_gt(F('.06'),298)
    check(F('1.5')/(1+F(2,298))==F('1.49'))
    check(500**2*10*100*8==2*10**9)
    check(F('1.49')*F('.99')-7*g==F('1.1181')>b+2*e)
    print("finite comparisons passed; high-correlation exponent gap:",gap)
if __name__=='__main__':rates()
