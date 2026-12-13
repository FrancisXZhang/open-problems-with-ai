"""Rational arithmetic for selected margins in Notes 256-261."""
from fractions import Fraction as Q

gamma = Q(14, 15)
cap = Q(19, 20)
delta = Q(1, 300000)
U = 1 + gamma
D = Q(199, 200)
K = 240
loss = Q(1, 1000)
gate_loss = Q('0.043')
eps = Q(1, 10**4)
sigma = Q('2.1')*eps
coarse = Q('0.015')


def check(name, lhs, rhs):
    assert lhs > rhs, (name, lhs, rhs)
    print(name, lhs, '>', rhs)


if __name__ == '__main__':
    check('near group residual exponent', Q(1, 10000), 4*Q('0.0003')**2)
    check('group loss absorption', loss, Q(1, 10000))
    check('neighbor median upper', Q('1.4')**2, U+Q('0.001'))
    # A difference of squares bounded below, with the sum of roots below 3.
    check('mean minus quantile limit', (1-eps**2)*(U+Q('0.0005'))-U, 3*Q('0.00001'))
    check('conditional tail at 2a', (1-eps**2-Q('0.7'))**2/2, Q(1,50))
    check('exceptional weight', D, gamma+Q('0.001'))
    check('separation', 2-2*(U+Q('0.001'))/(1+cap), Q('0.01'))
    check('width relative to a group', D-gamma, Q('0.06'))
    check('outside conditional probability', 1-gamma-3*delta, Q('0.06'))
    check('weak residual gate', (1-delta)/(1+delta)-gamma-gate_loss, Q('0.02'))
    check('strong residual gate', 2-U-gate_loss, Q('0.02'))
    check('gate shift cost', gate_loss, 2*Q('1.4')*coarse)
    check('gate stays positive', 1-cap, coarse)
    check('coarse displacement coefficient', coarse**2/4, 8*sigma**2)
    check('coarse tail rate', coarse**2/(16*sigma**2), 201)
    check('large threshold tail rate', 1/(16*sigma**2), 101)
    check('large threshold series', 99*16, 150)
    check('representative cap', Q('1.395')**2, U)
    check('small retained mass', 1+D, Q('1.411')**2)
    check('required gap', Q('1.411')-coarse, Q('1.395'))
    check('tail Markov', 200-30, 150)
    check('rare envelope', 60-40-3*gamma, 1+loss)
    check('small gap relative to Q', Q(20), Q(16))
    check('strong pair margin', 1+D-U, Q('0.06'))
    def weak(k):
        return (k-1)*(1-gamma)-k*(k-1)*delta-2*gamma*delta
    minimum, k = min((weak(k), k) for k in range(2, K))
    check('weak tuples (minimum at k=%d)' % k, minimum, Q('0.06'))
    assert all(Q(i)/(1+(i-1)*delta)-1-(i-1)*gamma-2*gamma*delta >= weak(i)
               for i in range(2,K))
    check('big weak set with one band', K/(1+(K-1)*delta)-(K+3)*gamma, 10)
    check('retained power', Q('0.02'), loss)
    print('All selected margins passed.')
