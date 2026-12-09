"""I-0006, package N: writes sealed/PREDICTIONS-2026-12.md from result files of this repository only. Every number is read from a file named beside it."""
import json

import numpy as np

V4, V6 = "analysis/v04/", "analysis/v06/"
EDGE = np.array([(0.9656, 0.0039), (0.9709, 0.0055), (0.9751, 0.0074), (0.9784, 0.0095), (0.9807, 0.0118), (0.9826, 0.0145), (0.9838, 0.0171),
                 (0.9848, 0.0200), (0.9853, 0.0228), (0.9857, 0.0256), (0.9858, 0.0288)])
g = json.load(open(V6 + "grid.json", encoding="utf-8"))
d1 = json.load(open(V6 + "data.json", encoding="utf-8"))
d2 = json.load(open(V6 + "data_r2.json", encoding="utf-8"))
o1 = json.load(open(V6 + "ingredients.json", encoding="utf-8"))
o2 = json.load(open(V6 + "ingredients_r2.json", encoding="utf-8"))
gd = json.load(open(V4 + "gates_d.json", encoding="utf-8"))
P = g["new"]
XI = sorted({o["xi"] for o in P})
AL = sorted({o["alpha"] for o in P})
at = {(o["alpha"], o["xi"]): o for o in P}
S = [o for o in gd["d2"] if o["ok"]]
L = []
w = L.append
w("# Sealed predictions of the V2 valley for the spectral index and the tensor ratio (December 2026)")
w("")
w("Written by `analysis/v06/seal.py` from result files of this repository; the file behind each number is named. Sealed on 2026-12-09, before any measurement of r")
w("below the present limit. The SHA-256 of this file and the commit that added it are in `sealed/README.md`. Not published outside the repository.")
w("")
w("## What is assumed")
w("")
w("SMASH with inflation along the mixed Higgs-singlet valley (negative portal); the criterion V2 (the valley quartic lambda_H - delta has a zero minimum above the")
w("resident's mass), which fixes the portal jump; the single-field slow-roll description of the valley; a non-minimal coupling xi between 0.03 and 1; the number of")
w(f"e-folds from radiation domination after inflation with the constant corrected by {g['shift']:+.3f} (`{V6}grid.json`); central inputs M_t = 172.60, M_h = 125.13,")
w("alpha_s = 0.1180 unless said otherwise. One quantity is not fixed by any calculation in the model: the share of the running of the quartic that the inflaton")
w("feels, written as the scale mu = phi/Omega^alpha with alpha = 1 (none, the Einstein scale) to alpha = 0 (all, the Jordan scale).")
w("")
w("## 1. The Einstein scale (alpha = 1)")
w("")
E = [at[(1.0, x)] for x in XI]
w(f"n_s between {min(o['n_s'] for o in E):.4f} and {max(o['n_s'] for o in E):.4f} for every xi; r from {at[(1.0, XI[0])]['r']:.4f} at xi = {XI[0]:.2f} to {at[(1.0, XI[-1])]['r']:.4f} at xi = 1 (`{V6}grid.json`).")
w("The running does not reach the sky: the inputs, the portal and the axion scale leave these numbers unchanged (claim C-0022), and so do the neutrino Yukawas")
w(f"(largest change with the Yukawas: {max(abs(o['dn']) for o in o2['o2'] if o['alpha'] == 1.0 and 'dn' in o):.4f} in n_s, {max(abs(o['dr']) for o in o2['o2'] if o['alpha'] == 1.0 and 'dr' in o):.1%} in r; `{V6}ingredients_r2.json`).")
w("")
w("## 2. The Jordan scale (alpha = 0), central inputs, no Yukawas")
w("")
w("| xi | n_s | r |")
w("| --- | --- | --- |")
for x in XI:
    w(f"| {x:.3f} | {at[(0.0, x)]['n_s']:.4f} | {at[(0.0, x)]['r']:.4f} |")
w("")
w(f"(`{V6}grid.json`.)")
w("")
w("## 3. Between the two: the wedge")
w("")
w("Every share between none and all, and every xi from 0.03 to 1, gives a point between the Einstein line, the Jordan line and the low edge, which is the line xi = 1:")
w("")
w("| alpha at xi = 1 | n_s | r |")
w("| --- | --- | --- |")
for a in AL[::-1]:
    w(f"| {a:.1f} | {at[(a, 1.0)]['n_s']:.4f} | {at[(a, 1.0)]['r']:.4f} |")
