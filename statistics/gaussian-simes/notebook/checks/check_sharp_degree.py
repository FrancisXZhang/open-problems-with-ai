"""Algebra and two independent evaluations of the kernels in Notes 1016-1020."""
from math import factorial
from flint import arb as A, acb, arb_poly, fmpq_mpoly_ctx, ctx

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
ctx.prec=160


def algebra():
    ring=fmpq_mpoly_ctx.get(["x","s","h","hp","c","n"])
    x,s,h,hp,c,n=ring.gens()
    # f=1/x-c/h. Numerators of -f'-f^2 and 1/h^2-1/(cx)^2.
    assert h**2-c*hp*x*x-(h-c*x)**2 == c*(2*x*h-x*x*(hp+c))
    assert (h-c*x)**2-2*h*(h-c*x) == c*c*x*x-h*h
    # s=exp(x). Differentiate P and h_1 after clearing the common x*s.
    u=x*s+x-2*(s-1)
    v=x*s-(s-1)
    w=x*s

    def diff(q):
        return q.derivative(0)+s*q.derivative(1)

    left=(diff(u)*w-u*diff(w))*v-2*u*(diff(v)*w-v*diff(w))
    right=2*s**2-(x**3-x*x+4*x+4)*s+x*x+4*x+2
    assert left == s*right
    poly=lambda k: k**3-4*k**2+7*k+4
    assert 2*poly(n)-poly(n+1) == n*(n-3)*(n-4)
    for k in range(7):
        val=2**(k+1)-poly(k)+[2,4,2,0,0,0,0][k]
        assert val == (10 if k==6 else 0)
    assert 2*10**40 < factorial(38)
    print("Exact polynomial checks, initial Taylor coefficients, and cutoff passed.")


def integral(i,j,lam):
    # ell(z)=(z-1+exp(-z))/z^2 has a removable singularity.
    err=A(0,(1/A(10**40)).upper())
    c=1-lam

    def ell(z):
        if abs(z)<1:
            u=acb(0)
            for k in range(35,-1,-1):
                u=1/A(factorial(k+2))-z*u
            return u+acb(err,err)
        return (z-1+(-z).exp())/(z*z)

    def f(y,analytic):
        if analytic and not abs(y)<96:
            return acb("nan")
        b=lam*ell(y)
        return (((-i*y).exp()*(b+c*j*ell(j*y))
               +(-j*y).exp()*(b+c*i*ell(i*y)))/(c+y*b)**2)

    end=A(64)
    tol=1/A(10**22)
    ans=acb.integral(f,0,end,abs_tol=tol,rel_tol=tol,eval_limit=50000)
    assert ans.imag.contains(0)
    return 2/c+ans.real+A(0,(2*(-end).exp()/(end*c)).upper())


def series(i,j,lam,N):
    # Direct sum of the limiting joint law. Each diagonal k+l=n
    # is obtained by polynomial multiplication with ball coefficients.
    P=i+j
    ratio=lam*(1-lam).exp()
    q=ratio*(A(N+3)/(N+2))**3
    assert q<1
    bound=2*P.exp()*(N+2)*(N+1+P)**2*ratio**(N+1)/(1-q)
    assert bound < 1/A(10**19)

    def parts(u):
        a,b,c=[],[],[]
        scale=(-lam*u).exp()
        step=lam*(-lam).exp()
        for k in range(N+1):
            z=u+k
            t=scale*z**k
            a.append(t)
            b.append(t*z.log())
            c.append(t/z)
            scale*=step/(k+1)
        return arb_poly(a),arb_poly(b),arb_poly(c)

    a,b,c=parts(i)
    x,y,z=parts(j)
    v=a*z+x*c
    w=b*z+y*c
    ans=A(0)
    for k in range(N+1):
        t=P+k
        ans+=t*(v[k]*t.log()-w[k])
    return (1-lam)*ans+A(0,bound.upper())


if __name__ == "__main__":
    algebra()
    print("Arb precision",ctx.prec)
    for p,q,N in [(0,1,10),(1,20,45),(1,2,420),(3,5,720)]:
        lam=A(p)/q
        print(f"level {p}/{q}, series cutoff {N}")
        values={}
        for r,s in [(2,2),(2,4),(4,4),(4,6),(5,7)]:
            i,j=A(r)/2,A(s)/2
            a=integral(i,j,lam)
            b=series(i,j,lam,N)
            assert a.overlaps(b)
            if p:
                assert a > 4*A(2).log()/(1-lam)
            elif r==s:
                assert a.overlaps(4*A(2).log())
            val=a.union(b)
            values[r,s]=val
            k=int((val*10**15).floor().unique_fmpz())
            assert k<val*10**15<k+1
            print(f"  K({r}/2,{s}/2) times 10^15 between {k} and {k+1}")
        for h in (2,4):
            gap=values[h,h+2]-values[h,h]
            assert gap<0 if 2*p>q else gap>0
    print("Both comparisons reverse between levels 1/2 and 3/5.")
    print("The uniform inequality and optimality argument are analytic.")
