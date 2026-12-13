"""Check the averaged share and total rejection in note 85, using Arb."""
from flint import arb, ctx
from math import factorial

ctx.prec = 192
rho = arb(3)/20
t = arb(1)/60
deg = 24

def coeffs(u):
    x = arb(2).sqrt()*(1-u).erfinv()
    h = [arb(1),x]
    for k in range(1,deg-1):
        h.append(x*h[-1]-k*h[-2])
    mult = (2/arb.pi()).sqrt()*(-x*x/2).exp()
    return {k:mult*h[k-1] for k in range(2,deg+1,2)}

H = {j:coeffs(j*t) for j in (1,2,3)}
def joint(i,j):
    core = i*j*t*t + sum(rho**k*H[i][k]*H[j][k]/factorial(k) for k in H[i])
    return core+arb(0,(rho**(deg+2)/4).upper())

def certify(name,value,lo,hi):
    print(name,value.str(19))
    if not (arb(lo)<value<arb(hi)):
        raise ArithmeticError("enclosure failed")

if __name__=="__main__":
    j12,j13,j22,j23,j33=[joint(i,j) for i,j in [(1,2),(1,3),(2,2),(2,3),(3,3)]]
    q0=1-6*t+j33
    q1=2*(2*t-j33+j13)
    q2=j33-2*j13-j22+2*j12
    b=q0+3*q1/2+3*q2
    d=(1-3*t)*(2*j12-j22)+2*t*(j13+j23-j33)
    print("degree",deg,"absolute remainder per J <=",(rho**(deg+2)/4).upper().str(8))
    certify("B1",b,"0.99999702","0.99999703")
    certify("F",3*t-d,"0.0499157","0.0499159")
    certify("B2 = B3",(3*(1+d/(1-3*t))-b)/2,"1.00013","1.00014")
    # Independent grid enumeration. Category i is ((i-1)t,it] for i=1,2,3.
    # Category 4 is (3t,1]. The two dependent coordinates are exchangeable.
    def cdf(i,j):
        if min(i,j)==0:return arb(0)
        if i==j==4:return arb(1)
        if max(i,j)==4:return min(i,j)*t
        return joint(i,j)
    fg=arb(0)
    bg=arb(0)
    for i in range(1,5):
        for j in range(1,5):
            p=cdf(i,j)+cdf(i-1,j-1)-cdf(i-1,j)-cdf(i,j-1)
            if not p>0:raise ArithmeticError("unverified cell")
            for k in range(1,5):
                cell=[i,j,k]
                if any(v<=r for r,v in enumerate(sorted(cell),1)):
                    fg+=p*(t if k<4 else 1-3*t)
                elif k==4:
                    bg+=3*p/cell.count(4)
    if not (fg.overlaps(3*t-d) and bg.overlaps(b)):
        raise ArithmeticError("disjoint enclosures")
    certify("grid B1",bg,"0.99999702","0.99999703")
    certify("grid F",fg,"0.0499157","0.0499159")
