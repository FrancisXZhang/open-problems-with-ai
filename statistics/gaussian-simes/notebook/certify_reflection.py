"""Rigorous interval checks for the two-million-test reflection example in 75.
Run via guard.py with python-flint 0.9.0 on PYTHONPATH. No large arrays.
"""
from math import factorial, comb
from flint import arb as A, ctx
ctx.prec=192
n=10**6
K=6
J=20
alpha=A(1)/20
t=alpha/(2*n)
s=A(n-1)/n
v=A(2*n-1).sqrt()/n
R=A(1)/(n-1)
pi=A.pi()
def z(q): return A(2).sqrt()*(1-q).erfinv()
def phi(x): return (-x*x/2).exp()/(2*pi).sqrt()
def G(x): return (x/A(2).sqrt()).erfc()
def show(k,x): print(k,x.str(18))
def strict(a,b):
    if not a<b: raise ArithmeticError(f"could not verify {a} < {b}")
a=[z(2*j*t) for j in range(1,K+1)]
strict(1,a[-1])
strict(a[0],6)
split=(a[-1]-z((2*K+1)*t))/(2*v)
strict(1,split)
split_error=G(split)
strict(v*split,a[-1])
show("lower threshold a_K",a[-1])
show("split in sd",split)
show("split tail",split_error)

# At rank j>K, use the jth factorial moment up to J, then the Jth.
# For j>=J, C(n,J) (j alpha/n)^J/C(j,J) is largest at j=J.
def base(j): return A(comb(n,j))*(j*alpha/n)**j
tail=sum(base(j) for j in range(K+1,J))+(n-J+1)*base(J)
show("independent rank tail",tail)
# J-dimensional marginal density ratio on [ -b0,b0 ]^J for within-X/Y equicorrelation.
b0=A(12)
rr=A(1)/n
# determinant >= (1-1/n)^J, max eigenvalue <= 1+(J-1)/n
ratio=(1-rr)**(-J//2)*((J-1)*rr*J*b0*b0/2).exp()
large=2*(n*G(b0)+ratio*tail)
show("marginal density factor",ratio)
show("full large-rank bound",large)

# Compare residual law to independence by signed first covariance derivatives.
M=(a[0]+1)/s
delta=2*R*M/(1-R)
vmin=(1-2*R**2/(1-R)).sqrt()
strict(delta,a[-1])
two_sum=sum((-x*x/(2*(1+R))).exp() for x in a)**2/(2*pi*(1-R*R).sqrt())
dratio=2*R*M**2/(1-R**2)
flip=4*(n-2)*delta*sum(phi(x-delta)/vmin for x in a)
error=2*comb(n,2)*R*two_sum*(dratio+flip)+G(1/v)
show("unsigned derivative cost",4*comb(n,2)*R*two_sum)
show("density change factor",dratio)
show("jump change factor",flip)
show("signed interpolation error",error)

def loss(j):
    x=a[j-1]
    mean_h=v*(2/pi).sqrt()
    c=x*(1-s)
    e1=(mean_h+c)/s
    e2=(v*v+2*c*mean_h+c*c)/(s*s)
    e3=(2*v*v*mean_h+3*c*v*v+3*c*c*mean_h+c**3)/(s**3)
    rate=2*phi(x)/(2*j*t)
    # 1-xd <= exp(-xd-d^2/2) <= exp(-xd) <= 1-xd+(xd)^2/2
    low=rate*(e1-x*e2/2)
    high=low+rate*x*x*e3/6
    show("loss lower "+str(j),low)
    show("loss upper "+str(j),high)
    return low,high
l1,h1=loss(1)
lk,hk=loss(K)
p=sum((j*alpha)**(j-1)/factorial(j-1) for j in range(2,K+1))
strict(p,1)
show("forced rank > 1",p)
lower=alpha*(1-h1)-tail-error
upper=alpha*(1-((1-p)*l1+p*lk))+error+split_error+large
show("lower bound",lower)
show("upper bound",upper)
strict(lower,upper)
strict(upper,alpha)
strict(A("0.04968254"),lower)
strict(upper,A("0.04968513"))
# Coarser independent check. No sign cancellation. For the upper bound use
# only Simes equality at the largest common ratio q_K/(K*alpha/n).
plain=4*comb(n,2)*R*two_sum
weak_lower=alpha*(1-h1)-tail-plain
weak_upper=alpha*(1-lk)+plain+split_error+large
show("unsigned lower",weak_lower)
show("unsigned upper",weak_upper)
strict(A("0.04966"),weak_lower)
strict(weak_upper,A("0.04972"))
