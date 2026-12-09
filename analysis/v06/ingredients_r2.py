"""I-0006, package O2 round 2 (PLAN_o2_r2.md, frozen): smaller Yukawas, within the reach of the V2 solver."""
import hashlib
import json
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "43cba5f702edbdcaed954ef5639f30bdcf299ac1881241fd8d7530aa24a2c895"
assert hashlib.sha256(open("analysis/v06/PLAN_o2_r2.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis/v06")
import ingredients as ing  # noqa: E402

if __name__ == "__main__":
    Y = (0.001, 0.002, 0.003, 0.004, 0.006, 0.007, 0.008)
    pts = [(a, x, y) for a in (0.0, 1.0) for x in (0.1, 1.0) for y in Y]
    with ProcessPoolExecutor(max_workers=10) as ex:
        B = list(ex.map(ing.o2, pts))
    r1 = json.load(open("analysis/v06/ingredients.json", encoding="utf-8"))["o2"]
    ref = {(o["alpha"], o["xi"]): o for o in r1 if o["y4"] == 0.0}
    L = ["scale     xi   y4      jump     mu*        n_s      r        dn_s      dr/r     r over the low edge"]
    a_ok, c_ok, d_ok, top = True, True, True, {}
    for a in (0.0, 1.0):
        for x in (0.1, 1.0):
            rs = [ref[(a, x)]["r"]]
            for o in [o for o in B if o["alpha"] == a and o["xi"] == x]:
                nm = "Jordan  " if a == 0.0 else "Einstein"
                if "err" in o:
                    L.append(f"{nm}  {x:.1f}  {o['y4']:.3f}   no root in the bracket ({o['err'][:40]})")
                    if a == 1.0 and o["y4"] <= 0.004:
                        a_ok = False
                    continue
                z = ref[(a, x)]
                dn, dr = o["n_s"] - z["n_s"], o["r"] / z["r"] - 1
                inside = ing.EDGE[0, 0] <= o["n_s"] <= ing.EDGE[-1, 0]
                ratio = o["r"] / float(np.interp(o["n_s"], ing.EDGE[:, 0], ing.EDGE[:, 1])) if inside else float("nan")
                o.update(dn=dn, dr=dr, over_edge=ratio)
                top[(a, x)] = o["y4"]
                rs.append(o["r"])
                if a == 1.0:
                    a_ok &= abs(dn) <= 0.0005 and abs(dr) <= 0.03
                if inside:
                    c_ok &= ratio >= 0.85
                L.append(f"{nm}  {x:.1f}  {o['y4']:.3f}   {o['delta']:.4f}   {o['mustar']:.2e}   {o['n_s']:.4f}   {o['r']:.4f}   {dn:+.4f}   {dr:+.1%}   " + (f"{ratio:.2f}" if inside else "n_s outside the table"))
            if a == 0.0:
                d_ok &= all(b < c for b, c in zip(rs[1:], rs[:-1])) and len(rs) > 2
    G = {"O2a-r": bool(a_ok), "O2c-r": bool(c_ok), "O2d-r": bool(d_ok)}
    L += ["", "largest y4 with a root: " + "; ".join(f"{'Jordan' if k[0] == 0.0 else 'Einstein'} xi {k[1]}: {v}" for k, v in top.items()), "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in G.items())]
    print("\n".join(L))
    open("analysis/v06/ingredients_r2_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, gates=G, o2=B, top={f"{k[0]}_{k[1]}": v for k, v in top.items()}), open("analysis/v06/ingredients_r2.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
