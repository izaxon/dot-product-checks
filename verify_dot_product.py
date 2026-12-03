#!/usr/bin/env python3
"""
Independent numerical checks of "A Dot Product Is All You Need" (E. Mostaque, 26 Nov 2026)
https://github.com/emad-ii/dot-product

Scope: Section 2 (the law and the operator) plus the lattice form of the Section 3.1
feature map. Section 3 proper (Fock space, evolution, relativity, Born rule, update)
is not tested here.

These are finite numerical checks. A pass means "no error found at these sizes",
not a proof. Requires numpy and scipy. Runs in well under a minute.

    python3 verify_dot_product.py
"""
import sys
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.integrate import quad
from scipy.optimize import brentq, minimize
from scipy.special import j0

rng = np.random.default_rng(20261203)
RESULTS = []


def report(section, name, ok, detail):
    RESULTS.append(ok)
    print(f"[{'PASS' if ok else 'FAIL'}] {section:<5} {name}\n         {detail}")


# ----------------------------------------------------------------------------- graphs
def path_laplacian(n):
    """Graph Laplacian of a path with n sites (free ends)."""
    L = 2.0 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    L[0, 0] = L[-1, -1] = 1.0
    return L


def box_laplacian(ns, nt):
    """Free box: ns sites along the normal, nt sites transverse. Site index = s * nt + t."""
    return np.kron(path_laplacian(ns), np.eye(nt)) + np.kron(np.eye(ns), path_laplacian(nt))


def random_connected_graph(n, extra):
    A = np.zeros((n, n))
    for i in range(1, n):  # random spanning tree, then extra edges
        j = rng.integers(i)
        A[i, j] = A[j, i] = 1
    while A.sum() / 2 < n - 1 + extra:
        i, j = rng.integers(n, size=2)
        if i != j:
            A[i, j] = A[j, i] = 1
    return A


# ============================================================================ Section 2.2
def check_copy_rotation():
    """The product law of two independent copies is rotation invariant only for a Gaussian.
    In characteristic-function form: phi(t cos a) * phi(t sin a) == phi(t) for all t, a."""
    t = np.linspace(0.1, 6, 60)[:, None]
    a = np.linspace(0, np.pi / 2, 31)[None, :]

    def defect(phi):
        return np.abs(phi(t * np.cos(a)) * phi(t * np.sin(a)) - phi(t)).max()

    laws = {
        "gaussian": lambda x: np.exp(-x**2 / 2),
        "fair sign": np.cos,
        "uniform": lambda x: np.sinc(x * np.sqrt(3) / np.pi),
        "laplace": lambda x: 1 / (1 + x**2 / 2),
    }
    d = {k: defect(v) for k, v in laws.items()}
    ok = d["gaussian"] < 1e-12 and all(v > 1e-2 for k, v in d.items() if k != "gaussian")
    report("2.2", "copy rotation singles out the Gaussian", ok,
           "defect: " + ", ".join(f"{k} {v:.1e}" for k, v in d.items()))

    # The paper's example: two fair signs, rotated by 45 degrees, first coordinate is 0 half the time.
    outcomes = [(x + y) / np.sqrt(2) for x in (-1, 1) for y in (-1, 1)]
    zero_frac = np.mean(np.isclose(outcomes, 0))
    report("2.2", "two fair signs fail the 45-degree test", zero_frac == 0.5,
           f"rotated first coordinate vanishes in {zero_frac:.0%} of outcomes (unrotated: never)")


# ============================================================================ Section 2.3
def maxent_multipliers(ell, S, r):
    """Solve sum w = S, sum ell*w = r*S with w = 1/(alpha + beta*ell)."""
    N = len(ell)
    lo = -(N / S) / (ell.max() - r)
    hi = (N / S) / (r - ell.min())
    h = lambda b: np.sum((ell - r) / (N / S + b * (ell - r)))
    eps = 1e-9 * (hi - lo)
    beta = brentq(h, lo + eps, hi - eps, xtol=1e-15, rtol=1e-14)
    return N / S - beta * r, beta


