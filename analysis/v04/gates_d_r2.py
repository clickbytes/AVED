"""Package D, round 2 (PLAN_gates_d_r2.md, frozen). Run once; --smoke uses other seeds and writes nothing."""
import hashlib
import json
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.stats import spearmanr

PLAN_SHA = "c66070f3aaf10b83981c4ef8e5d3e1b2ff47b4f597321390e04a71936520e994"
assert hashlib.sha256(open("analysis/v04/PLAN_gates_d_r2.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
sys.path.insert(0, "analysis/explore")
sys.path.insert(0, "analysis/v04")
import alpha_scan as al  # noqa: E402
import efolds as ef  # noqa: E402
import fastrun as fr  # noqa: E402
import forward as fw  # noqa: E402
import forward_cut as fc  # noqa: E402
import shape as sh  # noqa: E402

warnings.filterwarnings("ignore")
C0, CUT = 0.0204, 1.22e19


def inputs(rng):
    return float(rng.normal(172.60, 0.54)), float(rng.normal(125.13, 0.11)), float(rng.normal(0.1180, 0.0009))


def d1(p):
    inp, xi = p
    try:
        _, _, j = al.point((0.0, xi), inputs=inp)
        if j is None:
            return dict(point=p, ok=False, why="no inflation")
        fast = fr.Fast(tuple(inp) + (80.3625,), mus=fr.extended_grid(300 * fr.MBAR))
        m = j["m_rho"]
        d = float(fr.v2(fast, [m])[0])
        lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
        lf = ef.lamfun_cubic(lH, de, lsr, on, 0, fast.mus)
        cut = al.model_alpha(xi, lambda mu: lf(np.minimum(mu, CUT)), 0.0)
        ein = al.model_alpha(xi, lf, 1.0)
        xs, _, _ = fw.profile(fast, m)
        f = fc.slow_roll_cut(xi, 0.0, xs, CUT)
        return dict(point=p, ok=True, nJ=j["n_s"], nC=cut["n_s"], rC=cut["r"], nE=ein["n_s"], fn=f["n_s"], fr=f["r"], N_below=f["N_below"], N=f["N"])
    except fr.V2NoRoot:
        return dict(point=p, ok=False, why="V2 refused")


def d4(p):
    inp, m = p
    try:
        mustar, out = sh.shape(inp, m)
        return dict(point=p, ok=True, mustar=mustar, ratio=[(L, 2 / L * (a + b) / (2 / L - C0)) for L, (a, b) in zip(sh.LS, out) if L in (6.0, 8.0, 10.0, 12.0) and np.isfinite(a)])
    except fr.V2NoRoot:
        return dict(point=p, ok=False, why="V2 refused")


if __name__ == "__main__":
    smoke = "--smoke" in sys.argv
    r1, r4 = np.random.default_rng(11 if smoke else 20261218), np.random.default_rng(12 if smoke else 20261219)
    P1 = [(inputs(r1), float(math.exp(r1.uniform(math.log(0.03), math.log(1.0))))) for _ in range(2 if smoke else 60)]
    P4 = [(inputs(r4), float(math.exp(r4.uniform(math.log(5e5), math.log(5e7))))) for _ in range(2 if smoke else 80)]
    with ProcessPoolExecutor(max_workers=12) as ex:
        R1, R4 = list(ex.map(d1, P1)), list(ex.map(d4, P4))
    L, G = [], {}
    A = [o for o in R1 if o["ok"]]
    xi = np.array([o["point"][1] for o in A])
    dn = np.array([o["fn"] - o["nC"] for o in A])
    dr = np.array([o["fr"] / o["rC"] - 1 for o in A])
    share = np.array([(o["nC"] - o["nE"]) / (o["nJ"] - o["nE"]) for o in A])
    fshare = np.array([(o["fn"] - o["nE"]) / (o["nJ"] - o["nE"]) for o in A])
    frac = np.array([o["N_below"] / o["N"] for o in A])
    G["D1r-a"] = bool(np.all(np.abs(dn) <= 0.0005) and np.all(np.abs(dr) <= 0.03))
    G["D1r-b"] = bool(np.all(share[xi <= 0.15] < 0.06)) if np.any(xi <= 0.15) else False
    rho = float(spearmanr(xi, share)[0]) if len(A) > 2 else float("nan")
    G["D1r-c"] = bool(rho > 0.5)
    L.append(f"D1r: {len(R1)} points, {len(A)} computed; forward with the cut against numerical with the cut: dn_s {dn.min():+.4f} to {dn.max():+.4f}, dr/r {dr.min():+.1%} to {dr.max():+.1%}")
    L.append(f"     surviving share {share.min():+.3f} to {share.max():+.3f}; for xi <= 0.15 ({int(np.sum(xi <= 0.15))} points) at most {share[xi <= 0.15].max() if np.any(xi <= 0.15) else float('nan'):+.3f}; rank correlation with xi {rho:+.2f}")
    L.append(f"     share from the forward model {fshare.min():+.3f} to {fshare.max():+.3f}; share of the e-folds below the cut {frac.min():.2f} to {frac.max():.2f}; rank correlation of the surviving share with it {float(spearmanr(frac, share)[0]) if len(A) > 2 else float('nan'):+.2f}")
    for lo, hi in ((0.03, 0.15), (0.15, 0.3), (0.3, 0.6), (0.6, 1.0)):
        m = (xi >= lo) & (xi < hi)
        if m.any():
            L.append(f"     xi {lo:.2f} to {hi:.2f}: {int(m.sum()):2d} points, surviving share {share[m].min():+.3f} to {share[m].max():+.3f}, e-folds below the cut {frac[m].min():.2f} to {frac[m].max():.2f}")
    C = [o for o in R4 if o["ok"]]
    lowp = [o for o in C if o["mustar"] < 1e16]
    hip = [o for o in C if o["mustar"] >= 1e16]
    rl = np.array([v for o in lowp for _, v in o["ratio"]])
    rh = np.array([v for o in hip for _, v in o["ratio"]])
    G["D4r-a"] = bool(len(rl) > 0 and np.all(np.abs(rl - 1) <= 0.03))
    L.append(f"D4r: {len(R4)} profiles, {len(C)} computed ({len(R4) - len(C)} refused); mu* below 1e16: {len(lowp)} profiles, {len(rl)} values, ratio {rl.min():.4f} to {rl.max():.4f}")
    L.append(f"     mu* at or above 1e16: {len(hip)} profiles, {len(rh)} values" + (f", ratio {rh.min():.4f} to {rh.max():.4f}" if len(rh) else ""))
    L += ["", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in G.items())]
    print("\n".join(L))
    if not smoke:
        open("analysis/v04/gates_d_r2_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
        json.dump(dict(plan_sha256=PLAN_SHA, gates=G, d1=R1, d4=R4), open("analysis/v04/gates_d_r2.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
