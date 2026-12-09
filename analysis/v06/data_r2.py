"""I-0006, package M round 2 (PLAN_m_r2.md, frozen): the r likelihood as a half-Gaussian at zero, and what holds under both constructions."""
import hashlib
import json

PLAN_SHA = "28216c4ccfa4b64354d6c443777a1ab13396efac8d1c220ac4eb4388285de1aa"
assert hashlib.sha256(open("analysis/v06/PLAN_m_r2.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
DATA = [("Planck 2018", 0.9649, 0.0042), ("P-ACT", 0.9709, 0.0038), ("P-ACT-LB", 0.974, 0.003), ("P-ACT-LB, DESI DR2", 0.9752, 0.0030), ("CMB-SPA + DESI", 0.9726, 0.0028)]
SR = 0.036 / 1.959964

if __name__ == "__main__":
    P = [o for o in json.load(open("analysis/v06/grid.json", encoding="utf-8"))["new"] if "err" not in o]
    r1 = {s["name"]: s for s in json.load(open("analysis/v06/data.json", encoding="utf-8"))["sets"]}
    chi = lambda o, d: ((o["n_s"] - d[1]) / d[2]) ** 2 + (o["r"] / SR) ** 2          # noqa: E731
    L, R = [f"BICEP/Keck as a half-Gaussian at zero with its 95 % point at 0.036: width {SR:.5f}", ""], []
    for d in DATA:
        best = min(P, key=lambda o: chi(o, d))
        cb = chi(best, d)
        ce = [chi(o, d) - cb for o in P if o["alpha"] == 1.0]
        cj = [(o["xi"], chi(o, d) - cb, o["n_s"], o["r"]) for o in P if o["alpha"] == 0.0]
        win = [x for x, c, _, _ in cj if c <= 4]
        w1 = r1[d[0]]["window"]
        both = [max(min(win), w1[0]), min(max(win), w1[1])] if win and w1 else None
        both = both if both and both[0] <= both[1] else None
        e1 = min(r1[d[0]]["einstein"]) - r1[d[0]]["best"]["chi2"]
        L += [f"{d[0]} (n_s = {d[1]} +- {d[2]})",
              f"   best of the grid: alpha {best['alpha']:.1f}, xi {best['xi']:.3f} (n_s {best['n_s']:.4f}, r {best['r']:.4f})",
              f"   Einstein end over xi: Delta chi2 {min(ce):.1f} to {max(ce):.1f} (round 1: from {e1:.1f}); beyond 4 under both: {'yes' if min(ce) > 4 and e1 > 4 else 'no'}",
              "   Jordan end by xi, Delta chi2: " + "  ".join(f"{x:.3f}: {c:.1f}" for x, c, _, _ in cj),
              "   Jordan window of xi: this construction " + (f"{min(win):.3f} to {max(win):.3f}" if win else "none") + "; round 1 " + (f"{w1[0]:.3f} to {w1[1]:.3f}" if w1 else "none") + "; under both " + (f"{both[0]:.3f} to {both[1]:.3f}" if both else "none"), ""]
        R.append(dict(name=d[0], best=dict(alpha=best["alpha"], xi=best["xi"], n_s=best["n_s"], r=best["r"]), einstein=[min(ce), max(ce)], einstein_out_both=bool(min(ce) > 4 and e1 > 4),
                      jordan=[dict(xi=x, dchi2=c) for x, c, _, _ in cj], window=[min(win), max(win)] if win else None, window_both=both))
    print("\n".join(L))
    open("analysis/v06/data_r2_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, width=SR, sets=R), open("analysis/v06/data_r2.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
