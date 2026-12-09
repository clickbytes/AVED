"""PERM8: new computations for P5-P8 and the scorecard (PLAN.md, frozen). Usage: python run.py /path/to/dessert"""
import hashlib, json, math, sys, warnings
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src")); sys.path.insert(0, (sys.argv[1] if len(sys.argv) > 1 else "../dessert") + "/src")
from dessert import extended, matching   # noqa
from valley import inflation as inf      # noqa
assert hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest() in (HERE / "study.toml").read_text()
MBAR = 2.435e18; MUS = np.logspace(math.log10(300), math.log10(30 * MBAR), 481)
L = []; OUT = {}; G = {}
def say(s=""): print(s, flush=True); L.append(s)
def prof(Mt, MJ=None, d=0.0):
    X0 = matching.start(Mt, 125.20, 0.1180, 80.3692); x0 = np.repeat(np.atleast_2d(X0[0]), len(MUS), axis=0)
    kw = {} if MJ is None else {"M_J": MJ, "dlam": d}
    return extended.run(x0, Mt, MUS, steps=2000, **kw)["x"][:, 4]
def lmin(l, MJ): return float(l[(MUS > max(1e10, 1.0 if MJ is None else MJ))].min())
def jump_tan(Mt, MJ): return brentq(lambda d: lmin(prof(Mt, MJ, d), MJ), 0.0, 0.05, xtol=1e-7)
def model_N(xi, lf, presc, N=56.5):
    o = inf.model(xi, lf, presc); a, b = o[55], o[60]
    if a is None or b is None: return None
    w = (N - 55) / 5; return {k: a[k] + w * (b[k] - a[k]) for k in ("n_s", "r", "lam0")}
def higgs_inflation(l):
    lf = lambda mu, l=l: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), np.log(MUS), l)
    res = {}
    for presc, name in (("I", "Jordan"), ("II", "Einstein")):
        g = lambda lx: math.log(model_N(10 ** lx, lf, presc)["lam0"])
        xs = np.linspace(0, 5, 51); gv = [g(x) for x in xs]; root = None
        for a_, b_, ga, gb in zip(xs[:-1], xs[1:], gv[:-1], gv[1:]):
            if ga * gb < 0: root = brentq(g, a_, b_, xtol=1e-4); break
        res[name] = None if root is None else {"xi": 10 ** root, **model_N(10 ** root, lf, presc)}
    return res
say("G1: tangency jumps at M_t = 172.60")
d8 = jump_tan(172.60, 1e8); d6 = jump_tan(172.60, 1e6)
G["G1"] = abs(d8 / 0.01130 - 1) < 0.03 and abs(d6 / 0.01048 - 1) < 0.03
say(f"   jump(1e8) = {d8:.5f} (P15 0.01130); jump(1e6) = {d6:.5f} (P15 0.01048): {'PASS' if G['G1'] else 'FAIL'}")
OUT["jump_1e8"] = d8; OUT["jump_1e6"] = d6
for tag, MJ, d in (("P6 triplet 1e8", 1e8, d8), ("P7 SMASH lam_Hs>0 1e6", 1e6, d6)):
    say(f"\n{tag}: Higgs inflation on the full-theory lambda_H, jump {d:.5f} kept, M_t lowered")
    OUT[tag] = []
    for dM in (0.05, 0.1, 0.2, 0.3):
        l = prof(172.60 - dM, MJ, d); k = np.argmin(np.where(MUS > MJ, l, 9)); r = higgs_inflation(l)
        for sc in ("Jordan", "Einstein"):
            q = r[sc]
            if q is None: say(f"   dM {dM} {sc}: no xi"); continue
            say(f"   M_t {172.60-dM:.2f} {sc:8s}: lambda_min {l[k]:.1e} at {MUS[k]:.1e}; xi_H {q['xi']:7.1f}; n_s {q['n_s']:.4f}; r {q['r']:.4f}")
            OUT[tag].append({"dM": dM, "scale": sc, **q})
            if tag.startswith("P6") and dM == 0.3 and sc == "Einstein": G["G2"] = abs(q["n_s"] - (1 - 2 / 56.5)) < 0.003
say(f"G2 plateau limit: {'PASS' if G.get('G2') else 'FAIL'}")
say("\nP8: one-loop gauge unification")
X0 = matching.start(172.60, 125.20, 0.1180, 80.3692)[0]; MT = 172.60
a0 = np.array([4 * math.pi / X0[0], 4 * math.pi / X0[1], 4 * math.pi / X0[2]]); bSM = np.array([41 / 10, -19 / 6, -7.0])
def ainv(mu, th):
    a = a0 - bSM / (2 * math.pi) * math.log(mu / MT)
    for M, db in th:
        if mu > M: a = a - np.array(db) / (2 * math.pi) * math.log(mu / M)
    return a
def delta(th):
    f = lambda lm: ainv(10 ** lm, th)[0] - ainv(10 ** lm, th)[1]
    lm = brentq(f, 3, 19.5); a = ainv(10 ** lm, th); return 10 ** lm, a[2] - a[0]
m0, d0 = delta([]); G["G3"] = abs(m0 / 1.06e13 - 1) < 0.02 and abs(d0 / -5.55 - 1) < 0.01
say(f"   SM: M12 {m0:.3e}, Delta {d0:+.3f} (B3: 1.06e13, -5.55): {'PASS' if G['G3'] else 'FAIL'}")
trip = (1e8, [3 / 5, 2 / 3, 0.0]); ksvz = (1e10, [0.0, 0.0, 2 / 3])
for name, th in (("triplet 1e8", [trip]), ("KSVZ 1e10", [ksvz]), ("KSVZ 1e10 + triplet 1e8", [trip, ksvz])):
    m, d = delta(th); say(f"   {name:26s}: M12 {m:.3e}, Delta {d:+.3f}"); OUT[f"P8 {name}"] = {"M12": m, "Delta": d}
dn = 4 / 7 * (10.75 / 106.75) ** (4 / 3); OUT["P5_dNeff_max"] = dn
say(f"\nP5: one Goldstone decoupling at g*s = 106.75 gives Delta N_eff = {dn:.4f} (upper end; thermalisation not computed)")
(HERE / "output.txt").write_text("\n".join(L) + "\n"); (HERE / "results.json").write_text(json.dumps({"gates": G, "numbers": OUT}, indent=1, default=float))