def check_maxent():
    N, S = 6, 3.0
    A = random_connected_graph(N, extra=3)
    L = np.diag(A.sum(1)) - A
    ell = np.linalg.eigvalsh(L)
    lbar = ell.mean()

    worst_c = worst_id = worst_opt = 0.0
    signs_ok = True
    rivals_beaten = rivals = 0
    for r in (0.35 * lbar, 0.8 * lbar, lbar + 0.5 * (ell.max() - lbar)):
        alpha, beta = maxent_multipliers(ell, S, r)
        w = 1 / (alpha + beta * ell)
        C = np.linalg.inv(alpha * np.eye(N) + beta * L)
        worst_c = max(worst_c, abs(np.trace(C) - S), abs(np.trace(L @ C) - r * S),
                      abs((alpha + beta * r) * S - N))
        # stiffness identity  N (lbar - r) = beta * sum w (ell - r)^2
        worst_id = max(worst_id, abs(N * (lbar - r) - beta * np.sum(w * (ell - r) ** 2)))
        signs_ok &= (beta > 0) == (r < lbar) and (r >= lbar or alpha > 0)

        # (a) independent optimiser that does not assume the form alpha*I + beta*L
        iu = np.tril_indices(N)

        def unpack(x):
            T = np.zeros((N, N))
            T[iu] = x
            return T @ T.T

        cons = [{"type": "eq", "fun": lambda x: np.trace(unpack(x)) - S},
                {"type": "eq", "fun": lambda x: np.trace(L @ unpack(x)) - r * S}]
        best = None
        for _ in range(3):
            T0 = np.eye(N) * np.sqrt(S / N) + 0.05 * np.tril(rng.standard_normal((N, N)))
            res = minimize(lambda x: -np.linalg.slogdet(unpack(x))[1], T0[iu], constraints=cons,
                           method="SLSQP", options={"maxiter": 2000, "ftol": 1e-15})
            if best is None or res.fun < best.fun:
                best = res
        worst_opt = max(worst_opt, np.abs(unpack(best.x) - C).max())

        # (b) random feasible rivals must have strictly smaller entropy
        ld = np.linalg.slogdet(C)[1]
        basis = np.stack([np.eye(N).ravel(), L.ravel()])
        proj = np.eye(N * N) - basis.T @ np.linalg.solve(basis @ basis.T, basis)
        for _ in range(500):
            D = rng.standard_normal((N, N))
            D = (proj @ (D + D.T).ravel()).reshape(N, N)
            Cr = C + rng.uniform(0.001, 0.2) * D / np.linalg.norm(D)
            if np.linalg.eigvalsh(Cr).min() > 0:
                rivals += 1
                rivals_beaten += np.linalg.slogdet(Cr)[1] < ld

    report("2.3", "MaxEnt constraints and stiffness identity", worst_c < 1e-10 and worst_id < 1e-10,
           f"max constraint error {worst_c:.1e}, identity error {worst_id:.1e}")
    report("2.3", "beta > 0 exactly when r < mean eigenvalue; alpha > 0 there", bool(signs_ok),
           "three ratios r tested, two below and one above tr(L)/N")
    report("2.3", "generic optimiser lands on (alpha*I + beta*L)^-1", worst_opt < 1e-4,
           f"SLSQP over all positive-definite matrices, max entry difference {worst_opt:.1e}")
    report("2.3", "random feasible rivals have lower entropy", rivals_beaten == rivals and rivals > 500,
           f"{rivals_beaten}/{rivals} rivals with the same two traces beaten")


