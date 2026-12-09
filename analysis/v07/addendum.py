"""Writes sealed/ADDENDUM-2026-12.md from the result files of I-0007. The sealed file of December 2026 is not touched."""
import json

V7 = "analysis/v07/"
A = json.load(open(V7 + "yukawa.json", encoding="utf-8"))
B = json.load(open(V7 + "yukawa_r2.json", encoding="utf-8"))
PTS = [(0.0, 0.1), (0.0, 1.0), (1.0, 0.1), (1.0, 1.0)]
nm = lambda a: "Jordan" if a == 0.0 else "Einstein"  # noqa: E731
L = []
w = L.append
w("# Addendum to the sealed predictions of December 2026: the neutrino Yukawas")
w("")
w("Written on 2026-12-09 by `analysis/v07/addendum.py` from `analysis/v07/yukawa.json` and `analysis/v07/yukawa_r2.json` (iteration I-0007, plans frozen before the runs).")
w("`PREDICTIONS-2026-12.md` is unchanged and keeps its hash. This file says what was learnt after it about one of its stated gaps, and corrects one of its falsifiers.")
w("")
w("## 1. The range of y4")
w("")
w("The seal says that beyond y4 = 0.004 to 0.007 the V2 solver finds no root in its bracket. That was the bracket. On the whole range of the jump for which the Higgs quartic stays finite up to the cut-off:")
w("")
w("| scale | xi | cut-off (reduced Planck masses) | last y4 with a root | last y4 with the Higgs quartic below 1 |")
w("| --- | --- | --- | --- | --- |")
for a, x in PTS:
    for c in ("1", "30", "300"):
        w(f"| {nm(a)} | {x} | {c} | {B['end'][f'{a},{x},{c}']:.5f} | {B['pert'][f'{a},{x},{c}']:.5f} |")
w("")
sm = {(o["alpha"], o["xi"]): o["y4_smash"] for o in A["masses"] if o["fa"] == 7e10 and o["cut"] == "300"}
w("SMASH's own bound at the same points (the singlet quartic positive up to 30 Planck masses): " + ", ".join(f"{sm[p]:.4f}" for p in PTS) + ". The roots end where the pole of the Higgs quartic comes below the cut-off.")
w("")
w("## 2. n_s and r along y4 (central inputs, resident mass kept, cut-off 300)")
w("")
w("| scale | xi | y4 | n_s | r | r against y4 = 0 |")
w("| --- | --- | --- | --- | --- | --- |")
for a, x in PTS:
    for o in sorted([o for o in B["sky"] if o["alpha"] == a and o["xi"] == x and "r" in o], key=lambda o: o["y4"]):
        w(f"| {nm(a)} | {x} | {o['y4']:.5f} | {o['n_s']:.4f} | {o['r']:.4f} | {o['dr']:+.1%} |")
w("")
J = [o for o in B["sky"] if o["alpha"] == 0.0 and "r" in o]
pert = lambda o: o["y4"] <= B["pert"][f"{o['alpha']},{o['xi']},300"] + 1e-12  # noqa: E731
w("The gate that r goes on falling at the Jordan scale (R3 of `analysis/v07/PLAN_r2.md`) **failed**: r falls to "
  f"{min(o['dr'] for o in J):+.1%} and then rises. The Einstein scale does not move at any y4 (largest change of r {max(abs(o['dr']) for o in B['sky'] if o['alpha'] == 1.0 and 'r' in o):.1%}).")
w("")
w("## 3. The corrected falsifier")
w("")
ns_small = max(o["n_s"] for o in J if o["y4"] <= 0.004)
w(f"Falsifier 2 of the seal reads: n_s above 0.986. It holds as sealed only for y4 up to 0.004 (largest n_s {ns_small:.4f}). With larger Yukawas, at xi = 1 and the Jordan scale, n_s reaches "
  f"{max(o['n_s'] for o in J if pert(o)):.4f} while the Higgs quartic stays below 1, and {max(o['n_s'] for o in J):.4f} at the last root; r reaches {max(o['r'] for o in J if pert(o)):.4f} and {max(o['r'] for o in J):.4f}.")
w(f"Corrected: **n_s above 0.986 refutes V2 only together with y4 at or below 0.004. n_s above {max(o['n_s'] for o in J if pert(o)):.4f} (central inputs, xi up to 1) leaves only roots whose Higgs quartic exceeds 1 below the cut-off,**")
w(f"where this computation is not to be trusted; the largest n_s at any root found is {max(o['n_s'] for o in J):.4f}, on a grid of y4 with step 0.00025 near an end where n_s rises steeply, so it is not offered as a limit.")
w("Falsifiers 1, 3 and 4 are unchanged: the Einstein-scale numbers do not move, and at the Jordan scale the smallest r along y4 is "
  f"{min(o['r'] for o in J if o['xi'] == 0.1):.4f} (xi = 0.1) and {min(o['r'] for o in J if o['xi'] == 1.0):.4f} (xi = 1).")
w("")
w("## 4. The right-handed neutrinos")
w("")
w("With M_2 = M_3 = sqrt(x) M_1 and SMASH's relations (S-0002): the largest M_1 that V2 allows for the hierarchical spectrum (x = 9), at the last y4 with the Higgs quartic below 1, cut-off 300:")
w("")
w("| scale | xi | f_A, GeV | M_1 at x = 9, GeV | vanilla leptogenesis (5e8 GeV) | M_2/M_1 at which the paper's estimate is met |")
w("| --- | --- | --- | --- | --- | --- |")
for o in B["spectrum"]:
    if o["which"] == "pert":
        w(f"| {nm(o['alpha'])} | {o['xi']} | {o['fa']:.1e} | {o['M1_at_9']:.2e} | {'met' if o['vanilla'] else 'not met'} | {o['x'] ** 0.5:.2f} |")
w("")
w("No leptogenesis was computed; the conversion from masses to an asymmetry is the estimate of SMASH's appendix on the CP sources.")
open("sealed/ADDENDUM-2026-12.md", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
print(len(L), "lines")
