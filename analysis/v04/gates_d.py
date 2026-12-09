"""Package D of I-0004 (PLAN_gates_d.md, frozen): the exploratory statements under gates. Run once; --smoke uses other seeds, two points per part, writes nothing."""
import hashlib
import json
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "be3f9b29d9ca991b3edb736bd9e507b20c6ad01ac258824f8eda4d3cef1c52b8"
assert hashlib.sha256(open("analysis/v04/PLAN_gates_d.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import efolds as ef  # noqa: E402
import fastrun as fr  # noqa: E402
import shape as sh  # noqa: E402

warnings.filterwarnings("ignore")
C0, CUT = 0.0204, 1.22e19
EDGE = np.array([(0.9656, 0.0039), (0.9709, 0.0055), (0.9751, 0.0074), (0.9784, 0.0095), (0.9807, 0.0118), (0.9826, 0.0145), (0.9838, 0.0171),
                 (0.9848, 0.0200), (0.9853, 0.0228), (0.9857, 0.0256), (0.9858, 0.0288)])


def inputs(rng):
    return float(rng.normal(172.60, 0.54)), float(rng.normal(125.13, 0.11)), float(rng.normal(0.1180, 0.0009))


def xi_of(rng):
    return float(math.exp(rng.uniform(math.log(0.03), math.log(1.0))))


def d1(p):
    """Planck test and the running of the index at one point: Jordan scale, the cut, Einstein scale."""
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
        _, _, e = al.point((1.0, xi), inputs=inp)
        return dict(point=p, ok=True, nJ=j["n_s"], nC=cut["n_s"], nE=ein["n_s"], runJ=j["run"], runE=e["run"], NJ=j["N"], NE=e["N"])
    except fr.V2NoRoot:
        return dict(point=p, ok=False, why="V2 refused")


def d2(p):
    inp, xi, alpha = p
    try:
        _, _, q = al.point((alpha, xi), inputs=inp)
        if q is None:
            return dict(point=p, ok=False, why="no inflation")
        return dict(point=p, ok=True, n_s=q["n_s"], r=q["r"])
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
    s1, s2, s4 = (1, 2, 3) if smoke else (20261215, 20261216, 20261217)
    n1, n2, n4 = (2, 2, 2) if smoke else (40, 300, 40)
    r1, r2, r4 = np.random.default_rng(s1), np.random.default_rng(s2), np.random.default_rng(s4)
    P1 = [(inputs(r1), xi_of(r1)) for _ in range(n1)]
    P2 = [(inputs(r2), xi_of(r2), float(r2.uniform(0, 1))) for _ in range(n2)]
    P4 = [(inputs(r4), float(math.exp(r4.uniform(math.log(5e5), math.log(5e7))))) for _ in range(n4)]
    with ProcessPoolExecutor(max_workers=12) as ex:
        R1, R2, R4 = list(ex.map(d1, P1)), list(ex.map(d2, P2, chunksize=4)), list(ex.map(d4, P4))
    L, G = [], {}
    A = [o for o in R1 if o["ok"]]
    big = [o for o in A if o["nJ"] - o["nE"] > 0.003]
    share = [(o["nC"] - o["nE"]) / (o["nJ"] - o["nE"]) for o in big]
    G["D1"] = bool(len(big) > 0 and max(abs(v) for v in share) < 0.10)
    L.append(f"D1: {len(R1)} points, {len(A)} computed, {len(big)} with a shift above 0.003; surviving share from {min(share):+.3f} to {max(share):+.3f}; shift from {min(o['nJ'] - o['nE'] for o in A):.4f} to {max(o['nJ'] - o['nE'] for o in A):.4f}")
    dr = [abs(o["runJ"] - o["runE"]) for o in A]
    pl = [max(abs(o["runJ"] + 2 / o["NJ"] ** 2), abs(o["runE"] + 2 / o["NE"] ** 2)) for o in A]
    G["D3"] = bool(max(dr) < 0.001 and max(pl) < 0.001)
    L.append(f"D3: running at the Jordan scale {min(o['runJ'] for o in A):+.5f} to {max(o['runJ'] for o in A):+.5f}, at the Einstein scale {min(o['runE'] for o in A):+.5f} to {max(o['runE'] for o in A):+.5f}; largest difference {max(dr):.5f}; largest distance from -2/N^2 {max(pl):.5f}")
    B = [o for o in R2 if o["ok"]]
    ns, r = np.array([o["n_s"] for o in B]), np.array([o["r"] for o in B])
    low = np.interp(ns, EDGE[:, 0], EDGE[:, 1])
    G["D2a"] = bool(not np.any((ns >= 0.9725) & (r < 0.006)))
    G["D2b"] = bool(np.all(r >= 0.85 * low))
    G["D2c"] = bool(ns.max() <= 0.9875)
    G["D2d"] = bool(np.mean(r > 0.036) <= 0.08)
    L.append(f"D2: {len(R2)} points, {len(B)} computed, {len(R2) - len(B)} left out ({sum(o.get('why') == 'V2 refused' for o in R2)} refused by V2); n_s from {ns.min():.4f} to {ns.max():.4f}; r from {r.min():.4f} to {r.max():.4f}")
    L.append(f"    smallest r / low edge: {np.min(r / low):.3f}; points with n_s >= 0.9725: {int(np.sum(ns >= 0.9725))}, their smallest r {(r[ns >= 0.9725].min() if np.any(ns >= 0.9725) else float('nan')):.4f}; share with r > 0.036: {np.mean(r > 0.036):.1%}")
    for o in B:
        if o["r"] > 0.036:
            (mt, mh, als), xi, alpha = o["point"]
            L.append(f"    r > 0.036: n_s {o['n_s']:.4f} r {o['r']:.4f} at M_t {mt:.2f} alpha_s {als:.4f} xi {xi:.3f} alpha {alpha:.2f}")
    C = [o for o in R4 if o["ok"]]
    rat = np.array([v for o in C for _, v in o["ratio"]])
    G["D4"] = bool(len(rat) > 0 and np.all(np.abs(rat - 1) <= 0.03))
    L.append(f"D4: {len(R4)} profiles, {len(C)} computed, {len(rat)} values; tilt over (2/L - {C0}) from {rat.min():.4f} to {rat.max():.4f}; mu* from {min(o['mustar'] for o in C):.2e} to {max(o['mustar'] for o in C):.2e}")
    for L0 in (6.0, 8.0, 10.0, 12.0):
        v = np.array([x for o in C for l, x in o["ratio"] if l == L0])
        if len(v):
            L.append(f"    L = {L0:4.1f}: {len(v)} profiles, ratio {v.min():.4f} to {v.max():.4f}, mean {v.mean():.4f}")
    L += ["", "gates: " + ", ".join(f"{k} {'PASS' if G[k] else 'FAIL'}" for k in ("D1", "D2a", "D2b", "D2c", "D2d", "D3", "D4"))]
    print("\n".join(L))
    if not smoke:
        open("analysis/v04/gates_d_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
        json.dump(dict(plan_sha256=PLAN_SHA, gates=G, d1=R1, d2=R2, d4=R4), open("analysis/v04/gates_d.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