def check_random_walk():
    """Not in the paper: the MaxEnt covariance is the visit count of a killed random walk."""
    alpha, beta = 0.4, 1.0
    L = box_laplacian(7, 5)
    N = len(L)
    deg = np.diag(L).copy()
    A = np.diag(deg) - L
    G = np.linalg.inv(alpha * np.eye(N) + beta * L)
    M = alpha + beta * deg
    P = beta * A / M[:, None]  # hop to each neighbour w.p. beta/M, die w.p. alpha/M

    series, term = np.zeros((N, N)), np.eye(N)
    for _ in range(4000):
        series += term
        term = term @ P
    exact_err = np.abs(series / M[None, :] - G).max()
    report("walk", "(alpha*I + beta*L)^-1 = sum over walk paths (exact)", exact_err < 1e-12,
           f"Neumann series of the killed walk vs matrix inverse, max difference {exact_err:.1e}")

    start, walkers = 12, 400_000
    nbrs = [np.flatnonzero(A[i]) for i in range(N)]
    pos = np.full(walkers, start)
    visits = np.zeros(N)
    while len(pos):
        visits += np.bincount(pos, minlength=N)
        pos = pos[rng.random(len(pos)) >= alpha / M[pos]]
        nxt = np.empty_like(pos)
        for i in np.unique(pos):
            sel = pos == i
            nxt[sel] = rng.choice(nbrs[i], size=sel.sum())
        pos = nxt
    mc_err = np.abs(visits / walkers / M - G[start]).max()
    report("walk", "same thing by simulation", mc_err < 5e-3,
           f"{walkers} simulated walkers vs matrix inverse, max difference {mc_err:.1e}")


def reflected_matrix(C, ns, nt):
    """R[x, y] = C(theta x, y) for x, y on the positive side of the plane s = 0."""
    half = ns // 2
    idx = lambda s: (s + half) * nt + np.arange(nt)
    pos = np.concatenate([idx(s) for s in range(1, half + 1)])
    neg = np.concatenate([idx(-s) for s in range(1, half + 1)])
    return C[np.ix_(neg, pos)], pos, neg, idx(0)


def check_reflection_positivity():
    ns, nt, alpha, beta = 11, 5, 0.3, 1.0
    L = box_laplacian(ns, nt)
    I = np.eye(len(L))
    C = np.linalg.inv(alpha * I + beta * L)
    R, pos, neg, plane = reflected_matrix(C, ns, nt)
    mn = np.linalg.eigvalsh((R + R.T) / 2).min()
    report("2.3", "degree-one law is reflection positive on the lattice", mn > -1e-12,
           f"min eigenvalue of the reflected matrix {mn:.1e} (box {ns}x{nt})")

    # eq. (4): <theta X, X> = E[(E[X | plane])^2], i.e. R factors through the plane
    through = C[np.ix_(neg, plane)] @ np.linalg.solve(C[np.ix_(plane, plane)], C[np.ix_(plane, pos)])
    err = np.abs(R - through).max()
    rank = np.linalg.matrix_rank(R, tol=1e-10)
    report("2.3", "the two halves are independent given the plane (eq. 4)", err < 1e-12,
           f"reflected matrix minus its factorisation through the plane: {err:.1e}")
    report("3.1", "a state is what the plane knows: rank = plane size", rank == nt,
           f"reflected matrix is {len(R)}x{len(R)} with rank {rank}; the plane has {nt} sites")

    # control from the author's note: a positive sum of free resolvents stays reflection positive
    C2 = C + np.linalg.inv(2.0 * I + 0.5 * L)
    mn2 = np.linalg.eigvalsh(reflected_matrix(C2, ns, nt)[0]).min()
    report("2.4", "control: sum of two free laws is still reflection positive", mn2 > -1e-12,
           f"min eigenvalue {mn2:.1e} (so the test below is not negative by construction)")


