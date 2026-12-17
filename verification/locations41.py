"""Exact interval reconstruction for Stage 41, given rational moments."""
from fractions import Fraction as Q
from itertools import combinations, product


def solve(matrix, rhs):
    """Gauss-Jordan elimination. Return None at exact singularity."""
    n = len(rhs)
    a = [list(map(Q, row)) + [Q(v)] for row, v in zip(matrix, rhs)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = a[pivot], a[j]
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[j])]
    return [row[-1] for row in a]


def recover(moments):
    """Return left and right endpoint polynomials, ascending coefficient order.
    Assumes exact moments of the indicator of a finite union of intervals.
    """
    m = []
    c = [Q(1)]
    for value in moments:
        m.append(Q(value))
        k = len(m)
        c.append(sum((j+1)*m[j]*c[k-1-j] for j in range(k))/k)
        if k % 2 == 0:
            continue
        n = (k-1)//2
        H = [[c[i+j+1] for j in range(n+1)] for i in range(n+1)]
        if solve(H, [0]*(n+1)) is not None:
            continue
        d = solve([row[:n] for row in H[:n]], [-x for x in H[n][:n]])
        d.append(Q(1))
        left = [sum(d[j]*c[j-i] for j in range(i, n+1)) for i in range(n+1)]
        return left, d
    raise ValueError("insufficient moments for exact singular stop")


def maxima(xs, values):
    """Include domain endpoints and all recovered breaks in strictly sorted xs."""
    if not xs or len(xs) != len(values) or any(x >= y for x,y in zip(xs,xs[1:])):
        raise ValueError("invalid breakpoints")
    top = max(values)
    spans = []
    for i, value in enumerate(values):
        if value == top:
            if i and values[i-1] == top:
                spans[-1] = (spans[-1][0], xs[i])
            else:
                spans.append((xs[i], xs[i]))
    return top, spans


def monic(roots):
    coeff = [Q(1)]
    for x in roots:
        coeff = [a-x*b for a,b in zip([Q(0)]+coeff, coeff+[Q(0)])]
    return coeff


def verify_intervals():
    grid = [Q(i,3) for i in range(-4,5)]
    count = 0
    for n in range(5):
        for endpoints in combinations(grid, 2*n):
            left, right = endpoints[::2], endpoints[1::2]
            m = [sum(((b**k-a**k)/k for a,b in zip(left,right)), Q(0))
                 for k in range(1,2*n+2)]
            assert recover(m) == (monic(left), monic(right))
            try:
                recover(m[:-1])
            except ValueError:
                pass
            else:
                raise AssertionError("premature stop")
            count += 1
    assert maxima([0,1,2,3,4,5],[2,2,0,2,0,2]) == (2,[(0,1),(3,3),(5,5)])
    assert maxima([0,1,2],[1,1,1]) == (1,[(0,2)])
    assert maxima([0,1,2],[0,2,1]) == (2,[(1,1)])
    return count


def inverse(S):
    a,b,c = S
    det = a*c-b*b
    assert a > 0 and det > 0
    return c/det, -b/det, a/det


def verify_matrix():
    count = 0
    for n,s,p,h in product(map(Q,[1,2,5]),repeat=4):
        # Complement compliance [[3,1],[1,2]], membrane compliance 4.
        k = s/(1+4*s)
        a,b,c = inverse((1/n+3,Q(1),1/k+2))
        v = ((1/n+3)/p**2, 1/(p*h), (1/s+6)/h**2)
        assert inverse(v) == (a*p*p,b*p*h,c*h*h)
        count += 1
    for r in map(Q,[1,2,5,10000]):
        for j in range(3):
            assert (1/r**3)*r**j == (1/r)**(3-j)
    return count


if __name__ == "__main__":
    print(verify_intervals(), "interval lists and early-stop checks passed")
    print(verify_matrix(), "congruences, 12 scaling checks and 3 tie cases passed")
