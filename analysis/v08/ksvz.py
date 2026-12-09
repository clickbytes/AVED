"""I-0008 (PLAN.md, frozen): the KSVZ quark in the running of the gauge couplings, as a wrapper around the engine. Run once; --smoke checks the wrapper without a quark at one point."""
import hashlib
import json
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np

PLAN_SHA = "013eaeb375acec775629896b16df4c7778cdd6fa65e41906a0cd65eac02c7697"
sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
K = 1 / (16 * math.pi ** 2)
CENTRAL = (172.60, 125.13, 0.1180)
ORIG = fr.Fast
MQ, HYPER = None, False
POINTS = [(0.0, 0.1), (0.0, 1.0), (1.0, 1.0)]
EST = {1e6: 0.00118, 1e8: 0.00039, 1e10: 0.00011}
SIG = {1e6: 4.28, 1e8: 1.42, 1e10: 0.39}


def beta_q(x):
    b = list(fr.sm.beta(x))
    b[2] += K * (2.0 / 3.0) * x[2] ** 2
    if HYPER:
        b[0] += K * (4.0 / 15.0) * x[0] ** 2
    return b


def advance(x, ta, tb, n):
    """n RK4 steps from ta to tb; the quark's terms are on when the interval lies above its mass."""
    if tb == ta:
        return x
    f = beta_q if (MQ is not None and 0.5 * (ta + tb) > 2 * math.log(MQ)) else fr.sm.beta
    h = (tb - ta) / n
    for _ in range(n):
        k1 = f(x)
        k2 = f([a + h / 2 * b for a, b in zip(x, k1)])
        k3 = f([a + h / 2 * b for a, b in zip(x, k2)])
        k4 = f([a + h * b for a, b in zip(x, k3)])
        x = [a + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4) for a, b1, b2, b3, b4 in zip(x, k1, k2, k3, k4)]
    return x


def leg(x, ta, tb, n):
    """From ta to tb, split at the quark mass if it lies inside."""
    tq = 2 * math.log(MQ) if MQ is not None else None
    if tq is not None and ta < tq < tb:
        return advance(advance(x, ta, tq, 4), tq, tb, 4)
    return advance(x, ta, tb, n)


class FastQ(ORIG):
    def __init__(self, inputs, sub=1, mus=None):
        super().__init__(inputs, sub, mus)
        tg = self.tg
        n0 = max(4, int(math.ceil((tg[0] - self.t0) / (tg[1] - tg[0])))) * sub
        x = leg([float(v) for v in self.x0[:, 0]], self.t0, float(tg[0]), n0)
        out = [x]
        for j in range(len(tg) - 1):
            x = leg(x, float(tg[j]), float(tg[j + 1]), sub)
            out.append(x)
        self.sm_states = np.array(out)
        self.sm = self.sm_states[:, 4]

    def profiles(self, mrho, delta):
        mrho, delta = np.broadcast_arrays(np.atleast_1d(np.asarray(mrho, float)), np.atleast_1d(np.asarray(delta, float)))
        tg = self.tg
        out = np.repeat(self.sm_states[:, :, None], len(mrho), axis=2)
        for c in range(len(mrho)):
            tj = 2 * math.log(mrho[c])
            k = int(np.searchsorted(tg, tj))
            x = leg([float(v) for v in self.sm_states[k - 1]], float(tg[k - 1]), tj, 4 * self.sub)
            x[4] += float(delta[c])
            t = tj
            for j in range(k, len(tg)):
                x = leg(x, t, float(tg[j]), self.sub)
                t = float(tg[j])
                out[j, :, c] = x
        return out


