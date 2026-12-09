"""D3: critical Higgs inflation on the dessert engine (PLAN.md, frozen). Usage: python run.py /path/to/dessert"""
import hashlib, json, math, sys, warnings
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, (sys.argv[1] if len(sys.argv) > 1 else "../dessert") + "/src")
from dessert import extended, matching   # noqa: E402
from valley import inflation as inf      # noqa: E402
plan_hash = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
assert plan_hash in (HERE / "study.toml").read_text()
MBAR = 2.435e18
MUS = np.logspace(math.log10(300), math.log10(30 * MBAR), 481)
lines = []
def say(s=""): print(s, flush=True); lines.append(s)
def lam_profile(Mt):
    X0 = matching.start(Mt, 125.20, 0.1180, 80.3692)
    x0 = np.repeat(np.atleast_2d(X0[0]), len(MUS), axis=0)
    return extended.run(x0, Mt, MUS, steps=2000)["x"][:, 4]
def lmin(Mt):
    l = lam_profile(Mt); return float(l[MUS > 1e10].min())
Mtan = brentq(lmin, 169.5, 172.5, xtol=1e-5)
say(f"tangency top mass (min lambda = 0 above 1e10 GeV): {Mtan:.4f} GeV")
out = {"M_t_tan": Mtan, "rows": []}
gate_val = None
for dM in (0.005, 0.02, 0.05, 0.1, 0.3):
    Mt = Mtan - dM; l = lam_profile(Mt); k = np.argmin(np.where(MUS > 1e10, l, 9))
    lamfun = lambda mu, l=l: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), np.log(MUS), l)
    for presc in ("II", "I"):
        def g(lx):
            q = inf.model(10 ** lx, lamfun, presc)[55]
            return math.log(q["lam0"]) if q else float("nan")
        xs = np.linspace(-1, 5, 61); gv = [g(x) for x in xs]
        root = None
        for a, b, ga, gb in zip(xs[:-1], xs[1:], gv[:-1], gv[1:]):
            if np.isfinite(ga) and np.isfinite(gb) and ga * gb < 0:
                root = brentq(g, a, b, xtol=1e-4); break
        if root is None:
            say(f"  M_t {Mt:.3f} (-{dM}) {presc}: no xi_H in 0.1..1e5 matches A_s"); continue
        q = inf.model(10 ** root, lamfun, presc)[55]
        say(f"  M_t {Mt:.3f} (-{dM}) {presc}: lambda_min {l[k]:.2e} at {MUS[k]:.1e} GeV; xi_H {10**root:.1f}; n_s {q['n_s']:.4f}; r {q['r']:.4f}")
        out["rows"].append({"dM": dM, "presc": presc, "M_t": Mt, "lambda_min": float(l[k]), "xi_H": 10 ** root, "n_s": q["n_s"], "r": q["r"]})
        if dM == 0.3 and presc == "II": gate_val = (q["n_s"], q["r"], 10 ** root)
ok = gate_val is not None and abs(gate_val[0] - 0.965) < 0.003 and abs(gate_val[1] / 0.0035 - 1) < 0.3
say(f"gate (dM = 0.3, II -> standard Higgs inflation): {'PASS' if ok else 'FAIL'} {gate_val}")
out["gate"] = ok
(HERE / "output.txt").write_text("\n".join(lines) + "\n")
(HERE / "results.json").write_text(json.dumps({"plan_sha256": plan_hash, "numbers": out}, indent=1, default=float))
