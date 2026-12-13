"""Finite checks of rates and counting in note 37. No claims about Gaussian limits."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import comb
def check(ok):
    if not ok: raise ArithmeticError('inequality failed')
def margin(label,value):
    check(value>0)
    print(label, value)
def rates():
    g=Q('.051')
    cap=Q('.24')
    b2=1+2*g
    entry=Q('.5')-g
    margin('ten',g-Q(1,20))
    check(b2<Q('1.05')**2 and 1-(Q('.95')**2)>Q('.31')**2)
    w=Q('2.5')*g
    check(b2*Q('.05')/(2*Q('1.95'))<w)
    x=Q('.26')
    margin('first conditional Markov',entry-w-x-g)
    margin('first conditional density',x-w-Q('1.5')*g-g)
    x=Q('.055')
    margin('second tail slack',Q('.338')-b2*(1-cap)/(2*(1+cap)))
    margin('second conditional Markov',entry-Q('.338')-x-g)
    margin('second conditional density',x-g)
    # The ratio (1+2*y)/(1+y) is increasing, so we check its largest value.
    check(3>b2*((1+2*cap)/(1+cap))**2)
    margin('diffuse triple',3/(1+2*cap)-2)
    margin('nonzero limiting correlation',Q('1.5')/(1+2*cap)-b2/(1+cap)-2*g-Q('.02'))
    margin('vanishing moderate',Q('1.5')-2*g-b2-2*Q('.06'))
    margin('positive definiteness',Q('.06')-g)
    margin('tiny Taylor',Q('1.5')*Q('.99')-7*g-b2)
    check(Q('.24')*Q('1.06')<1)
def count():
    # Exhaustive admissible counts for K<=200; J2 cannot exceed comb(K-N,2).
    cases=0
    for k in range(3,201):
        check(1+k+2*comb(k,2)<=10*comb(k,3))
        for n in range(k+1):
            for j in {0,comb(k-n,2)}:
                for rejection in [0,1]:
                    if (n or j) and not rejection:continue
                    H=rejection-n+comb(n,2)-j
                    check(H<=comb(n,3)+int(rejection and not n and not j))
                    check(abs(H)<=10*comb(k,3))
                    cases+=1
    print('response/overlap counts:',cases)
    # Ordered product sum using e3 via Newton; small multisets of weights.
    cases=0
    for k in range(3,11):
        for w in combinations_with_replacement(range(1,10),k):
            q=sum(w)
            if 4*max(w)>=q:continue
            T=q**3-3*q*sum(x*x for x in w)+2*sum(x**3 for x in w)
            check(8*T>=3*q**3)
            cases+=1
    print('diffuse mass vectors:',cases)
def check_sets():
    # Stronger exact enumeration of note 37 (9) with successful triples,
    # including mixed unequal weights. p in units of alpha/sum(weights).
    count=0
    for w in [(1,1,1,1,1),(1,1,1,2,3)]:
        n=len(w)
        sets=[tuple(i for i in range(n) if (m>>i)&1) for m in range(1,1<<n)]
        caps=[(S,sum(w[j] for j in S)) for S in sets]
        for p in product(range(1,sum(w)+2),repeat=n):
            K=sum(x<=sum(w) for x in p)
            N=sum(x<=y for x,y in zip(p,w))
            success=[S for S,t in caps if all(p[i]<=t for i in S)]
            J=sum(len(S)==2 and all(p[j]>w[j] for j in S) for S in success)
            H=int(bool(success))-N+comb(N,2)-J
            check(H<=any(len(S)>=3 for S in success)+comb(N,3))
            check(abs(H)<=10*comb(K,3))
            count+=1
    print('full five-coordinate configurations:',count)
if __name__=='__main__':
    rates()
    count()
    check_sets()
