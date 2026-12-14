"""Print a self-contained SVG for Note 415. Python 3.10+, standard library only."""
from math import acosh, erf, erfc, exp, sqrt, tanh


def f(k):
    return acosh(20*exp(k))


def sign(k):
    t = tanh(f(k))
    return f(k)-2*k*(1/t+t)


def value(k):
    if k == 0:
        return 2.5
    b = sqrt(2*k)
    d = f(k)/b
    return 100*(erfc(d/sqrt(2))+(erf((d-b)/sqrt(2))+erf((d+b)/sqrt(2)))/80)


# Throughout the displayed range d(b) is attained at b.
lo, hi = 0.0, 2.2
assert f(hi)-2*hi/tanh(f(hi)) > 0 and sign(lo)>0>sign(hi)
for _ in range(55):
    mid = (lo+hi)/2
    if sign(mid)>0:
        lo = mid
    else:
        hi = mid
peak = (lo+hi)/2
assert value(2) < value(0) < value(1) < value(peak)
ink, muted, line, green, orange = "#142C3C","#425D70","#D3DFE4","#006F70","#B14318"


def x(k):
    return 110+375*k


def y(p):
    return 139+2000*(2.54-p)


def label(px, py, text, size=18, fill=ink, align="start", weight=400):
    print(f'<text x="{px:.2f}" y="{py:.2f}" text-anchor="{align}" fill="{fill}" '
          f'font-size="{size}" font-weight="{weight}">{text}</text>')


def segment(x1,y1,x2,y2,stroke,width=1):
    print(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" fill="none" '
          f'stroke="{stroke}" stroke-width="{width}"/>')


print('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 556" width="1000" height="556" role="img" aria-labelledby="title description">
<title id="title">Limiting Simes rejection probability / Simes 极限误报率</title>
<desc id="description">At level 5%, the limiting probability rises from 2.5% to about 2.525% and then falls to 2.447% at kappa 2. The vertical axis starts at 2.40%.</desc>
<rect width="1000" height="556" rx="12" fill="#FAFCFD"/>
<g font-family="Arial, DejaVu Sans, Noto Sans CJK SC, Microsoft YaHei, sans-serif">''')
label(40,46,"Limiting Simes rejection probability   /   Simes 极限误报率",28,ink,weight=700)
label(40,80,"Nominal level  5%     ·     Within-group correlation  0.5     /     名义水平  5%     ·     组内相关  0.5",18,muted)
for j in range(8):
    p=2.40+0.02*j
    segment(x(0),y(p),x(2.2),y(p),line if j!=5 else "#8CA4AD",1 if j!=5 else 1.6)
    label(x(0)-14,y(p)+6,f"{p:.2f}%",17,muted,"end")
for j in range(12):
    k=0.2*j
    segment(x(k),y(2.40),x(k),y(2.40)+6,muted)
    label(x(k),y(2.40)+27,f"{k:.1f}",16,muted,"middle")
points = " ".join(f"{x(k/200):.2f},{y(value(k/200)):.2f}" for k in range(441))
print(f'<polyline points="{points}" fill="none" stroke="{green}" stroke-width="4" stroke-linejoin="round"/>')
for k in [0,1,peak,2]:
    color = orange if k==peak else green
    print(f'<circle cx="{x(k):.2f}" cy="{y(value(k)):.2f}" r="6.5" fill="{color}" stroke="white" stroke-width="2"/>')
segment(x(peak)+5,y(value(peak))-5,x(peak)+44,126,orange,1.5)
label(x(peak)+51,129,"κ ≈ 1.230    ·    2.5250%",19,orange,weight=700)
label(x(0)+7,y(value(0))-15,"2.5000%",18,green,weight=700)
label(x(1)-5,y(value(1))-12,"2.5199%",18,green,"end",700)
label(x(2)-16,y(value(2))+8,"2.4469%",18,green,"end",700)
label(520,489,"κ = (log m) × between-group correlation     ·     κ = (log m) × 组间相关",19,ink,"middle",600)
label(520,531,"Vertical axis enlarged   ·   limiting values only     /     纵轴已放大，仅表示极限值",17,muted,"middle")
print("</g></svg>")
