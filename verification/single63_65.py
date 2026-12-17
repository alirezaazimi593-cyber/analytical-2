"""Finite checks for Stages 63–65. Python 3, SymPy. Not a continuum solver."""
from fractions import Fraction as Q
from itertools import product
from math import e, log, sqrt
from sympy import Matrix, Rational, eye
from probes34 import X, Y, Poly, assemble, grid


def update(P, row, gamma):
    col = P * row.T
    pivot = 1 + gamma * (row * col)[0]
    assert pivot >= Rational(1, 2)
    return P - gamma * col * col.T / pivot


def dual_check():
    P, B = eye(3), eye(3)
    for row, gamma in [(Matrix([[1, 2, 0]]), 3),
                       (Matrix([[1, 2, 0]]), 4),
                       (Matrix([[1, 0, 1]]), -Rational(1, 8)),
                       (Matrix([[1, 0, -1]]), -Rational(1, 8))]:
        P = update(P, row, gamma)
        B += gamma * row.T * row
        assert B.inv() == P
    # z0 >= 0, z2 = 0. Check the multiplier sign on an active inequality.
    row = Matrix([[-2, 1, 3]])
    z = Matrix([0, 1/B[1, 1], 0])
    corrected = z.T * B
    assert corrected[0] - row[0] > 0 and corrected[1] == row[1]
    exact = (2 * row * z - z.T * B * z)[0]
    assert exact == (corrected * P * corrected.T)[0]
    for v, w in product(range(-6, 7), range(7)):
        b = row + Matrix([[w, 0, v]])
        assert (b * P * b.T)[0] >= exact
    print("4 rank-one updates and 91 dual bounds passed")


def plate_trials():
    count = 0
    for t2, n, k, x in product((1, 2), (0, 7, None), (0, 13, None), (3, 5)):
        data = (10, 6, 300, Q(1, 4), 1, t2)
        U = grid(*data)[2]
        site = (x, 3, 1, 1)
        d = X * (10-X)
        factor = (X-x)*(X-x)+(Y-3)*(Y-3) if n is None else Poly(1)
        upper = U
        for common, positive in [(0, 0), (1, 0), (0, 1), (-1, 1)]:
            w = d*common
            fields = (w+d*factor*positive, w, Poly(), Poly(), Poly(), Poly())
            A, G, *_ = assemble(data, site, (n, k), fields, (4, 2))
            for scale in [1, 2, 4, 8]:
                trial = U - max(Q(0), U*G-A)*scale**2/(1+G*scale**2)
                assert 0 < trial <= U
                if G:
                    assert trial >= min(U, A/G)
                upper = min(upper, trial)
            count += 1
        assert upper <= U
    print(count, "exact plate trials passed")


def ramp(x):
    return max(0, min(1, x))


def tree_selector(j, roots):
    # Synthetic f(x)=distance to finitely many exact targets on [0,1].
    # Each leaf supplies its exact lower interval endpoint for f.
    n = 2**j
    widths = [min(max(0, Q(i,n)-x, x-Q(i+1,n)) for x in roots)
              for i in range(n)]
    weights = [ramp(1-j*t) for t in widths]
    centers = [Q(2*i+1, 2*n) for i in range(n)]
    record, result = 0, 0
    for v, center in zip(weights, centers):
        step = max(0, v-record)
        result += step*center
        record += step
    assert record == 1
    return result


def selection_check():
    for roots in [[Q(3,10), Q(4,5)], [Q(1,2), Q(3,4)], [Q(0)], [Q(1)]]:
        for j in (4, 7, 10, 13):
            y = tree_selector(j, roots)
            assert 0 <= y <= 1
            assert abs(y-min(roots)) <= Q(1,j)+Q(1,2**j)
    # Finite-step oracle with adjustable width; no undecidable comparisons.
    for j in (4, 8, 12):
        n = 2**j
        z = [Q(2*i+1,2*n) for i in range(n)]
        err = Q(1,n)
        for x in [Q(0), Q(1,2), Q(1)]:
            # gap=max(0,z-1/2)^2, plus a bounded uniform perturbation
            approx = [max(0,t-Q(1,2))**2+err for t in z]
            c = min(abs(x-t)+j*max(0,g-err-err) for t,g in zip(z,approx))
            o = min(abs(x-t)+2*ramp(1-j*max(0,g-err)) for t,g in zip(z,approx))
            assert abs(c+o-abs(x-Q(1,2))) <= 2/sqrt(j)+2*sqrt(err)
    print("16 tied/endpoint selections and 9 boundary queries passed")


def sync_step(previous, widths, midpoints, hard_mid):
    worst, r = 0, 0
    for k,w in enumerate(widths, 1):
        worst = max(worst,w)
        r += max(0,1-k*k*worst)
    q = min(previous+1, r)
    z = 0
    for k,(w,m) in enumerate(zip(widths,midpoints),1):
        weight = max(0, 1-abs(q-k))
        if weight:
            assert k*k*w < 1
        d = max(0,k*(hard_mid-m))
        z += weight*d/(1+d)
    return q,z


def sequence_check():
    for branch in ("inverse", "singular", "zero"):
        q = 0
        for j in range(1,181):
            widths = [(1+k*k)/j**4 for k in range(1,j+1)]
            def loss(k):
                if branch == "inverse":
                    return 4/(k+3)
                if branch == "singular":
                    return 1/sqrt(k)
                return 0
            mids = [8-loss(k)+widths[k-1]/4 for k in range(1,j+1)]
            next_q, z = sync_step(q, widths, mids, 8)
            assert q <= next_q <= q+1
            assert 0 <= z <= 1.00000000001
            q = next_q
        assert q > 100
        assert abs(z-{"inverse":.8, "singular":1, "zero":0}[branch]) < .1
    print("540 synchronized finite levels passed")


def slope_check():
    c = 2-e/2
    count = 0
    for i, j in product(range(64),range(-100,101)):
        a, x = 2**(-i/8), j/100
        v = (1-a)**2+2*a*(1-x)
        val = ((1-a*x)*log(v)+2*a*x)/a**2 if v else 2
        assert val >= c-1e-8
        count += 1
    x = 1-e/2
    assert abs((1-x)*log(2-2*x)+2*x-c)<1e-14
    print(count, "kernel samples and exact minimizing configuration checked")


if __name__ == "__main__":
    dual_check()
    plate_trials()
    selection_check()
    sequence_check()
    slope_check()
