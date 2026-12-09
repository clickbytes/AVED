"""The forward model with the quartic frozen above a cut-off scale (repair of gate D1). The slow-roll expressions of analysis/explore/forward.py
with the tilt set to zero, and the quartic held at its value at the cut, wherever mu = phi / Omega^alpha is above the cut."""
import math
import sys

from scipy.integrate import quad
from scipy.optimize import brentq

sys.path.insert(0, "analysis/explore")
import forward as fw  # noqa: E402

M, A_S, C_N, C0 = fw.M, fw.A_S, fw.C_N, fw.C0


def slow_roll_cut(xi, alpha, xs, cut, c0=C0):
    k = 1 + 6 * xi
    Lc = math.log(cut) - xs
    lnmu = lambda x: 0.5 * math.log(x / xi) + math.log(M) - 0.5 * alpha * math.log1p(x)      # noqa: E731
    Lf = lambda x: lnmu(x) - xs                                                              # noqa: E731
    w = lambda x: 1 - alpha * x / (1 + x)                                                    # noqa: E731
    s = lambda x: (2 / Lf(x) - c0) * w(x) if Lf(x) < Lc else 0.0                             # noqa: E731
    g = lambda x: 4 / (1 + x) + s(x)                                                         # noqa: E731
    eps = lambda x: xi * g(x) ** 2 * (1 + x) ** 2 / (2 * x * (1 + k * x))                    # noqa: E731
    lnU = lambda x: 2 * math.log(min(Lf(x), Lc)) - c0 * min(Lf(x), Lc) + 2 * math.log(x / (1 + x))   # noqa: E731
    xe = brentq(lambda x: eps(x) - 1, 0.09 * xi, 1e4)
    xc = None
    if Lf(xe) < Lc < Lf(1e6):
        xc = brentq(lambda x: Lf(x) - Lc, xe, 1e6)

    def Nof(x):
        f = lambda y: (1 + k * y) / (2 * xi * (1 + y) ** 2 * g(y))                           # noqa: E731
        if xc is not None and xe < xc < x:
            return quad(f, xe, xc, limit=200)[0] + quad(f, xc * (1 + 1e-12), x, limit=200)[0]
        return quad(f, xe, x, limit=200)[0]

    def miss(x):
        vk = A_S * 24 * math.pi ** 2 * eps(x)
        return Nof(x) - (C_N + 0.5 * math.log(vk) - 0.25 * (math.log(vk) + lnU(xe) - lnU(x)))
    x = brentq(miss, xe * 1.5, 1e6)
    above = Lf(x) >= Lc
    sp = 0.0 if above else -2 * w(x) ** 2 / Lf(x) ** 2 - (2 / Lf(x) - c0) * 2 * alpha * x / (1 + x) ** 2
    gp = -8 * x / (1 + x) ** 2 + sp
    dlne = 2 * gp / g(x) + 4 * x / (1 + x) - 2 - 2 * k * x / (1 + k * x)
    N_below = Nof(xc) if (xc is not None and xc < x) else (Nof(x) if not above else 0.0)
    return dict(n_s=1 - 2 * eps(x) + xi * (1 + x) ** 2 * g(x) / (x * (1 + k * x)) * dlne, r=16 * eps(x), x=x, N=Nof(x), N_below=N_below,
                pivot_above_cut=bool(above))
