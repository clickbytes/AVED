"""S0: reproduce the branch results with gates (PLAN.md, frozen). Usage: python run.py /path/to/dessert"""
import hashlib, json, math, sys, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
DESSERT = sys.argv[1] if len(sys.argv) > 1 else "../dessert"
sys.path.insert(0, DESSERT + "/src")
from dessert import extended, matching          # noqa: E402
from valley import flow, inflation as inf       # noqa: E402

plan_hash = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
assert plan_hash in (HERE / "study.toml").read_text(), "PLAN.md changed after freezing"
lines, gates, out = [], [], {}
def say(s): print(s, flush=True); lines.append(s)
def gate(name, ok, value):
    gates.append({"name": name, "passed": bool(ok), "value": value}); say(f"  {'PASS' if ok else 'FAIL'}  {name}: {value}")
    return ok
def finish():
    (HERE / "output.txt").write_text("\n".join(lines) + "\n")
    (HERE / "results.json").write_text(json.dumps({"study": "S0b", "plan_sha256": plan_hash, "gates": gates,
        "all_gates_passed": all(g["passed"] for g in gates), "numbers": out}, indent=1, default=float))

say("S0b gates")
ok = True
for N in (50, 55, 60):
    q = inf.model(1e-5)[N]
    e1 = abs((1 - q["n_s"]) / (3 / (N + 1)) - 1); e2 = abs(q["r"] / (16 / (N + 1)) - 1)
    ok &= gate(f"1 phi^4 limit N={N}", e1 < 0.01 and e2 < 0.01, f"1-n_s rel {e1:.4f}, r rel {e2:.4f}")
from scipy.optimize import brentq as _bq
xe = 2 / math.sqrt(3); Nf = lambda x: 0.75 * (x - math.log1p(x)) - 0.75 * (xe - math.log1p(xe))
for N in (50, 55, 60):
    q = inf.model(1e4)[N]
    x = _bq(lambda x: Nf(x) - N, xe, 1e4)
    ra = 64 / (3 * x * x); na = 1 - 8 / x ** 2 + 8 * (1 - x) / (3 * x * x)
    e1 = abs(q["r"] / ra - 1); e2 = abs(q["n_s"] - na)
    ok &= gate(f"2 plateau limit (exact) N={N}", e1 < 0.02 and e2 < 3e-4, f"r {q['r']:.5f} vs {ra:.5f} (rel {e1:.4f}); n_s {q['n_s']:.5f} vs {na:.5f}")
r10 = inf.model(10)[55]["r"]; rs = [inf.model(6e-3)[N]["r"] for N in (50, 55, 60)]
ok &= gate("3 SMASH r range", abs(r10 / 0.0038 - 1) < 0.15 and min(rs) <= 0.07 <= max(rs), f"r(xi=10)={r10:.4f}; r(xi=6e-3)={min(rs):.4f}..{max(rs):.4f}")
F = flow.Flow(extended, matching)
hm = F.higgs_min(1e6, 0.01048)
ok &= gate("4 tangency jump", abs(hm) < 2e-4, f"min lambda_H = {hm:+.2e}")
d1 = F.delta_V2(1e6)
F2 = flow.Flow(extended, matching, steps=4000, npts=721); d2 = F2.delta_V2(1e6)
q1 = inf.model(1.0, F.f_inflaton(1e6, d1), "I")[55]; q2 = inf.model(1.0, F.f_inflaton(1e6, d1), "I", npts=40000)[55]
ok &= gate("5 convergence", abs(d2 / d1 - 1) < 0.005 and abs(q2["n_s"] - q1["n_s"]) < 1e-4 and abs(q2["r"] / q1["r"] - 1) < 0.01,
           f"delta0** {d1:.5f} vs {d2:.5f}; n_s {q1['n_s']:.5f} vs {q2['n_s']:.5f}; r {q1['r']:.5f} vs {q2['r']:.5f}")
if not ok:
    say("a gate failed: stop"); finish(); sys.exit(1)

say("\nOutputs")
p = F.profile(1e6, 0.01048); v = F.MUS[p["on"] & (p["lH"] - p["delta"] < 0)]
say(f"V1: valley quartic negative from {v.min():.2e} to {v.max():.2e} GeV"); out["V1_negative"] = [v.min(), v.max()]
D2 = {}
for m in (1e5, 1e6, 1e7):
    D2[m] = F.delta_V2(m); vm, mu = F.valley_min(m, D2[m])
    say(f"V2: m_rho {m:.0e}: delta0** {D2[m]:.5f}, critical at {mu:.2e} GeV"); out[f"V2_{m:.0e}"] = {"delta0": D2[m], "mu_crit": mu}
LAM = {}
for m, d in D2.items():
    fl = F.f_inflaton(m, d)
    for presc in ("II", "I"):
        for xi in (0.02, 0.05, 0.1, 0.3, 1, 3, 10, 100, 1000, 1e4):
            q = inf.model(xi, fl, presc)[55]
            LAM[(presc, xi, m)] = q["lam0"]
            say(f"  infl m_rho {m:.0e} {presc:2s} xi {xi:7g}: n_s {q['n_s']:.4f} r {q['r']:.4f} lam_sigma0 {q['lam0']:.2e}")
            out[f"infl_{m:.0e}_{presc}_{xi:g}"] = q
say("Fixed point m_rho = sqrt(2 lam_sigma(m_rho)) f_A:")
LM = np.log10(list(D2)); DD = list(D2.values())
for presc in ("II", "I"):
    for xi in (0.05, 0.1, 0.3, 1):
        lam = [LAM[(presc, xi, m)] for m in D2]
        for fA in (3e10, 5.7e10, 1.2e11):
            m = 1e6
            for _ in range(60):
                ls = 10 ** np.interp(min(max(math.log10(m), 5), 7), LM, np.log10(lam)); m = math.sqrt(2 * ls) * fA
            d = float(np.interp(min(max(math.log10(m), 5), 7), LM, DD))
            tag = "" if 1e5 <= m <= 1e7 else " (outside the grid)"
            say(f"  {presc:2s} xi {xi:4g} f_A {fA:.1e}: m_rho {m:.2e}{tag}, delta0** {d:.4f}, lam_sigma0 {ls:.2e}, lam_Hsigma -{math.sqrt(d * ls):.1e}")
            out[f"fp_{presc}_{xi:g}_{fA:.1e}"] = {"m_rho": m, "delta0": d, "lam_sigma0": ls}
finish()
