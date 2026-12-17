"""Stage 38. Rational placement from an external certified site interval oracle."""
from fractions import Fraction as F


def steps(width, K, eps):
    k = 0
    while K*width > 2*eps/3:
        width *= F(2, 3)
        k += 1
    return k


def search(lo, hi, k, evaluate):
    # Return a lower value and its full witness, not only the last coordinate.
    for _ in range(k):
        a, b = (2*lo+hi)/3, (lo+2*hi)/3
        if evaluate(a)[0] >= evaluate(b)[0]:
            hi = b
        else:
            lo = a
    return evaluate((lo+hi)/2)


def solve_box(box, alpha, D, eps, oracle):
    """alpha >= Stage 37 beta, D >= stress Lipschitz bound, eps > 0."""
    x0, x1, y0, y1 = map(F, box)
    alpha, D, eps = map(F, (alpha, D, eps))
    w, h = x1-x0, y1-y0
    if w < 0 or h < 0 or alpha <= 0 or D < 0 or eps <= 0:
        raise ValueError("invalid box or constants")
    cx, cy = (x0+x1)/2, (y0+y1)/2
    K = D + alpha*(w+h)
    kx = steps(w, K, eps)
    ky = steps(h, K, eps/(kx+1))
    tau = eps/(3*(kx+1)*(ky+1))
    def penalty(x, y):
        return alpha*((x-cx)**2+(y-cy)**2)
    def profile(x):
        def at(y):
            l, u = map(F, oracle(x, y, tau))
            if not 0 <= u-l <= tau:
                raise ValueError("site interval too wide or inverted")
            return l-penalty(x, y), (x, y)
        return search(y0, y1, ky, at)
    low, point = search(x0, x1, kx, profile)
    return (low+penalty(*point), low+eps+alpha*(w*w+h*h)/4, point)


def partition(box, m, alpha, D, eps, oracle):
    x0, x1, y0, y1 = map(F, box)
    if not isinstance(m, int) or m < 1:
        raise ValueError("m must be a positive integer")
    w, h = (x1-x0)/m, (y1-y0)/m
    rows = []
    for i in range(m):
        for j in range(m):
            cell = (x0+i*w, x0+(i+1)*w, y0+j*h, y0+(j+1)*h)
            rows.append((*solve_box(cell, alpha, D, eps, oracle), cell))
    best = max(rows, key=lambda row: row[0])
    return best[0], max(r[1] for r in rows), best[2], [
        r[3] for r in rows if r[1] >= best[0]]


if __name__ == "__main__":
    cases = [
        (lambda x,y: 5-abs(x-F(1,3))-abs(y-F(2,7)), 5, [(F(1,3),F(2,7))]),
        (lambda x,y: 2+x*x+y*y, 4, [(i,j) for i in (-1,1) for j in (-1,1)]),
        (lambda x,y: 4+x-y*y, 5, [(1,0)]),
        (lambda x,y: 3, 3, [(0,0),(-1,1),(1,-1)])]
    for f, target, winners in cases:
        for m in (1, 2, 3):
            calls = [0]
            def oracle(x, y, tau):
                calls[0] += 1
                low = f(x,y) - (calls[0] % 2)*tau
                return low, low+tau
            eps = F(1,m*m)
            l, u, p, boxes = partition((-1,1,-1,1), m, 2, 4, eps, oracle)
            assert l <= f(*p) <= target <= u and u-l <= 5*eps
            for x, y in winners:
                assert any(a<=x<=b and c<=y<=d for a,b,c,d in boxes)
            if f(-1,-1) == f(0,0) == f(1,1):
                assert len(boxes) == m*m
    print("12 rational interval placement cases passed")
