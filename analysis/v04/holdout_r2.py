"""Second hold-out test of the forward model (PLAN_forward_r2.md, frozen). Run once; --smoke runs three points of another seed and writes nothing."""
import hashlib
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "60f0c67a461a3102d062e3407498a15549a68f1ad53930538249cd3a44e30460"
assert hashlib.sha256(open("analysis/v04/PLAN_forward_r2.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import forward as fw  # noqa: E402


def draw(seed, n):
    rng = np.random.default_rng(seed)
    P = []
    for _ in range(n):
        mt, mh, als = rng.normal(172.60, 0.54), rng.normal(125.13, 0.11), rng.normal(0.1180, 0.0009)
        xi = math.exp(rng.uniform(math.log(0.03), math.log(1.0)))
        alpha = rng.uniform(0, 1)
        fa = math.exp(rng.uniform(math.log(3e10), math.log(3e11)))
        P.append((float(mt), float(mh), float(als), float(xi), float(alpha), float(fa)))
    return P


def one(p):
    mt, mh, als, xi, alpha, fa = p
    out = dict(point=p, num=None, fwd=None)
    try:
        _, _, q = al.point((alpha, xi), inputs=(mt, mh, als), fa=fa)
        if q is not None and math.isfinite(q["n_s"]) and math.isfinite(q["r"]):
            out["num"] = dict(n_s=q["n_s"], r=q["r"], s=q["s"])
    except Exception as e:                                     # noqa: BLE001
        out["num_err"] = type(e).__name__ + ": " + str(e)[:120]
    try:
        f = fw.forward((mt, mh, als), xi, alpha, fa=fa)
        if math.isfinite(f["n_s"]) and math.isfinite(f["r"]):
            out["fwd"] = dict(n_s=f["n_s"], r=f["r"], s=f["s"], L=f["L"])
    except Exception as e:                                     # noqa: BLE001
        out["fwd_err"] = type(e).__name__ + ": " + str(e)[:120]
    return out


if __name__ == "__main__":
    smoke = "--smoke" in sys.argv
    with ProcessPoolExecutor(max_workers=12) as ex:
        R = list(ex.map(one, draw(99 if smoke else 20261214, 3 if smoke else 200)))
    L = ["M_t     M_h     alpha_s  xi      alpha  f_A      | numerical n_s / r | forward n_s / r   | dn_s     dr/r    ds"]
    comp, refused, mismatch, h1, h2, h3 = 0, 0, 0, 0, 0, 0
    worst = [0.0, 0.0, 0.0]
    for o in R:
        mt, mh, als, xi, alpha, fa = o["point"]
        head = f"{mt:.2f}  {mh:.2f}  {als:.4f}  {xi:.4f}  {alpha:.3f}  {fa:.2e} | "
        if o["num"] is None and o["fwd"] is None:
            refused += 1
            L.append(head + "refused by both: " + o.get("num_err", "no inflation")[:70])
            continue
        if o["num"] is None or o["fwd"] is None:
            mismatch += 1
            L.append(head + f"MISMATCH numerical {'ok' if o['num'] else o.get('num_err', 'none')}; forward {'ok' if o['fwd'] else o.get('fwd_err', 'none')}")
            continue
        comp += 1
        dn, dr, ds = o["fwd"]["n_s"] - o["num"]["n_s"], o["fwd"]["r"] / o["num"]["r"] - 1, o["fwd"]["s"] - o["num"]["s"]
        h1 += abs(dn) <= 0.0005 and abs(dr) <= 0.03
        h2 += abs(dn) <= 0.0015 and abs(dr) <= 0.08
        h3 += abs(ds) <= 0.005
        worst = [max(worst[0], abs(dn)), max(worst[1], abs(dr)), max(worst[2], abs(ds))]
        L.append(head + f"{o['num']['n_s']:.4f} / {o['num']['r']:.4f}   | {o['fwd']['n_s']:.4f} / {o['fwd']['r']:.4f}   | {dn:+.4f}  {dr:+.1%}  {ds:+.4f}")
    gates = dict(H0=bool(mismatch == 0 and refused <= 10), H1=bool(comp > 0 and h1 >= 0.95 * comp), H2=bool(h2 == comp), H3=bool(h3 == comp))
    L += ["", f"points {len(R)}: comparable {comp}, refused by both {refused}, mismatch {mismatch}",
          f"within H1 tolerance {h1} of {comp}; within H2 tolerance {h2} of {comp}; within H3 tolerance {h3} of {comp}",
          f"worst: dn_s {worst[0]:.4f}, dr/r {worst[1]:.1%}, ds {worst[2]:.4f}", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in gates.items())]
    print("\n".join(L[-4:] if not smoke else L))
    if not smoke:
        open("analysis/v04/holdout_r2_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
        json.dump(dict(plan_sha256=PLAN_SHA, gates=gates, counts=dict(n=len(R), comparable=comp, refused=refused, mismatch=mismatch, h1=int(h1), h2=int(h2), h3=int(h3)),
                       worst=worst, points=R), open("analysis/v04/holdout_r2.json", "w", encoding="utf-8", newline="\n"), indent=1)
