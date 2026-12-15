"""Exact finite tests of the moving intervals in Note 1112. Python 3.10+."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Enable assertions.")


def cells(data, a, p):
    queue = [(F(start), F(1)) for start in range(-2, 2)]
    while queue:
        left, s = queue.pop()
        group = [i for i in data if left <= i[0] < left+s]
        if not group:
            continue
        w = sum(i[3] for i in group)
        if w < 128*p*s and 4*p*s > a:
            queue.extend([(left, s/2), (left+s/2, s/2)])
            continue
        yield left, s, w, group


def whole_strip(group, a, t, left, right):
    # For each label the maximum over y is at an endpoint.
    costs = sorted((max(abs(f*(left-b)+r*t), abs(f*(right-b)+r*t))-a, w)
                   for b, f, r, w in group)
    # At each possible jump, check the strict inequality BEFORE counting ties.
    points = {F(0), 3*t}
    points.update(q for q, _ in costs if 0 < q < 3*t)
    for m in points:
        assert sum(w for q, w in costs if q < m) > m
    return len(points)


def audit(a, p, data):
    assert 0 < a <= p <= 1
    total = sum(w for b, f, r, w in data)
    assert total <= 1
    for b, f, r, w in data:
        assert abs(b) <= F(3, 2) and p <= abs(f) <= 2*p and abs(r) <= 1 and w > 0
    light = heavy = strips = tested = 0
    covered = area = F(0)
    for left, s, w, group in cells(data, a, p):
        assert s > a/(8*p)
        covered += w
        if w < 128*p*s:
            light += 1
            area += s*w/1024
            for j in range(1, 9):
                t = w*j/8192
                assert 0 < t <= p
                tested += whole_strip(group, a, t, left, left+s)
                strips += 1
        else:
            heavy += 1
            area += s*a/8
            for j in range(9, 17):
                t = p*s*j/16
                zeros = [(b-r*t/f, v) for b, f, r, v in group]
                assert 0 < t <= p
                for center, _ in zeros:
                    points = {abs(b-center) for b, v in zeros if 0 < abs(b-center) <= 2*s}
                    points.add(2*s)
                    if all(sum(v for b, v in zeros if abs(b-center) < l) >= 4*p*l
                           for l in points):
                        break
                else:
                    raise AssertionError("No admissible center.")
                lo, hi = center-a/(8*p), center+a/(8*p)
                assert -4 <= lo <= hi <= 4 and left-2*s <= lo <= hi <= left+3*s
                tested += whole_strip(group, a, t, lo, hi)
                strips += 1
    assert covered == total and area/8 >= a*total/65536
    return light, heavy, strips, tested


def main():
    totals = [0]*4
    cases = 0
    for p in (F(1), F(1, 32), F(1, 128), F(1, 10**6)):
        for width in (1, 2, 8, 64, 2**14):
            a = p/width
            for size in (1, 7, 25):
                for mode in range(4):
                    data = []
                    for j in range(size):
                        b = (F(0), F(-3, 2) if j % 2 else F(3, 2),
                             F((17*j % 23)-11, 8), F(j % 5-2, width*8))[mode]
                        f = p*(-1)**j*(1+F((j+mode) % 5, 4))
                        r = (F(1), F(-1), F(0), F(7, 8))[(j+mode) % 4]
                        w = F(1, size) if mode < 2 else F(2**j, 2**size-1)
                        data.append((b, f, r, w))
                    values = audit(a, p, data)
                    totals = [x+y for x, y in zip(totals, values, strict=True)]
                    cases += 1
    print("Cases, light cells, heavy cells, strips, mass thresholds")
    print(cases, *totals)


if __name__ == "__main__":
    main()
