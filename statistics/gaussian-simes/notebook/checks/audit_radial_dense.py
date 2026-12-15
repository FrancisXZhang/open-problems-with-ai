"""Exact Gaussian pairing checks and independent bin checks at short degrees."""
from check_radial_dense import (ctx,need,comb,prod,begin,test,tasks,header,tempfile,
        projection,radial,lru_cache,unit,V,compile_cpp)
from audit_split_transfer import bins,direct,A
from itertools import permutations,combinations,combinations_with_replacement,product
from fractions import Fraction as F
from math import factorial as fac
ctx.prec=256


def matmul(H,J):
    return [[sum(i*j for i,j in zip(x,y)) for y in zip(*J)] for x in H]


def coeffs(H,N):
    # det(I-z H)^(-1/2), by the logarithmic derivative.
    m=len(H)
    M=H
    traces=[0]
    out=[F(1)]
    for h in range(1,N+1):
        traces.append(sum(M[i][i] for i in range(m)))
        out.append(sum(traces[i]*out[h-i] for i in range(1,h+1))/(2*h))
        M=matmul(M,H)
    return out


def matrix(m,entries):
    M=[[0]*m for _ in range(m)]
    for (i,j),x in zip(combinations(range(m),2),entries,strict=True):
        M[i][j]=M[j][i]=x
    return M


def exact(H,N,scale,full=False):
    m=len(H)
    S=sum(x*x for row in H for x in row)//2
    check=matmul(H,H)
    need(max(sum(map(abs,row)) for row in check)<=scale**2)
    @lru_cache(None)
    def wick(a):
        if sum(a)==0:
            return 1
        i=next(k for k,b in enumerate(a) if b)
        y=list(a)
        y[i]-=1
        value=0
        for j,k in enumerate(y):
            if not k or H[i][j]==0:
                continue
            y[j]-=1
            value+=k*H[i][j]*wick(tuple(y))
            y[j]+=1
        return value
    radial_check=coeffs(H,N)
    projected=[F(0)]*(N+1)
    for h in range(2,N+1):
        homogeneous=pairs=F(0)
        fifth={}
        for u in combinations_with_replacement(range(h+1),m):
            if sum(u)!=h:
                continue
            ps=set(permutations(u))
            total=sum(wick(tuple(2*t for t in v)) for v in ps)
            radial_term=F(total,2**h*prod(fac(i) for i in u))
            homogeneous+=radial_term
            projected[h]+=F(total**2,len(ps)*prod(fac(2*i) for i in u))
            if u[-3]==0:
                pairs+=radial_term
            if 2*u[-1]>h:
                need(total==0)
            if 2*u[-1]==h or (h%2==0 and sum(i>0 for i in u)==3):
                need(total>=0)
            if m==4 and h==5:
                fifth[u]=radial_term
        need(homogeneous==radial_check[h])
        need(projected[h]<=projection(m,h)*S*S*scale**(2*h-4))
        need(abs(homogeneous)<=radial(m,h)*S*scale**(h-2))
        if h%2==0:
            exp=F(comb(h,h//2),2**h)*sum(H[i][j]**h for i,j in combinations(range(m),2))
            need(pairs==exp and homogeneous>=pairs)
        if h==3:
            need(3*(m-1)*abs(homogeneous)<=(m-2)*S*scale)
        if m==4 and h==5:
            a=b=F(0)
            for i,j,k in combinations(range(m),3):
                t=H[i][j]*H[j][k]*H[k][i]
                A=H[i][j]**2+H[j][k]**2+H[k][i]**2
                a+=F(3,2)*t*A
                b+=F(3,2)*t*(S-A)
            need(fifth[0,1,2,2]==a and fifth[1,1,1,2]==b)
            need(9*abs(a+b)<=2*S*scale**3 and 2*abs(a-b)<=S*scale**3)
    if not full:
        return 0
    averaged=[F(0)]*(N+1)
    count=0
    for p in permutations(range(m)):
        for signs in product((-1,1),repeat=m-1):
            s=(1,)+signs
            J=[[s[i]*s[j]*H[p[i]][p[j]] for j in range(m)] for i in range(m)]
            v=coeffs(matmul(H,J),N)
            for h in range(2,N+1):
                averaged[h]+=v[h]
            count+=1
    need(all(v==count*w for v,w in zip(averaged,projected)))
    return count


def short_test(proc,m,N,r,a,b):
    _,minimum,penalty,_,trace=test(proc,m,a,b,N,r,True)
    u=A(a+b)/(2*unit)
    masses=bins(m,N//2,u)
    need((direct(m,(),masses)+u-1).contains(0))
    total=A(0)
    pairs=[]
    w=A(r.numerator)/r.denominator
    compared=0
    for h in range(2,N+1):
        if h%2==0:
            pairs.append(direct(m,(h//2,)*2,masses)/(1-u)*comb(h,h//2)/2**h)
        if h==2:
            continue
        index,bound,g,*boxes=trace[h-3]
        need(index==h)
        shift=A(g)/V
        values=[]
        energy=A(0)
        for t in combinations_with_replacement(range(h//2+1),m):
            if sum(t)!=h or t[-3]==0:
                continue
            x=direct(m,t,masses)/(1-u)
            j=len(values)
            need(boxes[2*j]<=V*x and V*x<=boxes[2*j+1],m,h,t)
            values.append(x)
            diff=x-shift
            if diff>0 and (2*t[-1]==h or (h%2==0 and sum(i>0 for i in t)==3)):
                continue
            energy+=diff**2*len(set(permutations(t)))*prod(comb(2*i,i) for i in t)/4**h
        compared+=len(values)
        need(len(values)*2==len(boxes))
        if h==3:
            cost=abs(values[0])*(m-2)/(3*(m-1))
        elif m==4 and h==5:
            x,y=values
            cost=abs(x+y)/9+abs(x-y)/4
        else:
            k=projection(m,h)
            l=radial(m,h)
            cost=(energy*k.numerator/k.denominator).sqrt()
            if h%2 or shift<0:
                cost+=abs(shift)*l.numerator/l.denominator
        need(cost*V<=bound,m,h,cost,bound)
        total+=w**(h-2)*cost
    need(total*V<=penalty)
    for j in range(97):
        z=w*w*j/96
        need(V*sum(x*z**i for i,x in enumerate(pairs))>=minimum)
    return compared


def main():
    count=0
    for entries,scale in [([1,-2,3,2,1,1],6),([3,4,0,0,-4,3],5),
                          ([-1,-1,-1,-1,-1,-1],3),([1,0,0,0,0,1],1)]:
        count+=exact(matrix(4,entries),9,scale,True)
    for m in (5,6):
        entries=[(i*i+2*i+3)%7-3 for i in range(comb(m,2))]
        H=matrix(m,entries)
        exact(H,7,max(sum(map(abs,x)) for x in H))
    print('pairing identities, six matrices, full sign-permutation sums',count)
    with tempfile.TemporaryDirectory() as folder:
        prog=compile_cpp(folder,True)
        N=8
        for m in (4,5,6):
            r=tasks(m)[0]
            sets=[(5000000 if m==4 else 100000,5000500 if m==4 else 100040),
                  (31300000,31330000),(75100000,75104000),(unit-1,unit)]
            with begin(prog,header(m,N,r)) as proc:
                c=sum(short_test(proc,m,N,r,a,b) for a,b in sets)
                proc.stdin.close()
                need(proc.wait()==0)
            print('m',m,'degree',N,'boxes',len(sets),'mixed moments',c)
    print('OK')


if __name__=='__main__':
    main()
