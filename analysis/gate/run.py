"""Iteration 0.1 (I-0001): gates G1, G1b, G2a, G2b; reproductions R1-R5 of S-0016; F1 the m_rho fixed point.

Plan: analysis/gate/PLAN.md (frozen; its SHA-256 is written into results.json). Engine: related/dessert at 4e3de7d.
    python analysis/gate/run.py
Writes analysis/gate/output.txt and analysis/gate/results.json. Nothing random.
"""
from __future__ import annotations

import hashlib
import json
import math
import subprocess
import sys
import warnings
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "related" / "dessert" / "src"))
sys.path.insert(0, str(HERE))
warnings.filterwarnings("ignore")
from dessert import extended, matching  # noqa: E402
import inflation_xi as inf  # noqa: E402

MBAR = 2.435e18
P16 = 16 * math.pi ** 2
MUS = np.logspace(math.log10(300), math.log10(30 * MBAR), 361)
ROW_A = (172.60, 125.20, 0.1180, 80.3692)
SMASH_IN = (172.38, 125.09, 0.1185, 80.385)
OUT: list[str] = []
RES: dict = {}


def say(s: str = "") -> None:
    print(s, flush=True)
    OUT.append(s)


class Engine:
    """Standard Model + tree-level jump at m_rho (dessert), with one-loop portal and lambda_sigma running above it."""

    def __init__(self, inputs):
        self.inputs = inputs
        x0 = matching.start(*inputs)
        self.x0 = np.repeat(np.atleast_2d(x0[0]), len(MUS), axis=0)
        self.sm = extended.run(self.x0, inputs[0], MUS, steps=2000)["x"][:, 4]
        self._cache: dict = {}

    def profile(self, mrho: float, d0: float):
        key = (round(math.log(mrho), 12), round(d0, 14))
        if key in self._cache:
            return self._cache[key]
        x = extended.run(self.x0, self.inputs[0], MUS, steps=2000, M_J=mrho, dlam=d0)["x"]
        g1, g2, yt, lH = x[:, 0], x[:, 1], x[:, 3], x[:, 4]
        on = MUS > mrho
        lnmu = np.log(MUS)
        gam = (12 * lH + 6 * yt - 4.5 * g2 - 0.9 * g1) / P16
        I = np.concatenate([[0], np.cumsum(0.5 * (gam[1:] + gam[:-1]) * np.diff(lnmu))])
        i0 = int(np.argmax(on))
        I -= I[i0]
        ratio = np.exp(2 * I)                     # (lam_Hs / lam_Hs(m_rho))^2
        dls = 8 * d0 * ratio / P16               # d(lam_s/lam_s0)/dln mu, independent of lam_s0
        lsr = np.concatenate([[0], np.cumsum(0.5 * (dls[1:] + dls[:-1]) * np.diff(lnmu))])
        lsr = lsr - lsr[i0] + 1.0                # lam_s(mu) / lam_s(m_rho)
        delta = d0 * ratio / lsr                 # lam_Hs^2 / lam_s
        out = (lH, delta, lsr, on)
        self._cache[key] = out
        return out

    def valley_min(self, mrho: float, d0: float):
        lH, de, _, on = self.profile(mrho, d0)
        v = np.where(on, lH - de, np.nan)
        k = int(np.nanargmin(v))
        return float(v[k]), float(MUS[k])

    def v2(self, mrho: float, guess: float | None = None) -> float:
        """delta0** with min over mu > m_rho of the valley quartic = 0. A guess only narrows the bracket (speed);
        if the narrow bracket holds no sign change, the full bracket [0.011, 0.25] is used."""
        f = lambda d: self.valley_min(mrho, d)[0]
        if guess is not None:
            lo, hi = guess * 0.93, guess * 1.07
            if f(lo) < 0 < f(hi):
                return brentq(f, lo, hi, xtol=1e-7)
        return brentq(f, 0.011, 0.25, xtol=1e-7)


def lambda_I(sm: np.ndarray) -> float:
    k = int(np.argmax(sm < 0))
    if k == 0:
        return float("nan")
    a, b = math.log(MUS[k - 1]), math.log(MUS[k])
    return math.exp(a + (b - a) * sm[k - 1] / (sm[k - 1] - sm[k]))


def inflation(eng: Engine, mrho: float, d0: float, xi: float, presc: str, A_s: float = 2.1e-9):
    lH, de, lsr, on = eng.profile(mrho, d0)
    f = np.where(on, (1 - de / lH) * lsr, np.nan)
    lamfun = lambda mu: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), np.log(MUS), np.nan_to_num(f, nan=1.0))
    saved = inf.A_S
    inf.A_S = A_s
    try:
        return inf.model(xi, lamfun, presc)
    finally:
        inf.A_S = saved


