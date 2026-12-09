"""Gates A2 and K of iteration 0.2 (analysis/v02/PLAN.md; tolerances and statistics are frozen there).

    python analysis/v02/robustness.py [--draws N] [--workers W]

A2: draws of (M_t, M_h, alpha_s) -> delta0** and mu* at m_rho = 1e6 GeV, regression slopes against C-0014.
K : fixed points on the default and the extended grid at the centre and four corners; change of n_s and r.
Writes robustness_output.txt and robustness.json next to this file. A failed gate is a result, exit code 0."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "gate"))
warnings.filterwarnings("ignore")
import fastrun as fr  # noqa: E402
import closure as cl  # noqa: E402
import inflation_xi as inf  # noqa: E402

CENTRAL = (172.60, 125.13, 0.1180, 80.3625)
SIGMA = (0.27, 0.11, 0.0009)
SEED = 20261210
N_DRAWS = 2000
MRHO_A2 = 1e6
C14 = (0.028, -0.015, -11.0)          # C-0014 slopes: per GeV (M_t), per GeV (M_h), per unit (alpha_s)
SLOPE_TOL = 0.15
DN_TOL, DR_TOL = 0.002, 0.005
PIVOT_FLAG = 200.0                     # in MBAR
FA = 7e10
COMBOS = [(p, xi, FA) for p in ("II", "I") for xi in (0.05, 0.1, 0.3, 1.0)]


def make_draws(n=N_DRAWS, seed=SEED):
    rng = np.random.default_rng(seed)
    return np.array(CENTRAL[:3]) + np.array(SIGMA) * rng.standard_normal((n, 3))


def a2_draw(row):
    """One draw -> dict(delta, log10_mustar, sm_stable, no_root)."""
    mt, mh, als = (float(x) for x in row)
    fast = fr.Fast((mt, mh, als, CENTRAL[3]))
    out = dict(mt=mt, mh=mh, alpha_s=als, sm_stable=bool(fast.sm.min() >= 0))
    try:
        delta = float(fr.v2(fast, [MRHO_A2])[0])
    except ValueError:
        out.update(delta=float("nan"), log10_mustar=float("nan"), no_root=True)
        return out
    _, mustar = fr.valley_min(fast, [MRHO_A2], [delta])
    out.update(delta=delta, log10_mustar=float(math.log10(mustar[0])), no_root=False)
    return out


def _map(fn, items, workers):
    if workers <= 1:
        return [fn(x) for x in items]
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(fn, items, chunksize=max(1, len(items) // (workers * 8))))   # order preserved


def regress(draws, y):
    A = np.column_stack([np.ones(len(draws)), draws[:, 0] - CENTRAL[0], draws[:, 1] - CENTRAL[1], draws[:, 2] - CENTRAL[2]])
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    return [float(c) for c in coef]


def run_a2(n_draws=N_DRAWS, workers=1):
    draws = make_draws(n_draws)
    res = _map(a2_draw, [r for r in draws], workers)
    ok = [r for r in res if not r["no_root"]]
    d = np.array([r["delta"] for r in ok])
    lm = np.array([r["log10_mustar"] for r in ok])
    X = np.array([[r["mt"], r["mh"], r["alpha_s"]] for r in ok])
    pd, pl = np.percentile(d, [16, 50, 84]), np.percentile(lm, [16, 50, 84])
    cd, cl_ = regress(X, d), regress(X, lm)
    rel = [(cd[i + 1] - C14[i]) / C14[i] for i in range(3)]
    passes = [abs(x) <= SLOPE_TOL for x in rel]
    return dict(n_draws=n_draws, n_with_root=len(ok), n_no_root=n_draws - len(ok),
                sm_stable_fraction=float(np.mean([r["sm_stable"] for r in res])),
                delta_p16_50_84=[float(x) for x in pd], log10_mustar_p16_50_84=[float(x) for x in pl],
                log10_mustar_width=float(pl[2] - pl[0]),
                delta_regression=dict(intercept=cd[0], slopes=cd[1:], c0014=list(C14), relative_difference=rel, pass_each=passes),
                log10_mustar_regression=dict(intercept=cl_[0], slopes=cl_[1:]),
                gate_pass=bool(all(passes)), first_draws=res[:20])


# ------------------------------------------------------------------ K
def k_points():
    mt, mh, als, mw = CENTRAL
    pts = [("centre", CENTRAL)]
    for sm in (1, -1):
        for sa in (1, -1):
            pts.append((f"Mt{'+' if sm > 0 else '-'}0.54,as{'+' if sa > 0 else '-'}0.0009", (mt + sm * 0.54, mh, als + sa * 0.0009, mw)))
    return pts


def _pivot(point, mus, m_rho, delta, xi, presc):
    fast = fr.Fast(point, mus=mus)
    d = fr.v2(fast, [m_rho])
    lH, de, lsr, on = fr.valley(fast.profiles([m_rho], d), [m_rho], d, fast.mus)
    q = inf.model(xi, cl._lamfun(lH, de, lsr, on, 0, fast.mus), presc)[55]
    mu = q["phi"] if presc == "I" else q["mu"]
    return float(mu / fr.MBAR), bool(mu > fast.mus[-1])


def _status(exc):
    if isinstance(exc, ValueError):
        return f"no root ({exc})"
    if isinstance(exc, TypeError):
        return f"N=55 not reached ({exc})"
    return f"error {type(exc).__name__} ({exc})"


def _entry(point, mus, combo, r):
    """r: result dict of fixed_points for this combo."""
    presc, xi, _ = combo
    if not r["converged"]:
        return dict(status=f"not converged after {len(r['path'])} steps", m_rho=r["m_rho"])
    last = r["path"][-1]
    try:
        piv, clipped = _pivot(point, mus, r["m_rho"], last[1], xi, presc)
    except Exception as e:  # noqa: BLE001
        return dict(status=_status(e), m_rho=r["m_rho"], n_s=last[3], r=last[4])
    return dict(status="ok", m_rho=r["m_rho"], delta=last[1], lam_sigma=last[2], n_s=last[3], r=last[4], pivot_mbar=piv, clipped=clipped)


def k_job(args):
    label, point, grid = args
    mus = None if grid == "default" else fr.extended_grid(300 * fr.MBAR)
    out = {}
    try:
        results = cl.fixed_points(COMBOS, inputs=point, mus=mus)
        for c, r in zip(COMBOS, results):
            out[c] = _entry(point, mus, c, r)
    except Exception:  # noqa: BLE001  one combo at a time
        for c in COMBOS:
            try:
                r = cl.fixed_points([c], inputs=point, mus=mus)[0]
                out[c] = _entry(point, mus, c, r)
            except Exception as e:  # noqa: BLE001
                out[c] = dict(status=_status(e))
    return label, grid, out


def k_row(label, combo, a, b):
    presc, xi, _ = combo
    row = dict(point=label, prescription=presc, xi=xi, default=a, extended=b)
    if a["status"] == "ok" and b["status"] == "ok":
        dn, dr = b["n_s"] - a["n_s"], b["r"] - a["r"]
        row.update(dn=dn, dr=dr, passed=bool(abs(dn) <= DN_TOL and abs(dr) <= DR_TOL),
                   pivot_over_200=bool(b["pivot_mbar"] > PIVOT_FLAG), text="PASS" if abs(dn) <= DN_TOL and abs(dr) <= DR_TOL else "FAIL")
    else:
        row.update(passed=False, pivot_over_200=False, text="default: " + a["status"] + " | extended: " + b["status"])
    return row


def run_k(workers=1, points=None, combos=None):
    pts = k_points() if points is None else points
    jobs = [(l, p, g) for l, p in pts for g in ("default", "extended")]
    res = {(l, g): o for l, g, o in _map(k_job, jobs, min(workers, len(jobs)))}
    return [k_row(l, c, res[(l, "default")][c], res[(l, "extended")][c]) for l, _ in pts for c in COMBOS]


def k_verdicts(rows):
    out = {}
    for presc in ("II", "I"):
        rs = [r for r in rows if r["prescription"] == presc]
        centre = [r for r in rs if r["point"] == "centre"]
        if not all(r["passed"] for r in centre):
            out[presc] = "artefact"
        elif all(r["passed"] for r in rs):
            out[presc] = "robust"
        else:
            out[presc] = "robust only at the centre"
    return out


def _f(x, fmt):
    return format(x, fmt) if x is not None else "-"


def k_table(rows):
    lines = [f"{'point':22s} {'p':2s} {'xi':>4s} {'m_rho def':>10s} {'m_rho ext':>10s} {'n_s def':>8s} {'n_s ext':>8s} {'r def':>8s} {'r ext':>8s} "
             f"{'piv/MBAR d':>10s} {'piv/MBAR e':>10s} {'clip d/e':>8s} verdict"]
    for r in rows:
        a, b = r["default"], r["extended"]
        g = lambda e, k, f: _f(e.get(k), f)  # noqa: E731
        clip = f"{int(a.get('clipped', False))}/{int(b.get('clipped', False))}" if "clipped" in a or "clipped" in b else "-"
        txt = r["text"] + (f" (dn {r['dn']:+.4f}, dr {r['dr']:+.4f})" if "dn" in r else "") + (" PIVOT>200" if r["pivot_over_200"] else "")
        lines.append(f"{r['point']:22s} {r['prescription']:2s} {r['xi']:4.2f} {g(a,'m_rho','.3e'):>10s} {g(b,'m_rho','.3e'):>10s} "
                     f"{g(a,'n_s','.4f'):>8s} {g(b,'n_s','.4f'):>8s} {g(a,'r','.4f'):>8s} {g(b,'r','.4f'):>8s} "
                     f"{g(a,'pivot_mbar','.2f'):>10s} {g(b,'pivot_mbar','.2f'):>10s} {clip:>8s} {txt}")
    return "\n".join(lines)


def a2_text(a):
    dr, lr = a["delta_regression"], a["log10_mustar_regression"]
    L = [f"Gate A2: {a['n_draws']} draws, seed {SEED}, m_rho = {MRHO_A2:.0e} GeV",
         f"draws with no root: {a['n_no_root']}; fraction with SM stable (min lambda >= 0): {a['sm_stable_fraction']:.4f}",
         "delta0** 16/50/84 %: " + " ".join(f"{x:.5f}" for x in a["delta_p16_50_84"]),
         "log10 mu* 16/50/84 %: " + " ".join(f"{x:.4f}" for x in a["log10_mustar_p16_50_84"]) + f"; width (84-16) {a['log10_mustar_width']:.4f}",
         f"regression of delta0**: intercept {dr['intercept']:.5f}"]
    for n, u, s, c, rel, p in zip(("M_t", "M_h", "alpha_s"), ("/GeV", "/GeV", ""), dr["slopes"], dr["c0014"], dr["relative_difference"], dr["pass_each"]):
        L.append(f"  slope {n:8s} {s:+.5f}{u:5s} vs C-0014 {c:+.3f}: relative difference {rel:+.2%}  {'PASS' if p else 'FAIL'}")
    L.append(f"A2 overall: {'PASS' if a['gate_pass'] else 'FAIL'}")
    L.append(f"regression of log10 mu* (no gate): intercept {lr['intercept']:.4f}, slopes M_t {lr['slopes'][0]:+.4f}/GeV, "
             f"M_h {lr['slopes'][1]:+.4f}/GeV, alpha_s {lr['slopes'][2]:+.2f}")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--draws", type=int, default=N_DRAWS)
    ap.add_argument("--workers", type=int, default=min(os.cpu_count() or 1, 8))
    args = ap.parse_args(argv)
    plan_sha = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
    lines = []

    def emit(s=""):
        print(s, flush=True)
        lines.append(s)

    emit(f"PLAN.md sha256 {plan_sha}")
    emit(f"central inputs {CENTRAL}, sigma {SIGMA}, kernel {fr.KERNEL}")
    emit()
    a2 = run_a2(args.draws, args.workers)
    emit(a2_text(a2))
    emit()
    emit(f"Gate K: f_A = {FA:.0e} GeV; tolerances |dn| <= {DN_TOL}, |dr| <= {DR_TOL}; extended grid to 300 MBAR")
    rows = run_k(args.workers)
    emit(k_table(rows))
    ver = k_verdicts(rows)
    emit()
    for p in ("II", "I"):
        emit(f"K verdict, prescription {p}: {ver[p]}")
    (HERE / "robustness_output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    js = dict(plan_sha256=plan_sha, seed=SEED, central=CENTRAL, sigma=SIGMA, k_points=[(l, p) for l, p in k_points()],
              A2=a2, K=rows, verdicts=dict(A2="PASS" if a2["gate_pass"] else "FAIL", K=ver))
    with open(HERE / "robustness.json", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(js, fh, indent=1, default=float)
    return 0


if __name__ == "__main__":
    sys.exit(main())
