"""I-0014 (analysis/v14/PLAN.md, frozen): the running of the spectral index, alpha_run = d n_s/d ln k, across the wedge."""
import hashlib
import json
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

PLAN_SHA = "20bf8e5a35767399f784b2589bf50e09478a3bad818309cab69d5c47e6333eed"
assert hashlib.sha256(open("analysis/v14/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
for p in ("analysis", "analysis/gate", "analysis/v03", "analysis/explore"):
    sys.path.insert(0, p)
warnings.filterwarnings("ignore")
import alpha_scan as asn  # noqa: E402
import efolds as ef  # noqa: E402
import forward as fw  # noqa: E402
import inflation_xi as inf  # noqa: E402

DC = -0.25 * math.log(2) - 0.25 * math.log(1.5) - (math.log(124.5 / 3.909) / 3 - 0.25 * math.log(124.5 / 3.363))
C_OLD = fw.C_N
fw.C_N = C_OLD + DC
ef.C = C_OLD + DC
asn.ef.C = C_OLD + DC
M = fw.M
INPUTS = (172.60, 125.13, 0.1180)
ACT = (0.0062, 0.0052)


def pieces(xi, alpha, xs, c0, tilt=True):
    k = 1 + 6 * xi
    lnmu = lambda x: 0.5 * math.log(x / xi) + math.log(M) - 0.5 * alpha * math.log1p(x)      # noqa: E731
    Lf = lambda x: lnmu(x) - xs                                                              # noqa: E731
    w = lambda x: 1 - alpha * x / (1 + x)                                                    # noqa: E731
    s = (lambda x: (2 / Lf(x) - c0) * w(x)) if tilt else (lambda x: 0.0)                     # noqa: E731
    g = lambda x: 4 / (1 + x) + s(x)                                                         # noqa: E731
    eps = lambda x: xi * g(x) ** 2 * (1 + x) ** 2 / (2 * x * (1 + k * x))                    # noqa: E731
    dNdx = lambda x: (1 + k * x) / (2 * xi * (1 + x) ** 2 * g(x))                            # noqa: E731

    def n_s(x, h=1e-6):
        e1, e2 = eps(x * (1 + h)), eps(x * (1 - h))
        dlne_dx = (math.log(e1) - math.log(e2)) / (2 * h * x)
        return 1 - 2 * eps(x) + dlne_dx / dNdx(x)
    return eps, dNdx, n_s


def run_at(xi, alpha, xs, c0, x, tilt=True, h=1e-4):
    _, dNdx, n_s = pieces(xi, alpha, xs, c0, tilt)
    dns_dx = (n_s(x * (1 + h)) - n_s(x * (1 - h))) / (2 * h * x)
    return -dns_dx / dNdx(x), n_s(x)


def gate1(xi):
    eps, dNdx, _ = pieces(xi, 0.0, 0.0, 0.0, tilt=False)
    xe = brentq(lambda x: eps(x) - 1, 1e-6, 1e4)
    x55 = brentq(lambda x: quad(dNdx, xe, x, limit=200)[0] - 55, xe * 1.01, 1e7)
    mine, _ = run_at(xi, 0.0, 0.0, 0.0, x55, tilt=False)
    o = inf.model(xi, None, "I")
    num = -(o[60]["n_s"] - o[50]["n_s"]) / 10
    return dict(xi=xi, method=mine, numerical=num, passed=abs(mine - num) <= 2e-4)


def point(a):
    alpha, xi, c0 = a
    try:
        q = fw.forward(INPUTS, xi, alpha, c0=c0)
        xs = math.log(q["mustar"])
        r_, ns = run_at(xi, alpha, xs, c0, q["x"])
        return dict(alpha=alpha, xi=xi, c0=c0, run=r_, n_s=q["n_s"], n_s_check=ns, r=q["r"], N=q["N"], m_rho=q["m_rho"], mustar=q["mustar"])
    except Exception as e:                                                                   # noqa: BLE001
        return dict(alpha=alpha, xi=xi, c0=c0, err=type(e).__name__ + ": " + str(e)[:80])


def gate2(alpha, xi):
    q = fw.forward(INPUTS, xi, alpha)
    fast = fw.fr.Fast(INPUTS + (80.3625,), mus=fw.G)
    xs, f, top = fw.profile(fast, q["m_rho"])
    lamfun = lambda mu: f(np.minimum(np.log(mu), top))                                       # noqa: E731
    num = asn.model_alpha(xi, lamfun, alpha)["run"]
    mine, _ = run_at(xi, alpha, xs, fw.C0, q["x"])
    return dict(alpha=alpha, xi=xi, method=mine, numerical=num, passed=abs(mine - num) <= max(3e-4, 0.25 * abs(num)))


if __name__ == "__main__":
    L = []
    say = lambda s="": (print(s, flush=True), L.append(s))                                    # noqa: E731
    out = {"plan_sha256": PLAN_SHA, "C_shift": DC}
    g1 = [gate1(x) for x in (0.05, 0.3, 1.0)]
    for g in g1:
        say(f"G1 xi {g['xi']}: method {g['method']:+.6f}, numerical {g['numerical']:+.6f}  {'PASS' if g['passed'] else 'FAIL'}")
    with ProcessPoolExecutor() as ex:
        g2 = list(ex.map(gate2, [a for a, x in [(0.0, 0.05), (0.0, 0.3), (0.0, 1.0), (1.0, 0.05), (1.0, 0.3), (1.0, 1.0)]],
                         [x for a, x in [(0.0, 0.05), (0.0, 0.3), (0.0, 1.0), (1.0, 0.05), (1.0, 0.3), (1.0, 1.0)]]))
    for g in g2:
        say(f"G2 alpha {g['alpha']} xi {g['xi']}: method {g['method']:+.6f}, numerical {g['numerical']:+.6f}  {'PASS' if g['passed'] else 'FAIL'}")
    out["G1"], out["G2"] = g1, g2
    out["gates"] = {"G1": all(g["passed"] for g in g1), "G2": all(g["passed"] for g in g2)}
    say(f"gates: G1 {'PASS' if out['gates']['G1'] else 'FAIL'}, G2 {'PASS' if out['gates']['G2'] else 'FAIL'}")
    if all(out["gates"].values()):
        XI = [float(v) for v in np.geomspace(0.03, 1.0, 11)]
        AL = [round(0.1 * i, 1) for i in range(11)]
        pts = [(a, x, c) for c in (0.0204, 0.0222) for a in AL for x in XI]
        with ProcessPoolExecutor() as ex:
            res = list(ex.map(point, pts))
        out["grid"] = res
        for c in (0.0204, 0.0222):
            for name, sel in (("Jordan (alpha 0)", lambda p: p["alpha"] == 0.0), ("Einstein (alpha 1)", lambda p: p["alpha"] == 1.0),
                              ("wedge", lambda p: True)):
                v = [p["run"] for p in res if "run" in p and p["c0"] == c and sel(p)]
                say(f"c0 {c}: {name:18s} alpha_run {min(v):+.5f} to {max(v):+.5f}  ({len(v)} points); "
                    f"from ACT {(min(v) - ACT[0]) / ACT[1]:+.2f} to {(max(v) - ACT[0]) / ACT[1]:+.2f} sigma")
        bad = [p for p in res if "err" in p]
        say(f"points without a result: {len(bad)}; largest |n_s(check) - n_s(forward)| "
            f"{max(abs(p['n_s_check'] - p['n_s']) for p in res if 'run' in p):.1e}")
        for x in XI:
            j = [p for p in res if "run" in p and p["c0"] == 0.0204 and p["xi"] == x and p["alpha"] in (0.0, 1.0)]
            if len(j) == 2:
                say(f"  xi {x:.3f}: Jordan {j[0]['run']:+.5f} (n_s {j[0]['n_s']:.4f})  Einstein {j[1]['run']:+.5f} (n_s {j[1]['n_s']:.4f})  difference {j[0]['run'] - j[1]['run']:+.5f}")
    json.dump(out, open("analysis/v14/running.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
    open("analysis/v14/running_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
