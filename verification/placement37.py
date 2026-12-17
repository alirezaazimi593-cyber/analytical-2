"""Exact rational Stage 37 envelope for a rectangular site box."""
from fractions import Fraction as F
from itertools import combinations, product


def envelope(box, beta, trials):
    """Return upper bound and all envelope maximizers. Rows are x,y,A,px,py."""
    x0, x1, y0, y1 = map(F, box)
    beta = F(beta)
    if beta <= 0 or x1 < x0 or y1 < y0:
        raise ValueError("invalid box or curvature")
    forms = []
    for row in trials:
        x, y, a, p, q = map(F, row)
        forms.append((p-2*beta*x, q-2*beta*y,
                      a-p*x-q*y+beta*(x*x+y*y)))
    if not forms:
        raise ValueError("at least one cut is required")
    lines = [(1, 0, -x0), (1, 0, -x1), (0, 1, -y0), (0, 1, -y1)]
    lines.extend(tuple(i-j for i, j in zip(f, g))
                 for f, g in combinations(forms, 2))
    points = set(product((x0, x1), (y0, y1)))
    for (a, b, c), (d, e, f) in combinations(lines, 2):
        det = a*e-b*d
        if det:
            x, y = F(b*f-c*e, det), F(c*d-a*f, det)
            if x0 <= x <= x1 and y0 <= y <= y1:
                points.add((x, y))
    scores = {z: beta*(x*x+y*y)+min(a*x+b*y+c for a, b, c in forms)
              for z in points for x, y in [z]}
    top = max(scores.values())
    return top, sorted(z for z in points if scores[z] == top)


def check_envelope():
    box = (-1, 1, -1, 1)
    cuts = [(0, 0, 10, p, q) for p, q in product((-3, 3), repeat=2)]
    assert envelope(box, 1, cuts+cuts) == (10, [(0, 0)])
    assert envelope(box, 1, [(0, 0, 2, 0, 0)]) == (
        4, list(product((-1, 1), repeat=2)))
    assert envelope((0, 1, 0, 0), 1, [(0, 0, 0, 2, 0),
                     (1, 0, 0, -2, 0)]) == (F(5, 4), [(F(1, 2), 0)])
    for k in range(1, 21):
        trials = [(F(i, 3), F(j, 3), 5+i, k*j, 2*i-k)
                  for i, j in ((1, 2), (-2, -1), (3, 0), (0, 1))]
        beta = F(k, 7)
        top, sites = envelope(box, beta, trials)
        def value(X, Y):
            return min(a+p*(X-x)+q*(Y-y)+beta*((X-x)**2+(Y-y)**2)
                       for x, y, a, p, q in trials)
        assert all(value(*z) == top for z in sites)
        assert all(value(F(i, 8), F(j, 8)) <= top
                   for i, j in product(range(-8, 9), repeat=2))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def tr(a):
    return list(map(list, zip(*a)))


def check_transport():
    # Verify J^T Z' J + (h.Pv) Hess(chi) = Z for nonsymmetric J.
    for i, j in product(range(-5, 6), repeat=2):
        x, y = F(i, 30), F(j, 30)
        J = [[1+2*x, -x], [2*y, 1-y]]
        det = 1+2*x-y
        P = [[(1-y)/det, -2*y/det], [x/det, (1+2*x)/det]]
        assert mul(tr(J), P) == [[1, 0], [0, 1]]
        v = mul(P, [[3], [-2]])
        t = x*v[0][0]+y*v[1][0]
        Z = [[2, 3], [3, -1]]
        H = [[1, 4], [4, -2]]
        L = [[Z[r][s]-t*H[r][s] for s in range(2)] for r in range(2)]
        Y = mul(mul(P, L), tr(P))
        assert mul(mul(tr(J), Y), J) == L


if __name__ == "__main__":
    check_envelope()
    check_transport()
    print("3 exact envelope cases, 5780 grid comparisons, 121 transport checks passed")