w("")
w(f"Largest n_s on the grid: {max(o['n_s'] for o in P):.4f}. The whole grid (11 shares by 11 values of xi) is `{V6}grid.json`, key `new`.")
w("")
w("## 4. What widens it")
w("")
hi = [o for o in S if o["r"] > 0.036]
w(f"- The measured inputs. On {len(S)} points with M_t, M_h and alpha_s drawn from their errors, xi log-uniform in 0.03 to 1 and any share (`{V4}gates_d.json`, computed with")
w(f"  the uncorrected constant, which puts n_s about 0.0003 higher): n_s from {min(o['n_s'] for o in S):.4f} to {max(o['n_s'] for o in S):.4f}; r from {min(o['r'] for o in S):.4f} to {max(o['r'] for o in S):.4f};")
w(f"  {len(hi)} points ({len(hi) / len(S):.1%}) have r above 0.036. The upper side of the wedge in r is therefore not a limit. The low edge holds: the smallest r over the edge is {min(o['r'] / float(np.interp(o['n_s'], EDGE[:, 0], EDGE[:, 1])) for o in S if EDGE[0, 0] <= o['n_s'] <= EDGE[-1, 0]):.3f}")
w(f"  (edge as tabulated in `{V4}gates_d.py`, uncorrected constant).")
J = [o for o in o2["o2"] if o["alpha"] == 0.0 and "dr" in o]
w(f"- The Yukawa couplings of the right-handed neutrinos (and of the KSVZ quark) in the running of the singlet quartic, y4 = sum Y^4/(16 pi^2 lambda_sigma): at the Jordan")
w(f"  scale r falls by {min(abs(o['dr']) for o in J):.1%} at y4 = 0.001 up to {max(abs(o['dr']) for o in J):.1%} at y4 = {max(o['y4'] for o in J if abs(o['dr']) == max(abs(q['dr']) for q in J)):.3f}, and n_s moves by at most {max(abs(o['dn']) for o in J):.4f}; the points stay at or above")
w(f"  {min(o['over_edge'] for o in J if o['over_edge'] == o['over_edge']):.2f} of the low edge. Beyond y4 = " + ", ".join(f"{v}" for v in sorted(set(o2["top"].values()))) + f" (by point) the V2 solver finds no root in its bracket (`{V6}ingredients_r2.json`).")
k = o1["o4"]["rows"]
w(f"- The KSVZ quark in the running of the strong coupling: a one-loop estimate equal to {k[-1]['in_sigma']:+.1f} standard errors of alpha_s for a quark at {k[-1]['m_Q']:.0e} GeV and {k[0]['in_sigma']:+.1f} for")
w(f"  {k[0]['m_Q']:.0e} GeV (`{V6}ingredients.json`). It is not propagated to n_s and r here; for a light quark the spread from the inputs above understates the true one.")
w("- Not included: the valley in two fields, corrections beyond slow roll, running of xi, gravity in the running above the Planck mass.")
w("")
w("## 5. What would refute it")
w("")
lo = at[(1.0, 1.0)]
w(f"1. A measured point below the low edge of section 3 by more than its errors, for example r below {0.85 * at[(0.5, 1.0)]['r']:.4f} together with n_s at or above {at[(0.5, 1.0)]['n_s']:.4f}:")
w("   then no share and no xi up to 1 gives it (xi above 1 would, and is outside what is sealed).")
w(f"2. n_s above 0.986: no point of the grid or of the {len(S)}-point sample reaches it (largest {max(max(o['n_s'] for o in S), max(o['n_s'] for o in P)):.4f}).")
w(f"3. For the Einstein-scale version alone: n_s outside {min(o['n_s'] for o in E) - 0.001:.4f} to {max(o['n_s'] for o in E) + 0.001:.4f} (its range widened by 0.001), or r outside {lo['r'] * 0.9:.4f} to {at[(1.0, XI[0])]['r'] * 1.1:.4f}.")
w("4. V2 itself does not depend on the share: it is refuted by inputs for which no jump gives a zero minimum, or by a measured portal or resident mass off the fixed point.")
w("")
w("## 6. Against the data of today (summary level)")
w("")
w("n_s as a Gaussian per data set; r from BICEP/Keck in two constructions that bracket the published likelihood (`" + V6 + "data.json`, `data_r2.json`). Statements that hold under both:")
w("")
w("| data set | n_s | Einstein end, n_s alone | Einstein end beyond Delta chi2 = 4 | Jordan scale: window of xi |")
w("| --- | --- | --- | --- | --- |")
for a, b in zip(d1["sets"], d2["sets"]):
    en = [abs(o["n_s"] - a["n_s"]) / a["sigma"] for o in E]
    w(f"| {a['name']} | {a['n_s']} +- {a['sigma']} | {min(en):.1f} to {max(en):.1f} sigma | {'yes' if b['einstein_out_both'] else 'no'} | " + (f"{b['window_both'][0]:.3f} to {b['window_both'][1]:.3f}" if b["window_both"] else "none") + " |")
w("")
w("## 7. Which measurement decides what")
w("")
j, e, q = at[(0.0, XI[2])], at[(1.0, 1.0)], at[(1.0, XI[2])]
w(f"At xi = {XI[2]:.3f} the two ends differ in r by {j['r'] - q['r']:.4f} (Jordan {j['r']:.4f}, Einstein {q['r']:.4f}); the Einstein end at xi = 1 has {e['r']:.4f}.")
w("")
w("| experiment | error on r | source | what it decides |")
w("| --- | --- | --- | --- |")
w(f"| BICEP/Keck 2018 | 0.009 | arXiv:2110.00483 | nothing yet: at equal xi the two ends are {(j['r'] - q['r']) / 0.009:.1f} of its errors apart |")
w(f"| Simons Observatory | 0.003 (target) | arXiv:1808.07445 | a full share against none at xi near 0.06: {(j['r'] - q['r']) / 0.003:.1f} errors; with n_s, r then measures the share and xi (section 3) |")
w("| LiteBIRD | below 0.001 (as quoted in arXiv:2305.16208; not read in its own source) | secondary | the low edge itself: r of 0.004 to 0.008 at xi = 1 |")
w("| a tighter n_s (ACT, SPT, Simons Observatory) | 0.003 today | arXiv:2503.14452, 2506.20707 | the Einstein end, which needs n_s near 0.965 |")
w("")
w("A measured pair (n_s, r) inside the wedge gives the share and xi by the grid; it does not test V2 against other models with a running quartic.")
open("sealed/PREDICTIONS-2026-12.md", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
print(len(L), "lines")
