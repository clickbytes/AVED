"""Scan of the interpolating scale mu = phi / Omega^alpha (alpha = 0: Jordan scale, 1: Einstein scale) against the n_s data sets and the bound on r.
The family is this project's own simplest interpolation, NOT the one of arXiv:2305.16208 (not read). V2 saturated, f_A 7e10 GeV, central inputs, setup of efolds.py
with the fixed point re-found for each (alpha, xi). Exploratory: no plan, no gate."""
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import efolds as ef  # noqa: E402
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
M = ef.M
DATA = {"Planck18": (0.9649, 0.0042), "P-ACT": (0.9709, 0.0038), "P-ACT-LB": (0.9743, 0.0034), "SPT+DESI": (0.9726, 0.0028)}
R_BOUND = 0.036


def model_alpha(xi, lamfun, alpha):
    """efolds.model_smash with mu = phi / Omega^alpha (copy of its body; only the line for mu differs)."""
    A_s = ef.inf.A_S
    phi = np.geomspace(1e-3 * M, 200 * M, 20000)
    Om2 = 1 + xi * phi ** 2 / M ** 2
    f = lamfun(phi / Om2 ** (alpha / 2))
    U = f * phi ** 4 / (4 * Om2 ** 2)
    dchi = np.sqrt(Om2 + 6 * xi ** 2 * phi ** 2 / M ** 2) / Om2
    dlnU = np.gradient(np.log(np.maximum(U, 1e-300)), phi)
    eps = 0.5 * M ** 2 * (dlnU / dchi) ** 2
    Uc = np.gradient(U, phi) / dchi
    eta = M ** 2 * np.gradient(Uc, phi) / dchi / U
    ok = np.isfinite(eps) & (U > 0)
    bad = np.where(ok & (eps >= 1) & (phi < 10 * M))[0]
    iend = int(bad[-1]) + 1
    N = np.concatenate([[0], np.cumsum(0.5 * (np.where(ok, dchi ** 2 / (M ** 2 * dlnU), 0.0)[1:] + np.where(ok, dchi ** 2 / (M ** 2 * dlnU), 0.0)[:-1]) * np.diff(phi))])
    N = N - N[iend]
    with np.errstate(all="ignore"):
        vk = A_s * 24 * math.pi ** 2 * eps
        g = N - (ef.C + 0.5 * np.log(vk) - 0.25 * np.log(vk * U[iend] / U))
    cand = np.where(ok & np.isfinite(g) & (np.arange(len(phi)) > iend))[0]
    s = np.where(np.sign(g[cand][:-1]) != np.sign(g[cand][1:]))[0]
    if len(s) == 0:
        return None
    k = cand[s[0]]
    ns = 1 - 6 * eps + 2 * eta
    up, dn = int(np.argmin(np.abs(N - (N[k] + 2)))), int(np.argmin(np.abs(N - (N[k] - 2))))
    run = -(ns[up] - ns[dn]) / (N[up] - N[dn])                 # dn_s/dln k, as a difference over four e-folds around the pivot
    tilt = float(np.gradient(np.log(f), np.log(phi))[k])       # s = dln(quartic)/dln(phi) at the pivot
    return dict(run=float(run), s=tilt, N=float(N[k]), n_s=float(1 - 6 * eps[k] + 2 * eta[k]), r=float(16 * eps[k]), lam0=float(A_s * 24 * math.pi ** 2 * M ** 4 * eps[k] / U[k]), phi=float(phi[k] / M))


def point(args, inputs=(172.60, 125.13, 0.1180), fa=7e10):
    alpha, xi = args
    fast = fr.Fast(tuple(inputs) + (80.3625,), mus=fr.extended_grid(300 * fr.MBAR))
    m = 1e6
    for _ in range(40):
        d = float(fr.v2(fast, [m])[0])
        lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
        q = model_alpha(xi, ef.lamfun_cubic(lH, de, lsr, on, 0, fast.mus), alpha)
        if q is None or not q["lam0"] > 0:
            return alpha, xi, None
        new = math.sqrt(2 * q["lam0"]) * fa
        if abs(math.log(new / m)) < 1e-3:
            q["m_rho"] = m
            return alpha, xi, q
        m = new
    return alpha, xi, q


if __name__ == "__main__":
    alphas, xis = (0.0, 0.25, 0.5, 0.75, 1.0), (0.03, 0.05, 0.07, 0.1, 0.2, 0.5, 1.0)
    with ProcessPoolExecutor(max_workers=12) as ex:
        res = {(a, x): q for a, x, q in ex.map(point, [(a, x) for a in alphas for x in xis])}
    L = ["alpha  xi     n_s     r      m_rho    | sigma from n_s: " + "  ".join(DATA) + " | r vs 0.036"]
    for a in alphas:
        for x in xis:
            q = res[(a, x)]
            if q is None:
                L.append(f"{a:4.2f} {x:5.2f}   no inflation"); continue
            sg = "  ".join(f"{(q['n_s'] - m) / s:+5.1f}" for m, s in DATA.values())
            L.append(f"{a:4.2f} {x:5.2f}  {q['n_s']:.4f} {q['r']:.4f} {q['m_rho']:.1e} | {sg} | {'OVER' if q['r'] > R_BOUND else 'ok'}")
    print("\n".join(L))
    open("analysis/explore/alpha_scan_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
