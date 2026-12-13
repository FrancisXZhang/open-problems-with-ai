"""Note 182. Certified integration in rank two by cutting all threshold crossings.
Only handles inputs where distinct affine crossings inside the strip can be separated.
"""
from fractions import Fraction as Q
from itertools import combinations
from flint import arb as A, acb as C, ctx
import sys

def check(ok, title):
    if not ok:
        raise ArithmeticError(title)

def num(q):
    q=Q(q)
    return A(q.numerator)/q.denominator

def profile(a0, sl, weights):
    a=num(a0)
    sq2=A(2).sqrt()
    norm=(2*A.pi()).sqrt()
    alpha=(a/sq2).erfc()
    r=list(map(Q,sl))
    total=sum(map(Q,weights))
    mass=[Q(x)/total for x in weights]
    w=mass[1:]
    n=len(w)
    check(len(r)==n and len(set(r))==n and min(mass)>0 and a>0, 'model')
    lines={}
    def add_line(i,q):
        if (i,q) not in lines:
            z=a if q==1 else sq2*(num(q)*alpha).erfcinv()
            lines[i,q]=z*(1+num(r[i])**2).sqrt()
        return i,q
    centers=[add_line(i,Q(1)) for i in range(n)]
    crosses=[]
    for size in range(1,n+1):
        for subset in combinations(range(n),size):
            q=sum(w[i] for i in subset)
            crosses.append([add_line(i,q) for i in subset])
    pts=[-a,a]
    for k,l in combinations(lines,2):
        if k[0]==l[0]:
            continue
        x=(lines[k]-lines[l])/num(r[k[0]]-r[l[0]])
        if x < -a or x > a:
            continue
        check(x > -a and x < a, 'indeterminate endpoint')
        pts.append(x)
    pts.sort(key=float)
    cells=[]
    for left,right in zip(pts,pts[1:]):
        check(left<right,'unordered cuts')
        x=(left+right)/2
        value={k:l-num(r[k[0]])*x for k,l in lines.items()}
        order=sorted(lines,key=lambda k:float(value[k]))
        check(all(value[j]<value[k] for j,k in zip(order,order[1:])), 'ambiguous order')
        pos={k:j for j,k in enumerate(order)}
        F=min((max(c,key=pos.get) for c in crosses),key=pos.get)
        chain=[k for k in order if k in centers and pos[k]<pos[F]]+[F]
        coef={F:Q(-1)}
        s=Q(0)
        for k,l in zip(chain,chain[1:]):
            s+=w[k[0]]
            coef[k]=coef.get(k,0)+s/(1-s)
            coef[l]=coef.get(l,0)-s/(1-s)
        if cells and cells[-1][-1]==coef:
            cells[-1]=(cells[-1][0],right,coef)
        else:
            cells.append((left,right,coef))
    ans=A(0)
    target=A(2)**(-ctx.prec//2)
    for left,right,coef in cells:
        for k,c in coef.items():
            d,s=lines[k],num(r[k[0]])
            def f(x,analytic):
                # Entire function. All discrete choices have already been made.
                return (-x*x/2).exp()*((d-s*x)/sq2).erfc()
            I=C.integral(f,left,right,abs_tol=target,rel_tol=target)
            check(I.imag.contains(0) and I.real.is_finite(),'integration')
            ans+=num(c)*I.real/norm
    diff=ans/(1-alpha)
    print('a',a0,'cuts',len(pts)-2,'pieces',len(cells),'B_i-1',diff.str(14),
          'normalized', (diff/alpha).str(14),flush=True)
    return diff

if __name__=='__main__':
    ctx.prec=224 if '--fine' in sys.argv else 144
    print('bits',ctx.prec)
    data=[
      ('4',['0.42988','-0.38506'],[551709,63711415,35736876]),
      ('6',['-0.01925','0.62271'],[365835001,5174255390000000,4825744240000000]),
      ('0.1',['0.05','94.64556'],[1,2000000,97999999])]
    for a,r,weights in data:
        ans=profile(a,r,weights)
        check(ans>0,'nonpositive margin')
