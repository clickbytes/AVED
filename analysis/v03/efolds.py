"""T-0015 and the interpolation check: N from SMASH's expression (arXiv:1610.01639, eq. Reheatquart) and a smooth quartic.

N(k) = ln(a_eq H_eq/a0 H0) - 1/4 ln(3 H_eq^2/M^2) - ln(k/a0 H0) + 1/2 ln(V_k/M^4) + 1/4 ln(M^4/V_end), instant
reheating into radiation (HHSI). M is the reduced Planck mass. Cosmology: Planck 2018 (h 0.674, Omega_m 0.315, z_eq 3402),
k = 0.05 /Mpc; these enter N at the level of 0.1."""
from __future__ import annotations

import math
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "gate"))
import closure as cl  # noqa: E402
import fastrun as fr  # noqa: E402
import inflation_xi as inf  # noqa: E402

warnings.filterwarnings("ignore")
M = inf.M
H0 = 2.1332e-42 * 0.674            # GeV
OM, ZEQ, K_OVER_A0H0 = 0.315, 3402.0, 0.05 / (0.674 * 100 / 299792.458)
H_EQ = H0 * math.sqrt(2 * OM) * (1 + ZEQ) ** 1.5
C = (math.log(math.sqrt(2 * OM) * math.sqrt(1 + ZEQ)) - 0.25 * math.log(3 * H_EQ ** 2 / M ** 2) - math.log(K_OVER_A0H0))


def model_smash(xi, lamfun, presc, A_s=None, end="plateau"):
    """Like inflation_xi.model, but the pivot is where N(phi) equals SMASH's N for that point. Returns one dict."""
    A_s = inf.A_S if A_s is None else A_s
    phi = np.geomspace(1e-3 * M, 200 * M, 20000)
    Om2 = 1 + xi * phi ** 2 / M ** 2
    mu = phi / np.sqrt(Om2) if presc == "II" else phi
    f = lamfun(mu)
    U = f * phi ** 4 / (4 * Om2 ** 2)
    dchi = np.sqrt(Om2 + 6 * xi ** 2 * phi ** 2 / M ** 2) / Om2
    lnU = np.log(np.maximum(U, 1e-300))
    dlnU = np.gradient(lnU, phi)
    eps = 0.5 * M ** 2 * (dlnU / dchi) ** 2
    Uc = np.gradient(U, phi) / dchi
    Ucc = np.gradient(Uc, phi) / dchi
    eta = M ** 2 * Ucc / U
    ok = np.isfinite(eps) & (U > 0)
    # End of inflation: the largest field value below 10 M with eps >= 1, reached coming down the plateau. The parent's
    # choice (the first slow-roll point from the smallest field) picks phi = 1e-3 M when the valley quartic touches
    # zero near mu* (such small fields are inside the grid), and returns a spurious end; see C-0020.
    bad = np.where(ok & (eps >= 1) & (phi < 10 * M))[0]
    iend = int(bad[-1]) + 1 if end == "plateau" else int(np.argmax(ok & (eps < 1)))
    integrand = np.where(ok, dchi ** 2 / (M ** 2 * dlnU), 0.0)
    N = np.concatenate([[0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(phi))])
    N = N - N[iend]
    with np.errstate(all="ignore"):
        vk = A_s * 24 * math.pi ** 2 * eps                       # V_k / M^4
        vend = vk * U[iend] / U                                   # V_end / M^4
        need = C + 0.5 * np.log(vk) - 0.25 * np.log(vend)
        g = N - need
    cand = np.where(ok & np.isfinite(g) & (np.arange(len(phi)) > iend))[0]
    s = np.where(np.sign(g[cand][:-1]) != np.sign(g[cand][1:]))[0]
    if len(s) == 0:
        return None
    k = cand[s[0]]
    e, et = eps[k], eta[k]
    lam0 = A_s * 24 * math.pi ** 2 * M ** 4 * e / U[k]
    return dict(phi_end=float(phi[iend] / M), n_s=float(1 - 6 * e + 2 * et), r=float(16 * e), lam0=float(lam0), phi=float(phi[k]), N=float(N[k]),
                H=math.sqrt(lam0 * U[k] / 3) / M)


def lamfun_cubic(lH, de, lsr, on, c, mus):
    f = np.where(on[:, c], (1 - de[:, c] / lH[:, c]) * lsr[:, c], 1.0)
    cs = CubicSpline(np.log(mus), f)
    lo, hi = np.log(mus[0]), np.log(mus[-1])
    return lambda mu: cs(np.clip(np.log(mu), lo, hi))


def fixed_point(fast, presc, xi, s=1.0, fa=7e10, mode="smash", smooth=False, steps=40, tol=1e-3, end="plateau"):
    m = 1e6
    for _ in range(steps):
        d0 = float(fr.v2(fast, [m])[0])
        d = s * d0
        lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
        lf = lamfun_cubic(lH, de, lsr, on, 0, fast.mus) if smooth else cl._lamfun(lH, de, lsr, on, 0, fast.mus)
        if mode == "smash":
            q = model_smash(xi, lf, presc, end=end)
        else:
            q = inf.model(xi, lf, presc)[55]
        if q is None or not q["lam0"] > 0:
            return None
        new = math.sqrt(2 * q["lam0"]) * fa
        q["m_rho"] = m
        if abs(math.log(new / m)) < tol:
            return q
        m = new
    return q


def main():
    fast = fr.Fast((172.60, 125.13, 0.1180, 80.3625), mus=fr.extended_grid(300 * fr.MBAR))
    print(f"constant C = {C:.3f}; N = C + 1/2 ln(V_k/M^4) - 1/4 ln(V_end/M^4)")
    print(f"{'presc':5} {'xi':>5} | {'N=55':>16} | {'N SMASH':>16} N | smooth+SMASH      | dn (SMASH-55) dr/r")
    for presc in ("II", "I"):
        for xi in (0.05, 0.1, 0.3, 1.0):
            a = fixed_point(fast, presc, xi, mode="n55")
            b = fixed_point(fast, presc, xi)
            c = fixed_point(fast, presc, xi, smooth=True)
            f = lambda q: f"{q['n_s']:.4f} {q['r']:.4f}" if q else "-"  # noqa: E731
            print(f"{presc:5} {xi:5.2f} | {f(a):>16} | {f(b):>16} {b['N']:.2f} | {f(c):>16} {c['N']:.2f}  | {b['n_s'] - a['n_s']:+.4f} {b['r'] / a['r'] - 1:+.1%}")


if __name__ == "__main__":
    main()
