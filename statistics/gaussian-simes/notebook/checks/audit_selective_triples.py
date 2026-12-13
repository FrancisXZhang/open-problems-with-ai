"""Exact scalar comparisons for selectively centering the weak triples."""
from fractions import Fraction as F
def margin(name,v):
    if v<=0:
        raise ValueError((name,v))
    print(name,v)
def check():
    g=F(1,2)
    small=F(1,100)
    strong=F(1,1000)
    cutoff=F(21,100)
    def theta(k):
        return 1/(1+(k-1)*small)-F(1,1000)
    margin('weak order three',3*theta(3)-2-g*(2-theta(3)))
    margin('orders 4 to 15',min(k*theta(k)-2-g*(k-theta(k)) for k in range(4,16)))
    margin('sixteen, positive limit',16/(1+15*small)-16*g-2-2*g)
    margin('sixteen, limit zero',16-16*g-6-2*g)
    margin('sixteen, Taylor',16*F(99,100)-20*g-2-2*g)
    margin('strongest pair over cutoff',3/(1+2*strong)-g-3/(1+cutoff))
    def budget(nu):
        margin('3nu-2',3*nu-2)
        margin('2nu-1',2*nu-1)
        return 4*nu-g*(3-nu)
    margin('all four weak',budget(1/(1+3*strong))-3/(1+small))
    slope=F(7,4)
    margin('star sqrt',slope*slope-3)
    margin('lower spectrum',1-2*strong-slope*cutoff)
    def nu(r): return 1/(1+2*strong+slope*r)
    margin('derivative',F(9,2)*slope*nu(cutoff)**2-2)
    margin('one strong spoke',budget(nu(cutoff))-2/(1+cutoff))
    # 218. Minimum bounds for b(t) from the three polynomial comparisons.
    margin('second moment left',F(4,100)/F(6,5)-F(1,40))
    margin('second moment middle',F(48,1000)/F(16,9)-F(1,40))
    margin('second moment right',(F(48,1000)+(F(1,3)-F(1,5))*F(2,5))/F(9,4)-F(1,40))
if __name__=='__main__':
    check()

def support_test(w):
    """For each cell minimize the bound over all choices of weak triples."""
    from itertools import combinations,product
    n=len(w)
    W=sum(w)
    I=range(n)
    masks=list(range(1,1<<n))
    sets={m:[i for i in I if m>>i&1] for m in masks}
    wt={m:sum(w[i] for i in sets[m]) for m in masks}
    small=[m for m in masks if len(sets[m])<=2]
    triples=[m for m in masks if len(sets[m])==3]
    layouts={m:[v for v in masks if v&m==v] for m in masks}
    num=0
    for p in product(range(1,W+2),repeat=n):
        works={m:max(p[i] for i in sets[m])<=wt[m] for m in masks}
        ok={m:int(any(works[v] for v in layouts[m])) for m in masks}
        B={m:sum((-1)**(len(sets[m])-len(sets[v]))*ok[v]
                  for v in layouts[m]) for m in triples}
        H=ok[masks[-1]]-sum(ok[1<<i] for i in I)-sum(
            ok[m]-sum(ok[1<<i] for i in sets[m]) for m in small if len(sets[m])==2)
        triple_cost={m:0 for m in triples}
        for m in triples:
            if all(p[i]<=w[i] for i in sets[m]):
                triple_cost[m]=1
        if H>0 and not any(p[i]<=w[i] for i in I):
            m=max((m for m in masks if works[m]),key=wt.__getitem__)
            S=sorted(sets[m],key=w.__getitem__,reverse=True)
            i,j=S[:2]
            if 4*w[i]>=wt[m]:
                l=max((i,j),key=p.__getitem__)
                y=p[l]-w[i]-w[j]
                if y<=0: raise ArithmeticError('leading pair')
                for k in S[2:]:
                    triple_cost[(1<<i)+(1<<j)+(1<<k)]+=F(w[k],max(min(w),y))
            else:
                for i,j,k in combinations(S,3):
                    triple_cost[(1<<i)+(1<<j)+(1<<k)]+=F(16*w[i]*w[j]*w[k],wt[m]**3)
        # Each triple contributes its nonnegative charge if strong.
        # If weak it contributes its signed coefficient + fourth-coordinate cost.
        worst=0
        for m in triples:
            extra=sum(p[i]<=W for i in I if not m>>i&1)
            val=triple_cost[m]
            worst+=min(val,B[m]+extra*(val+abs(B[m])))
        if worst<H:
            raise ArithmeticError((p,H,worst))
        num+=1
    print('selective weights',w,'cells',num,'selections per cell',1<<len(triples))
if __name__=='__main__':
    for weights in [(1,1,1,1,1),(1,2,3,4),(1,1,1,2,3)]:
        support_test(weights)
