"""Writes sealed/ADDENDUM-2026-12-b.md from analysis/v14/running.json (I-0014). The sealed files written before are not touched."""
import json

R = json.load(open("analysis/v14/running.json", encoding="utf-8"))
assert all(R["gates"].values()), "the gates of I-0014 did not pass: no addendum"
G = [p for p in R["grid"] if "run" in p and p["c0"] == 0.0204]
ACT = (0.0062, 0.0052)
J = sorted([p for p in G if p["alpha"] == 0.0], key=lambda p: p["xi"])
E = sorted([p for p in G if p["alpha"] == 1.0], key=lambda p: p["xi"])
lo, hi = min(p["run"] for p in G), max(p["run"] for p in G)
dmax = max(abs(j["run"] - e["run"]) for j, e in zip(J, E))
L = []
w = L.append
w("# Second addendum to the sealed predictions of December 2026: the running of the spectral index")
w("")
w("Written on 2026-12-09 by `analysis/v14/addendum.py` from `analysis/v14/running.json` (iteration I-0014, plan `analysis/v14/PLAN.md` frozen before the run, both gates passed). "
  "`PREDICTIONS-2026-12.md` and `ADDENDUM-2026-12.md` are unchanged. This file adds one observable they do not state: alpha_run = d n_s / d ln k at k = 0.05/Mpc.")
w("")
w("## 1. The prediction")
w("")
w(f"Over the whole wedge of the seal (121 points: alpha from 0 to 1, xi from 0.03 to 1, central inputs, the corrected constant in N, c0 = 0.0204): **alpha_run from {lo:+.5f} to {hi:+.5f}**. "
  "With c0 = 0.0222 the range is the same to five decimals.")
w("")
w("| xi | Jordan scale (alpha 0): n_s | alpha_run | Einstein scale (alpha 1): n_s | alpha_run |")
w("| --- | --- | --- | --- | --- |")
for j, e in zip(J, E):
    w(f"| {j['xi']:.3f} | {j['n_s']:.4f} | {j['run']:+.5f} | {e['n_s']:.4f} | {e['run']:+.5f} |")
w("")
w("## 2. What it decides")
w("")
w(f"It does not decide between the two readings: the branches differ by at most {dmax:.5f} at the same xi, so telling them apart by 3 sigma would need an error on alpha_run below {dmax / 3:.5f}. "
  f"It tests the whole chain: against ACT DR6 ({ACT[0]} +- {ACT[1]}, the abstract of arXiv:2503.14454; the data combination, P-ACT-LB, is from its section IV.1 as summarised, not read verbatim) every point sits {(hi - ACT[0]) / ACT[1]:+.2f} to {(lo - ACT[0]) / ACT[1]:+.2f} sigma from the measured value.")
w("")
w("## 3. Falsifier")
w("")
w(f"A measurement of alpha_run that excludes the interval [{lo:+.5f}, {hi:+.5f}] at 3 sigma excludes every point of the wedge, both readings at once. "
  f"With the error of ACT ({ACT[1]}) that needs a central value above {hi + 3 * ACT[1]:+.4f} or below {lo - 3 * ACT[1]:+.4f}.")
open("sealed/ADDENDUM-2026-12-b.md", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
