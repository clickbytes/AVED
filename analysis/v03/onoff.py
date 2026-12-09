"""V2 on / off (analysis/v03/PLAN_onoff.md): fixed points with delta = s * delta0**(m_rho)."""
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
import closure as cl  # noqa: E402
import fastrun as fr  # noqa: E402
import inflation_xi as inf  # noqa: E402

warnings.filterwarnings("ignore")
CENTRAL = (172.60, 125.13, 0.1180, 80.3625)
FA = 7e10
SCALES = (0.0, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5)


def point(fast, presc, xi, s, N=55, tol=1e-3, steps=40):
    m = 1e6
    last = None
    for _ in range(steps):
        d0 = float(fr.v2(fast, [m])[0])
        d = s * d0
        lH, de, lsr, on = fr.valley(fast.profiles([m], d0 if s == 0 else d), [m], d, fast.mus)
        try:
            q = inf.model(xi, cl._lamfun(lH, de, lsr, on, 0, fast.mus), presc)[N]
        except Exception as e:  # noqa: BLE001
            return dict(status=f"error {type(e).__name__}")
        if q is None or not q["lam0"] > 0:
            return dict(status="no inflation at N=55")
        new = math.sqrt(2 * q["lam0"]) * FA
        last = dict(status="ok", m_rho=m, delta=d, n_s=q["n_s"], r=q["r"], lam0=q["lam0"])
        if abs(math.log(new / m)) < tol:
            return last
        m = new
    last["status"] = "not converged"
    return last


def main():
    fast = fr.Fast(CENTRAL, mus=fr.extended_grid(300 * fr.MBAR))
    rows, lines = [], [f"V2 on/off at {CENTRAL}, f_A {FA:.0e}, N 55", f"{'presc':5} {'xi':>5} {'s':>4} {'m_rho':>10} {'delta':>8} {'n_s':>8} {'r':>8}  status"]
    for presc in ("II", "I"):
        for xi in (0.05, 0.1, 0.3, 1.0):
            for s in SCALES:
                p = point(fast, presc, xi, s)
                rows.append(dict(presc=presc, xi=xi, s=s, **p))
                if p["status"] == "ok":
                    lines.append(f"{presc:5} {xi:5.2f} {s:4.1f} {p['m_rho']:10.3e} {p['delta']:8.4f} {p['n_s']:8.4f} {p['r']:8.4f}  ok")
                else:
                    lines.append(f"{presc:5} {xi:5.2f} {s:4.1f} {'-':>10} {'-':>8} {'-':>8} {'-':>8}  {p['status']}")
    lines += ["", "V2 (s=1) against s=1.2 and s=1.5 (allowed portals above the threshold): dn, dr/r, m_rho ratio"]
    for presc in ("II", "I"):
        for xi in (0.05, 0.1, 0.3, 1.0):
            a = next(r for r in rows if r["presc"] == presc and r["xi"] == xi and r["s"] == 1.0)
            for s2 in (1.2, 1.5):
                b = next(r for r in rows if r["presc"] == presc and r["xi"] == xi and r["s"] == s2)
                if a["status"] == "ok" and b["status"] == "ok":
                    lines.append(f"{presc:3} xi {xi:4.2f} s {s2}: dn {b['n_s'] - a['n_s']:+.4f}  dr/r {b['r'] / a['r'] - 1:+.1%}  m_rho x{b['m_rho'] / a['m_rho']:.2f}  delta {b['delta']:.3f}")
    lines += ["", "V2 on (s=1) against no portal (s=0, constant quartic): dn, dr/r, m_rho ratio"]
    for presc in ("II", "I"):
        for xi in (0.05, 0.1, 0.3, 1.0):
            a = next(r for r in rows if r["presc"] == presc and r["xi"] == xi and r["s"] == 1.0)
            b = next(r for r in rows if r["presc"] == presc and r["xi"] == xi and r["s"] == 0.0)
            if a["status"] == "ok" and b["status"] == "ok":
                lines.append(f"{presc:3} xi {xi:4.2f}: dn {a['n_s'] - b['n_s']:+.4f}  dr/r {a['r'] / b['r'] - 1:+.1%}  m_rho x{a['m_rho'] / b['m_rho']:.2f}")
    print("\n".join(lines))
    (HERE / "onoff_output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (HERE / "onoff.json").write_text(json.dumps(rows, indent=1, default=float) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