def run(a):
    global MQ, HYPER
    kind, alpha, xi, mq, hyper, inputs = a
    MQ, HYPER = mq, hyper
    fr.Fast = ORIG if kind == "engine" else FastQ
    o = dict(kind=kind, alpha=alpha, xi=xi, m_Q=mq, hyper=hyper, inputs=list(inputs))
    try:
        _, _, q = al.point((alpha, xi), inputs=inputs)
        if q is None:
            return dict(o, err="no inflation")
        fast = fr.Fast(tuple(inputs) + (80.3625,), mus=fr.extended_grid(300 * fr.MBAR))
        d = float(fr.v2(fast, [q["m_rho"]])[0])
        _, mu = fr.valley_min(fast, [q["m_rho"]], [d])
        i = int(np.argmin(np.abs(np.log(fast.mus / 1e15))))
        return dict(o, n_s=q["n_s"], r=q["r"], m_rho=q["m_rho"], jump=d, mustar=float(mu[0]), lam_sm_1e15=float(fast.sm[i]))
    except Exception as e:                                     # noqa: BLE001
        return dict(o, err=type(e).__name__ + ": " + str(e)[:90])


if __name__ == "__main__":
    if "--smoke" in sys.argv:
        print(run(("engine", 1.0, 1.0, None, False, CENTRAL)))
        print(run(("wrapper", 1.0, 1.0, None, False, CENTRAL)))
        sys.exit(0)
    assert hashlib.sha256(open("analysis/v08/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
    T = [("engine", a, x, None, False, CENTRAL) for a, x in POINTS] + [("wrapper", a, x, None, False, CENTRAL) for a, x in POINTS]
    T += [("wrapper", a, x, mq, hy, CENTRAL) for a, x in POINTS for mq in EST for hy in (False, True)]
    T += [("engine", a, x, None, False, (172.60, 125.13, 0.1180 + s * 0.0009)) for a, x in POINTS for s in (1, -1)]
    with ProcessPoolExecutor(max_workers=12) as ex:
        R = list(ex.map(run, T))
    get = lambda kind, a, x, mq=None, hy=False, als=0.1180: [o for o in R if o["kind"] == kind and o["alpha"] == a and o["xi"] == x and o["m_Q"] == mq and o["hyper"] == hy and abs(o["inputs"][2] - als) < 1e-9][0]  # noqa: E731
    nm = lambda a: "Jordan  " if a == 0.0 else "Einstein"  # noqa: E731
    L, G = [], {}
    k0 = True
    L.append("K0  the wrapper without a quark against the engine")
    for a, x in POINTS:
        e, w = get("engine", a, x), get("wrapper", a, x)
        ok = "err" not in e and "err" not in w and abs(w["jump"] - e["jump"]) < 1e-6 and abs(w["mustar"] / e["mustar"] - 1) < 1e-3 and abs(w["n_s"] - e["n_s"]) < 1e-5 and abs(w["r"] / e["r"] - 1) < 1e-4
        k0 &= bool(ok)
        L.append(f"    {nm(a)} xi {x}: jump {e.get('jump', float('nan')):.7f} / {w.get('jump', float('nan')):.7f}, n_s {e.get('n_s', float('nan')):.6f} / {w.get('n_s', float('nan')):.6f}, r {e.get('r', float('nan')):.6f} / {w.get('r', float('nan')):.6f}" + (f"  {w.get('err', '')}{e.get('err', '')}"))
    G["K0"] = bool(k0)
    f0 = ORIG(CENTRAL + (80.3625,))
    x0 = [float(v) for v in f0.x0[:, 0]]
    b = fr.sm.beta(x0)
    c3, c1 = b[2] / (K * x0[2] ** 2), b[0] / (K * x0[0] ** 2)
    G["K1"] = bool(-7.6 <= c3 <= -6.9 and 4.0 <= c1 <= 4.4)
    L += [f"    K0 -> {'PASS' if k0 else 'FAIL'}", f"K1  engine's coefficients at the top mass: strong {c3:+.3f} (one loop -7), hypercharge {c1:+.3f} (one loop 4.1) -> {'PASS' if G['K1'] else 'FAIL'}"]
    base = get("wrapper", 1.0, 1.0)
    k2, rows = True, []
    for mq, est in EST.items():
        o = get("wrapper", 1.0, 1.0, mq)
        if "err" in o or "err" in base:
            k2 = False; rows.append(f"{mq:.0e}: not computed"); continue
        dl = o["lam_sm_1e15"] - base["lam_sm_1e15"]
        k2 &= bool(est / 1.5 <= dl <= est * 1.5)
        rows.append(f"{mq:.0e}: {dl:+.5f} (estimate {est:+.5f})")
    G["K2"] = bool(k2)
    L.append("K2  change of the Standard Model's Higgs quartic at 1e15 GeV from the strong term: " + "; ".join(rows) + f" -> {'PASS' if k2 else 'FAIL'}")
    L.append("")
    L.append("    scale     xi   m_Q     hypercharge | jump      mu*        m_rho      n_s      r        | dn_s      dr/r    | dr in units of one standard error of alpha_s")
    k3, k4, UNIT = True, True, {}
    for a, x in POINTS:
        z, up, dn = get("wrapper", a, x), get("engine", a, x, als=0.1189), get("engine", a, x, als=0.1171)
        unit = 0.5 * (up["r"] - dn["r"]) if "err" not in up and "err" not in dn else float("nan")
        UNIT[(a, x)] = unit
        L.append(f"    {nm(a)}  {x:.1f}  none                | {z['jump']:.5f}   {z['mustar']:.2e}   {z['m_rho']:.3e}  {z['n_s']:.4f}   {z['r']:.5f}  |")
        for s, o in ((+1, up), (-1, dn)):
            L.append(f"    {nm(a)}  {x:.1f}  alpha_s {s:+d} sigma    | " + (f"{o['jump']:.5f}   {o['mustar']:.2e}   {o['m_rho']:.3e}  {o['n_s']:.4f}   {o['r']:.5f}  | {o['n_s'] - z['n_s']:+.4f}   {o['r'] / z['r'] - 1:+.2%}" if "err" not in o else o["err"]))
        for mq in EST:
            for hy in (False, True):
                o = get("wrapper", a, x, mq, hy)
                if "err" in o:
                    L.append(f"    {nm(a)}  {x:.1f}  {mq:.0e}   {'yes' if hy else 'no '}         | {o['err']}")
                    if a == 1.0:
                        k3 = False
                    if a == 0.0 and x == 0.1 and not hy:
                        k4 = False
                    continue
                dn_, dr_ = o["n_s"] - z["n_s"], o["r"] / z["r"] - 1
                o.update(dn=dn_, dr=dr_, in_sigma=(o["r"] - z["r"]) / unit)
                if a == 1.0:
                    k3 &= bool(abs(dn_) <= 0.0005 and abs(dr_) <= 0.03)
                if a == 0.0 and x == 0.1 and not hy:
                    k4 &= bool(SIG[mq] / 2 <= o["in_sigma"] <= SIG[mq] * 2)
                L.append(f"    {nm(a)}  {x:.1f}  {mq:.0e}   {'yes' if hy else 'no '}         | {o['jump']:.5f}   {o['mustar']:.2e}   {o['m_rho']:.3e}  {o['n_s']:.4f}   {o['r']:.5f}  | {dn_:+.4f}   {dr_:+.2%}  | {o['in_sigma']:+.2f}")
    G["K3"], G["K4"] = bool(k3), bool(k4)
    L += ["", f"    K3 (Einstein scale unchanged) -> {'PASS' if k3 else 'FAIL'};  K4 (Jordan, xi 0.1: within a factor 2 of 4.28, 1.42, 0.39 standard errors) -> {'PASS' if k4 else 'FAIL'}",
          "", "gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in G.items())]
    open("analysis/v08/ksvz_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    json.dump(dict(plan_sha256=PLAN_SHA, gates=G, runs=R, coefficients=dict(strong=c3, hypercharge=c1), unit_r_per_sigma={f"{a},{x}": v for (a, x), v in UNIT.items()}),
              open("analysis/v08/ksvz.json", "w", encoding="utf-8", newline="\n"), indent=1)
    print("\n".join(L))
