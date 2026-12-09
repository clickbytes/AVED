"""Package F of I-0004 (PLAN_f.md, frozen): the forward model on a profile whose portal and singlet quartic run at two loops
(analysis/v02/twoloop.py, beta2.py). The resident mass and the singlet quartic at it are taken from the one-loop fixed point of the same
point and kept. Run once; --smoke runs the central inputs at one point and writes nothing."""
import hashlib
import json
import math
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PLAN_SHA = "e1598a976120d2e562250b4efdcc747af0c196b1afeb1e560a5f3e487118b3b4"
sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v02")
sys.path.insert(0, "analysis/v03")
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import fastrun as fr  # noqa: E402
import forward as fw  # noqa: E402
import twoloop as tl  # noqa: E402

warnings.filterwarnings("ignore")
C0 = 0.0204
G = fr.extended_grid(300 * fr.MBAR)


def profile2(fast, m, d, mode, ls0):
    """The loop of twoloop.run, keeping delta and the singlet quartic at every node."""
    st = fast.profiles(m, d)[:, :, 0]
    mus = fast.mus
    on = mus > m
    i0 = int(np.argmax(on))
    f = tl._betas(mode)
    lnmu = np.log(mus)
    lhs, ls = -math.sqrt(d * ls0), ls0
    de, lsa = np.full(len(mus), np.nan), np.full(len(mus), np.nan)
    de[i0], lsa[i0] = d, ls0
    for i in range(i0, len(mus) - 1):
        a, b = st[i], st[i + 1]
        h = (lnmu[i + 1] - lnmu[i]) / tl.SUB
        for k in range(tl.SUB):
            s0, s1, s2 = (a + (b - a) * (k + c) / tl.SUB for c in (0.0, 0.5, 1.0))
            k1 = f(s0[0], s0[1], s0[2], s0[3], s0[4], lhs, ls)
            k2 = f(s1[0], s1[1], s1[2], s1[3], s1[4], lhs + h / 2 * k1[0], ls + h / 2 * k1[1])
            k3 = f(s1[0], s1[1], s1[2], s1[3], s1[4], lhs + h / 2 * k2[0], ls + h / 2 * k2[1])
            k4 = f(s2[0], s2[1], s2[2], s2[3], s2[4], lhs + h * k3[0], ls + h * k3[1])
            lhs += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
            ls += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        de[i + 1], lsa[i + 1] = lhs ** 2 / ls, ls
    crit = 1 - de / st[:, 4]
    return on, crit, lsa / ls0


def both(fast, m, ls0, xi, alpha, mode):
    d, _, _, _, _ = tl.v2(fast, m, mode, ls0)
    on, crit, lsr = profile2(fast, m, d, mode, ls0)
    x = np.log(fast.mus)
    val = np.where(on & np.isfinite(crit), crit * lsr, 1.0)
    cs = CubicSpline(x, val)
    lf = lambda mu: cs(np.clip(np.log(mu), x[0], x[-1]))                    # noqa: E731
    num = al.model_alpha(xi, lf, alpha)
    cr = CubicSpline(x[on], crit[on])
    i = int(np.argmin(cr(x[on])))
    xo = x[on]
    xs = brentq(cr.derivative(), xo[max(i - 2, 0)], xo[min(i + 2, len(xo) - 1)])
    f = fw.slow_roll(xi, alpha, xs)
    tilt = CubicSpline(xo, np.log(np.maximum(crit[on] * lsr[on], 1e-300)))
    rat = [float(tilt(xs + L, 1)) / (2 / L - C0) for L in (8.0, 10.0) if xs + L < xo[-1]]
    return dict(delta=d, mustar=math.exp(xs), num=dict(n_s=num["n_s"], r=num["r"], s=num["s"]), fwd=dict(n_s=f["n_s"], r=f["r"], s=f["s"]), ratio=rat)


