"""Optional floating-point cross-check of five finite moment pairs in Note 382.
Uses a conditional integral with truncation at v=150. No certified error bound.
"""
from math import exp, log, log1p, sqrt, comb, fsum, pi
from scipy.integrate import quad
from scipy.special import ndtr, ndtri
from pathlib import Path
import re
if not __debug__:
    raise SystemExit("Use Python without -O")
folder = Path(__file__).resolve().parent
if folder.name == "checks":
    folder = folder.parent / "results"
rows=[tuple(map(int,re.findall(r'\((\d+),',s))) for s in (folder / 'quadratic-tail-checks.txt').read_text().splitlines() if s.startswith('d =')]
assert len(rows) == 5 and all(len(line)==2 for line in rows)
for d,(ref2,refm) in zip((64,256,1024,4096,16384),rows):
    # Direct integration in the first projection, without differentiating in rho.
    t=sqrt(d)
    x=-ndtri(exp(-t)*.5)
    def joint(r):
        if r==1: return exp(t)
        sig=sqrt((1-r)*(1+r))
        def integrand(v):
            z=x+v/x
            return exp(2*t-z*z/2)*sqrt(2/pi)/x*(ndtr((r*z-x)/sig)+ndtr((-r*z-x)/sig))
        return quad(integrand,0,150,epsabs=1e-13,epsrel=1e-12,limit=260)[0]
    mid=d//2
    mass=comb(d,mid)/2**d
    parts=[mass]
    for k in range(1,mid+1):
        mass *= (mid-k+1)/(mid+k)
        if mass < 1.e-230: break
        parts.append(2*mass*joint(k/mid))
    z2=fsum(parts)
    def moment(a):
        return exp(-a*t-a*a-mid*log1p(-2*a/t))
    mse=z2-4*exp(t)*ndtr(-x*sqrt(1-2/t))*moment(1)+exp(2.)*moment(2)
    err=max(abs(z2-(ref2+.5)*1e-10),abs(mse-(refm+.5)*1e-10))
    print('dimension',d,'E[H^2]',round(z2,10),'MSE',round(mse,10),'difference from interval midpoints',format(err,'.4g'))
    assert err < 1e-8
print('Double-precision cross-check only, five dimensions.')
