"""I-0007, round 2 (PLAN_r2.md, frozen): where the V2 roots end in y4, n_s and r up to there, and a consistent spectrum of the right-handed neutrinos."""
import hashlib
import json
import math
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "39ba2cbe77545898bc1c373aa85ef38b1abf1577cc5e67ffba09fb106fa2cf26"
sys.path.insert(0, "analysis/v07")
import yukawa as yk  # noqa: E402

GRID = [round(0.008 + 0.00025 * i, 5) for i in range(49)]
SKY = [0.0, 0.002, 0.004, 0.006, 0.008, 0.010, 0.012]


def task(a):
    alpha, xi, m, ls0, y4 = a
    return dict(alpha=alpha, xi=xi, y4=y4, cuts=yk.scan(m, ls0, 1, y4))


def sky(a):
    alpha, xi, m, ls0, y4 = a
    q = yk.sky(m, ls0, xi, alpha, y4)
    return dict(alpha=alpha, xi=xi, y4=y4, **({k: q[k] for k in ("n_s", "r", "jump")} if q else {}))


def m1(y4, m, fa, x):
    return (2 * math.pi ** 2 * y4 * m ** 2 * fa ** 2 / (1 + 2 * x ** 2)) ** 0.25


def spectrum(y4, m, fa):
    need = 5e8 * abs(yk.g(9))
    ok9 = m1(y4, m, fa, 9) * abs(yk.g(9)) >= need
    xs = np.linspace(9.0, 1.0005, 160000)
    good = [x for x in xs if m1(y4, m, fa, x) * abs(yk.g(x)) >= need]
    x = float(good[0]) if good else None
    return dict(vanilla=bool(ok9), x=x, M1=m1(y4, m, fa, x) if x else None, M1_at_9=m1(y4, m, fa, 9))


