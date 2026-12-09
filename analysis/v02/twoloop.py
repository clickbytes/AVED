"""Gate A4 of I-0002 (analysis/v02/PLAN.md): two-loop terms in the running of lambda_Hsigma and lambda_sigma above
m_rho (SMASH, Appendix; transcribed in beta2.py), against the one-loop running the project has used so far.

What is compared, at the plan's central inputs and m_rho = 1e5, 1e6, 1e7 GeV:
  engine      fastrun.v2 / fastrun.valley: the parent's one-loop formulas (portal: 12 lam_H + 6 yt^2 - 9/2 g2^2
              - 9/10 g1^2; lam_sigma: 8 lam_Hs^2), integrated by the trapezoid rule on the grid nodes;
  ode-engine  the same truncated formulas integrated by this file's RK4 (a check of the integrator: must agree);
  1-loop      the full one-loop betas of the Appendix (adds 8 lam_sigma + 8 lam_Hs in the portal, 20 lam_sigma^2);
  2-loop      one plus two loops.
The gauge couplings, y_t and lambda_H come from the engine's profile (three-loop Standard Model above the jump) in
every case: the back-reaction of the singlet on lambda_H (4 lam_Hs^2 and its two-loop terms) and the KSVZ quark in
the gauge running are not included; the size of the first is printed. Yukawas of the new fermions are set to zero.
As in fastrun.valley, delta is set to delta0 at the first grid node above m_rho.

The two-loop terms are not homogeneous in (lam_Hs, lam_sigma), so the absolute size of lam_sigma(m_rho) matters in
principle; it is run at 2e-10 and at 2e-8, the range of the fixed points of C-0012."""
from __future__ import annotations

import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import beta2  # noqa: E402
import fastrun as fr  # noqa: E402

CENTRAL = (172.60, 125.13, 0.1180, 80.3625)
P16 = 16 * math.pi ** 2
SUB = 4


def _engine_betas(g1, g2, g3, yt, lH, lhs, ls):
    return lhs * (12 * lH + 6 * yt - 4.5 * g2 - 0.9 * g1) / P16, 8 * lhs ** 2 / P16


def _betas(mode):
    if mode == "ode-engine":
        return _engine_betas
    loops = 1 if mode == "1-loop" else 2
    return lambda g1, g2, g3, yt, lH, lhs, ls: (beta2.beta_lam_Hsigma(g1, g2, g3, yt, lH, lhs, ls, loops=loops),
                                                beta2.beta_lam_sigma(g1, g2, g3, yt, lH, lhs, ls, loops=loops))


def run(fast, mrho, delta, mode, ls0):
    """delta(mu) on the grid nodes above m_rho; returns (valley quartic, mask)."""
    st = fast.profiles(mrho, delta)[:, :, 0]                      # (n, 5): g1^2, g2^2, g3^2, yt^2, lam_H
    mus = fast.mus
    on = mus > mrho
    i0 = int(np.argmax(on))
    f = _betas(mode)
    lnmu = np.log(mus)
    lhs, ls = -math.sqrt(delta * ls0), ls0
    de = np.full(len(mus), np.nan)
    de[i0] = delta
    for i in range(i0, len(mus) - 1):
        a, b = st[i], st[i + 1]
        h = (lnmu[i + 1] - lnmu[i]) / SUB
        for k in range(SUB):
            s0, s1, s2 = (a + (b - a) * (k + c) / SUB for c in (0.0, 0.5, 1.0))
            k1 = f(s0[0], s0[1], s0[2], s0[3], s0[4], lhs, ls)
            k2 = f(s1[0], s1[1], s1[2], s1[3], s1[4], lhs + h / 2 * k1[0], ls + h / 2 * k1[1])
            k3 = f(s1[0], s1[1], s1[2], s1[3], s1[4], lhs + h / 2 * k2[0], ls + h / 2 * k2[1])
            k4 = f(s2[0], s2[1], s2[2], s2[3], s2[4], lhs + h * k3[0], ls + h * k3[1])
            lhs += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            ls += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        de[i + 1] = lhs ** 2 / ls
    return st[:, 4] - de, on, lhs, ls


def v2(fast, mrho, mode, ls0):
    def vmin(d):
        v, on, _, _ = run(fast, mrho, d, mode, ls0)
        v = np.where(on & np.isfinite(v), v, np.inf)
        return float(v.min())
    d = brentq(vmin, 0.02, 0.13, xtol=1e-7)                     # above ~0.15 lambda_H meets a pole on the grid
    v, on, lhs, ls = run(fast, mrho, d, mode, ls0)
    v = np.where(on & np.isfinite(v), v, np.inf)
    k = int(np.argmin(v))
    lo, hi = max(k - 1, 0), min(k + 1, len(v) - 1)               # parabola through three nodes: mu* between nodes
    x, y = np.log10(fast.mus[lo:hi + 1]), v[lo:hi + 1]
    if len(x) == 3 and np.all(np.isfinite(y)):
        c = np.polyfit(x, y, 2)
        xs = -c[1] / (2 * c[0]) if c[0] > 0 else x[1]
    else:
        xs = math.log10(fast.mus[k])
    return d, math.log10(fast.mus[k]), float(xs), lhs, ls


def main():
    plan = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
    fast = fr.Fast(CENTRAL)
    lines = [f"A4: two-loop running of the portal and of lambda_sigma; inputs {CENTRAL}; plan {plan[:12]}"]
    rows, worst = [], 0.0
    for mrho in (1e5, 1e6, 1e7):
        d_eng = float(fr.v2(fast, [mrho])[0])
        _, mu_eng = fr.valley_min(fast, [mrho], [d_eng])
        lines.append(f"m_rho {mrho:.0e}: engine delta0** {d_eng:.5f}, mu* node {math.log10(float(mu_eng[0])):.3f}")
        for ls0 in (2e-10, 2e-8):
            res = {m: v2(fast, mrho, m, ls0) for m in ("ode-engine", "1-loop", "2-loop")}
            d1, _, x1, _, _ = res["1-loop"]
            d2, _, x2, lhs, ls = res["2-loop"]
            de, _, xe, _, _ = res["ode-engine"]
            dlog = x2 - x1
            worst = max(worst, abs(dlog))
            back = 4 * lhs ** 2 / P16
            lines.append(f"   lam_sigma(m_rho) {ls0:.0e}: ode-engine {de:.5f} / {xe:.3f}; 1-loop {d1:.5f} / {x1:.3f}; "
                         f"2-loop {d2:.5f} / {x2:.3f}; two-loop shift: delta0** {d2 / d1 - 1:+.3%}, "
                         f"log10 mu* {dlog:+.3f}; integrator check (ode-engine vs engine) {de / d_eng - 1:+.2e}; "
                         f"neglected back-reaction on d lam_H/dln mu at the top of the grid {back:.1e}")
            rows.append(dict(m_rho=mrho, lam_sigma0=ls0, delta_engine=d_eng, delta_ode_engine=de, delta_1loop=d1,
                             delta_2loop=d2, log10_mu_1loop=x1, log10_mu_2loop=x2, dlog10_mu=dlog,
                             rel_delta_shift=d2 / d1 - 1))
    ok = worst < 0.1
    lines.append(f"gate A4: largest |delta log10 mu*| = {worst:.3f} (tolerance 0.1) -> {'PASS' if ok else 'FAIL'}")
    print("\n".join(lines))
    (HERE / "twoloop_output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (HERE / "twoloop.json").write_text(json.dumps(dict(plan_sha256=plan, inputs=CENTRAL, rows=rows, worst=worst,
                                                       passed=ok), indent=1, default=float) + "\n",
                                       encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
