"""Certified tables, independent point checks and replay of the three-angle proof."""
from itertools import product
from math import isqrt
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from flint import arb, ctx

if not __debug__:
    raise SystemExit("Run with Python assertions enabled.")
ctx.prec = 100
S, N, K, D = 2**24, 2**13, 2**14, 10**8
TIERS = ((1024, 4096, 70), (4096, 5632, 38), (5632, 6656, 12))


def jobs():
    for low, high, c in TIERS:
        a = D//20
        while a < 9*D//10:
            step = c*a*isqrt(a)*(D-a)//(1000*D*isqrt(D))
            assert step > 0
            b = min(a+step, 9*D//10)
            yield low, high, a, b
            a = b


def enclose(x):
    y = (S*x).lower().floor().unique_fmpz()
    assert y is not None and y <= S*x and S*x <= y+1
    return int(y)


def accepts(i, j, k):
    return int(all(label > rank for rank, label in enumerate(sorted((i, j, k)))))


def mixed(i, j, k):
    return sum((-1)**(u+v)*accepts(i+u, j+v, k) for u, v in product(range(2), repeat=2))


def audit_labels():
    table = [(0, 0, 0, 0), (0, 0, 0, 1), (0, 0, 1, 0),
             (0, 0, 0, -1), (0, 1, 0, 0), (0, -1, -1, 0)]
    assert [tuple(mixed(i, j, k) for k in range(4))
            for i in range(3) for j in range(i, 3)] == table
    # Add an independent third p-value. Conditional on the first two labels,
    # the identity for the rejection probability is affine in t.
    for i, j in product(range(4), repeat=2):
        def reject(u, v):
            return int(i < u or j < v or max(i, j) < u+v)
        for t in (0, 1):
            left = sum(m*(1-accepts(i, j, k)) for k, m in enumerate((t, t, t, 1-3*t)))
            right = t+(1-3*t)*reject(1, 1)+t*(reject(1, 2)+reject(2, 1))
            assert left == right
    print("acceptance table, mixed differences and independent anchor verified", flush=True)


def reference(alpha, A, B, C):
    """Direct regression on two observations. No sum/difference rotation or grouping."""
    x, y, r = [(arb.pi()*i/(2*N)).cos() for i in (A, B, C)]
    den = 1-r*r
    sd = ((1-x*x-y*y-r*r+2*x*y*r)/den).sqrt()
    assert sd > 0
    rt = arb(2).sqrt()
    z = [rt*(alpha*k/3).erfcinv() for k in (1, 2, 3)]
    out = arb(0)
    for i, j, f, g in product(range(3), range(3), (-1, 1), (-1, 1)):
        u, v = f*z[i], g*z[j]
        mu = ((x-r*y)*u+(y-r*x)*v)/den
        density = (-(u*u-2*r*u*v+v*v)/(2*den)).exp()
        ends = [arb(1)]
        for w in z:
            ends.append((((w-mu)/(rt*sd)).erf()+((w+mu)/(rt*sd)).erf())/2)
        ends.append(arb(0))
        signed = sum(mixed(i, j, k)*(ends[k]-ends[k+1]) for k in range(4))
        out -= f*g*density*signed/2
    return out


def make(f):
    assert arb.pi()/16 < arb('0.2') and (arb.pi()*13/32).cos() < arb('0.3')
    rt = arb(2).sqrt()
    rows = list(jobs())
    print(S, 2*N, K, D, len(rows), file=f)
    for i in range(1, 2*N):
        print(enclose((arb.pi()*i/(4*N)).cos()), file=f)
    for i in range(1, 8*K+1):
        x = arb(i)/K
        print(enclose((-x*x/2).exp()), enclose(1-(x/rt).erfc()/2), file=f)
    for i, j, a, b in rows:
        alpha = arb(b)/D
        print(i, j, a, b, *(enclose(rt*(alpha*k/3).erfcinv()) for k in (1, 2, 3)), file=f)
    points = [(N, N, 1024), (N, N, 6656), (1024, 1024, 1024),
              (1339, 4480, 4480), (6000, 7200, 7200), (1024, 1024, 2047),
              (4352, 6144, 10239), (6784, 7296, 8352), (2600, 3300, 4400),
              (7912, 8600, 2096), (1201, 5345, 5762)]
    indices = (0, 40, 100, 150, 245, 374, 400, len(rows)-1)
    print(len(points)*len(indices), file=f)
    for j in indices:
        alpha = arb(rows[j][3])/D
        for point in points:
            print(j, *point, enclose(reference(alpha, *point)), file=f)


def main():
    audit_labels()
    compiler = shutil.which(os.environ.get("CXX", "c++"))
    if not compiler:
        raise SystemExit("C++17 compiler required")
    source = Path(__file__).with_name("audit_three_angles.cpp")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/"angles"
        subprocess.run([compiler, "-std=c++17", "-pthread", "-O3", str(source),
                        "-o", str(exe)], check=True)
        with tempfile.TemporaryFile(mode="w+t", dir=tmp, encoding="ascii") as f:
            make(f)
            f.seek(0)
            subprocess.run([str(exe)], stdin=f, check=True)


if __name__ == "__main__":
    main()
