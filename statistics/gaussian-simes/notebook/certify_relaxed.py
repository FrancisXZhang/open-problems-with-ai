"""A lower bound for the angle-marginal relaxation only. NOT joint Gaussian.
Numerical angles choose the multiplicities, Arb certifies the whole distribution.
"""
from math import pi
from fractions import Fraction
from functools import lru_cache
import numpy as np
from scipy.special import ndtri
from flint import arb,ctx
ctx.prec=150

def pick(n,m):
    # Floating point chooses a feasible design, but no part of the certificate
    # uses the optimality or numerical accuracy of that design.
    k=np.arange(1,m+1,dtype=np.float64)
    z2=ndtri(k/(40*m))**2
    ks=[]
    for j in range(0,n,128):
        theta=(pi/(2*n))*(np.arange(j,min(j+128,n))+.5)
        c2=np.cos(theta[:,None])**2
        h=(np.exp(-.5*z2/c2)-.00495)/k
        ix=h.argmax(axis=1)
        ks.extend(int(r+1) if row[r]>0 else m for row,r in zip(h,ix))
    return ks

def certificate(n,m):
    ks=pick(n,m)
    @lru_cache(None)
    def z2(k):
        return (1-arb(k)/(20*m)).erfinv()**2
    # Each fully used cell of angular measure 1/n, with k selected slots,
    # consumes m/(nk) of the total scenario probability. The last can be split.
    def ball(x):
        return arb(x.numerator)/x.denominator
    left=Fraction(1)
    mass_used=Fraction(0)
    lower=arb(0)
    step=arb.pi()/(2*n)
    for j,k in enumerate(ks):
        if not 1<=k<=m:raise ArithmeticError('invalid multiplicity')
        share=min(left,Fraction(m,n*k))
        left-=share
        mass_used+=share*Fraction(k,m)
        if j+1<n:
            c=((j+1)*step).cos()
            if not c>0:raise ArithmeticError('angle')
            lower+=ball(share)*(-z2(k)/(c*c)).exp()
        if not left:break
    if left or not 0<mass_used<1:raise ArithmeticError('allocation')
    if not lower>arb(5365)/100000:raise ArithmeticError(lower)
    print('Relaxation only. m',m,'angular cells',n,'last cell',j+1,
          'scenario mass 1, used marginal mass',ball(mass_used).str(15),
          'certified lower sum',lower.str(21),flush=True)

if __name__=='__main__':
    certificate(32768,1024)
