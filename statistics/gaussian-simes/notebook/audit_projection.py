"""Exact tests of the complex Hermite identities in 131, 133 and 134. Python stdlib."""
from fractions import Fraction as Q
from itertools import product, combinations
from functools import lru_cache
from math import comb, isqrt, prod, factorial


@lru_cache(None)
def gauss(k):
    return 0 if k%2 else prod(range(1,k,2))


def wick_table(cov):
    # E prod H_p_i for real X. Covariance modified by subtracting I on the diagonal.
    @lru_cache(None)
    def ev(p):
        if not any(p):
            return Q(1)
        i = next(i for i,k in enumerate(p) if k)
        v = list(p)
        v[i] -= 1
        out = Q(0)
        for j,n in enumerate(v):
            if not n:
                continue
            v[j] -= 1
            out += n*(cov[i][j]-int(i==j))*ev(tuple(v))
            v[j] += 1
        return out
    return ev


def cases():
    for m,h in ((4,1),(4,2),(16,1),(16,2),(16,3)):
        # Orthonormal Walsh columns and a non-scalar covariance on the orthogonal complement.
        def w(i,j):
            return Q((-1)**bin(i&j).count("1"),isqrt(m))
        u = [[w(i,j) for j in range(h)] for i in range(m)]
        for j,k in product(range(h),repeat=2):
            assert sum(t[j]*t[k] for t in u)==int(j==k)
        p = [[sum(a*b for a,b in zip(v,t)) for t in u] for v in u]
        r = [[(m*(int(i==j)-p[i][j])+
              (w(i,h)*w(j,h)-w(i,h+1)*w(j,h+1))/2)/(m-h)
              for j in range(m)] for i in range(m)]
        assert all(r[i][i]==1 for i in range(m))
        assert all(sum(r[i][j]*u[j][l] for j in range(m))==0
                   for i,l in product(range(m),range(h)))
        yield m,h,r,p,u


def check_shifts():
    c,a,g=Q(1,5),Q(4,5),Q(1,2)
    assert g*g==c/a
    count=nonzero=cancelled=0
    for m,h,r,p,u in cases():
        s=[[(r[i][j]-c*(int(i==j)-p[i][j]))/a for j in range(m)] for i in range(m)]
        # Independently integrate powers of the h Fourier variables as formal polynomials.
        @lru_cache(None)
        def phase(exponents):
            if sum(exponents)%2:
                return Q(0)
            terms = {(0,)*h:Q(1)}
            for i,n in enumerate(exponents):
                for _ in range(n):
                    nxt = {}
                    for x,coeff in terms.items():
                        for j in range(h):
                            y=x[:j]+(x[j]+1,)+x[j+1:]
                            nxt[y]=nxt.get(y,0)+coeff*u[i][j]*g
                    terms=nxt
            return (-1)**(sum(exponents)//2)*sum(v*prod(gauss(l) for l in k)
                                                   for k,v in terms.items())
        target,real=wick_table(r),wick_table(s)
        labels = range(min(m,6))
        for k in range(1, min(4,m)+1):
            for ixs in combinations(labels,k):
                for nn in product((2,4,6,8),repeat=k):
                    if sum(nn)>10:
                        continue
                    exps=tuple(nn[ixs.index(i)] if i in ixs else 0 for i in range(m))
                    direct=target(exps)
                    shifted=Q(0)
                    for removed in product(*(range(n+1) for n in nn)):
                        if sum(removed)%2:
                            continue
                        delta=tuple(removed[ixs.index(i)] if i in ixs else 0 for i in range(m))
                        coeff=prod(comb(n,v) for n,v in zip(nn,removed))
                        shifted+=coeff*real(tuple(x-y for x,y in zip(exps,delta)))*phase(delta)
                    assert direct==a**(sum(nn)//2)*shifted
                    count+=1
                    nonzero+=int(direct!=0)
                    cancelled+=int(direct==0 and real(exps)!=0)
    print("singular Walsh covariances",5,"Fourier shift identities",count,
          "nonzero",nonzero,"exact cancellations",cancelled)


def check_interpolation():
    # Numerators of Lagrange polynomials at the imaginary unit as pairs of rationals.
    count=0
    for d in range(1,15):
        n=2*d
        xs=[Q(i,d)-1 for i in range(n+1)]
        coeffs=[]
        for j,x in enumerate(xs):
            re,im=Q(1),Q(0)
            for l,y in enumerate(xs):
                if l!=j:
                    re,im=(-y*re-im)/(x-y),(re-y*im)/(x-y)
            bound=Q((2*d)**(2*d),factorial(j)*factorial(n-j))
            assert re**2+im**2<=bound**2
            coeffs.append((re,im))
        for k in range(n+1):
            val=tuple(sum(c[s]*x**k for c,x in zip(coeffs,xs)) for s in (0,1))
            assert val==((1,0),(0,1),(-1,0),(0,-1))[k%4]
            count+=1
    print("polynomials interpolated at i",count)


def one_coordinate():
    # Identity (2) of 131. Integrate the raw moments of N under complex phase,
    # then implement the unnormalized Hermite recurrence for the observation.
    count=0
    # sqrt(a)=3/5, sqrt(c)=4/5 for this algebraic test; it does not require spectral bounds.
    t,u=Q(3,5),Q(4,5)
    for x,b in product((Q(-1),Q(0),Q(2,3)),(Q(-3,2),Q(0),Q(1,3))):
        # pair is real and imaginary part
        def mul(z,v):
            a,c=z
            d,e=v
            return a*d-c*e, a*e+c*d
        def recurrence(z,n,scale):
            out=[(1,0),z]
            for j in range(1,n):
                cur=mul(out[-1],z)
                out.append(tuple(v-scale*j*w for v,w in zip(cur,out[-2])))
            return out
        # Shifted N has raw moments M_{j+1} = i b M_j + j M_{j-1}.
        moments=recurrence((0,b),18,-1)
        rhs=recurrence((x,b*u/t),18,1)
        polys=[[1],[t*x,u]]
        for n in range(1,18):
            f,prev=polys[-1],polys[-2]
            polys.append([p*t*x+q*u-n*r for p,q,r in zip(f+[0],[0]+f,prev+[0,0])])
        for j in range(0,19,2):
            direct=tuple(sum(c*m[s] for c,m in zip(polys[j],moments)) for s in (0,1))
            assert direct==tuple(t**j*v for v in rhs[j])
            count+=1
    print("individual tilted even moments",count)


if __name__=="__main__":
    one_coordinate()
    check_interpolation()
    check_shifts()
