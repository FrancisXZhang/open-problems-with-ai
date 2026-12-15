"""Four Gaussian tests grouped into two pairs sharing one Gaussian direction.
Every numerical enclosure uses Arb or integers. No assertion depends on floats.
"""
from flint import arb as A, arb_mat as M, ctx
from fractions import Fraction as F
from math import comb
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import os
import numpy as np
ctx.prec=164
zero=A(0)
D=1<<27
unit=10**8

def need(c):
    if not c:
        raise ArithmeticError("check failed")

def ball(t):
    return A(t.numerator)/t.denominator


@lru_cache(None)
def gauss(n):
    return tuple(A.legendre_p_root(n,j,weight=True) for j in range(n))


def rule(alpha):
    # x is a times the absolute value of the shared coordinate.
    z=[(alpha*i/4).erfcinv()*A(2).sqrt() for i in range(1,5)]
    need(z[0]<FIVE_HALVES and z[-1]>0)
    d=[zero]+z[:]
    for i in range(3):
        for j in range(i+1,4):
            d.extend(((z[i]+z[j])/2,(z[i]-z[j])/2))
    d.sort(key=lambda t:t.mid())
    need(all(l<r for l,r in zip(d,d[1:])))
    pts=[]
    for l,r in zip(d,d[1:]):
        p=1
        while (r-l)*10>3*p:
            p+=1
        rad=(r-l)/(2*p)
        n=6
        while not ((2*rad/A('0.7'))**(2*n)*FIVE_HALVES*10**11
                   < A('1e-28')*(2*n+1)*comb(2*n,n)**2):
            n+=1
        for j in range(p):
            for y,w in gauss(n):
                x=l+rad*(2*j+1+y)
                # D_ij is the probability for max < z_i and min < z_j.
                endpoints=[zero]
                intervals=[]
                for i,k in ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3)):
                    lo=(x-z[k]).max(zero)
                    hi=(z[i]-x).min(x+z[k])
                    if hi<lo:
                        intervals.append((0,0))
                        continue
                    need(hi>lo)
                    indices=[]
                    for v in (lo,hi):
                        # Share endpoint evaluations only through an enclosure.
                        idx=next((h for h,u in enumerate(endpoints) if u.overlaps(v)),None)
                        if idx is None:
                            idx=len(endpoints)
                            endpoints.append(v)
                        else:
                            endpoints[idx]=endpoints[idx].union(v)
                        indices.append(idx)
                    intervals.append(tuple(indices))
                pts.append((x,w*rad,tuple(endpoints),intervals))
    return pts


FIVE_HALVES=A(5)/2
SQ=(2/A.pi()).sqrt()


@lru_cache(None)
def coeffs(H):
    return [(1/A(j).sqrt(),(A(j-1)/j).sqrt()) for j in range(2,2*H+1)]


def sample(pts,r,H):
    ia=(2/(1-r)).sqrt()
    ib=1/(1+r).sqrt()
    cp=coeffs(H)
    vals=[]
    moments=[]
    for x,w,end,idx in pts:
        f=[(t*ib).erf() for t in end]
        a,b,c,d,e,g=[f[u]-f[l] for l,u in idx]
        row=[d-e/2,b-c/2,a-c/2,c-e,e-g,g]
        vals.append(row+[x*x for x in row])
        s=ia*x
        q=w*SQ*ia*(-s*s/2).exp()
        v=[q]
        q,p=q*s,q
        for j,(t,u) in enumerate(cp):
            q,p=q*s*t-p*u,q
            if j%2==0:
                v.append(q)
        moments.append(v)
    # Integrate the six functions against h_0, h_2, ..., h_2H.
    # Only h_0 is needed for their squares.
    data=(M(moments).transpose()*M(vals)).tolist()
    err=A(0,'1e-28')
    coeff=[[v+err for v in row[:6]] for row in data]
    sq=[data[0][k+6]+err-sum(col_i*col_i for col_i in col)
        for k,col in enumerate(zip(*coeff))]
    return [x for row in coeff for x in row]+sq


@lru_cache(None)
def table(N):
    t=tuple((1+A.cos_pi(A(2*k+1)/(2*N)))/2 for k in range(N))
    B=M([[comb(N-1,j)*x**j*(1-x)**(N-1-j) for j in range(N)] for x in t])
    return t,B.inv()


def schedule(H):
    need(1<=H<=16)
    N=1
    while 10*9**H*10**13>6**N:
        N+=1
    return N


edges=(0,240,425,565,670,750)
bands=tuple((F(a,1000),F(b,1000)) for side in (edges,tuple(-x for x in reversed(edges)))
            for a,b in zip(side,side[1:]))
bands=tuple(sorted(bands))


@lru_cache(None)
def params(N):
    t,inv=table(N)
    result=[]
    for l,r in bands:
        need(r-l<=(1-max(abs(l),abs(r)))/3)
        result.extend(ball(l)+ball(r-l)*x for x in t)
    return result


def construct(a,H):
    alpha=A(a)/unit
    pts=rule(alpha)
    N=schedule(H)
    t,inv=table(N)
    rows=[sample(pts,r,H) for r in params(N)]
    return [inv*M(rows[i:i+N]) for i in range(0,len(rows),N)]

