"""A closed form for n_s and r of the V2 valley, checked against the numerical scan (alpha_band_output.txt).

Along the valley U = lam(phi) phi^4 / (4 Omega^4), Omega^2 = 1 + x, x = xi phi^2 / Mbar^2, k = 1 + 6 xi, and the quartic has the tilt
s = dln(lam)/dln(phi). Then, exactly in slow roll (units Mbar = 1),
    g   = dlnU/dln(phi) = 4/(1+x) + s
    eps = xi g^2 (1+x)^2 / (2 x (1+k x)),                         r = 16 eps
    dN/dx = (1+k x) / (2 xi (1+x)^2 g)
    n_s - 1 = -2 eps + [xi (1+x)^2 g / (x (1+k x))] * [2 g'/g + 4x/(1+x) - 2 - 2k x/(1+k x)],   g' = -8x/(1+x)^2 + ds/dln(phi)
On the plateau (x >> 1), with s constant in the integral for N and ds/dln(phi) = -s^2/(2 kappa) (the hyperbola s = 2 kappa / ln(mu/mu*), C-0032):
    nu  = 2 xi s N / k
    r   = (8 xi s^2 / k) / (1 - exp(-nu))^2
    n_s = 1 - (4 xi s / k) / (exp(nu) - 1) - (xi s^2 / k) [ 1/(1 - exp(-nu))^2 + 1/kappa ]
which go to r = 2k/(xi N^2) and n_s = 1 - 2/N as s -> 0. Exploratory."""
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

KAPPA = 0.89


def plateau(xi, s, N, kappa=KAPPA):
    k = 1 + 6 * xi
    nu = 2 * xi * s * N / k
    if nu < 1e-8:
        return 1 - 2 / N, 2 * k / (xi * N ** 2)
    r = (8 * xi * s ** 2 / k) / (1 - math.exp(-nu)) ** 2
    return 1 - (4 * xi * s / k) / math.expm1(nu) - (xi * s ** 2 / k) * (1 / (1 - math.exp(-nu)) ** 2 + 1 / kappa), r


def exact(xi, s, N, kappa=KAPPA):
    """The slow-roll expressions without the plateau limit: s constant in N, the end of inflation where eps = 1."""
    k = 1 + 6 * xi
    g = lambda x: 4 / (1 + x) + s                                              # noqa: E731
    eps = lambda x: xi * g(x) ** 2 * (1 + x) ** 2 / (2 * x * (1 + k * x))        # noqa: E731
    xe = brentq(lambda x: eps(x) - 1, 1e-6, 1e4)
    Nof = lambda x: quad(lambda y: (1 + k * y) / (2 * xi * (1 + y) ** 2 * g(y)), xe, x)[0]   # noqa: E731
    x = brentq(lambda x: Nof(x) - N, xe * 1.0001, 1e7)
    gp = -8 * x / (1 + x) ** 2 - s ** 2 / (2 * kappa)
    dlne = 2 * gp / g(x) + 4 * x / (1 + x) - 2 - 2 * k * x / (1 + k * x)
    return 1 - 2 * eps(x) + xi * (1 + x) ** 2 * g(x) / (x * (1 + k * x)) * dlne, 16 * eps(x)


if __name__ == "__main__":
    rows = []
    for line in open("analysis/explore/alpha_band_output.txt", encoding="utf-8"):
        p = line.split()
        if len(p) == 7 and p[0][0].isdigit():
            rows.append([float(v) for v in p])
    A = np.array(rows)                       # alpha xi n_s r run s N
    L = ["alpha  xi      s       numerical n_s / r    plateau formula      slow-roll with constant s"]
    D = []
    for a, xi, n, r, _, s, N in A:
        n1, r1 = plateau(xi, s, N)
        n2, r2 = exact(xi, s, N)
        D.append((n1 - n, r1 / r - 1, n2 - n, r2 / r - 1))
        if a in (0.0, 0.5, 1.0) and round(xi, 4) in (0.03, 0.1220, 1.0):
            L.append(f"{a:3.1f}   {xi:6.4f}  {s:.4f}  {n:.4f} / {r:.4f}      {n1:.4f} / {r1:.4f}      {n2:.4f} / {r2:.4f}")
    D = np.array(D)
    L.append("")
    L.append(f"over {len(D)} points: plateau formula   n_s error mean {D[:, 0].mean():+.4f}, worst {np.abs(D[:, 0]).max():.4f};  r error mean {D[:, 1].mean():+.1%}, worst {np.abs(D[:, 1]).max():.1%}")
    L.append(f"                 slow-roll, const s  n_s error mean {D[:, 2].mean():+.4f}, worst {np.abs(D[:, 2]).max():.4f};  r error mean {D[:, 3].mean():+.1%}, worst {np.abs(D[:, 3]).max():.1%}")
    m = A[:, 1] >= 0.08
    L.append(f"for xi >= 0.08 ({m.sum()} points): plateau n_s worst {np.abs(D[m, 0]).max():.4f}, r worst {np.abs(D[m, 1]).max():.1%}; slow-roll n_s worst {np.abs(D[m, 2]).max():.4f}, r worst {np.abs(D[m, 3]).max():.1%}")
    print("\n".join(L))
    open("analysis/explore/closed_form_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")


def invert(ns, r, N=56.8):
    """(n_s, r) -> (s, xi) by least squares from several starts; None if no point of the family (s 0 to 0.2, xi 0.02 to 3) reproduces both."""
    from scipy.optimize import least_squares

    def res(v):
        n, rr = exact(math.exp(v[1]), v[0], N)
        return [(n - ns) / 1e-4, (rr / r - 1) / 1e-3]
    best = None
    for s0 in (0.01, 0.05, 0.1, 0.16):
        for x0 in (0.04, 0.15, 0.6):
            try:
                o = least_squares(res, [s0, math.log(x0)], bounds=([0.0, math.log(0.02)], [0.2, math.log(3.0)]))
            except Exception:
                continue
            if best is None or o.cost < best.cost:
                best = o
    if best is None or best.cost > 1.0:
        return None
    return float(best.x[0]), float(math.exp(best.x[1]))


def inverse_table():
    L = ["", "inverse: measured (n_s, r) -> tilt s and xi (N = 56.8); share = s / 0.165, the Jordan-scale tilt at the central inputs",
         "n_s      r       s       xi      share of the Jordan-scale tilt"]
    for ns in (0.9649, 0.9709, 0.9743):
        for r in (0.006, 0.010, 0.015, 0.020, 0.027):
            q = invert(ns, r)
            L.append(f"{ns:.4f}  {r:.3f}   " + (f"{q[0]:.3f}   {q[1]:.3f}   {q[0] / 0.165:.2f}" if q else "outside the family (xi 0.02 to 3, s 0 to 0.2)"))
    return L


if __name__ == "__main__":
    T = inverse_table()
    print("\n".join(T))
    open("analysis/explore/closed_form_output.txt", "a", encoding="utf-8", newline="\n").write("\n".join(T) + "\n")
