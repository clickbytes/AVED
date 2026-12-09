"""I-0011 (Q-0019): the forward model at both frame scales, both values of c0, on the seal's grid of xi.

The prediction of I-0011 was committed (b57b9e1) before this script was run; the script asserts the SHA-256 of its text.
The engine and `analysis/explore/forward.py` are not changed: only the argument c0 of `forward()` and the constant in N
(corrected as in `analysis/v06/efolds_grid.py`) are set here.

Run once from the repository root: python analysis/v11/grid.py
Writes analysis/v11/grid.json and analysis/v11/grid_output.txt. No random numbers."""
import hashlib
import json
import math
import re
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PRED_SHA = "f2e05dab0d5b03d7376c0b7abe41bd51b19cf82399daf795bca9eefa756298ad"
_t = open("iterations/I-0011.md", encoding="utf-8").read()
_m = re.search(r"## Prediction, written before the result\n(.*?)\n## Method", _t, re.S)
assert hashlib.sha256(_m.group(1).encode()).hexdigest() == PRED_SHA, "the prediction changed after it was committed"

sys.path.insert(0, "analysis/explore")
import forward as fw  # noqa: E402

C_OLD = fw.C_N
C0S = (0.0204, 0.0222)
INPUTS = (172.60, 125.13, 0.1180)


def shift(g):
    return -0.25 * math.log(2) - 0.25 * math.log(1.5) - (math.log(g / 3.909) / 3 - 0.25 * math.log(g / 3.363))


def one(a):
    alpha, xi, c0 = a
    fw.C_N = C_OLD + shift(124.5)
    try:
        q = fw.forward(INPUTS, xi, alpha, c0=c0)
        return dict(alpha=alpha, xi=xi, c0=c0, n_s=q["n_s"], r=q["r"], N=q["N"], s=q["s"], m_rho=q["m_rho"])
    except Exception as e:                                        # noqa: BLE001
        return dict(alpha=alpha, xi=xi, c0=c0, err=type(e).__name__ + ": " + str(e)[:80])


if __name__ == "__main__":
    XI = [float(v) for v in np.geomspace(0.03, 1.0, 11)]
    pts = [(a, x, c) for c in C0S for a in (0.0, 1.0) for x in XI]
    with ProcessPoolExecutor(max_workers=12) as ex:
        out = list(ex.map(one, pts))
    seal = {(o["alpha"], round(o["xi"], 9)): o for o in json.load(open("analysis/v06/grid.json", encoding="utf-8"))["new"] if "err" not in o}
    L = ["forward model, central inputs, constant in N corrected by %+.4f; c0 = %s" % (shift(124.5), ", ".join(map(str, C0S))), "",
         "alpha  xi      c0      n_s     r        N      | sealed (c0 = 0.0204): n_s    r       | difference n_s, r/r"]
    worst_n, worst_r, bad = 0.0, 0.0, 0
    for o in out:
        if "err" in o:
            bad += 1
            L.append(f"{o['alpha']:.1f}    {o['xi']:.4f}  {o['c0']}  failed: {o['err']}")
            continue
        s = seal.get((o["alpha"], round(o["xi"], 9)))
        d = ""
        if o["c0"] == 0.0204 and s is not None:
            dn, dr = o["n_s"] - s["n_s"], o["r"] / s["r"] - 1
            worst_n, worst_r = max(worst_n, abs(dn)), max(worst_r, abs(dr))
            d = f"| {s['n_s']:.4f}  {s['r']:.4f} | {dn:+.5f}  {dr:+.3%}"
        L.append(f"{o['alpha']:.1f}    {o['xi']:.4f}  {o['c0']}  {o['n_s']:.4f}  {o['r']:.4f}  {o['N']:.2f}  {d}")
    ok = bad == 0 and worst_n <= 0.0005 and worst_r <= 0.01
    L += ["", f"{len(out)} points, failed {bad}; against the seal at c0 = 0.0204: worst |dn_s| {worst_n:.6f}, worst |dr/r| {worst_r:.4%}",
          f"method check of the prediction (0.0005 in n_s and 1 % in r): {'PASS' if ok else 'FAIL'}"]
    print("\n".join(L))
    open("analysis/v11/grid_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(prediction_sha256=PRED_SHA, c_old=C_OLD, shift=shift(124.5), inputs=INPUTS, c0=C0S, method_check=bool(ok), points=out),
              open("analysis/v11/grid.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
