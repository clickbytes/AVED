"""EXPLORATORY (no frozen plan; nothing here enters a record as a result): what do the V2 numbers say about the
unknown heavy scalar, and how robust are they to the Standard Model inputs?

    python analysis/explore/unknown.py
Input uncertainties are from memory (L0), to be replaced by a sourced table before any of this becomes a plan:
M_t 172.57 +- 0.29 GeV, M_h 125.20 +- 0.11 GeV, alpha_s 0.1180 +- 0.0009; M_W fixed at 80.3692."""
from __future__ import annotations

import json
import math
import sys
import warnings
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "gate"))
warnings.filterwarnings("ignore")
import fastrun as fr  # noqa: E402
import closure as cl  # noqa: E402

V = 246.22
OUT = {}


def v2_or_none(f, m):
    try:
        return float(fr.v2(f, [m])[0])
    except ValueError:
        return None


def mu_star(f, m, d):
    lH, de, _, on = fr.valley(f.profiles(m, d), m, d)
    v = np.where(on[:, 0], lH[:, 0] - de[:, 0], np.inf)
    k = int(np.argmin(v))
    return float(fr.MUS[k]), float(lH[k, 0])


def main():
    rng = np.random.default_rng(20261209)
    # 1. Monte Carlo over the Standard Model inputs
    N = 300
    rows = []
    for _ in range(N):
        mt, mh, a = rng.normal(172.57, 0.29), rng.normal(125.20, 0.11), rng.normal(0.1180, 0.0009)
        f = fr.Fast((mt, mh, a, 80.3692))
        stable = bool(np.min(f.sm) > 0)
        LI = fr.lambda_I(f.sm)
        d = v2_or_none(f, 1e6)
        ms = mu_star(f, 1e6, d) if d is not None else (None, None)
        rows.append(dict(mt=mt, mh=mh, a=a, stable=stable, LI=LI, d=d, mu_star=ms[0], lH_star=ms[1], lam_min=float(np.min(f.sm))))
    ds = np.array([r["d"] for r in rows if r["d"] is not None])
    mss = np.array([r["mu_star"] for r in rows if r["mu_star"] is not None])
    LIs = np.array([r["LI"] for r in rows if np.isfinite(r["LI"])])
    print(f"1. Monte Carlo, {N} draws (seed 20261209)")
    print(f"   SM alone stable to 30 M_P in {sum(r['stable'] for r in rows)}/{N} draws")
    print(f"   Lambda_I: median {np.median(LIs):.2e}, 16-84% {np.percentile(LIs,16):.2e} - {np.percentile(LIs,84):.2e} GeV")
    print(f"   delta0**(m_rho=1e6): median {np.median(ds):.4f}, 16-84% {np.percentile(ds,16):.4f} - {np.percentile(ds,84):.4f}")
    print(f"   touching scale mu*: median {np.median(mss):.2e}, 16-84% {np.percentile(mss,16):.2e} - {np.percentile(mss,84):.2e} GeV")
    c = np.corrcoef([r["mt"] for r in rows if r["d"] is not None], ds)[0, 1]
    sl = np.polyfit([r["mt"] for r in rows if r["d"] is not None], ds, 1)[0]
    print(f"   d delta0**/d M_t = {sl:.4f} per GeV (corr {c:.2f})")
    OUT["mc"] = rows

    # 2. delta0** and mu* against m_rho, central inputs
    f = fr.Fast((172.57, 125.20, 0.1180, 80.3692))
    ms = np.logspace(3, 10, 29)
    dd = fr.v2(f, ms)
    ok = [m for m in np.logspace(10, 11.5, 31) if v2_or_none(f, m) is not None]
    print(f"   V2 has a solution only for m_rho up to {max(ok):.2e} GeV (Lambda_I here {fr.lambda_I(f.sm):.2e})")
    print("\n2. Central inputs (172.57): delta0** and touching scale against m_rho")
    for m, d in list(zip(ms, dd))[::4]:
        s, lh = mu_star(f, m, d)
        print(f"   m_rho {m:.1e}: delta0** {d:.4f}, mu* {s:.2e} GeV, lambda_H(mu*) {lh:.4f}")
    p = np.polyfit(np.log10(ms), dd, 1)
    print(f"   fit delta0** = {p[1]:.4f} + {p[0]:.4f} log10(m_rho/GeV)")
    OUT["v2_vs_mrho"] = dict(m=ms.tolist(), d=dd.tolist())

    # 3. what V2 fixes: only delta = lam_Hs^2/lam_s; with inflation, lam_s and so lam_Hs and mixing
    print("\n3. Fixed points over xi (f_A = 7e10 GeV), both prescriptions: the scalar's couplings and mixing with h")
    combos = [(p_, xi, 7e10) for p_ in ("II", "I") for xi in (0.01, 0.03, 0.05, 0.1, 0.3, 1.0, 3.0)]
    res = cl.fixed_points(combos, inputs=(172.57, 125.20, 0.1180, 80.3692))
    OUT["fixed"] = []
    for (p_, xi, fA), r in zip(combos, res):
        if not r["converged"]:
            print(f"   {p_:2s} xi {xi}: not converged"); continue
        m, d, ls, ns, rr = r["path"][-1]
        lhs = -math.sqrt(d * ls)
        theta = lhs * V / (ls * fA)                      # C-0013: theta = lam_Hs v / (lam_s v_sigma)
        print(f"   {p_:2s} xi {xi:<4}: m_rho {r['m_rho']:.2e} GeV, lam_s {ls:.1e}, lam_Hs {lhs:.1e}, mixing {theta:.1e}, n_s {ns:.4f}, r {rr:.4f}")
        OUT["fixed"].append(dict(presc=p_, xi=xi, m_rho=r["m_rho"], delta=d, lam_s=ls, lam_hs=lhs, theta=theta, n_s=ns, r=rr))
    (HERE / "unknown.json").write_text(json.dumps(OUT, indent=0, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
