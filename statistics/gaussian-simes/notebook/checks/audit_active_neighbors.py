"""Finite audits for Notes 301-304. These do not certify the Gaussian estimates."""
from fractions import Fraction as F
from itertools import combinations, product

def ip(u, v):
    return sum(a*b for a, b in zip(u, v))

def gram_squares():
    # Each vector has squared norm 1 or 2, so 4 times every squared
    # correlation is integral. Include cycles of negative sign product.
    vectors = [(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),
               (0,1,1),(0,1,-1),(1,0,1),(1,0,-1)]
    V = range(len(vectors))
    B = [[4*ip(x,y)**2 // (ip(x,x)*ip(y,y)) for y in vectors] for x in vectors]
    signed = sum(ip(x,y)*ip(y,z)*ip(z,x) < 0
                 for x,y,z in combinations(vectors, 3))
    assert signed > 0
    # Sum over ordered triples, including repeats, using permutation counts.
    terms = []
    for i in V:
        for j in range(i+1):
            for k in range(j+1):
                f = 2*(B[i][j]+B[i][k]+B[j][k])
                terms.append((i,j,k,1 if i==k else 3 if i==j or j==k else 6,f))
    checked = nontrivial = 0
    worst = F(1)
    for w in product(range(3),repeat=len(vectors)):
        W = sum(w)
        if not W:
            continue
        energy = sum(w[i]*w[j]*B[i][j] for i in V for j in V)
        # For every tested direction, Cauchy with its rank-one projector.
        assert all(sum(w[i]*row[i] for i in V)**2 <= 4*energy for row in B)
        moment = good = 0
        # (1.2 / 1.02)^2 * 3^2 = 3600/289.
        for i,j,k,c,f in terms:
            mass = c*w[i]*w[j]*w[k]
            moment += mass*f
            good += mass*(289*f*W*W <= 3600*energy)
        assert moment == 6*energy*W
        assert 4*good > W**3
        nontrivial += good < W**3
        worst = min(worst,F(good,W**3))
        checked += 1
    assert nontrivial > 0
    print("signed negative triples, weights, cases excluding some samples",
          signed, checked, nontrivial)
    print("minimum good fraction for the small three-draw examples", worst)

def repeated_indices():
    # 100 orthogonal directions, ordered draws with replacement.
    # Check a Frobenius cutoff <1 in a second example.
    for n in (3,4,5,6,7,8):
        size = 100
        threshold = F(36*n*n,25*size)
        assert threshold < 1
        exact = F(1)
        for k in range(n):
            exact *= F(size-k,size)
        assert exact > F(1,4)
    print("orthogonal family, draws 3 through 8, last exact fraction", exact)

def budgets():
    assert F(51*12,10*144) == F(17,40)
    assert F(17,40)*F(202,200) <= F(43,100)
    assert 1-(F(102,120))**2 > F(1,4)
    assert F(57,100)-F(3,72)>F(52,100)
    assert F(52,100)*50 == 26
    assert 72*(1-F(2,12)) == 60 and 72*(1-F(4,12)) == 48
    # Error exponents after the middle range is restored.
    assert max(1+6-60,1+1-60) < -F(1,2)
    assert 1+3-60 < -51
    assert 5+2+2-48 == -39
    assert 1+F(1,2)+6-60 < -F(55,2)
    # Example, including arbitrary added tests.
    beta = F(6,25)
    assert beta/12 == F(1,50)
    assert F(1,500)+2*F(1,2000)<min(F(1,200),beta/72)
    assert F(3,4)<1-beta
    assert F(1,10**8)+F(1,5000)**2 < (F(1,50)**2-F(1,10**8))**2
    assert (1-F(1,289))/(72*4) == F(1,289)
    print("local counting, middle-range exponents and augmentation constraints passed")

if __name__ == "__main__":
    budgets()
    gram_squares()
    repeated_indices()
