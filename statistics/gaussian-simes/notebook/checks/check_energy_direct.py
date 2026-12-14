"""Floating-point checks of Note 390, identities (3) and (5). No certification."""
from itertools import product
import numpy as np
from scipy.special import ndtr, ndtri, erfcx, roots_hermitenorm, roots_legendre

if not __debug__:
    raise SystemExit("Use Python without -O")

phi0 = 1/np.sqrt(2*np.pi)
r2 = np.sqrt(2)
def phi(x):
    return phi0*np.exp(-0.5*x*x)


def compute(Y, probs, vec, w, t, b, h):
    # Integrate the normal tail derivative of V=P_b Q_t from the original Q_t.
    # Project first. This also works with repetitions and singular covariance.
    z = -ndtri(np.exp(-t)/2)
    R = 2*phi(z)*np.exp(t)
    A, dA = R**2, 2*R*(R-z)
    sig = np.sqrt(1-b*b)
    mus = (Y @ vec.T)*b
    arg1, arg2 = (mus-z)/sig, (-mus-z)/sig
    U = np.exp(t)*((ndtr(arg1)+ndtr(arg2)) @ w)
    dU = U-np.exp(t)*((phi(arg1)+phi(arg2)) @ w)/(sig*R)
    psi = 2*U-4*h*(np.sqrt(1+U/h)-1)
    psi1 = 2*(1-1/np.sqrt(1+U/h))
    weight = (1+U/h)**(-1.5)/h
    grad = np.zeros_like(Y)
    q, weights = roots_legendre(128)
    for i in range(vec.shape[0]):
        mu, inverse = np.unique(mus[:, i], return_inverse=True)
        end = max(abs(mu))+12+z
        x = z+(end-z)*(q+1)/2
        kernel = ((end-z)/2)*weights*erfcx(x/r2)*np.sqrt(np.pi/2)/sig
        diff = phi((x[None, :]-mu[:, None])/sig)-phi((x[None, :]+mu[:, None])/sig)
        values = (diff @ kernel)[inverse]
        grad += (b*np.exp(t)*w[i])*values[:, None]*vec[i, None, :]
    norm = np.sum(grad**2, axis=1)
    energy = probs @ (psi+0.5*A*weight*norm)
    expected = probs @ ((A+0.5*dA-0.75*A*dU/(h+U))*weight*norm)
    grad_U = b*np.exp(t)/sig*((phi(arg1)-phi(arg2))*w) @ vec
    ibp = probs @ (weight*np.sum(grad_U*grad, axis=1))
    return energy, expected, probs @ (psi1*dU), probs @ psi, ibp


if __name__ == "__main__":
    q, v = roots_hermitenorm(44)
    v = v/v.sum()
    samples = np.array(list(product(q, repeat=2)))
    mass = np.outer(v, v).ravel()
    examples = [
        ([[1, 0]], [1.0]),
        ([[1, 0], [0, 1]], [.5, .5]),
        ([[1, 0], [3/5, 4/5]], [.5, .5]),
        ([[1, 0], [-.5, np.sqrt(.75)], [-.5, -np.sqrt(.75)]], [.2, .4, .4]),
        ([[1, 0], [1, 0], [-1, 0], [.6, -.8], [0, 1]], [.1, .2, .1, .2, .1])]
    errs = []
    for basis, weights in examples:
        A = np.array(basis)
        assert np.allclose((A*A).sum(axis=1), 1)
        for t, b, h in product((.4, 1.4, 3.), (.35, .55), (1., 20.)):
            step = 2e-5
            m, v, p = (compute(samples, mass, A, np.array(weights), s, b, h)
                       for s in (t-step, t, t+step))
            errs.append([abs((p[0]-m[0])/(2*step)-v[1]),
                         abs((p[3]-m[3])/(2*step)-v[2]), abs(v[2]-v[4])])
            assert 0 <= v[0] <= 2.5*sum(weights) and v[1] > 0
    print(len(errs), "quadrature cases, max absolute errors:", np.max(errs, axis=0))
    assert np.max(errs) < 2e-7
