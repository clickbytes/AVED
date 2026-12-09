"""I-0012 (analysis/v12/PLAN.md, frozen): sections 3.1 and 3.2 of the H-001 prompt in AVED's own model.

Part A: the prompt's inputs and choices with AVED's engine and inflation code, gated. Part B: AVED's choices, one at a time, as readings."""
import hashlib
import json
import math
import sys
import warnings

import numpy as np

PLAN_SHA = "7e156f92b7785544397a23e98d17da74898187eaeee098f7b05edbaf51280b3e"
assert hashlib.sha256(open("analysis/v12/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
for p in ("analysis", "analysis/gate", "analysis/v03"):
    sys.path.insert(0, p)
warnings.filterwarnings("ignore")
import closure as cl  # noqa: E402
import efolds as ef  # noqa: E402
import fastrun as fr  # noqa: E402
import inflation_xi as inf  # noqa: E402

IN_OUT = (172.60, 125.20, 0.1180, 80.3692)
IN_AVED = (172.60, 125.13, 0.1180, 80.3625)
XI = (0.03, 0.05, 0.07, 0.10, 0.15)
P31 = {1e5: (0.05904, 8.0e15), 1e6: (0.07029, 2.1e15), 1e7: (0.08146, 6.2e14)}
P32 = {0.03: ((0.9694, 0.0350), (0.9643, 0.0210), (0.9643, 0.0211)), 0.05: ((0.9727, 0.0299), (0.9649, 0.0142), (0.9648, 0.0142)),
       0.07: ((0.9748, 0.0285), (0.9651, 0.0111), (0.9651, 0.0112)), 0.10: ((0.9769, 0.0281), (0.9653, 0.0088), (0.9653, 0.0088)),
       0.15: ((0.9790, 0.0288), (0.9655, 0.0070), (0.9654, 0.0070))}
COLS = ("jordan_running", "jordan_const", "einstein_running")
BETA = (0.177, 0.179)
C0 = (0.0204, 0.0222)
L = []


def say(s=""):
    print(s, flush=True)
    L.append(s)


def setup(inputs, m=1e6):
    fast = fr.Fast(inputs)
    d0 = float(fr.v2(fast, [m])[0])
    lH, de, lsr, on = fr.valley(fast.profiles([m], d0), [m], d0, fast.mus)
    lt = np.where(on[:, 0], lH[:, 0] - de[:, 0], np.nan)
    return fast, d0, cl._lamfun(lH, de, lsr, on, 0, fast.mus), lH[:, 0], de[:, 0], lt


def at56(xi, lf, presc):
    o = inf.model(xi, lf, presc)
    a, b = o[55], o[60]
    w = (56.5 - 55) / 5
    return {k: a[k] + w * (b[k] - a[k]) for k in ("n_s", "r", "phi", "mu")}


def table(lf, mus, lH, de, lt):
    lnmu = np.log(mus)
    with np.errstate(all="ignore"):
        beta = np.gradient(np.log(np.where(lt > 0, lt, np.nan)), lnmu)
    rows = []
    for xi in XI:
        jr, jc, er = at56(xi, lf, "I"), at56(xi, None, "I"), at56(xi, lf, "II")
        mu = jr["phi"]
        g = lambda arr: float(np.interp(math.log(mu), lnmu, np.nan_to_num(arr)))   # noqa: E731
        rows.append(dict(xi=xi, jordan_running=jr, jordan_const=jc, einstein_running=er, mu_pivot=mu,
                         lam_H=g(lH), delta=g(de), lam_tilde=g(lt), beta_eff=g(beta)))
    return rows


if __name__ == "__main__":
    out = {"plan_sha256": PLAN_SHA, "gates": {}}
    say("Part A: the prompt's inputs " + str(IN_OUT) + ", AVED's engine (fastrun) and inflation code (gate/inflation_xi)")
    fast = fr.Fast(IN_OUT)
    d = fr.v2(fast, list(P31))
    a1 = True
    out["A1"] = {}
    for (m, (dp, mp)), dv in zip(P31.items(), d):
        _, mu = fr.valley_min(fast, [m], [dv])
        ok = abs(dv - dp) <= 0.0005 and abs(math.log10(mu[0] / mp)) <= 1 / 40
        a1 &= ok
        out["A1"][f"{m:.0e}"] = dict(delta0=float(dv), mu_star=float(mu[0]), printed=(dp, mp), passed=bool(ok))
        say(f"  m_rho {m:.0e}: delta0** {dv:.5f} (printed {dp:.5f}), mu* {mu[0]:.2e} (printed {mp:.1e})  {'PASS' if ok else 'FAIL'}")
    out["gates"]["A1"] = bool(a1)
    _, d0, lf, lH, de, lt = setup(IN_OUT)
    rows = table(lf, fast.mus, lH, de, lt)
    a2 = a3 = True
    say("  xi   | Jordan running     | Jordan const       | Einstein running   | pivot mu   lam_H   delta   lam_t    beta_eff  2/L-c0")
    for r_ in rows:
        cells = []
        for c, (pn, pr) in zip(COLS, P32[r_["xi"]]):
            q = r_[c]
            ok = abs(q["n_s"] - pn) <= 0.0005 and abs(q["r"] / pr - 1) <= 0.03
            a2 &= ok
            r_[c]["printed"] = (pn, pr)
            r_[c]["passed"] = bool(ok)
            cells.append(f"{q['n_s']:.4f} {q['r']:.4f}{' ' if ok else '!'}")
        b = r_["beta_eff"]
        okb = BETA[0] * 0.97 <= b <= BETA[1] * 1.03
        a3 &= okb
        r_["beta_passed"] = bool(okb)
        _, mus_ = fr.valley_min(fast, [1e6], [d0])
        Lp = math.log(r_["mu_pivot"] / mus_[0])
        r_["closed_form"] = [2 / Lp - c for c in C0]
        say(f"  {r_['xi']:.2f} | " + " | ".join(cells) + f" | {r_['mu_pivot']:.2e} {r_['lam_H']:.4f} {r_['delta']:.4f} {r_['lam_tilde']:.5f} "
            f"{b:.4f}{' ' if okb else '!'} {r_['closed_form'][0]:.4f}/{r_['closed_form'][1]:.4f}")
    out["gates"]["A2"], out["gates"]["A3"] = bool(a2), bool(a3)
    out["A"] = rows
    say(f"gates: A1 {'PASS' if a1 else 'FAIL'}, A2 {'PASS' if a2 else 'FAIL'}, A3 {'PASS' if a3 else 'FAIL'}")

    say("\nPart B (readings, not gated): differences from Part A, n_s and r of the Jordan and Einstein running columns")
    base = {r_["xi"]: r_ for r_ in rows}
    fastB, d0B, lfB, lHB, deB, ltB = setup(IN_AVED)
    _, muB = fr.valley_min(fastB, [1e6], [d0B])
    say(f"  B1 AVED inputs {IN_AVED}: delta0** {d0B:.5f} (A {d0:.5f}), mu* {muB[0]:.2e}")
    rowsB1 = table(lfB, fastB.mus, lHB, deB, ltB)
    C_OLD = ef.C
    dC = -0.25 * math.log(2) - 0.25 * math.log(1.5) - (math.log(124.5 / 3.909) / 3 - 0.25 * math.log(124.5 / 3.363))
    out["B"] = []
    for rb in rowsB1:
        xi = rb["xi"]
        e = {"xi": xi}
        for c in ("jordan_running", "einstein_running"):
            e[f"B1_{c}"] = (rb[c]["n_s"] - base[xi][c]["n_s"], rb[c]["r"] / base[xi][c]["r"] - 1)
        for c, presc in (("jordan_running", "I"), ("einstein_running", "II")):
            q2 = ef.model_smash(xi, lfB, presc, end="plateau")
            ef.C = C_OLD + dC
            q3 = ef.model_smash(xi, lfB, presc, end="plateau")
            ef.C = C_OLD
            e[f"B23_{c}"] = None if q2 is None else (q2["n_s"] - base[xi][c]["n_s"], q2["r"] / base[xi][c]["r"] - 1, q2["N"])
            e[f"B3_{c}"] = None if q3 is None else (q3["n_s"] - base[xi][c]["n_s"], q3["r"] / base[xi][c]["r"] - 1, q3["N"])
        out["B"].append(e)
        f = lambda t: "   none   " if t is None else f"{t[0]:+.4f} {100 * t[1]:+5.1f}%"   # noqa: E731
        say(f"  xi {xi:.2f}: B1 inputs J {f(e['B1_jordan_running'])} E {f(e['B1_einstein_running'])} | "
            f"+plateau end, SMASH N J {f(e['B23_jordan_running'])} E {f(e['B23_einstein_running'])} | "
            f"+corrected constant J {f(e['B3_jordan_running'])} E {f(e['B3_einstein_running'])}")
    json.dump(out, open("analysis/v12/reproduce.json", "w"), indent=1, default=float)
    open("analysis/v12/reproduce_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
