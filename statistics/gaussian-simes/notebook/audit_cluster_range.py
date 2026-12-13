"""Rational checks of the uniform exponent comparisons in 215--216.
The comparisons include all bins. No simulated probabilities are used.
"""
from fractions import Fraction as F
from itertools import combinations, product

def check(ok,name):
    if not ok:
        raise ArithmeticError(name)

def margin(name,x):
    check(x>0,name)
    print(name, x, "approx", round(float(x),10))

def lam(r):
    return (1-r)/(1+r)

def degree(r):
    return (1+G)*lam(r)-(1-G)

G=F(21,50)
U=F(421,1000)
W=F(81,800)
e=F(1,10000)
tiny=F(1,100)
psi=F(45,100)
edges=list(map(lambda k:F(k,100),[0,23,28,32,35,38,40]))+[U]

def checks():
    margin("215 separation",1-2*G)
    margin("208 quantiles",F('1.2')**2-1-G)
    margin("208 derivative",1-U*(1+F('1.2')))
    margin("211 upper residual covariance",psi-(U-edges[1]**2)/(1-U*U))
    margin("211 moment gap",1-G-(1+G)*lam(edges[1])*2*psi/(1+psi))
    weak=[]
    for k in range(3,12):
        nu=1/(1+(k-1)*tiny)-F(1,1000)
        weak.append(k*nu-2-G*(k-nu))
    margin("208 weak interpolation",min(weak))
    margin("208 weak tail",min(12/(1+11*tiny)-12*G-2-2*G,
        12-12*G-6-2*G,12*F('0.99')-16*G-2-2*G))
    theta=1/(1+2*W)-F(1,1000)
    check(2*theta>1,"third support")
    margin("212 weighted triple",3*theta-2-G*(2-theta))
    for r,base in [(tiny,2+2*G),(W,2)]:
        nu=1/(1+3*r)
        check(3*nu-1>=1 and 2*nu>=1 and 1+3*(1-nu)<=3-nu,'power')
        margin("212 fourth item at "+str(r),4*nu-G*(3-nu)-base)
    margin("213 tiny triples",3/(1+2*e)-G-2*(1+G)/(1+W))
    # ell-r >= 17/100 and ell' <= 78/100 by squaring.
    x=F('0.17')
    slope=F('0.78')
    check(U**2+8*edges[1]**2>(U+2*x)**2,"ell gap")
    check(U**2<(2*slope-1)**2*(U**2+8*edges[1]**2),"ell slope")
    margin("213 h derivative",2*(1+x/(1+U))**2-3*slope)
    table=[]
    for k,(p,s) in enumerate(zip(edges,edges[1:])):
        b=degree(p) if p else G
        # Lower bound c using a rational square test, rounded down to 0.001.
        def good(m):
            c=F(m,1000)
            t=2*(3/c-1)-U
            return t>=0 and t*t>=U*U+8*s*s
        lo,hi=1,3001
        while lo+1<hi:
            mid=(lo+hi)//2
            if good(mid):
                lo=mid
            else:
                hi=mid
        c=F(lo,1000)
        check(good(lo) and not good(hi),"spectral certificate")
        h=lam(s)/(1+2*s)
        d1=h-(G+b)*(1-c/3)
        d2=h-b
        d3=lam(s)*(1/(1+2*s)-G)-b*max(0,2-c)
        check(min(d1,d2,d3)>0,"213 group bounds")
        table.append(min(d1,d2,d3))
        print("bin",k+1,"end",s,"b",b,"c >=",c,"gaps",
              *[round(float(x),9) for x in (d1,d2,d3)])
    margin("213 minimum bin gap",min(table))

def merge_test():
    # Units: p and weights are both measured in the same unit of alpha.
    # Enumerate all nontrivial subsets C containing the first coordinate.
    for w in [(1,1,1,1),(1,2,3,4),(2,3,1,1)]:
        n=len(w)
        W=sum(w)
        full=range(n)
        sets=[C for k in range(1,n+1) for C in combinations(full,k)]
        mass={C:sum(w[i] for i in C) for C in sets}
        gain=loss=checks=0
        for p in product(range(1,W+2),repeat=n):
            orig=[S for S in sets if max(p[i] for i in S)<=mass[S]]
            for C in sets:
                if len(C)<2 or 0 not in C:
                    continue
                checks+=1
                # Check coarsening against a direct sort, retaining 0.
                pairs=[(p[0],mass[C])]+[(p[i],w[i]) for i in full if i not in C]
                q=0
                merged=False
                for value,weight in sorted(pairs):
                    q+=weight
                    merged|=value<=q
                if orig and not merged:
                    loss+=1
                    for S in orig:
                        check(0 not in S and not set(S).isdisjoint(C),"lost set")
                        check(p[0]>mass[S]+w[0],"lost threshold")
                if not orig and merged:
                    gain+=1
        check(min(gain,loss)>0,"both changes covered")
        print("215 weights",w,"configurations",checks,"gain",gain,"loss",loss)

if __name__=="__main__":
    checks()
    merge_test()
