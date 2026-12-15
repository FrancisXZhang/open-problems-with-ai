"""Algebra and two enclosures for the deletion limit in Notes 1010-1013."""
from flint import acb, arb as A, ctx, fmpq_mpoly_ctx
from math import factorial
if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
ctx.prec=144


def positive(lam):
    # s=exp(-y). For |y|<1/2 remove one y from each difference.
    err=A(0,(A(1)/10**30).upper())
    def f(y,analytic):
        if analytic and not abs(y)<80:
            return acb("nan")
        s=(-y).exp()
        if abs(y)<A(1)/2:
            left=right=den=acb(0)
            for k in range(31,-1,-1):
                v=A(2**(k+1))/factorial(k+2)
                left=-y*left+v
                right=-y*right+1/A(factorial(k+1))-v
                den=-y*den+(k+1)*v
            left+=acb(err,err)
            right+=acb(err,err)
            den+=acb(err,err)
            u=1-y*left
        else:
            u=(1-s*s)/(2*y)
            left=1-u
            right=u-s
            den=u-s*s
        return s*u**2*right*left/((1-lam*u)**2*(1+s)*den**2)
    hi=A(56)
    tol=A(1)/10**18
    main=acb.integral(f,0,hi,abs_tol=tol,rel_tol=tol,eval_limit=50000)
    assert main.imag.contains(0)
    return main.real+A(0,(2*(-hi).exp()/(1-lam)**2).upper())


def series(lam, limit, ratio):
    # Sum Note 1010 directly at eta=0, including the derivative from a half.
    from functools import lru_cache

    @lru_cache(None)
    def log(k):
        return A(k).log()

    @lru_cache(None)
    def side(i2, k, p):
        u=i2+2*k+p
        z=A(u)/2
        weight=(-lam*z).exp()*lam**k*z**(k+p)/factorial(k)
        return u,weight

    def term(i2,j2,k,l,p,q):
        u,x=side(i2,k,p)
        v,y=side(j2,l,q)
        return (1-lam)*x*y*j2/v*(i2*(u+v))*(log(u+v)-log(u))/4

    value=A(0)
    for n in range(limit+1):
        factor=1+(n+lam*(2+n))/2
        for k in range(n+1):
            l=n-k
            value+=term(1,2,k,l,0,0)+term(2,1,k,l,0,0)
            value-=factor*term(2,2,k,l,0,0)
            value+=lam*(term(2,2,k,l,1,0)+term(2,2,k,l,0,1))

    assert lam*(1-lam).exp()<ratio
    z=ratio*(A(limit+5)/(limit+4))**4
    assert z<1
    bound=200*(limit+4)**4*ratio**(limit+1)/(1-z)
    assert bound<1/A(10**15)
    return value+A(0,bound.upper())


def finite(n, limit):
    # n is the number of representatives. Original number of tests is 2*n.
    from functools import lru_cache
    from math import comb

    def directed(N,i,j,s):
        q=(N-i-j-s)//2
        assert 2*q+i+j+s == N
        d=20*N

        @lru_cache(None)
        def K(k):
            z=A(2).sqrt()*(A(k)/d).erfcinv()
            return (2/A.pi()).sqrt()*z*(-z*z/2).exp()

        mass=value=A(0)
        for a,b in ([(0,0)] if not s else [(0,0),(0,1),(1,1)]):
            for l in range(min(limit,q)+1):
                w=i+j+2*l+b
                outer=comb(q,l)*(1-A(w)/d)**(q-l+s-b-1)*(1-A(N)/d)
                for k in range(l+1):
                    u=i+2*k+a
                    p=(outer*comb(l,k)*(A(u)/d)**(k+a)
                       *(A(w-u)/d)**(l-k+b-a)*j/(w-u))
                    value+=p*i*K(w)*(K(u)/u-K(w)/w)/2
                    mass+=p
        assert mass > A(99)/100
        tail=(1-mass).upper()
        assert tail>=0
        return value+A(0,(tail*i*K(1)/2).upper())

    full=2*directed(2*n,2,2,0)
    first=directed(2*n-1,1,2,0)+directed(2*n-1,2,1,0)
    rest=2*directed(2*n-1,2,2,1)
    t=1/A(20*n)
    a=A(2).sqrt()*t.erfcinv()
    return (first+(n//2-1)*rest-(n//2)*full)/(t*t*a*a)


def algebra():
    ctx_poly=fmpq_mpoly_ctx.get(["s","u","p"])
    s,u,p=ctx_poly.gens()
    assert (1+s)+(p-1)*(1+3*s)+(p-1)*(p-2)*s == p*(1+p*s)
    assert p*(1+2*s)+p*(p-1)*s == p*(1+(p+1)*s)
    # Differentiate W = g/d, using u' = num/den, and clear denominators.
    g=s**2*(1-u)*(1-s)
    d=2*(1+s)*(u-s**2)
    num=2*u*(u-s**2)
    den=s*(1-s**2)
    dw=((g.derivative(0)*d-g*d.derivative(0))*den
        +(g.derivative(1)*d-g*d.derivative(1))*num)
    assert ((1-(1+s)*u)*den*d**2-dw*(1+s)**2
            ==4*u*(u-s)*(1-u)*den*(1+s)**3)
    # On the half disk, the omitted coefficients after k=31 in all
    # three endpoint expansions are bounded by 2(k+1)/(k+2)!.
    assert 4*33*10**30 < factorial(34)
    print("Three exact polynomial identities and the series cutoff passed.")


if __name__ == "__main__":
    algebra()
    print("Arb precision",ctx.prec)
    cases=[(0,1,24,A(1)/20),(1,20,48,A(1)/7),
           (1,4,135,A(11)/20),(1,2,450,A(5)/6)]
    for p,q,n,v in cases:
        lam=A(p)/q
        first=series(lam,n,v)
        second=positive(lam)
        assert first.overlaps(second)
        if not p:
            assert first.overlaps((A(3**9)/2**14).log()/4)
        both=first.union(second)
        k=int((both*10**14).floor().unique_fmpz())
        assert 0<k and k<both*10**14<k+1
        print(f"lambda={p}/{q}, cutoff={n}, both enclosures times 10^14 between {k} and {k+1}")
    ctx.prec=320
    print("Finite coefficients at alpha=1/20, Arb precision",ctx.prec)
    for k in [8,16,32,64]:
        value=finite(2**k,72)
        m=int((value*10**12).floor().unique_fmpz())
        assert 0<m and m<value*10**12<m+1
        print(f"n=2^{k}, normalized coefficient times 10^12 between {m} and {m+1}")
    print("The all-level sign argument is analytic.")
