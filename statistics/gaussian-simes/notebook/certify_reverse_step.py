"""Independent checks for 183 and 184. python-flint 0.9.0, no sampling."""
from flint import acb as C, arb as A, ctx

def require(value, label):
    if not value:
        raise ArithmeticError(label)

def run(bits):
    ctx.prec = bits
    print("precision", bits)
    sqrt2, sqrt3 = A(2).sqrt(), A(3).sqrt()
    norm = (A(2)*A.pi()).sqrt()
    alpha = A(1)/20
    a,b,c = [sqrt2*(alpha*k/3).erfcinv() for k in (3,2,1)]
    require(a*a>A(7)/2 and b<2*a and c/2<a<b<c, "thresholds")
    def density(x):
        return (-x*x/2).exp()/norm
    def upper(x):
        return (x/sqrt2).erfc()/2
    def integral(f, x1,x2):
        tol=A(2)**(-bits*2//3)
        v=C.integral(lambda x,analytic: f(x), x1,x2,
                     abs_tol=tol, rel_tol=tol)
        require(v.real.is_finite() and v.imag.contains(0), "integral")
        return v.real
    def J(s):
        x1=A(16)
        v=integral(lambda x: density(x)*upper((x+2*a)/sqrt3),s,x1)
        return v + A(0,upper(x1))
    p1,p2=J(a),J(b)
    d3=3*p1-6*p2
    def wedge(x, top):
        return density(x)*(upper(x/sqrt3)-upper((x+2*top)/sqrt3))
    accept=12*(integral(lambda x:wedge(x,x),0,c/2)
               +integral(lambda x:wedge(x,c-x),c/2,b))
    reject=1-accept
    d2=reject-alpha-d3
    require(p1>0 and d3>A("0.000000755") and d3<A("0.000000756"), "last step")
    require(reject>0 and reject<alpha and d2 < -d3, "cancellation")
    print("P(E)",6*p1)
    print("J(b,a)/J(a,a)",p2/p1)
    print("Delta3",d3)
    print("Delta2",d2)
    print("F",reject)
    require((1-(-A(1)/128).exp())/norm>A(1)/1024 and A.pi()<A(16)/5, "cone")
    m=A(1024)
    z=m/64
    bound=(1+z+z*z/2)*(-z).exp()+1024*(-m*m/256).exp()
    require(m*bound<1, "all earlier counts")
    print("184. m=1024, a>=1. upper bound for m times probability",m*bound)

if __name__=="__main__":
    for bits in (144,224):
        run(bits)
