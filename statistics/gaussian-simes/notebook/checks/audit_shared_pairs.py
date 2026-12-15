"""Check the two-pair tables, independent-coordinate moments and the singular example."""
from check_shared_pairs import A, F, need, rule, sample, zero, SQ
from itertools import product
from math import comb, factorial


def accepted(seq):
    return int(all(j<k for j,k in enumerate(sorted(seq))))


def doubled(seq):
    i,j=sorted(seq)
    def d(u,v):
        return int(i>=u and j>=v)
    return [2*d(2,3)-d(2,4),2*d(1,3)-d(1,4),2*d(1,2)-d(1,4),
            2*(d(1,4)-d(2,4)),2*(d(2,4)-d(3,4)),2*d(3,4)]


def labels():
    for t in product(range(5),repeat=4):
        x,y=doubled(t[:2]),doubled(t[2:])
        need(4*accepted(t)==sum(x[i]*y[(i+3)%6] for i in range(6)))
        need(all(0<=v<=2 for v in x))
        if min(t[:2])>0:
            z=sum((-1)**(a+b)*accepted((t[0]-a,t[1]-b,*t[2:]))
                  for a,b in product(range(2),repeat=2))
            need(abs(z)<=1)
            if max(t)<4:
                need(z==0)
    print("Acceptance and jump tables: 625 label assignments")


def independent(alpha,H):
    # S=(X+Y)/sqrt(2). Integrate h_{2j} in each bin of each original coordinate.
    z=[(alpha*j/4).erfcinv()*A(2).sqrt() for j in range(1,5)]
    tails=[[zero]+[alpha*j/4 for j in range(1,5)]+[A(1)]]
    for j in range(1,H+1):
        t=[zero]
        for x in z:
            # Explicit monomial form, rather than the orthogonal recurrence.
            n=2*j-1
            u=sum((-1)**k*factorial(n)*x**(n-2*k)/
                  (factorial(n-2*k)*factorial(k)*2**k) for k in range(j))
            t.append(SQ*(-x*x/2).exp()*u/A(factorial(n+1)).sqrt())
        tails.append(t+[zero])
    m=[[y-x for x,y in zip(t,t[1:])] for t in tails]
    direct=[]
    for h in range(H+1):
        v=[zero]*6
        for a,b in product(range(5),repeat=2):
            coef=sum(A(comb(2*h,2*j)).sqrt()*m[j][a]*m[h-j][b]
                     for j in range(h+1))/2**(h+1)
            v=[x+coef*y for x,y in zip(v,doubled((a,b)))]
        direct.extend(v)
    obs=sample(rule(alpha),zero,H)[:-6]
    need(len(obs)==len(direct) and all(x.overlaps(y) and abs(x-y)<A('1e-20')
                                        for x,y in zip(obs,direct)))
    return len(obs)


def singular(alpha):
    z=[(alpha*j/4).erfcinv()*A(2).sqrt() for j in range(1,5)]
    ia=A(3).sqrt()
    ib=A(3).sqrt()/2
    ans=zero
    for x,w,_,_ in rule(alpha):
        # Independently partition the positive residual axis at all thresholds.
        cuts=[zero]
        for v in z:
            for y in (v-x,x-v,x+v):
                need(y>0 or y<0)
                if y>0:
                    cuts.append(y)
        cuts.sort(key=lambda u:u.mid())
        masses=[]
        for l,r in zip(cuts,cuts[1:]):
            need(l<r)
            y=(l+r)/2
            marks=[]
            for u in (x+y,abs(x-y)):
                need(all(u<v or u>v for v in z))
                marks.append(sum(u<v for v in z))
            if min(marks):
                masses.append((marks,(r*ib).erf()-(l*ib).erf()))
        g=sum(p*q for a,p in masses for b,q in masses if accepted(a+b))
        ans+=w*SQ*ia*(-3*x*x/2).exp()*g
    return ans+A(0,'1e-28')


def margins():
    d=A('0.22')
    v=A('0.05')
    p=A.pi()
    need(64/(2*p*d.sqrt())<23)
    need(SQ*(-A(1)/18).exp()>A('0.75'))
    c=144/((2*p)**3*v).sqrt()+28/(2*p*d.sqrt())*(1/d.sqrt()+32/(2*p*v).sqrt())
    need(4*c/3<1000)
    e=F(2,10**6)
    for u,b,k in [(F(8,10**5),F(695,1000),23),(F(12,10**4),F(24,100),23),
                  (F(4,1000),F(1),1000)]:
        need((1-200*e)*u*b>k*e)
    print("Covariance perturbation constants: PASS")


if __name__=="__main__":
    labels()
    n=0
    print("Singular example. Level in units of 1/10000, acceptance in units of 1e-12")
    for k in (500,1000,5000,9000,9999):
        alpha=A(k)/10000
        n+=independent(alpha,16)
        u=singular(alpha)*10**12
        lo=int(u.lower().floor().unique_fmpz())
        need(lo<=u and u<=lo+1 and lo>10**12-k*10**8)
        print(k,lo,lo+1)
    print("Independent-coordinate coefficients checked:",n)
    margins()
    print("PASS")
