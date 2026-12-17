"""Identity and sampling checks. These do not prove compactness or a plate rate."""
import numpy as np
import sympy as sp


def radial():
    r = sp.symbols("r", positive=True)
    f = 16*r**2-8*r**2*sp.log(r)-16*r**sp.Rational(3, 2)
    assert f.subs(r, 1) == sp.diff(f, r).subs(r, 1) == 0
    assert sp.limit(f, r, 0) == 0
    lap = sp.diff(f, r, 2)+sp.diff(f, r)/r
    work = -3*sp.integrate(f/r**sp.Rational(3, 2), (r, 0, 1))
    u = sp.symbols("u", positive=True)
    integrand = sp.expand(2*u**3*lap.subs(r, u**2)**2)
    cost = 2*sp.pi*sp.integrate(integrand, (u, 0, 1), meijerg=False)
    assert work == sp.Rational(16, 3) and cost == 32*sp.pi
    assert sp.simplify(work**2/(4*cost)-2/(9*sp.pi)) == 0
    print("Clamped radial trial:", work, cost)


def derivative(t, x):
    # log1p avoids loss in the far field.
    a = 1/t
    z = a*a-2*a*x
    with np.errstate(divide="ignore", invalid="ignore"):
        result = (t*t-t*x)*np.log1p(z)+2*t*x
    return np.where((t == 1) & (x == 1), 2., result)


def pairs():
    t = np.geomspace(1.e-5, 1., 501)[:, None]
    x = np.linspace(-1., 1., 401)
    b = 2-np.e/2-2/np.e**2
    d, e = derivative(t, x), derivative(1/t, x)
    assert d.min() >= -2/np.e**2 and e.min() >= 2-np.e/2
    assert (d+e).min() >= b
    print("Reciprocal pairs:", d.size, "sample minimum:", (d+e).min())
    rng = np.random.default_rng(72)
    for _ in range(50):
        radii = np.exp(rng.uniform(-5, 5, 64))
        theta = rng.uniform(-np.pi, np.pi, 64)
        weights = rng.random(64)
        matrix = derivative(radii[None, :]/radii[:, None],
                            np.cos(theta[None, :]-theta[:, None]))
        assert weights @ matrix @ weights >= b*weights.sum()**2/2


def signs():
    A, B, r, C, theta, Ct = sp.symbols("A B r C theta Ct")
    slope = -A/r-r*C
    gap = A+B*theta*r+theta**2*r**2*Ct
    bound = (1-theta)*A/r**2+theta**2*(Ct-C)-(theta-theta**2)*C
    assert sp.simplify(gap.subs(B, slope)/r**2-bound) == 0
    assert sp.simplify(2*A/r**2+slope/r-(A/r**2-C)) == 0
    print("Contact value and radial derivative identities passed")


if __name__ == "__main__":
    radial()
    pairs()
    signs()
