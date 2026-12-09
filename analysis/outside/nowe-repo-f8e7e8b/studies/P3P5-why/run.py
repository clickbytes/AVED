import hashlib, json, math, sys, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src")); sys.path.insert(0, (sys.argv[1] if len(sys.argv) > 1 else "../dessert") + "/src")
from dessert import extended, matching   # noqa
from valley import flow, inflation as inf  # noqa
assert hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest() in (HERE / "study.toml").read_text()
L = []; OUT = {"rows": []}
def say(s=""): print(s, flush=True); L.append(s)
F = flow.Flow(extended, matching); MUS = F.MUS
d0 = json.loads((HERE.parent / "S0b-reproduce" / "results.json").read_text())["numbers"]["V2_1e+06"]["delta0"]
p = F.profile(1e6, d0); on = p["on"]
lH, de = p["lH"], p["delta"]; lt = np.where(on, lH - de, np.nan); f = np.where(on, (1 - de / lH) * p["ls_rel"], np.nan)
lnmu = np.log(MUS)
beta_lt = np.gradient(np.log(np.where(on & (lt > 0), lt, np.nan)), lnmu)
lf_run = lambda mu: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), lnmu, np.nan_to_num(f, nan=1.0))
def at(arr, mu): return float(np.interp(math.log(mu), lnmu, arr))
def NN(xi, lf, presc, N=56.5):
    o = inf.model(xi, lf, presc); a, b = o[55], o[60]; w = (N - 55) / 5
    return {k: a[k] + w * (b[k] - a[k]) for k in ("n_s", "r", "lam0", "phi", "mu")}
say(f"V2 at m_rho = 1e6 GeV, delta0** = {d0:.5f}; N* = 56.5")
say(" xi    | Jordan running: n_s   r      | Jordan const: n_s   r     | Einstein running: n_s  r    | pivot mu*      lam_H   delta   lam_t    cancel  beta_eff  ampl")
for xi in (0.03, 0.05, 0.07, 0.1, 0.15):
    jr = NN(xi, lf_run, "I"); jc = NN(xi, None, "I"); er = NN(xi, lf_run, "II")
    mu = jr["mu"] if False else jr["phi"]          # Jordan scale: mu = phi
    a_lH, a_d, a_lt = at(np.nan_to_num(lH), mu), at(np.nan_to_num(de), mu), at(np.nan_to_num(lt), mu)
    b = at(np.nan_to_num(beta_lt), mu)
    say(f" {xi:4.2f}  |   {jr['n_s']:.4f}  {jr['r']:.4f}     |  {jc['n_s']:.4f}  {jc['r']:.4f}   |   {er['n_s']:.4f}  {er['r']:.4f}    | {mu:.2e}  {a_lH:.4f}  {a_d:.4f}  {a_lt:.5f}  {1-a_lt/a_lH:.3f}   {b:+.3f}   {a_lH/a_lt:5.1f}")
    OUT["rows"].append({"xi": xi, "jordan_running": jr, "jordan_const": jc, "einstein_running": er, "mu_pivot": mu, "lam_H": a_lH, "delta": a_d, "lam_tilde": a_lt, "beta_eff": b})
g = [r for r in OUT["rows"] if r["xi"] == 0.1][0]["jordan_const"]
gate = 0.964 <= g["n_s"] <= 0.968 and 0.008 <= g["r"] <= 0.011
say(f"gate (const, xi = 0.1): {'PASS' if gate else 'FAIL'} n_s {g['n_s']:.4f} r {g['r']:.4f}")
k = np.nanargmin(lt); say(f"valley critical point: mu = {MUS[k]:.2e} GeV, lam_t = {lt[k]:.1e}")
(HERE / "output.txt").write_text("\n".join(L) + "\n"); (HERE / "results.json").write_text(json.dumps(OUT, indent=1, default=float))
