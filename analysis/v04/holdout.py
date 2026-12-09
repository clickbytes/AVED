"""Hold-out test of the forward model (PLAN_forward.md, frozen). Run once."""
import hashlib
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "b65b76720c9c73f1fffe0b06a210b06bf1d486228d212b7e7267c2b00ef196b9"
assert hashlib.sha256(open("analysis/v04/PLAN_forward.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import forward as fw  # noqa: E402


def draw():
    rng = np.random.default_rng(20261212)
    P = []
    for _ in range(60):
        mt, mh, als = rng.normal(172.60, 0.54), rng.normal(125.13, 0.11), rng.normal(0.1180, 0.0009)
        xi = math.exp(rng.uniform(math.log(0.03), math.log(1.0)))
        alpha = rng.uniform(0, 1)
        fa = math.exp(rng.uniform(math.log(3e10), math.log(3e11)))
        P.append((float(mt), float(mh), float(als), float(xi), float(alpha), float(fa)))
    return P


def one(p):
    mt, mh, als, xi, alpha, fa = p
    out = dict(point=p)
    try:
        _, _, q = al.point((alpha, xi), inputs=(mt, mh, als), fa=fa)
        out["num"] = None if q is None else dict(n_s=q["n_s"], r=q["r"], s=q["s"], m_rho=q.get("m_rho"))
    except Exception as e:                                     # noqa: BLE001
        out["num"], out["num_err"] = None, str(e)[:200]
    try:
        f = fw.forward((mt, mh, als), xi, alpha, fa=fa)
        out["fwd"] = dict(n_s=f["n_s"], r=f["r"], s=f["s"], m_rho=f["m_rho"], L=f["L"])
    except Exception as e:                                     # noqa: BLE001
        out["fwd"], out["fwd_err"] = None, str(e)[:200]
    return out


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=12) as ex:
        R = list(ex.map(one, draw()))
    L = ["M_t     M_h     alpha_s  xi      alpha  f_A      | numerical n_s / r   | forward n_s / r     | dn_s     dr/r    ds"]
    h1 = h2 = h3 = both = 0
    worst = [0.0, 0.0, 0.0]
    for o in R:
        mt, mh, als, xi, alpha, fa = o["point"]
        head = f"{mt:.2f}  {mh:.2f}  {als:.4f}  {xi:.4f}  {alpha:.3f}  {fa:.2e} | "
        if o["num"] is None or o["fwd"] is None:
            both += (o["num"] is None and o["fwd"] is None)
            L.append(head + f"numerical: {'none' if o['num'] is None else 'ok'}; forward: {'none' if o['fwd'] is None else 'ok'}  {o.get('num_err', '')} {o.get('fwd_err', '')}")
            continue
        dn, dr, ds = o["fwd"]["n_s"] - o["num"]["n_s"], o["fwd"]["r"] / o["num"]["r"] - 1, o["fwd"]["s"] - o["num"]["s"]
        h1 += abs(dn) <= 0.0005 and abs(dr) <= 0.03
        h2 += abs(dn) <= 0.0015 and abs(dr) <= 0.08
        h3 += abs(ds) <= 0.005
        worst = [max(worst[0], abs(dn)), max(worst[1], abs(dr)), max(worst[2], abs(ds))]
        L.append(head + f"{o['num']['n_s']:.4f} / {o['num']['r']:.4f}     | {o['fwd']['n_s']:.4f} / {o['fwd']['r']:.4f}     | {dn:+.4f}  {dr:+.1%}  {ds:+.4f}")
    n = len(R)
    gates = dict(H1=bool(h1 >= 57), H2=bool(h2 == n), H3=bool(h3 == n))
    L += ["", f"points {n}; both calculations failed at {both}; within H1 tolerance {h1}; within H2 tolerance {h2}; within H3 tolerance {h3}",
          f"worst: dn_s {worst[0]:.4f}, dr/r {worst[1]:.1%}, ds {worst[2]:.4f}", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in gates.items())]
    print("\n".join(L))
    open("analysis/v04/holdout_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, gates=gates, counts=dict(n=n, h1=int(h1), h2=int(h2), h3=int(h3), both_failed=int(both)), worst=worst, points=R),
              open("analysis/v04/holdout.json", "w", encoding="utf-8"), indent=1)