if __name__ == "__main__":
    assert hashlib.sha256(open("analysis/v07/PLAN_r2.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
    R1 = json.load(open("analysis/v07/yukawa.json", encoding="utf-8"))
    fp = {(o["alpha"], o["xi"], o["fa"]): o for o in R1["fixed_points"]}
    P = [(a, x, fp[(a, x, 7e10)]["m_rho"], fp[(a, x, 7e10)]["ls0"]) for a, x in yk.POINTS]
    with ProcessPoolExecutor(max_workers=12) as ex:
        S = list(ex.map(task, [p + (y,) for p in P for y in GRID], chunksize=4))
    nm = lambda a: "Jordan  " if a == 0.0 else "Einstein"  # noqa: E731
    old = [o for o in R1["scans"] if o["kind"] == "main" and o["loops"] == 1]
    L, GATE, END, PERT = [], {}, {}, {}
    L.append("1   the end of the roots (one loop; y4 in steps of 0.00025)")
    L.append("    scale     xi   cut-off  y4_end   jump     mu*       lamH max  | next y4: max v at the largest admissible jump | y4_pert (lambda_H below 1)  jump    r1 root at 0.012 / here")
    r1ok, r2a = True, True
    for a, x, m, ls0 in P:
        rows = sorted([o for o in S if o["alpha"] == a and o["xi"] == x], key=lambda o: o["y4"])
        allr = sorted([o for o in old if o["alpha"] == a and o["xi"] == x and o["y4"] < 0.008] + rows, key=lambda o: o["y4"])
        for cut in yk.CUTS:
            b = yk.ymax([o for o in rows if o["y4"] >= 0.012], cut)
            nxt = [o for o in rows if b and o["y4"] > b["y4"]]
            okc = bool(b and 0.012 <= b["y4"] < 0.020 and nxt and nxt[0]["cuts"][cut]["root"] is None)
            r1ok &= okc
            pert = [o for o in allr if o["cuts"][cut]["root"] is not None and o["cuts"][cut]["lamH_max"] < 1]
            p = pert[-1] if pert else None
            END[(a, x, cut)], PERT[(a, x, cut)] = b, p
            o12 = [o for o in rows if o["y4"] == 0.012][0]["cuts"][cut]["root"]
            r12 = [o for o in old if o["alpha"] == a and o["xi"] == x and o["y4"] == 0.012][0]["cuts"][cut]["root"]
            r2a &= bool(o12 is not None and r12 is not None and abs(o12 - r12) < 1e-5)
            c, n = (b["cuts"][cut] if b else None), (nxt[0]["cuts"][cut] if nxt else None)
            L.append(f"    {nm(a)}  {x:.1f}  {cut:>3}      " + (f"{b['y4']:.5f}  {c['root']:.4f}   {c['mustar']:.2e}  {c['lamH_max']:7.3f}" if b else "none") +
                     "   | " + (f"y4 {nxt[0]['y4']:.5f}: {n['vmax']:+.5f} at {n['vmax_at']:.3f} of {n['largest_admissible']:.3f}" if n and n.get("vmax") is not None else "-") +
                     "   | " + (f"{p['y4']:.5f}  {p['cuts'][cut]['root']:.4f}" if p else "none") + f"   {r12:.5f} / {o12:.5f}")
    GATE["R1"] = bool(r1ok)
    L += [f"    R1 -> {'PASS' if r1ok else 'FAIL'}", ""]

    with ProcessPoolExecutor(max_workers=12) as ex:
        K = list(ex.map(sky, [p + (y,) for p in P for y in SKY + sorted({END[(p[0], p[1], "300")]["y4"], PERT[(p[0], p[1], "300")]["y4"]} - set(SKY))]))
    L.append("2   n_s and r against y4 (numerical model, resident mass kept, 300 reduced Planck masses)")
    r3, r2b, FALL = True, True, {}
    kept = {(o["xi"], o["y4"]): o["fall_kept"] for o in R1["resolved"]}
    for a, x, m, ls0 in P:
        rows = sorted([o for o in K if o["alpha"] == a and o["xi"] == x and "r" in o], key=lambda o: o["y4"])
        z = rows[0]
        L.append(f"    {nm(a)}  xi {x:.1f}: " + "; ".join(f"y4 {o['y4']:.5f}: {o['n_s']:.4f} {o['r']:.4f} ({o['r'] / z['r'] - 1:+.1%})" for o in rows))
        for o in rows:
            o["dr"], o["dn"] = o["r"] / z["r"] - 1, o["n_s"] - z["n_s"]
        if a == 0.0:
            r3 &= all(q["r"] < p["r"] for p, q in zip(rows[:-1], rows[1:]))
            r2b &= abs([o for o in rows if o["y4"] == 0.004][0]["dr"] - kept[(x, 0.004)]) < 1e-3
        else:
            r3 &= all(abs(o["dn"]) <= 0.0005 and abs(o["dr"]) <= 0.03 for o in rows if o["y4"] <= 0.006)
        FALL[(a, x)] = {o["y4"]: o for o in rows}
    GATE["R2"], GATE["R3"] = bool(r2a and r2b), bool(r3)
    L += [f"    R2 (round 1 reproduced) -> {'PASS' if GATE['R2'] else 'FAIL'};  R3 (r falls on at the Jordan scale; Einstein scale unchanged to 0.006) -> {'PASS' if r3 else 'FAIL'}", ""]

    same = {}
    for a, x in ((0.0, 0.1), (1.0, 1.0)):
        ym = {k: yk.ymax([o for o in R1["scans"] if o["kind"] == k and o["alpha"] == a and o["xi"] == x and o["loops"] == 1], "300")["y4"] for k in ("main", "fa3.0e+10", "fa1.2e+11")}
        same[(a, x)] = len(set(ym.values())) == 1
    L.append("3   a consistent spectrum M_2 = M_3 = sqrt(x) M_1; enough if M_1 |g(x)| >= 5e8 GeV |g(9)|  (round-1 y4_max equal at the three f_A: " + ", ".join(f"{nm(a).strip()} {x}: {v}" for (a, x), v in same.items()) + ")")
    L.append("    scale     xi   f_A       y4        M_1 at x = 9  vanilla enough  | largest x that is enough   M_2/M_1   M_1 there")
    SP = []
    for a, x, fa in [(a, x, 7e10) for a, x in yk.POINTS] + [(a, x, f) for a, x in ((0.0, 0.1), (1.0, 1.0)) for f in (3e10, 1.2e11)]:
        m = fp[(a, x, fa)]["m_rho"]
        for label, src in (("end", END), ("pert", PERT)):
            y = src[(a, x, "300")]["y4"]
            s = spectrum(y, m, fa)
            SP.append(dict(alpha=a, xi=x, fa=fa, which=label, y4=y, **s))
            L.append(f"    {nm(a)}  {x:.1f}  {fa:.1e}  {y:.5f} ({label:4})  {s['M1_at_9']:.2e}   {str(s['vanilla']):5}          | " + (f"{s['x']:.3f}   {math.sqrt(s['x']):.3f}   {s['M1']:.2e}" if s["x"] else "none above 1.0005"))
    L += ["", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in GATE.items())]
    open("analysis/v07/yukawa_r2_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, gates=GATE, scans=S, sky=K, spectrum=SP, same_ymax_across_fa={f"{a},{x}": v for (a, x), v in same.items()},
                   end={f"{a},{x},{c}": (v["y4"] if v else None) for (a, x, c), v in END.items()}, pert={f"{a},{x},{c}": (v["y4"] if v else None) for (a, x, c), v in PERT.items()}),
              open("analysis/v07/yukawa_r2.json", "w", encoding="utf-8", newline="\n"), indent=1)
    print("\n".join(L))
