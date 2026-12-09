"""I-0006, package L (PLAN.md, frozen): the forward model on a grid with SMASH's constant in N and with the corrected one."""
import hashlib
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "44ce10b75c1f8c90602a477b3acef3b106cd531571b8f1779efd6b0b429f38b0"
assert hashlib.sha256(open("analysis/v06/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis/explore")
import forward as fw  # noqa: E402

C_OLD = fw.C_N


def shift(g):
    return -0.25 * math.log(2) - 0.25 * math.log(1.5) - (math.log(g / 3.909) / 3 - 0.25 * math.log(g / 3.363))


def one(a):
    alpha, xi, dc = a
    fw.C_N = C_OLD + dc
    try:
        q = fw.forward((172.60, 125.13, 0.1180), xi, alpha)
        return dict(alpha=alpha, xi=xi, n_s=q["n_s"], r=q["r"], N=q["N"], s=q["s"], m_rho=q["m_rho"])
    except Exception as e:                                     # noqa: BLE001
        return dict(alpha=alpha, xi=xi, err=type(e).__name__ + ": " + str(e)[:60])


if __name__ == "__main__":
    XI = [float(v) for v in np.geomspace(0.03, 1.0, 11)]
    AL = [round(0.1 * i, 1) for i in range(11)]
    pts = [(a, x) for a in AL for x in XI]
    dC, dC2 = shift(124.5), shift(106.75)
    with ProcessPoolExecutor(max_workers=12) as ex:
        old = list(ex.map(one, [(a, x, 0.0) for a, x in pts]))
        new = list(ex.map(one, [(a, x, dC) for a, x in pts]))
        alt = list(ex.map(one, [(a, x, dC2) for a, x in pts if a in (0.0, 1.0)]))
    L = [f"constant in N: SMASH's expression {C_OLD:.3f}; corrections -(1/4)ln2 = {-0.25 * math.log(2):+.3f}, -(1/4)ln(3/2) = {-0.25 * math.log(1.5):+.3f}, species (g = 124.5) = {dC + 0.25 * math.log(3):+.3f}; total {dC:+.3f} (with g = 106.75: {dC2:+.3f})",
         "alpha  xi      old: N  n_s  r            corrected: N  n_s  r        dn_s      dr/r"]
    near = lambda t: min(XI, key=lambda v: abs(math.log(v / t)))        # noqa: E731
    gate_xi = [near(t) for t in (0.03, 0.1, 0.3, 1.0)]
    worst, bad, dn_all = 0.0, 0, []
    for o, n in zip(old, new):
        if "err" in o or "err" in n:
            bad += 1; L.append(f"{o['alpha']:.1f}    {o['xi']:.4f}  failed: {o.get('err', n.get('err'))}"); continue
        dn, dr = n["n_s"] - o["n_s"], n["r"] / o["r"] - 1
        dn_all.append(dn)
        g = o["alpha"] in (0.0, 1.0) and o["xi"] in gate_xi
        if g:
            worst = max(worst, abs(dn))
        if o["alpha"] in (0.0, 0.5, 1.0):
            L.append(f"{o['alpha']:.1f}    {o['xi']:.4f}  {o['N']:.2f}  {o['n_s']:.4f}  {o['r']:.4f}     {n['N']:.2f}  {n['n_s']:.4f}  {n['r']:.4f}     {dn:+.5f}  {dr:+.2%}" + ("   gate" if g else ""))
    gate = worst <= 0.002 and bad == 0
    da = [b["n_s"] - a["n_s"] for a, b in zip([n for n in new if n["alpha"] in (0.0, 1.0)], alt) if "err" not in a and "err" not in b]
    L += ["", f"grid {len(pts)} points, failed {bad}; n_s moves by {min(dn_all):+.5f} to {max(dn_all):+.5f} over the grid; at the eight gate points (xi = " + ", ".join(f"{v:.4f}" for v in gate_xi) + f") by at most {worst:.5f}",
          f"g = 106.75 instead of 124.5 moves n_s by a further {min(da):+.6f} to {max(da):+.6f}", "note: the plan names the second gate value as 0.095; the grid value nearest to 0.1 is 0.0859, used here by the plan's rule",
          f"gate L1: {'PASS' if gate else 'FAIL'}"]
    print("\n".join(L[-5:]))
    open("analysis/v06/efolds_grid_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, gate=bool(gate), C_old=C_OLD, shift=dC, shift_g106=dC2, old=old, new=new), open("analysis/v06/grid.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