@lru_cache(None)
def transform(N,pieces):
    t,inv=table(N)
    rows=[]
    for i in range(pieces):
        for x in t:
            y=(x+i)/pieces
            rows.append([comb(N-1,j)*y**j*(1-y)**(N-1-j) for j in range(N)])
    return [inv*M(rows[i:i+N]) for i in range(0,len(rows),N)]


def quant(B):
    v=B.tolist()
    err=A(0,'1e-13')
    # Round each coefficient and its interpolation error to one unit.
    def quant_one(z):
        x=(z+err)*D
        k=int((x.mid()+A(1)/2).floor().unique_fmpz())
        need(abs(x-k)<1 and abs(k)*4<=5*D)
        return k
    coeff=[[quant_one(x) for x in row[:-6]] for row in v]
    tail=[]
    for col in list(zip(*v))[-6:]:
        # sqrt(y) <= (y/t+t)/2, t constant across this subinterval
        t=max(A('1e-9'),max(x.upper() for x in col)).sqrt()
        w=[]
        for x in col:
            p=((x+err)/t+t)*(D//2)
            k=max(0,int(p.upper().ceil().unique_fmpz()))
            need(k<=2*D and p<=k)
            w.append(k)
        tail.append(w)
    return coeff,list(zip(*tail))


def cut(blocks,pieces):
    N=blocks[0].nrows()
    bins=[]
    coeff=[]
    tail=[]
    for (l,r),B in zip(bands,blocks):
        for i in range(pieces):
            T=B if pieces==1 else transform(N,pieces)[i]*B
            a,b=quant(T)
            coeff.extend(a)
            tail.extend(b)
            bins.append((l+(r-l)*i/pieces,l+(r-l)*(i+1)/pieces))
    return bins,np.array(coeff,dtype=np.int64),np.array(tail,dtype=np.int64)


def symmetric(P):
    M=P[:,:3]@P[:,3:].T
    return M+M.T


def threshold(b1,b2):
    q=F(17,20)
    x,y=b1
    z,w=b2
    return min((q+x)*(q+z)/((1-x)*(1-z)),(q-y)*(q-w)/((1-y)*(1-w)))


def lower(blocks,H,pieces=1):
    bins,P,tails=cut(blocks,pieces)
    n=len(bins)
    N=schedule(H)
    need(P.shape==(n*N,6*(H+1)) and tails.shape==(n*N,6))
    # All intermediate sums fit in signed 64 bits.
    err=6*(5*D//2+1)
    need(6*((H+1)*(5*D//4)**2+4*D**2)+(H+1)*err < 2**63)
    b0=symmetric(P[:,:6])-err
    running=b0.copy()
    base=None
    for j in range(1,H+1):
        running+=symmetric(P[:,6*j:6*j+6])-err
        base=running.copy() if base is None else np.minimum(base,running)
    running-=symmetric(tails)
    base=np.minimum(base,running)
    def floors(X):
        return X.reshape(n,N,n,N).min(axis=(1,3)).tolist()
    fst=floors(b0)
    rest=floors(base)
    return min((min(rest[i][j],(1-t)*fst[i][j]+t*rest[i][j]),i,j)
        for i in range(n) for j in range(i+1)
        for t in [threshold(bins[i],bins[j])])


def verify(job):
    L,R=job
    a=R
    count=0
    score=unit
    while a>L:
        H=4 if a<=33000000 else 6 if a<=55000000 else 9 if a<=76000000 else 12 if a<=87000000 else 16
        blocks=construct(a,H)
        g,_,_=lower(blocks,H,2)
        gap=F(g,D**2)-(1-F(a,unit))
        need(gap>0)
        b=max(L,a-(gap*unit*9//10))
        need(L<=b<a)
        surplus=F(g,D**2)-(1-F(b,unit))
        score=min(score,surplus*unit//(1-F(b,unit)))
        need(score>0)
        count+=1
        a=b
    need(a==L)
    return L,R,count,score


def main():
    limits=[50000,57500,67500,80000,100000,125000,165000,225000,305000,
            410000,530000,660000,760000,830000,880000,910000,935000,952000,
            965000,975000,982000,987000,991000,993500,995500,996800,997800,
            998500,998950,999275,999500,999650,999760,999840,999900]
    jobs=[(100*x,100*y) for x,y in zip(limits,limits[1:])]
    need(jobs[0][0]==unit//20 and jobs[-1][1]==unit-unit//10000)
    need(all(l<r for l,r in jobs) and bands[0][0]==F(-3,4) and bands[-1][1]==F(3,4))
    need(all(x[1]==y[0] for x,y in zip(bands,bands[1:])))
    print("Two pairs with a shared direction. Scale",unit)
    print("Levels, intervals, minimum normalized surplus beyond the spectral case")
    n=0
    low=unit
    with ProcessPoolExecutor(max_workers=int(os.getenv("SIME_WORKERS","6"))) as pool:
        for job,row in zip(jobs,pool.map(verify,jobs)):
            l,r,c,gap=row
            need((l,r)==job)
            n+=c
            low=min(low,gap)
            print(l,r,c,gap,flush=True)
            need(gap>=(8000 if r<=30500000 else 120000 if r<=76000000 else 400000))
    print("Total",n,"minimum",low)
    print("PASS")


if __name__=="__main__":
    main()
