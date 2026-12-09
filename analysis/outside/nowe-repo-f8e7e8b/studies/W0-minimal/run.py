"""W0: the minimal world (PLAN.md, frozen). Usage: python run.py /path/to/dessert"""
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
L = []; OUT = {}
def say(s=""): print(s, flush=True); L.append(s)
def prof(Mt, mh=125.20, a=0.1180):
    X0 = matching.start(Mt, mh, a, 80.3692); x0 = np.repeat(np.atleast_2d(X0[0]), len(MUS), axis=0)
    return extended.run(x0, Mt, MUS, steps=2000)["x"][:, 4]
def mtan(mh=125.20, a=0.1180):
    return brentq(lambda Mt: float(prof(Mt, mh, a)[MUS > 1e10].min()), 169.0, 173.0, xtol=1e-5)
say("1. FOUNDATION top mass")
M0 = mtan(); say(f"   M_t^tan = {M0:.3f} GeV (D3: 170.937)")
da = (mtan(a=0.1189) - mtan(a=0.1171)) / 2; dh = (mtan(mh=125.31) - mtan(mh=125.09)) / 2
say(f"   shift for alpha_s +-0.0009: {da:+.3f} GeV; for m_h +-0.11: {dh:+.3f} GeV; parametric total {math.hypot(da, dh):.3f} GeV")
OUT["M_tan"] = M0; OUT["d_alpha"] = da; OUT["d_mh"] = dh
gate1 = abs(M0 - 170.937) < 0.1
say("\n2. Tension with top determinations (prediction error 0.48 GeV from SEED E1)")
th = 0.48; dets = [("MC/direct PDG 2026 + 0.5 scheme", 172.60, math.hypot(0.27, 0.5)), ("pole PDG", 172.4, 0.7), ("NNPDF 2026 (abstract)", 172.80, 0.26)]
OUT["tension"] = {}
for name, v, s in dets:
    z = (v - M0) / math.hypot(s, th); OUT["tension"][name] = z
    say(f"   {name:32s} {v:.2f} +- {s:.2f}: {z:+.2f} sigma")
z = (162.5 - 161.44) / math.hypot(1.8, 0.29); OUT["tension"]["MS-bar"] = z
say(f"   {'MS-bar (E14 161.44 +- 0.29)':32s} 162.5 +2.1/-1.5: {z:+.2f} sigma")
say("\n3. Higgs inflation (N* = 56.5)")
rows = []; gate3 = None
def model_N(xi, lf, presc, N=56.5):
    o = inf.model(xi, lf, presc)
    a, b = o[55], o[60]
    if a is None or b is None: return None
    w = (N - 55) / 5
    return {k: a[k] + w * (b[k] - a[k]) for k in ("n_s", "r", "lam0")}
for dM in (0.05, 0.1, 0.2, 0.3, 0.5):
    Mt = M0 - dM; l = prof(Mt); k = np.argmin(np.where(MUS > 1e10, l, 9))
    lf = lambda mu, l=l: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), np.log(MUS), l)
    for presc, name in (("I", "Jordan mu=phi"), ("II", "Einstein mu=phi/Omega")):
        g = lambda lx: math.log(model_N(10 ** lx, lf, presc)["lam0"])
        xs = np.linspace(0, 5, 51); gv = [g(x) for x in xs]; root = None
        for a_, b_, ga, gb in zip(xs[:-1], xs[1:], gv[:-1], gv[1:]):
            if ga * gb < 0: root = brentq(g, a_, b_, xtol=1e-4); break
        if root is None: say(f"   dM {dM}: {name}: no xi"); continue
        q = model_N(10 ** root, lf, presc)
        say(f"   M_t {Mt:.3f} (-{dM}) {name:22s}: lambda_min {l[k]:.1e}; xi_H {10**root:7.1f}; n_s {q['n_s']:.4f}; r {q['r']:.4f}")
        rows.append({"dM": dM, "scale": name, "xi": 10 ** root, **q})
        if dM == 0.5 and presc == "II": gate3 = abs(q["n_s"] - (1 - 2 / 56.5)) < 0.003
OUT["inflation"] = rows
say("\n4. Neutrinos with m1 = 0 (normal ordering)")
d21, d31, s12, s13 = 7.4e-5, 2.51e-3, 0.304, 0.0222
m2, m3 = math.sqrt(d21), math.sqrt(d31); S = m2 + m3
c13 = 1 - s13
mbb = [abs(s12 * c13 * m2 + s13 * m3 * complex(math.cos(p), math.sin(p))) for p in np.linspace(0, 2 * math.pi, 721)]
say(f"   sum m_nu = {S:.4f} eV (SEED E15: 0.059); m_bb = {min(mbb)*1e3:.2f} to {max(mbb)*1e3:.2f} meV")
OUT["sum_mnu"] = S; OUT["mbb_meV"] = [min(mbb) * 1e3, max(mbb) * 1e3]
say(f"\ngates: M_tan {'PASS' if gate1 else 'FAIL'}; plateau limit {'PASS' if gate3 else 'FAIL'}")
(HERE / "output.txt").write_text("\n".join(L) + "\n"); (HERE / "results.json").write_text(json.dumps(OUT, indent=1, default=float))
