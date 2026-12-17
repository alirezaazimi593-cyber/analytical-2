"""Exact integer Bernstein and rational energy certificate. Standard Python."""
from fractions import Fraction as F
from math import comb, lcm

DATA = """7059308 611200 1717976 -35539634 168401627 -435288498 633110336 -504836949 198254875 -28180913
-8456858 -671290 13060467 -92684694 399845563 -975392869 1363496124 -1053889815 401629029 -54882958
1233352 -1731739 16225999 -112216035 442714424 -998879273 1299792476 -921503498 307732214 -31451299
152121 -800982 11578594 -81924576 297068768 -596436215 631661711 -277022103 -19717130 35976650
41488 -200823 2377460 -10030116 -4432272 156414601 -503696153 719445034 -484728204 124997722
6619 394584 -6965398 59709077 -289149181 837837322 -1468658041 1506733474 -825206241 185363675
-7722 728977 -12180308 97537800 -436389306 1165118971 -1887746263 1807006363 -934911265 200857920
-13107 842067 -13899503 109238817 -476896568 1238378431 -1950568115 1820061818 -922295786 195144788
-15201 874297 -14377663 112190822 -484926165 1245023365 -1939487123 1793556918 -903653619 190797563"""
scale = 10**8
rows = [list(map(int, row.split())) for row in DATA.splitlines()]
assert sum(row[0] for row in rows) == 0


def transform(v):
    n = len(v)-1
    common = lcm(*(comb(n, i) for i in range(n+1)))
    return [sum(v[i]*comb(k, i)*(common//comb(n, i)) for i in range(k+1))
            for k in range(n+1)]


def transpose(A):
    return list(zip(*A))


def coefficients():
    # Power basis in (u,s) on the unit square.
    P = [[0]*17 for _ in range(12)]
    P[0][3] = scale
    old, cur = [1], [1, 0, -2]
    for m, row in enumerate(rows):
        if m == 0:
            poly = old
        else:
            poly = cur
            nxt = [0]*(len(cur)+2)
            for i, v in enumerate(cur):
                nxt[i] += 2*v
                nxt[i+2] -= 4*v
            for i, v in enumerate(old):
                nxt[i] -= v
            old, cur = cur, nxt
        for j, c in enumerate(row):
            for i, v in enumerate(poly):
                P[j+2][i] += c*v
    return [transform(v) for v in transpose([transform(v) for v in P])]


def halves(A):
    left, right = [], []
    for v in A:
        a, b = [], []
        while v:
            a.append(v[0] << (len(v)-1))
            b.append(v[-1] << (len(v)-1))
            v = [x+y for x, y in zip(v, v[1:])]
        left.append(a)
        right.append(b[::-1])
    return transpose(left), transpose(right)


def prove(A, depth=0):
    if min(map(min, A)) >= 0:
        return 1, depth
    assert depth < 40, "unresolved Bernstein box"
    children = [prove(child, depth+1) for child in halves(A)]
    return sum(k for k, d in children), max(d for k, d in children)


def energy():
    p = [1-F(j, 2) for j in range(1,11)]
    work, cost = F(0), F(0)
    for m, row in enumerate(rows):
        v = [F(i, scale) for i in row]
        a, b = sum(v), sum(x*y for x,y in zip(v,p))
        if m == 0:
            cost += 4*(b*b+(b-2*a)**2)
            work += a*F(2,3)-(b-2*a)*F(4,9)
        else:
            cost += 2*(m+1)*(b-m*a)**2
            work += a/F(2*m-1,2)+(b-m*a)/2*(F(2,2*m+3)-F(2,2*m-1))
        work += sum(x/(F(1,2)-y) for x,y in zip(v[1:],p[1:]))
        cost += (1+(m==0))*sum(
            x*y*(i*i-m*m)*(j*j-m*m)/(2-i-j)
            for x,i in zip(v,p) for y,j in zip(v,p))
    lo = F(314159265358979323846,10**20)
    hi = lo+F(1,10**20)
    # Verify pi enclosure using Machin and the alternating series.
    def atan(q,n):
        return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    assert lo < 16*atan(5,20)-4*atan(239,21)
    assert 16*atan(5,21)-4*atan(239,20) < hi
    assert cost > 0
    return (9*lo/16-34/(9*lo)-3*work-hi*cost,
            9*hi/16-34/(9*hi)-3*work-lo*cost)


if __name__ == "__main__":
    lo, hi = energy()
    assert F(782994211125,10**12) < lo <= hi < F(782994211126,10**12)
    print("Trial interval", *map(float, energy()))
    print("Bernstein leaves and maximum depth", *prove(coefficients()))
