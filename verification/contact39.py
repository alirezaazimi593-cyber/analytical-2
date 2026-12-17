"""Stage 39. Exact rectangular cell certificates and independent unit checks."""
from fractions import Fraction as F
from itertools import product


def cells(L, b, j, trials, previous=()):
    """Rows are (polynomial callable, uniform gap error, dx bound, dy bound).
    Supply exact rationals. previous contains certified indices at level j-1.
    """
    if j < 0 or L <= 0 or b <= 0:
        raise ValueError("invalid level or plate dimensions")
    n = 2**j
    w, h = F(L)/n, F(b)/n
    old = set(previous)
    checks = []
    for p, err, dx, dy in trials:
        if min(err, dx, dy) < 0:
            raise ValueError("bounds must be nonnegative")
        checks.append((p, err+(dx*w+dy*h)/2))
    opened, unresolved = set(), set()
    for i, k in product(range(n), repeat=2):
        x, y = (2*i+1)*w/2, (2*k+1)*h/2
        ok = (i//2, k//2) in old or any(p(x, y) > t for p, t in checks)
        (opened if ok else unresolved).add((i, k))
    return opened, unresolved


def distance2(z, indices, L, b, j):
    """Squared distance to a finite union of closed cells."""
    w, h = F(L)/2**j, F(b)/2**j
    x, y = z
    return min((max(w*i-x, 0, x-w*(i+1))**2 +
                max(h*k-y, 0, y-h*(k+1))**2 for i, k in indices),
               default=float('inf'))


def interface(opened, unresolved):
    """Return all shared horizontal or vertical edges as index endpoints."""
    edges = set()
    for i, j in opened:
        for u in (0, 1):
            if (i+2*u-1, j) in unresolved:
                edges.add(((i+u, j), (i+u, j+1)))
            if (i, j+2*u-1) in unresolved:
                edges.add(((i, j+u), (i+1, j+u)))
    return edges


def rank0(small, large):
    """Image rank for finite induced subgraphs of an integer path."""
    assert small <= large
    remaining = set(large)
    rank = 0
    while remaining:
        stack = [remaining.pop()]
        hit = False
        while stack:
            x = stack.pop()
            hit |= x in small
            for y in (x-1, x+1):
                if y in remaining:
                    remaining.remove(y)
                    stack.append(y)
        rank += int(hit)
    return rank


def test_cells():
    a = F(1, 2)
    for p, dx, dy, kind in [
        (lambda x,y: 0, 0, 0, 'full'),
        (lambda x,y: x*(1-x), 1, 0, 'ends'),
        (lambda x,y: x*(1-x)*((x-a)**2+(y-a)**2), 1, 1, 'point'),
        (lambda x,y: x*(1-x)*(x-a)**2, 1, 0, 'line'),
        (lambda x,y: x*(1-x)*max(0,x-a)**2, 1, 0, 'patch')]:
        A = set()
        for j in range(7):
            old = A
            A, B = cells(1, 1, j, [(p, F(1,4**j), dx, dy)], old)
            assert len(A)+len(B) == 4**j and len(A) >= 4*len(old)
            assert distance2((0,a),B,1,1,j) == distance2((1,a),B,1,1,j) == 0
            if kind != 'ends':
                assert distance2((a,a),B,1,1,j) == 0
            if kind == 'full':
                assert not A
            if kind == 'patch':
                assert all(i*2 >= 2**j for i,k in A)
        assert bool(interface(A,B)) == (kind != 'full')
        if kind == 'ends':
            assert distance2((a,a), B, 1, 1, 6) == F(31,64)**2
        if kind == 'point':
            assert distance2((a,F(1,8)), B, 1, 1, 6) > 0


if __name__ == '__main__':
    test_cells()
    for p, delta, R in product(range(1, 6), range(1, 5), range(1, 7)):
        d = F(p*p, delta)-R
        if d <= 0:
            continue
        n = 1/d
        for c in (F(1,2), F(1), F(2)):
            val = -delta+c*n*p*p/(1+c*n*R)
            assert (val > 0)-(val < 0) == (c > 1)-(c < 1)
        assert F(delta)*d/p == p-F(delta)*R/p
    # All nested six-set chains on a four-vertex path.
    for labels in product(range(7), repeat=4):
        A,B,C,D,E,G = [{i for i,t in enumerate(labels) if t <= k} for k in range(6)]
        assert rank0(A,G) <= rank0(B,E) <= rank0(C,D)
    print("35 cell levels, threshold checks and 2401 rank chains passed")
