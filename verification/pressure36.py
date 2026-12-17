"""Stage 36. Exact rational checks and adaptive positive contact recombination."""
from fractions import Fraction as F
from itertools import product


def null_vector(rows):
    a = [list(map(F, row)) for row in rows]
    n = len(a[0])
    pivots = []
    for j in range(n):
        k = len(pivots)
        i = next((i for i in range(k, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[k], a[i] = a[i], a[k]
        a[k] = [x / a[k][j] for x in a[k]]
        for i in range(len(a)):
            if i != k:
                a[i] = [x - a[i][j]*y for x, y in zip(a[i], a[k])]
        pivots.append(j)
    free = next(j for j in range(n) if j not in pivots)
    v = [F(0)]*n
    v[free] = F(1)
    for i, j in enumerate(pivots):
        v[j] = -a[i][free]
    return v


def moments(points):
    return tuple(sum(w*z for z, w in zip(row, points.values()))
                 for row in zip(*[(1, x, y) for x, y in points]))


def compress(points, N):
    """Positive weights at rational unit-square coordinates, normalized axes."""
    if not isinstance(N, int) or N < 1:
        raise ValueError("positive integer budget required")
    pts = {(F(x), F(y)): F(w) for (x, y), w in points.items()}
    if not all(0 <= x <= 1 and 0 <= y <= 1 and w > 0
               for (x, y), w in pts.items()):
        raise ValueError("invalid point or weight")
    M = sum(pts.values())
    out = {}
    stack = [(pts, F(0), F(0), F(1))]
    total = F(0)
    while stack:
        p, x, y, h = stack.pop()
        m = sum(p.values())
        if (h*m)**2*N**3 > M*M:
            groups = {}
            for z, w in p.items():
                key = (x + (z[0] >= x+h/2)*h/2, y + (z[1] >= y+h/2)*h/2)
                groups.setdefault(key, {})[z] = w
            stack.extend((q, a, b, h/2) for (a, b), q in groups.items())
            continue
        total += (h*m)**2
        old = moments(p)
        while len(p) > 3:
            z = list(p)[:4]
            v = null_vector([[1]*4, *zip(*z)])
            t = min(p[u]/c for u, c in zip(z, v) if c > 0)
            for u, c in zip(z, v):
                p[u] -= t*c
                if not p[u]:
                    del p[u]
        assert old == moments(p)
        out.update(p)
    assert total*N*N <= 11*M*M and len(out) <= 33*N
    return out


def support(r, nodes):
    """Squared distance to the negative cone in a two-dimensional unit metric."""
    dot = lambda x, y: sum(a*b for a, b in zip(x, y))
    candidates = [r]
    for a in nodes:
        if dot(a, a) and dot(a, r) < 0:
            candidates.append(tuple(x-y*F(dot(a, r), dot(a, a))
                                    for x, y in zip(r, a)))
    for a, b in product(nodes, repeat=2):
        det = a[0]*b[1]-a[1]*b[0]
        if det and F(b[0]*r[1]-b[1]*r[0], det) >= 0 and F(
                a[1]*r[0]-a[0]*r[1], det) >= 0:
            candidates.append((0, 0))
    return min(dot(v, v) for v in candidates if all(dot(a, v) >= 0 for a in nodes))


if __name__ == "__main__":
    for pts in ({(F(i, 16), F(j, 16)): 1+i*j for i, j in product(range(17), repeat=2)},
                {(F(i, 64), F(i, 64)): 1+i for i in range(65)},
                {(F(1, 2), F(1, 3)): 1}):
        for N in (1, 2, 5, 16, 51):
            reduced = compress(pts, N)
            assert reduced.keys() <= pts.keys() and min(reduced.values()) > 0
            assert moments(pts) == moments(reduced)
            print(len(pts), N, len(reduced))
    for x, y in product(range(-10, 11), repeat=2):
        nodes = [(1, 0), (0, 1), (2, 0), (0, 0), (1, 1)]
        assert support((x, y), nodes) == max(x, 0)**2 + max(y, 0)**2
        assert support((x, y), [(1, 1)]) == x*x+y*y-F(min(x+y, 0)**2, 2)
    print("15 compression cases and 882 support checks passed")
