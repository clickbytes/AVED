"""I-0009 (PLAN.md, frozen): the forward model on the profiles changed by alpha_s, the KSVZ quark and the neutrino Yukawas. Run once."""
import hashlib
import json
import math
import sys
import warnings

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PLAN_SHA = "ed9513a7ceebb55e41e83fe4e012a3eefff0a90276233b05da0878f4db03d8c2"
assert hashlib.sha256(open("analysis/v09/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
for p in ("analysis", "analysis/v03", "analysis/explore", "analysis/v07", "analysis/v08"):
    sys.path.insert(0, p)
import fastrun as fr  # noqa: E402
import forward as fw  # noqa: E402
import ksvz  # noqa: E402
import yukawa as yk  # noqa: E402

warnings.filterwarnings("ignore")
C0 = 0.0204
GRID = fr.extended_grid(300 * fr.MBAR)


def measure(x, crit, f):
    """ln mu* and the local c0 of d ln f/dL = 2/L - c0, from a profile above the resident mass."""
    cs = CubicSpline(x, crit)
    i = int(np.argmin(cs(x)))
    xs = brentq(cs.derivative(), x[max(i - 2, 0)], x[min(i + 2, len(x) - 1)])
    t = CubicSpline(x, np.log(np.maximum(f, 1e-300)))
    return xs, float(np.mean([2 / L - float(t(xs + L, 1)) for L in (8.0, 10.0)]))


def case(label, xi, x, crit, f, num):
    xs, c0 = measure(x, crit, f)
    a, b = fw.slow_roll(xi, 0.0, xs, C0), fw.slow_roll(xi, 0.0, xs, c0)
    return dict(label=label, xi=xi, lnmu=xs, mustar=math.exp(xs), c0=c0, n_s=num["n_s"], r=num["r"],
                fixed=dict(n_s=a["n_s"], r=a["r"]), local=dict(n_s=b["n_s"], r=b["r"]))


K = json.load(open("analysis/v08/ksvz.json", encoding="utf-8"))
Y = json.load(open("analysis/v07/yukawa_r2.json", encoding="utf-8"))
FP = {(o["alpha"], o["xi"]): o for o in json.load(open("analysis/v07/yukawa.json", encoding="utf-8"))["fixed_points"] if o["fa"] == 7e10}
Gc, Yc = [], []
for xi in (0.1, 1.0):
    for o in K["runs"]:
        if o["alpha"] != 0.0 or o["xi"] != xi or o["hyper"] or (o["kind"] == "engine" and abs(o["inputs"][2] - 0.1180) < 1e-9):
            continue
        ksvz.MQ, ksvz.HYPER = o["m_Q"], False
        fast = (ksvz.ORIG if o["kind"] == "engine" else ksvz.FastQ)(tuple(o["inputs"]) + (80.3625,), mus=GRID)
        m, d = o["m_rho"], o["jump"]
        lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
        k = on[:, 0]
        crit = 1 - de[k, 0] / lH[k, 0]
        label = "none" if (o["kind"] == "wrapper" and o["m_Q"] is None) else (f"alpha_s {o['inputs'][2]:.4f}" if o["kind"] == "engine" else f"quark {o['m_Q']:.0e}")
        Gc.append(case(label, xi, np.log(fast.mus[k]), crit, crit * lsr[k, 0], o))
    m, ls0 = FP[(0.0, xi)]["m_rho"], FP[(0.0, xi)]["ls0"]
    for y in (0.0, 0.002, 0.004, 0.006, 0.008, 0.010, 0.012):
        o = [s for s in Y["sky"] if s["alpha"] == 0.0 and s["xi"] == xi and abs(s["y4"] - y) < 1e-9][0]
        lH, de, lsa, i0 = yk.profile(m, [o["jump"]], 1, ls0, y)
        k = np.arange(len(yk.fast().mus)) >= i0
        crit = 1 - de[k, 0] / lH[k, 0]
        Yc.append(dict(case(f"y4 {y:.3f}", xi, np.log(yk.fast().mus[k]), crit, crit * lsa[k, 0] / ls0, o), y4=y))

ok = lambda c, w: abs(c[w]["n_s"] - c["n_s"]) <= 0.0005 and abs(c[w]["r"] / c["r"] - 1) <= 0.03  # noqa: E731
L, G = [], {}
head = "    xi   case             mu*        c0 local | numerical n_s  r      | forward, c0 = 0.0204: dn_s    dr/r   | forward, local c0: dn_s    dr/r"
row = lambda c: (f"    {c['xi']:.1f}  {c['label']:15}  {c['mustar']:.3e}  {c['c0']:.4f}   | {c['n_s']:.4f}  {c['r']:.5f}      | {c['fixed']['n_s'] - c['n_s']:+.4f}  {c['fixed']['r'] / c['r'] - 1:+.1%}"  # noqa: E731
                 f"              | {c['local']['n_s'] - c['n_s']:+.4f}  {c['local']['r'] / c['r'] - 1:+.1%}")
L += ["G   the gauge running changed (alpha_s, the KSVZ quark)", head] + [row(c) for c in Gc]
G["E1"] = bool(all(ok(c, "fixed") for c in Gc))
e2, e3 = True, True
for xi in (0.1, 1.0):
    z = [c for c in Gc if c["xi"] == xi and c["label"] == "none"][0]
    for c in Gc:
        if c["xi"] == xi and c is not z:
            e2 &= bool(np.sign(c["r"] - z["r"]) == np.sign(c["lnmu"] - z["lnmu"]))
            e3 &= bool(abs(c["c0"] - z["c0"]) <= 0.002)
G["E2"], G["E3"] = bool(e2), bool(e3)
L += [f"    E1 (fixed c0 within tolerance in all {len(Gc)}) -> {'PASS' if G['E1'] else 'FAIL'};  E2 (r moves with mu*) -> {'PASS' if e2 else 'FAIL'};  E3 (c0 within 0.002 of the unchanged case) -> {'PASS' if e3 else 'FAIL'}", "",
      "Y   the Yukawa term in the singlet quartic", head] + [row(c) for c in Yc]
G["E4"] = bool(all(ok(c, "fixed") for c in Yc if c["y4"] <= 0.004) and all(abs(c["fixed"]["r"] / c["r"] - 1) > 0.03 for c in Yc if c["y4"] >= 0.010))
G["E5"] = bool(all(ok(c, "local") for c in Yc))
L += [f"    E4 (fixed c0 holds to y4 = 0.004 and fails in r at 0.010 and 0.012) -> {'PASS' if G['E4'] else 'FAIL'};  E5 (local c0 within tolerance at every y4) -> {'PASS' if G['E5'] else 'FAIL'}",
      "", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in G.items())]
open("analysis/v09/account_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
json.dump(dict(plan_sha256=PLAN_SHA, gates=G, gauge=Gc, yukawa=Yc), open("analysis/v09/account.json", "w", encoding="utf-8", newline="\n"), indent=1)
print("\n".join(L))
