"""Verify the circular coefficients via edge counts and check the integer sums."""
from check_pair_rotations import (begin,compile_cpp,n,weights,scale,header,test,
                                  need,column,q,P,V,unit,tempfile)
from check_star_bernstein import tensor
from audit_star_bridge import add,product as interval_product,down
from math import comb,factorial
from fractions import Fraction as F
from itertools import product,combinations_with_replacement


def direct(h,l):
    # (1+x)^(h+2l) (1-x)^(h-2l) via binomial expansion.
    a,b=h+2*l,h-2*l
    D=16**h*factorial(a)*factorial(b)
    row=[]
    for i in range(h//2+1):
        coeff=sum((-1)**j*comb(b,j)*comb(a,2*i-j) for j in range(2*i+1))
        mult=1 if 2*i==h else 2
        t=coeff*(-1)**i*mult
        for k in (i,h-i):
            t*=factorial(2*k)//factorial(k)
        row.append(t)
    return row,F((1 if l==0 else 2),D)


def check_weights():
    count=0
    for h in list(range(1,30))+[60,91,120,151,191,192]:
        for l in list(range(h//2+1)) if h<40 else (0,1,h//4,h//2-1,h//2):
            row,d=direct(h,l)
            size=0
            for i,(t,(a,b)) in enumerate(zip(row,weights(h,l),strict=True)):
                z=t**2*d
                mult=1 if 2*i==h else 2
                size+=z*4**h/(mult*comb(2*i,i)*comb(2*h-2*i,h-i))
                if t<0:
                    a,b=-b,-a
                need(0<=a<=b and a*a<=z*scale**2<=b*b)
                count+=1
            need(size==1,h,l)
    print('mode weights and normalization',count)


def wick(h,i,j,c,s):
    val=F(0)
    for a in range(2*min(i,j)+1):
        b,d=2*i-a,2*j-a
        e=2*h-a-b-d
        if e<0:
            continue
        val+=c**(a+e)*(-s)**b*s**d/(factorial(a)*factorial(b)*factorial(d)*factorial(e))
    for k in (i,h-i,j,h-j):
        val*=F(factorial(2*k),2**k*factorial(k))
    return val


def compare():
    total=0
    for h in range(1,13):
        m=h//2+1
        rows=[direct(h,l) for l in range(m)]
        for c,s in [(F(1),F(0)),(F(3,5),F(4,5)),(F(5,13),F(-12,13)),(F(20,29),F(21,29))]:
            need(c*c+s*s==1)
            cos=[F(1),1-8*c*c*s*s]
            for _ in range(2,m):
                cos.append(2*cos[1]*cos[-1]-cos[-2])
            bypair=[[F(0) for _ in range(m)] for _ in range(m)]
            for i,j in product(range(h+1),repeat=2):
                bypair[min(i,h-i)][min(j,h-j)]+=wick(h,i,j,c,s)
            for i,j in product(range(m),repeat=2):
                value=sum(row[i]*row[j]*d*cos[l] for l,(row,d) in enumerate(rows))
                need(value==bypair[i][j],h,i,j)
                total+=1
    print('angle expansion versus edge counts',total)


def check_partial(proc,a,b):
    cols=[column(a,b,k,n)[0] for k in (4,3,2,1)]
    rows=list(zip(*cols))
    # Check short prefixes against a full run with higher input rows set to zero.
    lim=19
    text=['0']
    for j,row in enumerate(rows):
        text.append(' '.join(str(v if j<=lim else 0) for x in row for v in x))
    proc.stdin.write(('\n'.join(text)+'\n').encode())
    proc.stdin.flush()
    got=tuple(map(int,proc.stdout.readline().split()))
    labels=list(combinations_with_replacement(range(4),2))
    Q={(s,t):tensor(s+t) for s in labels for t in labels}
    acc=[(0,0)]*(lim+1)
    low=P
    power=(2**50,)*2
    for h in range(1,n+1):
        if h<=2*lim:
            for l in range(h//2+1):
                out={k:(0,0) for k in labels}
                for i,w in enumerate(weights(h,l)):
                    if h-i>lim:
                        continue
                    for x,y in labels:
                        term=interval_product(rows[i][x],rows[h-i][y])
                        if x!=y:
                            term=add(term,interval_product(rows[i][y],rows[h-i][x]))
                        out[x,y]=add(out[x,y],interval_product(down(term,V),w))
                out={k:down(v,scale) for k,v in out.items()}
                z=(0,0)
                for x in labels:
                    line=(0,0)
                    for y in labels:
                        line=add(line,interval_product((Q[x,y],)*2,out[y]))
                    z=add(z,interval_product(line,out[x]))
                acc[l]=add(acc[l],down(interval_product(power,z),2**62))
        power=down(tuple(v*q.numerator for v in power),q.denominator)
        end=acc[0][0]-sum(max(-x,y) for x,y in acc[1:])
        low=min(low,end)
    need(got==(n,low,end),got,low,end)


def main():
    check_weights()
    compare()
    with tempfile.TemporaryDirectory() as folder,begin(compile_cpp(folder),header()) as proc:
        for a,b in [(50000,50150),(386000,388400),(850000,852600),(999895,999900)]:
            check_partial(proc,a,b)
        proc.stdin.close()
        need(proc.wait()==0)
    print('finite recurrence checks',4)
    print('OK')


if __name__=='__main__':
    main()
