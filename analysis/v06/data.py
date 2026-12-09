"""I-0006, package M (PLAN.md, frozen): summary-level likelihoods in (n_s, r) on the grid of package L with the corrected constant."""
import hashlib
import json
import math

from scipy.optimize import brentq
from scipy.stats import norm

PLAN_SHA = "44ce10b75c1f8c90602a477b3acef3b106cd531571b8f1779efd6b0b429f38b0"
assert hashlib.sha256(open("analysis/v06/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
DATA = [("Planck 2018", 0.9649, 0.0042, "arXiv:1807.06211"), ("P-ACT", 0.9709, 0.0038, "arXiv:2503.14452"), ("P-ACT-LB", 0.974, 0.003, "arXiv:2503.14452"),
        ("P-ACT-LB, DESI DR2", 0.9752, 0.0030, "arXiv:2503.14454"), ("CMB-SPA + DESI", 0.9726, 0.0028, "arXiv:2506.20707")]
SR, LIM = 0.009, 0.036
RC = brentq(lambda c: (norm.cdf((LIM - c) / SR) - norm.cdf(-c / SR)) / (1 - norm.cdf(-c / SR)) - 0.95, -0.05, 0.036)


def chi_r(r):
    return ((r - RC) / SR) ** 2 - ((max(RC, 0.0) - RC) / SR) ** 2


def chi(n, r, d):
    return ((n - d[1]) / d[2]) ** 2 + chi_r(r)


if __name__ == "__main__":
    g = json.load(open("analysis/v06/grid.json", encoding="utf-8"))
    P = [o for o in g["new"] if "err" not in o]
    L = [f"BICEP/Keck as a Gaussian of width {SR} truncated at zero with its 95 % point at {LIM}: centre {RC:.4f}", ""]
    st = 1 - 2 / 60
    t_act, t_pl = (0.974 - st) / 0.003, (st - 0.9649) / 0.0042
    m0 = 2 <= t_act <= 3 and abs(t_pl) <= 1
    L += [f"M0  Starobinsky at N = 60, n_s = {st:.4f}: {t_act:.1f} sigma below P-ACT-LB, {t_pl:+.1f} sigma from Planck 2018  -> {'PASS' if m0 else 'FAIL'}", ""]
    R = dict(gate=bool(m0), r_centre=RC, sets=[])
    for d in DATA:
        E = [o for o in P if o["alpha"] == 1.0]
        J = [o for o in P if o["alpha"] == 0.0]
        best = min(P, key=lambda o: chi(o["n_s"], o["r"], d))
        cb = chi(best["n_s"], best["r"], d)
        ce = [chi(o["n_s"], o["r"], d) for o in E]
        cj = [(o["xi"], chi(o["n_s"], o["r"], d), o["n_s"], o["r"]) for o in J]
        win = [x for x, c, _, _ in cj if c - cb <= 4]
        jb = min(cj, key=lambda v: v[1])
        L += [f"{d[0]} (n_s = {d[1]} +- {d[2]}, {d[3]})",
              f"   Einstein end over xi: chi2 {min(ce):.1f} to {max(ce):.1f} (n_s alone: {min(abs(o['n_s'] - d[1]) for o in E) / d[2]:.1f} to {max(abs(o['n_s'] - d[1]) for o in E) / d[2]:.1f} sigma)",
              f"   Jordan end: best at xi = {jb[0]:.3f} (n_s {jb[2]:.4f}, r {jb[3]:.4f}), chi2 {jb[1]:.1f}; within 4 of the grid's best for xi " + (f"{min(win):.3f} to {max(win):.3f}" if win else "nowhere"),
              "   Jordan end by xi: " + "  ".join(f"{x:.3f}: {c:.1f}" for x, c, _, _ in cj),
              f"   best of the grid: alpha {best['alpha']:.1f}, xi {best['xi']:.3f} (n_s {best['n_s']:.4f}, r {best['r']:.4f}), chi2 {cb:.1f}", ""]
        R["sets"].append(dict(name=d[0], n_s=d[1], sigma=d[2], einstein=[min(ce), max(ce)], jordan=[dict(xi=x, chi2=c, n_s=n, r=r) for x, c, n, r in cj],
                              window=[min(win), max(win)] if win else None, best=dict(alpha=best["alpha"], xi=best["xi"], n_s=best["n_s"], r=best["r"], chi2=cb)))
    L.append("limits: Gaussians from published means and errors, no correlation between n_s and r, central inputs, the grid of package L")
    print("\n".join(L))
    open("analysis/v06/data_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, **R), open("analysis/v06/data.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