def fixed_point(args):
    presc, xi, fA = args
    eng = Engine(ROW_A)
    m, d = 1e6, 0.0703
    for it in range(30):
        if not (1e3 < m < 1e10):
            return dict(converged=False, last_m_rho=m, why="m_rho left 1e3..1e10")
        d = eng.v2(m, guess=d)
        q = inflation(eng, m, d, xi, presc)[55]
        if q is None:
            return dict(converged=False, last_m_rho=m, why="N=55 not reached")
        mnew = math.sqrt(2 * q["lam0"]) * fA
        step = math.log(mnew / m)
        m = mnew
        if abs(step) < 1e-3:
            d = eng.v2(m, guess=d)
            q = inflation(eng, m, d, xi, presc)[55]
            q2 = inflation(eng, m, d, xi, presc, A_s=2.207e-9)[55]
            return dict(converged=True, m_rho=m, delta=d, lam_sigma=q["lam0"], lam_Hsigma=-math.sqrt(d * q["lam0"]),
                        n_s=q["n_s"], r=q["r"], steps=it + 1, lam_sigma_As2207=q2["lam0"])
    return dict(converged=False, last_m_rho=m, why="30 steps")


def main() -> None:
    plan_sha = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
    engine_commit = subprocess.run(["git", "-C", str(ROOT / "related" / "dessert"), "rev-parse", "HEAD"],
                                   capture_output=True, text=True).stdout.strip()
    RES.update(plan_sha256=plan_sha, engine_commit=engine_commit, inputs_row_A=ROW_A, inputs_smash=SMASH_IN,
               inflation_xi_sha256=hashlib.sha256((HERE / "inflation_xi.py").read_bytes()).hexdigest())
    say(f"plan sha256 {plan_sha}\nengine {engine_commit}")
    stop = False

    # ---- G1, G1b at SMASH's inputs
    es = Engine(SMASH_IN)
    LI = lambda_I(es.sm)
    dlog = math.log10(LI) - math.log10(6.5e12)
    g1 = abs(dlog) <= 0.5
    say(f"\nG1  Lambda_I(engine, SMASH inputs) = {LI:.3e} GeV; target 6.5e12; dlog10 = {dlog:+.3f}; tol 0.5 -> {'PASS' if g1 else 'FAIL'}")
    d_s = es.v2(1e6, guess=0.07)
    g1b = 1e-3 <= d_s <= 1e-1
    say(f"G1b V2 delta0** (SMASH inputs, m_rho 1e6) = {d_s:.5f}; range [1e-3, 1e-1] -> {'PASS' if g1b else 'FAIL'}")
    RES["G1"] = dict(Lambda_I=LI, dlog10=dlog, pass_=g1)
    RES["G1b"] = dict(delta=d_s, pass_=g1b)
    say(f"    (row A for reference: Lambda_I = {lambda_I(Engine(ROW_A).sm):.3e} GeV)")

    # ---- G2a, G2b exact inflation limits (constant lambda)
    q = inf.model(1e-6)[55]
    ns_a, r_a = 1 - 3 / 56, 16 / 56
    ea = (abs((1 - q["n_s"]) / (1 - ns_a) - 1), abs(q["r"] / r_a - 1))
    g2a = max(ea) <= 0.01
    say(f"\nG2a quartic: n_s {q['n_s']:.5f} vs {ns_a:.5f}, r {q['r']:.4f} vs {r_a:.4f}; rel errs {ea[0]:.4f}, {ea[1]:.4f} -> {'PASS' if g2a else 'FAIL'}")
    xe = 1 + 2 / math.sqrt(3)
    x = brentq(lambda x: 0.75 * ((x - xe) - math.log(x / xe)) - 55, xe + 1e-9, 1e4)
    ns_b, r_b = 1 - 8 / 3 * (x + 1) / (x - 1) ** 2, 64 / (3 * (x - 1) ** 2)
    q = inf.model(1e4)[55]
    eb = (abs((1 - q["n_s"]) / (1 - ns_b) - 1), abs(q["r"] / r_b - 1))
    g2b = max(eb) <= 0.02
    say(f"G2b plateau: n_s {q['n_s']:.5f} vs {ns_b:.5f}, r {q['r']:.5f} vs {r_b:.5f}; rel errs {eb[0]:.4f}, {eb[1]:.4f} -> {'PASS' if g2b else 'FAIL'}")
    RES["G2a"] = dict(rel_err=ea, pass_=g2a)
    RES["G2b"] = dict(rel_err=eb, pass_=g2b)
    if not (g2a and g2b):
        say("G2 failed: F1 and R4 are not run (plan).")

    # ---- R1-R5 at row A
    ea_ = Engine(ROW_A)
    lH, de, _, on = ea_.profile(1e6, 0.01048)
    neg = MUS[on & (lH - de < 0)]
    r1 = bool(len(neg)) and (5.4e10 / 1.5 <= neg.min() <= 5.4e10 * 1.5) and (lH - de)[-1] < 0
    say(f"\nR1 V1: valley negative from {neg.min():.3e} to {neg.max():.3e} GeV (grid end {MUS[-1]:.3e}); -> {'PASS' if r1 else 'MISS'}")
    RES["R1"] = dict(lo=float(neg.min()), hi=float(neg.max()), negative_at_grid_end=bool((lH - de)[-1] < 0), pass_=bool(r1))
    if not r1:
        stop = True
    R2, R3, R5 = {}, {}, {}
    for mrho, tgt, tsc in ((1e5, 0.0590, 8.0e15), (1e6, 0.0703, 2.1e15), (1e7, 0.0815, 6.2e14)):
        d = ea_.v2(mrho, guess=tgt)
        vmin, mstar = ea_.valley_min(mrho, d)
        lHp = ea_.profile(mrho, d)[0]
        below = float(np.min(ea_.sm[MUS <= mrho]))
        ok2 = abs(d / tgt - 1) <= 0.01
        ok3 = tsc / 2 <= mstar <= tsc * 2
        k = int(np.argmin(np.abs(MUS - mstar)))
        say(f"R2 m_rho {mrho:.0e}: delta0** {d:.5f} vs {tgt} ({(d / tgt - 1) * 100:+.2f} %) -> {'PASS' if ok2 else 'MISS'}; "
            f"R3 critical at {mstar:.2e} vs {tsc:.1e} -> {'PASS' if ok3 else 'MISS'}; lambda_H there {lHp[k]:.4f}; "
            f"R5 min lambda below m_rho {below:+.4f} -> {'positive' if below > 0 else 'NEGATIVE'}")
        R2[mrho] = dict(delta=d, target=tgt, pass_=ok2)
        R3[mrho] = dict(mu_star=mstar, target=tsc, lambda_H_star=float(lHp[k]), pass_=ok3)
        R5[mrho] = dict(min_lambda_below=below, positive=below > 0)
        if not ok2:
            stop = True
    RES.update(R2=R2, R3=R3, R5=R5)
    if stop:
        say("\nR1 or R2 missed: stop (plan). F1 and R4 not run.")
    elif g2a and g2b:
        d6 = R2[1e6]["delta"]
        R4 = {}
        for presc, xi, lo, hi in (("II", 0.05, 0.964, 0.965), ("I", 0.05, 0.971, 0.972), ("I", 0.1, 0.976, 0.976)):
            q = inflation(ea_, 1e6, d6, xi, presc)
            ns55, r55 = q[55]["n_s"], q[55]["r"]
            ok = lo - 0.002 <= ns55 <= hi + 0.002
            ns60 = q[60]["n_s"] if q[60] else float("nan")
            r60 = q[60]["r"] if q[60] else float("nan")
            say(f"R4 {presc:2s} xi {xi}: N=55 n_s {ns55:.4f} r {r55:.4f} (target {lo}-{hi}) -> {'PASS' if ok else 'MISS'}; "
                f"N=60 n_s {ns60:.4f} r {r60:.4f}; lam_sigma(m_rho) {q[55]['lam0']:.2e}")
            R4[f"{presc}_{xi}"] = dict(n_s_55=ns55, r_55=r55, n_s_60=ns60, r_60=r60, pass_=ok)
        RES["R4"] = R4

        # ---- F1 fixed point (each combination in its own process; same code, same engine)
        say("\nF1 fixed point m_rho = sqrt(2 lam_sigma(m_rho)) f_A (A_s = 2.1e-9, N = 55)")
        from concurrent.futures import ProcessPoolExecutor
        combos = [(p, xi, fA) for p in ("II", "I") for xi in (0.05, 0.1, 1.0) for fA in (3e10, 7e10, 1.2e11)]
        with ProcessPoolExecutor(max_workers=min(16, len(combos))) as ex:
            res = list(ex.map(fixed_point, combos))
        F1 = {}
        for (presc, xi, fA), r in zip(combos, res):
            F1[f"{presc}_{xi}_{fA:.1e}"] = r
            if r["converged"]:
                say(f"  {presc:2s} xi {xi:<5} f_A {fA:.1e}: m_rho {r['m_rho']:.3e} GeV, delta0** {r['delta']:.4f}, "
                    f"lam_sigma {r['lam_sigma']:.2e}, lam_Hs {r['lam_Hsigma']:.2e}, n_s {r['n_s']:.4f}, r {r['r']:.4f} "
                    f"({r['steps']} steps); A_s 2.207e-9: lam_sigma {r['lam_sigma_As2207']:.2e}")
            else:
                say(f"  {presc:2s} xi {xi:<5} f_A {fA:.1e}: not converged (last m_rho {r['last_m_rho']:.3e}, {r['why']})")
        RES["F1"] = F1

    (HERE / "output.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
    (HERE / "results.json").write_text(json.dumps(RES, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main()
