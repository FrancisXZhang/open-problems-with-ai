"""Rational bounds for the two passes. No Gaussian probabilities are simulated."""
from math import isqrt
from fractions import Fraction as F

S = 360_000_000
G, U, CAP = S*95//100, S*195//100, S*97//100
D = S//300000
K = 240
def up(n,d):
    return -((-n)//d)


def occupancy():
    # Apply the lower bound to all possible exponents in a row.
    for lo_r,hi_r,hi_t,goal in ((0,S*52//100,CAP,S//100),(S//2,CAP,CAP,-S//200),(0,CAP,D,S//100)):
        todo=[((S,lo_r,0),(U,hi_r,hi_t))]
        least,boxes=10*S,0
        while todo:
            lo,hi=todo.pop()
            y,r,t=lo
            Y,R,T=hi
            a=max(0,isqrt(y*S)*S-R*(isqrt(U*S)+1))
            s=max(2*S-U,a*a//(S*(S*S-R*R)))
            denom=max(S//1000,S+T-2*r*r//S)
            b=S-up(Y*S,S+t)+s*(S-T)//denom-2*D
            if b>=goal:
                least=min(least,b)
                boxes+=1
                continue
            i=max(range(3),key=lambda i:hi[i]-lo[i])
            m=(lo[i]+hi[i])//2
            assert m>lo[i],(lo,hi,b)
            todo.extend([(lo,hi[:i]+(m,)+hi[i+1:]),(lo[:i]+(m,)+lo[i+1:],hi)])
        print('row r bounds, t cap, boxes, minimum in grid units',lo_r,hi_r,hi_t,boxes,least)


def d(x,r):
    a=max(0,(1+isqrt(x*S))*S-r*isqrt(U*S))
    return x-up(a*a,S*(S*S-r*r))


def many():
    # Sizes 5 to 21. Bound the two one-dimensional minima for each z cell.
    step=S//1000
    assert G%step==0 and CAP%step==0
    base={}
    shifts=[0,S*3//5,S*2//5,S*4//5,S//5,S]+[j*S//20 for j in range(1,20) if j%4]
    for v in shifts:
        vs=[]
        for r in range(0,CAP,step):
            R=r+step
            u=max(S*4//5,S-R*v//S)
            h=-(S-u)**2*S-2*u*R*v
            h//=S*S
            B=min(G//3+d(S,r),d(U,r))
            A=0 if r<S//500 else min(G//3,U*r*r//(S*S+r*r)+7*S//100,B)
            vs.append((h,d(S,r),A,B))
        base[v]=vs
    # A coarser grid of shifts suffices if the lower envelope is positive.
    def visit(z,Z,orders):
        keep={}
        for k in orders:
            keep[k]=-100*S
        for v in shifts:
            t1=min(h+max(z,f) for h,f,A,B in base[v])
            t2=min(h+max(A,B-Z) for h,f,A,B in base[v])
            for k in tuple(keep):
                c=(k-2)*(S-G)-G-(k*(k-1)+2*k)*D
                val=c+2*v-up(v*v,S)+t1+(k-1)*t2
                if val>S//1000:
                    results[k].append(val)
                    del keep[k]
                else:keep[k]=max(keep[k],val)
            if not keep:return
        m=(z+Z)//2
        assert m>z,(z,Z,keep)
        visit(z,m,list(keep))
        visit(m,Z,list(keep))
    results={k:[] for k in range(5,22)}
    visit(0,G,list(results))
    for k,vals in results.items():
        print('size',k,'z intervals',len(vals),'lower bound',min(vals))


def scalar():
    g,delta=F(G,S),F(D,S)
    cap=F(CAP,S)
    p=F(199,200)
    def check(name,lo,hi):
        assert lo>hi,(name,lo,hi)
        print(name,lo,'>',hi)
    check('median upper quantile',F('1.4')**2,1+g+F('0.001'))
    check('median exponent margin',(1-F('1e-8'))*(1+g+F('.0005'))-(1+g),F('3e-5'))
    check('degree beyond extended cutoff',2/F('1.5')-2/F('1.52'),F('.01'))
    check('upper residual gate for large correlations',F('.029'),2*F('1.4')*F('.015')/F('1.5'))
    check('separation',2-2*(1+g+F('0.001'))/(1+cap),F('.01'))
    check('far weight',p,g+F('0.001'))
    check('outside using row loss',1-g-F('.01')-3*delta,F('.03'))
    check('representative cap',F('1.397')**2,1+g)
    check('empty retained set',1+p,F('1.412')**2)
    assert F('1.412')-F('1.397')==F('0.015')
    check('residual gate',1-cap,F('.015'))
    check('residual with row gain',(1-delta)/(1+delta)-g-F('.043'), F('.005'))
    check('first pass weak pairs',1-g-4*delta,F('.001'))
    check('first pass strong pairs',p-g-F('.01'),F('.001'))
    check('absolute cost of weak triples',1-g-6*(1+g)*delta,F('.049'))
    check('coarse count to refined count',F('.049')-F('.01'),F('.01'))
    check('opposite first range',2*delta/(1+delta),F(1,200000))
    check('opposite second range',F(2,3),F('.01'))
    check('squared threshold for row count',F('.002')**2,delta)
    check('two light diagonal',F(7,4)*F(25,26)-1-F('.098')/2,F(7,4)*F('.34'))
    check('tensor interval',F('.003')**2,delta)
    check('strong pair increment',1+p-(1+g),F('.04'))
    check('weak tuple increment',min((k-1)*(1-g)-k*(k-1)*delta-2*g*delta for k in range(2,K)),F('.04'))
    check('large set with one interval',K/(1+(K-1)*delta)-(K+3)*g,8)
    check('weak tuple signed',min(k*(1-(k-1)*delta-F('.001'))-2-g*(k-2+2*((k-1)*delta+F('.001'))) for k in range(3,K)),F('.04'))
    check('separated outside',min(k*(1-g)-k*(k+3)*delta for k in range(3,K)),F('.1'))
    check('external at large orders',min((k-2)*(1-g)-g-k*(k-1)*delta for k in range(22,K)),F('.04'))
    check('four weak vertices',2*(1-g)-12*delta,F('.098'))
    check('five or more weak vertices',min((k-2)*(1-g)-k*(k-1)*delta for k in range(5,22)),F('.14'))
    check('large tail 1',K/(1+(K-1)*delta)-K*g-6-2*g,1)
    check('large tail 2',F('.99')*K-(K+4)*g-2-2*g,1)
    check('small perturbations',60-40-3*g,1+F('.001'))
    print('All selected scalar bounds passed.')


if __name__=='__main__':
    print('scale',S,'delta',D,'cutoff',K)
    occupancy()
    many()
    scalar()