def one(p):
    inp, xi, alpha = p
    try:
        _, _, q = al.point((alpha, xi), inputs=inp)
        if q is None:
            return dict(point=p, ok=False, why="no inflation at one loop")
        fast = fr.Fast(tuple(inp) + (80.3625,), mus=G)
        m, ls0 = q["m_rho"], q["m_rho"] ** 2 / (2 * 7e10 ** 2)
        return dict(point=p, ok=True, m_rho=m, one=both(fast, m, ls0, xi, alpha, "1-loop"), two=both(fast, m, ls0, xi, alpha, "2-loop"),
                    engine=dict(n_s=q["n_s"], r=q["r"]))
    except (fr.V2NoRoot, ValueError) as e:
        return dict(point=p, ok=False, why=type(e).__name__ + ": " + str(e)[:80])


if __name__ == "__main__":
    smoke = "--smoke" in sys.argv
    if not smoke:
        assert hashlib.sha256(open("analysis/v04/PLAN_f.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
    rng = np.random.default_rng(20261221)
    P = [((172.60, 125.13, 0.1180), 0.1, 0.0)] if smoke else [
        ((float(rng.normal(172.60, 0.54)), float(rng.normal(125.13, 0.11)), float(rng.normal(0.1180, 0.0009))),
         float(math.exp(rng.uniform(math.log(0.03), math.log(1.0)))), float(rng.uniform(0, 1))) for _ in range(24)]
    with ProcessPoolExecutor(max_workers=12) as ex:
        R = list(ex.map(one, P))
    L = ["M_t     alpha_s  xi     alpha | two-loop profile: numerical n_s / r | forward n_s / r  | dn_s     dr/r   | mu* 2-loop/1-loop  n_s 2-1 (num)  r 2/1 (num)  tilt ratio at L=8,10"]
    ok = [o for o in R if o["ok"]]
    dn, dr = [], []
    for o in R:
        (mt, mh, als), xi, alpha = o["point"]
        if not o["ok"]:
            L.append(f"{mt:.2f}  {als:.4f}  {xi:.3f}  {alpha:.2f} | left out: {o['why']}"); continue
        t, s = o["two"], o["one"]
        dn.append(t["fwd"]["n_s"] - t["num"]["n_s"]); dr.append(t["fwd"]["r"] / t["num"]["r"] - 1)
        L.append(f"{mt:.2f}  {als:.4f}  {xi:.3f}  {alpha:.2f} | {t['num']['n_s']:.4f} / {t['num']['r']:.4f}                    | {t['fwd']['n_s']:.4f} / {t['fwd']['r']:.4f}  | {dn[-1]:+.4f}  {dr[-1]:+.1%}  | {t['mustar'] / s['mustar']:.3f}              {t['num']['n_s'] - s['num']['n_s']:+.4f}        {t['num']['r'] / s['num']['r']:.3f}       " + " ".join(f"{v:.3f}" for v in t["ratio"]))
    dn, dr = np.array(dn), np.array(dr)
    gate = bool(len(dn) > 0 and np.all(np.abs(dn) <= 0.0005) and np.all(np.abs(dr) <= 0.03))
    ms = np.array([o["two"]["mustar"] / o["one"]["mustar"] for o in ok])
    d2 = np.array([o["two"]["delta"] / o["one"]["delta"] for o in ok])
    sn = np.array([o["two"]["num"]["n_s"] - o["one"]["num"]["n_s"] for o in ok])
    sr = np.array([o["two"]["num"]["r"] / o["one"]["num"]["r"] - 1 for o in ok])
    rt = np.array([v for o in ok for v in o["two"]["ratio"]])
    L += ["", f"points {len(R)}, computed {len(ok)}; forward against numerical on the two-loop profile: dn_s {dn.min():+.4f} to {dn.max():+.4f}, dr/r {dr.min():+.1%} to {dr.max():+.1%}",
          f"two loops over one loop: jump {d2.min():.3f} to {d2.max():.3f}; mu* {ms.min():.3f} to {ms.max():.3f}; n_s {sn.min():+.4f} to {sn.max():+.4f}; r {sr.min():+.1%} to {sr.max():+.1%}",
          f"tilt of the two-loop profile over (2/L - {C0}) at L = 8 and 10: {rt.min():.3f} to {rt.max():.3f}", f"gate F1: {'PASS' if gate else 'FAIL'}"]
    print("\n".join(L if smoke else L[-5:]))
    if not smoke:
        open("analysis/v04/gates_f_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
        json.dump(dict(plan_sha256=PLAN_SHA, gate=gate, points=R), open("analysis/v04/gates_f.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
