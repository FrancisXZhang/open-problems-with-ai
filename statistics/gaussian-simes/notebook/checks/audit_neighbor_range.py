"""Independent finite checks for notes 211--214. Standard library only."""
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb

def check(condition, reason):
    if not condition:
        raise ArithmeticError(reason)

def gap(label,v):
    check(v>0,label)
    print(label, v, 'approx', round(float(v),9))

def constants():
    G=Q(2,5)
    check(G*(1+Q(6,5)**2)<1 and 1+G<Q(6,5)**2,'pair density')
    psi=Q(41,100)
    gap("211 conditional covariance",psi-(G-Q(1,16))/(1-G**2))
    gap("211 second moment",1-G-(1+G)*Q(3,5)*(2*psi)/(1+psi))
    def degree(s):
        return (1+G)*(1-s)/(1+s)-(1-G)
    check(degree(Q(1,4))==Q(6,25) and degree(Q(8,25))==Q(4,33),'degrees')
    powers=[]
    for k in range(3,12):
        v=1/(1+Q(k-1,100))-Q(1,1000)
        powers.append(k*v-2-G*(k-v))
    gap('212 weak terms',min(powers))
    gap('212 tail',min(12/(1+Q(11,100))-12*G-2-2*G,
        12-12*G-6-2*G,12*Q(99,100)-16*G-2-2*G))
    v=Q(25,29)-Q(1,1000)
    gap('212 three terms',3*v-2-G*(2-v))
    for v,rhs in [(Q(100,103),2+2*G),(Q(25,31),2)]:
        check(3*v-1>1 and 2*v>1 and 1+3*(1-v)<=3-v,'fourth exponent')
        gap('212 fourth item '+str(v),4*v-G*(3-v)-rhs)
    gap('213 small triples',3/(1+Q(2,2500))-G-(1+G)*Q(50,27))
    gap('213 derivative',2/(1+G)**2-3*Q(3,4)/Q(3,2)**2)
    check(3*G**2<8*Q(1,4)**2,'ell slope')
    cases=[(Q(1,4),G,Q('1.86'),G),
           (Q(8,25),Q(6,25),Q('1.77'),Q('0.314')),
           (G,Q(4,33),Q(5,3),Q(5,21))]
    for i,(s,b,c,h) in enumerate(cases):
        # Exact square comparison c <= 3/(1+(G+sqrt(G^2+8s^2))/2).
        hi=2*(3/c-1)-G
        check(hi>0 and hi**2>=G**2+8*s*s,'c bound')
        check(h<=(1-s)/((1+s)*(1+2*s)),'h bound')
        gap('213 singletons '+str(i+1),h-(G+b)*(1-c/3))
        if i>0:
            gap('213 diffuse '+str(i+1),h-b)
        if i<2:
            gap('213 outside '+str(i+1),h-G*Q(3,5)-b*(2-c))
        else:
            gap('213 outside 3',Q(3,7)*(Q(5,9)-G)-b*(2-c))
    # Two inequalities are tight at the excluded endpoint.
    check(cases[0][3]==G,'open endpoint')

def run_grid(w):
    n=len(w)
    W=sum(w)
    M=W+1
    full=2**n-1
    subsets=[tuple(j for j in range(n) if m>>j&1) for m in range(full+1)]
    mass=[sum(w[j] for j in T) for T in subsets]
    low=[m for m in range(1,full+1) if len(subsets[m])<=3]
    parts={m:[(v,(-1)**(len(subsets[m])-len(subsets[v]))) for v in low if v&m==v]
           for m in low}
    triples=[m for m in low if len(subsets[m])==3]
    nheavy=nfour=nonzero=narrow=0
    def accepts(T,p):
        # Alternative to computing acceptance using all subfamilies.
        total=0
        for i in sorted(T,key=p.__getitem__):
            total+=w[i]
            if p[i]<=total:
                return 1
        return 0
    tot=0
    for p in product(range(1,M+1),repeat=n):
        # Evaluate A and the Mobius terms on every p-value cell.
        A=accepts(subsets[full],p)
        tot+=A
        Ak={m:accepts(subsets[m],p) for m in low}
        B={m:sum(sign*Ak[v] for v,sign in parts[m]) for m in low}
        H=A-sum(B[m] for m in low if len(subsets[m])<=2)
        H4=A-sum(B.values())
        n0=sum(x<=W for x in p)
        if n0<4:
            check(H4==0,'fourth point required')
        for m in triples:
            if not B[m]:
                continue
            narrow+=1
            J=min(subsets[m],key=w.__getitem__)
            check(all(p[i]<=mass[m] for i in subsets[m]),'triple supports')
            check(any(mass[v]-w[J]<p[k]<=mass[v]
                      for v,_ in parts[m] if v>>J&1 for k in subsets[v]),'short interval')
        count=sum(x<=y for x,y in zip(p,w))
        cover=comb(count,3)
        if H>0 and count==0:
            success=[m for m in range(1,full+1)
                     if all(p[j]<=mass[m] for j in subsets[m])]
            m=max(success,key=mass.__getitem__)
            S=sorted(subsets[m],key=w.__getitem__,reverse=True)
            i,j=S[:2]
            check(len(S)>=3 and max(p[i],p[j])>w[i]+w[j],'no successful pair')
            if 4*w[i]>=mass[m]:
                nheavy+=1
                indicator_sum=0
                for l in [i,j]:
                    y=p[l]-w[i]-w[j]
                    if y>0:
                        for k in S[2:]:
                            check(w[k]<=w[j]<=w[i] and max(p[k],p[i],p[j])<=4*w[i],
                                  'ordered heavy')
                            indicator_sum+=Q(w[k],max(min(w),y))
                check(indicator_sum>=1,'sorted charge')
                cover+=indicator_sum
            else:
                weighted=6*sum(w[i]*w[j]*w[k] for i,j,k in combinations(S,3))
                cover+=Q(8*weighted,3*mass[m]**3)
        check(H<=cover,'triple upper')
        if H4:
            nonzero+=1
        if H4>0:
            nfour+=1
            check(H4<=(n0-3)*(cover+sum(abs(B[m]) for m in triples)),
                  'upper bound with a distinct fourth index')
    check(tot==W*M**(n-1),'weighted independence')
    print('weights',w,'cells',M**n,'sorted',nheavy,'narrow',narrow,
          'H4 nonzero',nonzero,'H4 positive',nfour)

if __name__=='__main__':
    constants()
    for w in [(1,1,1,1,1),(1,2,3,4),(1,1,2,4),(2,3,5),(1,1,1,2,3)]:
        run_grid(w)
