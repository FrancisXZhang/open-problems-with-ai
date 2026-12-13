"""Partial verification for notes 193-200. No random draws or large matrices.
Needs sympy and python-flint 0.9.0. Symbolic identities, finite tables, scalar intervals.
"""
from itertools import product, permutations
from fractions import Fraction as Q
import sympy as sp
from flint import arb as A, ctx

def check(cond, label):
    if not cond:
        raise ArithmeticError(label)

def algebra():
    # Note 193. Quadratic form in the two log gradients.
    p,q=Q(7,8),Q(1,2)
    check((1-p)*(1-q)==Q(1,4)**2,"reverse comparison determinant")
    check((1+Q(2,5))*4<=16,"reciprocal second moment")
    # Note 194. Integrate exp(E) by completing the square exactly.
    c,x,z,t=sp.symbols("c x z t",real=True)
    v=1-c*c
    ex=-(t-c*x)**2/v+(t-c*z)**2/2
    C2=sp.factor(sp.diff(ex,t,2)/2)
    C1=sp.factor(sp.diff(ex,t).subs(t,0))
    C0=sp.factor(ex.subs(t,0))
    check(sp.factor(C0-C1**2/(4*C2)-c**2*(x-z)**2/(1+c**2))==0,
          "normal density exponent")
    check(sp.factor((-2*C2)*v**2-(1-c**4))==0,"normal density constant")
    # Verify the last rational inequality after substituting 1/B <= h/100.
    h=sp.symbols("h")
    diff=sp.expand(((1+12*h)*(1-3*h-h/100)-5*h)*(1-2*h)-1)
    poly=sp.Poly(diff,h)
    low=sum(a/(3200**(k-1)) for (k,),a in poly.terms() if k==1 or a<0)
    check(low>0 and poly.eval(0)==0,"final coefficient")
    print("symbolic identities OK. final polynomial",diff)

def tuple_check():
    # Toy layers 2 and 3, not the numerical d>=5000 of the theorem.
    # Each vertex blocks itself. Additional edges for k=3 form a matching.
    # The smaller threshold at k=3 must forbid AT LEAST the edges at k=2.
    # Every ordered tuple has its FIRST vertex fixed.
    vertices=range(6)
    M=8
    edges3=((0,1),(2,3),(4,5))
    graphs=[]
    for bits in product((0,1,2),repeat=3):
        e={k:{p for p,b in zip(edges3,bits) if b>=4-k} for k in (2,3)}
        check(e[2]<=e[3],"nested exclusions")
        def ban(k,i,j):
            return i==j or (min(i,j),max(i,j)) in e[k]
        tables={(k,i):[p for p in permutations(vertices,k) if p[0]==i
                   and all(not ban(k,a,b) for a,b in zip(p,p[1:]))
                   and (k<3 or not ban(k,p[0],p[2]))]
                for k in (2,3) for i in vertices}
        neighborhoods={(k,i):tuple(j for j in vertices if ban(k,i,j))
                         for k in (2,3) for i in vertices}
        graphs.append((neighborhoods,tables))
    count=pairs=triples=both=0
    for neighbors,tables in graphs:
        for w in product((1,2),repeat=6):
            # At most k-1 earlier sites have been removed in the final choice.
            valid={(k,i):2*(k-1)*sum(w[j] for j in neighbors[k,i])<=M
                   for k in (2,3) for i in vertices}
            sums={}
            for key,tuples in tables.items():
                sums[key]=sum(w[p[0]]*w[p[1]]*(1 if len(p)==2 else w[p[2]]) for p in tuples)
            for d in product((2,3),repeat=6):
                if not all(valid[d[i],i] for i in vertices):
                    continue
                count+=1
                used=set()
                payment=Q(0)
                discarded=0
                for i in vertices:
                    k=d[i]
                    if sum(w[j] for j in vertices if d[j]>=k)<M:
                        discarded+=w[i]
                        continue
                    used.add(k)
                    # Independently sum all ordered tuples by enumeration.
                    restricted=sum(w[i]*w[t[1]]*(1 if k==2 else w[t[2]])
                                   for t in tables[k,i] if all(d[j]>=k for j in t))
                    check(sums[k,i]>=restricted>=w[i]*(M//2)**(k-1),
                          "restricted fixed-first-tuple charge")
                    payment+=Q(sums[k,i],(M//2)**(k-1))
                pairs+=2 in used
                triples+=3 in used
                both+=len(used)==2
                check(discarded<=M and M+payment>=sum(w),"layer total")
    check(min(pairs,triples,both)>0,"toy exercises both branches")
    print("toy admissible tables",count,"with k=2",pairs,"with k=3",triples,"with both",both)

def scalar(bits):
    ctx.prec=bits
    e=A(1).exp()
    B=A(10)**12
    t=B.log()
    log2=A(2).log()
    eta=(t/B).root(3)
    check(eta<1/A(3200) and eta*B>10**8 and 100/B<eta,"parameter sizes")
    check((A(4)/A(2).sqrt()).erfc()>1/B,"minimum z")
    check(128*t/log2>5000 and 128/log2+1/t<186,"D")
    check(372+5/t<400 and 4+(400*t).log()<t,"entropy")
    check(1/(A('0.5').exp()-1)<e,"large groups")
    check(4*e/(1-2*eta)**2<16,"middle constant")
    check(1/(7-Qarb(1,16))+2*Qarb(16,15)+Qarb(16,15)**2<5,"mixing integral")
    check(16*2*200*5<10**6,"mixing constant")
    check(1+16*5*2<200 and (1+log2+3)<5,"conditional record")
    check(2+4*(2+3+1)<64 and 2+4*(6+4)<64,"single-interval constants")
    check(2/(1-2*eta)+5+1+12*eta<12,
          "residual event error")
    d=5000
    check(32*(d+4)<2**d//4 and 2**(d//2)>1000*d,"large shift")
    check((3+d/128+d/8)*log2<d,"high-correlation mass gap")
    check(2**(d//4)>128*2**(d//128+1),"intermediate groups z range")
    check((100*d)*A(2)**(-d//2)+30*(d+4)*A(2)**(-d)<A(2)**(-17),"exponent")
    check(2*d*A(2)**(-d//8)<10**8/2 and 4*d*d*A(2)**(-d//2)<1,"tuple thresholds")
    check(1/(1-A(2)**Qarb(-1,16))+1/(1-1/e)<32,"tails")
    check(B**64/A(2)**19>8*t+1 and 2048/(eta*B)<Qarb(1,2),"geometric comparison")
    check((64*34+2048)*B**(-8)/(4*eta**2)<eta,"overall remainder")
    check(A("1.1")*2*e<8 and 32*9<1024,"tuple density")
    print("prec",bits,"constants OK")
    for n in (12,16,20,40):
        b=A(10)**n
        h=(b.log()/b).root(3)
        print("alpha=10^(-%s) upper ratio"%n,(1+12*h).str(24))

def Qarb(p,q):
    return A(p)/q

if __name__=="__main__":
    algebra()
    tuple_check()
    for bits in (144,224):
        scalar(bits)
