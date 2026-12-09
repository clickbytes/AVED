"""Forward model of the V2 valley: from the inputs to n_s and r with no numerical inflation.

Chain: (1) the engine profile at V2 gives mu* (where the valley quartic touches zero) and the size of the quartic;
(2) the tilt is the hyperbola with a constant offset, dln(f)/dL = 2/L - C0, L = ln(mu/mu*) (shape.py: the same for all inputs to about 1 %);
(3) the scale is mu = phi / Omega^alpha, so s = (2/L - C0) w with w = 1 - alpha x/(1+x), x = xi phi^2/Mbar^2;
(4) slow roll in closed form (closed_form.py) with s(x) kept inside the integral for N, N from SMASH's expression, and the fixed point
    m_rho = sqrt(2 lam0) f_A. Exploratory until a plan freezes it."""
import math
import sys
import warnings

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import efolds as ef  # noqa: E402
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
M, A_S, C_N = ef.M, ef.inf.A_S, ef.C
C0 = 0.0204
G = fr.extended_grid(300 * fr.MBAR)


def profile(fast, m):
    d = float(fr.v2(fast, [m])[0])
    lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
    k = on[:, 0]
    x = np.log(fast.mus[k])
    crit = CubicSpline(x, 1 - de[k, 0] / lH[k, 0])
    i = int(np.argmin(crit(x)))
    xs = brentq(crit.derivative(), x[max(i - 2, 0)], x[min(i + 2, len(x) - 1)])
    f = CubicSpline(x, (1 - de[k, 0] / lH[k, 0]) * lsr[k, 0])
    return xs, f, x[-1]


def slow_roll(xi, alpha, xs, c0=C0):
    k = 1 + 6 * xi
    lnmu = lambda x: 0.5 * math.log(x / xi) + math.log(M) - 0.5 * alpha * math.log1p(x)      # noqa: E731
    Lf = lambda x: lnmu(x) - xs                                                              # noqa: E731
    w = lambda x: 1 - alpha * x / (1 + x)                                                    # noqa: E731
    s = lambda x: (2 / Lf(x) - c0) * w(x)                                                    # noqa: E731
    g = lambda x: 4 / (1 + x) + s(x)                                                         # noqa: E731
    eps = lambda x: xi * g(x) ** 2 * (1 + x) ** 2 / (2 * x * (1 + k * x))                    # noqa: E731
    lnU = lambda x: 2 * math.log(Lf(x)) - c0 * Lf(x) + 2 * math.log(x / (1 + x))             # noqa: E731
    xe = brentq(lambda x: eps(x) - 1, 0.09 * xi, 1e4)
    Nof = lambda x: quad(lambda y: (1 + k * y) / (2 * xi * (1 + y) ** 2 * g(y)), xe, x, limit=200)[0]   # noqa: E731

    def miss(x):
        vk = A_S * 24 * math.pi ** 2 * eps(x)
        return Nof(x) - (C_N + 0.5 * math.log(vk) - 0.25 * (math.log(vk) + lnU(xe) - lnU(x)))
    x = brentq(miss, xe * 1.5, 1e6)
    sp = -2 * w(x) ** 2 / Lf(x) ** 2 - (2 / Lf(x) - c0) * 2 * alpha * x / (1 + x) ** 2
    gp = -8 * x / (1 + x) ** 2 + sp
    dlne = 2 * gp / g(x) + 4 * x / (1 + x) - 2 - 2 * k * x / (1 + k * x)
    return dict(n_s=1 - 2 * eps(x) + xi * (1 + x) ** 2 * g(x) / (x * (1 + k * x)) * dlne, r=16 * eps(x), x=x, lnmu=lnmu(x), eps=eps(x),
                s=s(x), L=Lf(x), N=Nof(x))


def forward(inputs, xi, alpha, fa=7e10, c0=C0):
    fast = fr.Fast(tuple(inputs) + (80.3625,), mus=G)
    m = 1e6
    for _ in range(40):
        xs, f, top = profile(fast, m)
        q = slow_roll(xi, alpha, xs, c0)
        lam0 = A_S * 24 * math.pi ** 2 * q["eps"] * 4 * xi ** 2 * (1 + q["x"]) ** 2 / (float(f(min(q["lnmu"], top))) * q["x"] ** 2)
        new = math.sqrt(2 * lam0) * fa
        if abs(math.log(new / m)) < 1e-3:
            break
        m = new
    q["m_rho"], q["mustar"] = m, math.exp(xs)
    return q


def _one(a):
    try:
        return forward((172.60, 125.13, 0.1180), a[1], a[0])
    except Exception as e:                                     # noqa: BLE001
        return dict(err=str(e))


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    rows = []
    for line in open("analysis/explore/alpha_band_output.txt", encoding="utf-8"):
        p = line.split()
        if len(p) == 7 and p[0][0].isdigit():
            rows.append([float(v) for v in p])
    A = np.array(rows)
    with ProcessPoolExecutor(max_workers=12) as ex:
        F = list(ex.map(_one, [(a, x) for a, x in A[:, :2]]))
    L = ["alpha  xi      numerical n_s / r     forward n_s / r      s numerical / forward"]
    D = []
    for (a, xi, n, r, _, s, N), q in zip(A, F):
        if "err" in q:
            L.append(f"{a:3.1f}   {xi:6.4f}  failed: {q['err'][:60]}"); continue
        D.append((q["n_s"] - n, q["r"] / r - 1, q["s"] - s))
        if a in (0.0, 0.5, 1.0) and round(xi, 4) in (0.03, 0.1220, 1.0):
            L.append(f"{a:3.1f}   {xi:6.4f}  {n:.4f} / {r:.4f}       {q['n_s']:.4f} / {q['r']:.4f}      {s:.4f} / {q['s']:.4f}")
    D = np.array(D)
    L.append("")
    L.append(f"{len(D)} of {len(A)} points: n_s error mean {D[:, 0].mean():+.4f}, worst {np.abs(D[:, 0]).max():.4f}; r error mean {D[:, 1].mean():+.1%}, worst {np.abs(D[:, 1]).max():.1%}; s error worst {np.abs(D[:, 2]).max():.4f}")
    print("\n".join(L))
    open("analysis/explore/forward_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
