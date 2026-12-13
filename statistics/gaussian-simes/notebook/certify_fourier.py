"""Arb checks for the scalar inequalities in notes 93-99. python-flint 0.9.0."""
from flint import arb,ctx
ctx.prec=192
def a(x):return arb(str(x))
nchecks=0
def lt(name,x,y):
    global nchecks
    if not x<y:raise ArithmeticError((name,x,y))
    nchecks+=1
    print(name,"verified")
if __name__=="__main__":
    pi=arb.pi()
    M=a(10)**6
    L=M.log()
    exp=lambda x:a(x).exp() if not isinstance(x,arb) else x.exp()
    # 93 and 94
    lt("truncated moment",a(1)/6,a(1)/3-a(1)/5+a(1)/14-a(1)/54)
    lt("smoothing exponent",a(".32"),(1-a(1)/144)/3)
    lt("low frequency integral",a(".3")/(12*a(".32")**3),a(".77"))
    lt("tail integral",(12+a(1)/12)*exp(-36),a(".001"))
    g5=(2/pi).sqrt()*exp(a("-12.5"))
    lt("hub node example",g5/5,a(".1")/10001)
    # 95
    lt("triple prefactor",4*(a("1.002")/a(".998").sqrt())**3*27,110)
    lt("triple power",a("2.99"),3/a("1.002"))
    lt("4+ prefactor",exp(1)*(2*exp(1))**3/(1-2*exp(1)/M**3),1000)
    lt("pair vs errors",110*exp(-a("1.956")*L)+1000*exp(-a(".996")*L),a(".02"))
    lt("flat star cap",8*a(100000001).log(),13**2)
    lt("flat star log",6*a(100000001).log(),12**2)
    # 96
    lt("cosine",a(".2"),(1-exp(-2))/4)
    lt("grid power",120*a(40).log(),33*L)
    lt("marked coordinate",50*a("1e-6"),L.sqrt())
    lt("sample square mgf",-(1-a("2e-6")).log()/2,a("1.01e-6"))
    lt("retained second moment",a("5.2")*g5,a(".001"))
    lt("Hoeffding exponent",1002,2*a(".16")**2/(625*a("1e-12")))
    lt("tilted variance",a(".75"),a(".8")/a(".04").cosh()**2)
    lt("small-argument sine",a(".99"),1-a(".1")**2/6)
    lt("product damping",a(".35"),(a(".8")-a("1e-8"))*a(".99")**2/(2*a(".04").cosh()**2))
    c=a(".35")
    # For x>=20, (1+x^2) <= 2x^2 <= x^3/10.
    tol=a(".0002")*(1/(2*c**2)+1/c**3)/pi
    tail=2*exp(-400*c)*(400/(2*c)+1/(2*c**2))/(10*pi)
    lt("central characteristic function",tol+tail,a(".002"))
    g=(1-a(".01")/a(".75"))*exp(-a(".01")/a("1.5"))/(2*(4*pi).sqrt())
    lt("normal curvature",a(".13"),g)
    lt("tilted derivative",a(".2"),1/(4*pi).sqrt()-a(".002")-a(".002")/a(".05"))
    lt("finite contour", (2*40*140*L).log(),(3500-300)*L)
    # 97
    lt("short and long errors",480*L*M**(-144)+12*L.sqrt()*(M**(-190)+M**(-74)),M**(-70))
    lt("positive event",a(".001"),a(".04")*exp(-2)/4)
    lt("full cancellation",M**(-69),a(".001")*M**(-40))
    lt("small norm fallback",4*(512*M).log(),M**10)
    lt("equal coefficients at 10^14",a(100000000000001).log(),a(100))
    # 98 and 99
    lt("Hessian Fourier bound",1+(100*L.sqrt())**3*M/(3*pi),M**5)
    lt("group low integration domain",2*(a(8).log()+11*L),25*L)
    lt("group error budget",4000*L*L.sqrt()*M**(-135)+20*L.sqrt()*(M**(-181)+M**(-66)),M**(-64))
    lt("group residual",a(".001")+M**(-6),a(".00125"))
    lt("small-level main bound",a(".2"),a(".9")/a("2.2")/a("1.000002"))
    lt("triple errors",4*exp(-a("2.889")*L),a(".001"))
    lt("low-correlation series",22*(L+a("1.125"))/M**4,a(".1"))
    lt("low-correlation ratio",4*exp((1-a(80)/9)*L),a(".5"))
    print("comparisons:",nchecks)
