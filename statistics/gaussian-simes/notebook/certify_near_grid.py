"""Rigorous finite part of note 143. Requires python-flint 0.9.0.
The input alpha intervals are chained by exact dyadic endpoints.
"""
from flint import arb, ctx
from functools import lru_cache

ctx.prec = 192
A = arb
pi, root2 = A.pi(), A(2).sqrt()
lo, hi = A(95)/100, A(105)/100


def require(ok):
    if not ok:
        raise ArithmeticError("Inconclusive comparison")


def G(x):
    return (x/root2).erfc()


def constants():
    c, C = lo, hi
    h = pi/32
    L = (2/pi).sqrt()
    J = (2*A(1).exp()/pi).sqrt()
    D = (2*A(16).log()+2)/256
    require(2*(1+2*C/c).log() < (A(154)/100)**2)
    require(A(154)/100/(c*pi) < A(517)/1000)
    require(c/C/(2*pi).sqrt() > A(36)/100)
    require(G(A(45)/100 * (2*C*pi/6).sin()) > 1-c/3)
    require(1-(-(A(36)/100)**2/2).exp() > A(62)/1000)
    require(A(62)/1000 * 2*16/(pi*C*(A(36)/100)) > L)
    require(C/L*((A(517)/1000)**2+D).sqrt() < A(72)/100)
    require(2*C/L*((A(3)/10)**2+D).sqrt() < A(92)/100)
    require(J*(-(3*c*h).tan()**2).exp()*c*pi/3 > A(120)/100)
    require(A(16)/5*(4*c*h).sin() > A(116)/100)
    require(2*(7*c*h).sin() > A(116)/100)
    require(2*C/J*((2*c*h).tan()**2).exp()/(c*pi/2) < A(111)/100)
    require((C*pi)**2/32 < c)
    require((9*C*h).cos() > 1-c/2)
    require((C*h).sin() < A(104)/1000)
    require(L*C*pi/2 < A(4)/3)
    require(7*c*h > A(65)/100)
    a = A(48)/10
    require((a*a+2).sqrt()/L*(-a*a*(A(65)/100)**2/2).exp() < A(5)/100)
    print("analytic constants passed")


def check(n):
    h = pi/(2*n)
    masses = [((hi*k).min(n-lo*(n-k)))/n for k in range(1,n+1)]
    start, end = G(A(1)/200), G((A(154)/100)/(2*lo*h).tan())
    p = start.upper()
    require(end > 0 and p < 1 and p > end)
    r0 = A(45 if n==3 else 36)/100
    require(n*(2/pi).sqrt()*(r0-r0**3/6-2*n/(200*pi*lo)) > 1)

    @lru_cache(None)
    def factors(bins, zeros):
        table = []
        for j in range(bins):
            x, y = A(j)/bins, A(j+1)/bins
            row = []
            for k in range(1,n+1):
                s = h*((k-1)+(x if k%2 else (1-y)))
                lower = ((k-1)*lo*h).max(pi/2-hi*(pi/2-s)) if zeros else lo*s
                c = lower.cos()
                require(c > 0)
                row.append(1/(c*c))
            table.append(row)
        return table

    count = 0
    max_bins = 0
    min_step = A(1)
    while not p < end:
        # Negative half of the squared thresholds
        values = [-((1-p*q).erfinv()**2) for q in masses]
        for bins, zeros in [(m,z) for m in [1, 8, 32, 128, 512, 2048, 8192] for z in (False,True)]:
            upper = A(0)
            for row in factors(bins, zeros):
                v = values[0]*row[0]
                for k in range(1,n):
                    v = v.max(values[k]*row[k])
                upper += v.exp()
            upper /= bins
            if upper < p * (A(99)/100 if bins < 128 else A(9999)/10000):
                break
        require(0 < upper and upper < p)
        # Strictly above upper, strictly below p, rounded to an exact dyadic.
        new = ((p+63*upper)/64).upper()
        require(upper < new and new < p)
        min_step = min_step.min((p-new)/p)
        p = new
        count += 1
        max_bins = max(max_bins,bins)
        require(count <= 50000)
    require(p < end)
    print(n, count, max_bins, min_step.str(7), end.str(8), p.str(8), flush=True)


if __name__ == "__main__":
    print("python-flint Arb bits",ctx.prec)
    constants()
    print("n intervals max_bins min_relative_step required_lower_alpha reached_alpha")
    for n in range(3,16):
        check(n)