# ============================================================================ Section 2.4
def check_lattice_nogo():
    ns, nt = 11, 5
    L = box_laplacian(ns, nt)
    I = np.eye(len(L))
    precisions = {
        "(L+0.3)^2": (L + 0.3 * I) @ (L + 0.3 * I),
        "(L+0.3)(L+2)": (L + 0.3 * I) @ (L + 2 * I),
        "L^2+0.3": L @ L + 0.3 * I,
        "L^3+0.3": L @ L @ L + 0.3 * I,
    }
    mins = {k: np.linalg.eigvalsh(reflected_matrix(np.linalg.inv(A), ns, nt)[0]).min()
            for k, A in precisions.items()}
    report("2.4", "higher-degree local precisions fail the reflected test (lattice)",
           all(v < -1e-6 for v in mins.values()),
           "min eigenvalue: " + ", ".join(f"{k} {v:.1e}" for k, v in mins.items()))

    # the paper's witness, pulses +1, -1 at s and 2s, on a 1-D chain with long correlation length
    n = 201
    A1 = path_laplacian(n) + 0.01 * np.eye(n)
    K = lambda C, d: C[n // 2 - d // 2, n // 2 + (d - d // 2)]
    w1 = (lambda C: K(C, 2) - 2 * K(C, 3) + K(C, 4))(np.linalg.inv(A1))
    w2 = (lambda C: K(C, 2) - 2 * K(C, 3) + K(C, 4))(np.linalg.inv(A1 @ A1))
    report("2.4", "two opposite pulses: positive for degree one, negative for the square",
           w1 > 0 and w2 < 0, f"K(2)-2K(3)+K(4) = {w1:+.3e} (degree one), {w2:+.3e} (squared operator)")


def check_continuum_formulas():
    # eq. (5): Gram determinant of the squared-operator kernel
    om, r, s = rng.uniform(0.3, 3, 200), rng.uniform(0.05, 3, 200), rng.uniform(0.05, 3, 200)
    kap = lambda x: (1 + om * x) * np.exp(-om * x)
    lhs = kap(2 * r) * kap(2 * s) - kap(r + s) ** 2
    rhs = -om**2 * (r - s) ** 2 * np.exp(-2 * om * (r + s))
    e5 = np.abs(lhs - rhs).max()
    report("2.4", "eq. (5) Gram determinant of the squared operator", e5 < 1e-12,
           f"200 random (omega, r, s): max error {e5:.1e}; determinant is always <= 0")

    u = rng.uniform(-20, 20, 1000)
    a = np.cos(2 * u) - 2 * np.cos(3 * u) + np.cos(4 * u)
    b = 2 * np.cos(3 * u) * (np.cos(u) - 1)
    c = -u**2 * np.cos(3 * u) * np.sinc(u / 2 / np.pi) ** 2
    et = max(np.abs(a - b).max(), np.abs(a - c).max())
    report("2.4", "trigonometric identity behind eq. (6)", et < 1e-10 and np.all(np.abs(a) <= u**2 + 1e-12),
           f"max error {et:.1e}; bound |.| <= u^2 holds on 1000 samples")

    # eq. (6): limit of the two-pulse form for degree >= 2, at transverse momentum k
    k = 0.7
    polys = {
        "(x+1)^2": lambda x: (x + 1) ** 2,
        "(x+1)(x+4)": lambda x: (x + 1) * (x + 4),
        "x^2+1": lambda x: x**2 + 1,
        "x^3+x+1": lambda x: x**3 + x + 1,
    }
    edges = [0, 1, 10, 100, 1000, 3000]  # tail beyond 3000 is below 1e-11

    def two_pulse(f, r):
        # K(2r) - 2K(3r) + K(4r) as one integral over the normal momentum q
        h = lambda q: (np.cos(2 * q * r) - 2 * np.cos(3 * q * r) + np.cos(4 * q * r)) * f(q)
        return sum(quad(h, a, b, limit=2000, epsabs=1e-16, epsrel=1e-12)[0]
                   for a, b in zip(edges, edges[1:])) / np.pi

    worst, negative, lines = 0.0, True, []
    for name, P in polys.items():
        f = lambda q: 1 / P(q * q + k * k)
        target = -quad(lambda q: q * q * f(q), 0, np.inf, epsabs=1e-13)[0] / np.pi
        ratios = [two_pulse(f, r) / r**2 for r in (1e-1, 1e-2, 1e-3)]  # converges at rate O(r)
        negative &= all(x < 0 for x in ratios)
        worst = max(worst, abs(ratios[-1] / target - 1))
        lines.append(f"{name}: {ratios[0]:.4f}, {ratios[1]:.4f}, {ratios[2]:.4f} -> {target:.4f}")
    report("2.4", "eq. (6) two-pulse limit is negative for every degree >= 2", negative and worst < 1e-2,
           "ratio at r = 0.1, 0.01, 0.001 -> stated limit. " + "; ".join(lines))

    om = np.sqrt(k * k + 1)
    rr = np.geomspace(1e-3, 5, 50)
    K1 = lambda d: np.exp(-om * d) / (2 * om)
    d1 = K1(2 * rr) - 2 * K1(3 * rr) + K1(4 * rr)
    report("2.4", "degree one survives the same two-pulse test", bool(np.all(d1 > 0)),
           f"K(2r)-2K(3r)+K(4r) > 0 at 50 separations, min {d1.min():.1e}")


def check_continuum_limit():
    """Section 2.3: lattice covariance at mesh a converges to (-Laplacian + m^2)^-1. D = 2."""
    m, sigma, half = 1.0, 0.6, 8.0
    x1, x2 = np.array([-0.5, 0.2]), np.array([0.9, -0.4])
    d = np.linalg.norm(x1 - x2)
    cont = lambda dist: quad(lambda p: np.exp(-sigma**2 * p * p) * j0(p * dist) * p / (p * p + m * m),
                             0, np.inf, epsabs=1e-13)[0] / (2 * np.pi)
    exact_ff, exact_fg = cont(0.0), cont(d)

    errs = []
    for a in (0.4, 0.2, 0.1):
        n = int(round(2 * half / a)) + 1
        xs = np.linspace(-half, half, n)
        e = np.ones(n)
        L1 = sp.diags([-e[:-1], 2 * e, -e[:-1]], [-1, 0, 1]).tolil()
        L1[0, 0] = L1[-1, -1] = 1
        L1 = L1.tocsr()
        A = (sp.kron(L1, sp.eye(n)) + sp.kron(sp.eye(n), L1)) / a**2 + m * m * sp.eye(n * n)
        X, Y = np.meshgrid(xs, xs, indexing="ij")
        bump = lambda c: (np.exp(-((X - c[0]) ** 2 + (Y - c[1]) ** 2) / (2 * sigma**2))
                          / (2 * np.pi * sigma**2)).ravel()
        f, g = bump(x1), bump(x2)
        sol = spla.spsolve(A.tocsc(), g)
        errs.append((a, abs(a**2 * f @ spla.spsolve(A.tocsc(), f) - exact_ff), abs(a**2 * f @ sol - exact_fg)))
    shrinking = all(errs[i + 1][1] < errs[i][1] / 3 and errs[i + 1][2] < errs[i][2] / 3 for i in range(2))
    report("2.3", "lattice covariance converges to (-Laplacian + m^2)^-1 as mesh -> 0",
           shrinking and errs[-1][1] < 1e-3,
           "error at mesh " + ", ".join(f"{a}: {e1:.1e}/{e2:.1e}" for a, e1, e2 in errs)
           + f" (variance / covariance; exact {exact_ff:.5f} / {exact_fg:.5f})")


if __name__ == "__main__":
    check_copy_rotation()
    check_maxent()
    check_random_walk()
    check_reflection_positivity()
    check_lattice_nogo()
    check_continuum_formulas()
    check_continuum_limit()
    print(f"\n{sum(RESULTS)}/{len(RESULTS)} checks passed")
    sys.exit(0 if all(RESULTS) else 1)
