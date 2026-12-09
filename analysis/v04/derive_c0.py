"""Package E of I-0004 (PLAN_e.md, frozen): c0 = -h''/(3h') - 8 delta*/P from the one-loop beta functions at the critical scale."""
import hashlib
import math
import sys
import warnings

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

PLAN_SHA = "961b235e27b0e2b8748ca38b891836f688d1ee61df0342ec2d9624248adac2b2"
assert hashlib.sha256(open("analysis/v04/PLAN_e.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis")
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
P = 16 * math.pi ** 2
G = fr.extended_grid(300 * fr.MBAR)


def rhs(v):
    a1, a2, a3, y, lam, d = v
    gam = (12 * lam + 6 * y - 4.5 * a2 - 0.9 * a1) / P
    return np.array([8.2 * a1 ** 2 / P, -(19 / 3) * a2 ** 2 / P, -14 * a3 ** 2 / P, y * (9 * y - 1.7 * a1 - 4.5 * a2 - 16 * a3) / P,
                     (24 * lam ** 2 + 12 * lam * y - 6 * y ** 2 - 3 * lam * (3 * a2 + 0.6 * a1) + 0.375 * (2 * a2 ** 2 + (a2 + 0.6 * a1) ** 2)) / P,
                     d * (2 * gam - 8 * d / P)])


def hfun(v):
    a1, a2, a3, y, lam, d = v
    return rhs(v)[4] / lam - 2 * (12 * lam + 6 * y - 4.5 * a2 - 0.9 * a1) / P + 8 * d / P


def flow(v0, t1, n):
    v, h = np.array(v0, float), t1 / n
    out = [v.copy()]
    for _ in range(n):
        k1 = rhs(v); k2 = rhs(v + 0.5 * h * k1); k3 = rhs(v + 0.5 * h * k2); k4 = rhs(v + h * k3)
        v = v + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        out.append(v.copy())
    return np.array(out)


def derive(inp, m):
    fast = fr.Fast(tuple(inp) + (80.3625,), mus=G)
    d = float(fr.v2(fast, [m])[0])
    st = fast.profiles([m], d)
    lH, de, lsr, on = fr.valley(st, [m], d, fast.mus)
    k = on[:, 0]
    x = np.log(fast.mus[k])
    crit = CubicSpline(x, 1 - de[k, 0] / lH[k, 0])
    i = int(np.argmin(crit(x)))
    xs = brentq(crit.derivative(), x[max(i - 2, 0)], x[min(i + 2, len(x) - 1)])
    v0 = [float(CubicSpline(x, st[k, j, 0])(xs)) for j in range(5)]
    v0.append(v0[4])                                           # delta* = lambda* at the critical scale
    up, dn = flow(v0, 0.5, 100), flow(v0, -0.5, 100)
    t = np.concatenate([-np.linspace(0, 0.5, 101)[:0:-1], np.linspace(0, 0.5, 101)])
    h = np.array([hfun(v) for v in np.concatenate([dn[:0:-1], up])])
    c = np.polyfit(t, h, 4)                                    # h = c4 t^4 + c3 t^3 + c2 t^2 + c1 t + c0
    h1, h2 = c[3], 2 * c[2]
    # the same two numbers from the engine's own profile, for the report
    f = CubicSpline(x, np.log(np.maximum((1 - de[k, 0] / lH[k, 0]) * lsr[k, 0], 1e-300)))
    prof = [2 / L - float(f(xs + L, 1)) for L in (6.0, 10.0) if xs + L < x[-1]]
    return dict(mustar=math.exp(xs), part_h=-h2 / (3 * h1), part_s=-8 * v0[5] / P, c0=-h2 / (3 * h1) - 8 * v0[5] / P, h0=float(c[4]), h1=float(h1), prof=prof)


if __name__ == "__main__":
    rng = np.random.default_rng(20261220)
    L, C, left = ["M_t     M_h     alpha_s  m_rho    mu*        -h''/(3h')  -8 delta*/P  derived c0  h at mu* (one loop)  2/L - tilt of the profile at L = 6, 10"], [], 0
    for _ in range(20):
        inp = (float(rng.normal(172.60, 0.54)), float(rng.normal(125.13, 0.11)), float(rng.normal(0.1180, 0.0009)))
        m = float(math.exp(rng.uniform(math.log(5e5), math.log(5e7))))
        try:
            q = derive(inp, m)
        except fr.V2NoRoot:
            left += 1; L.append(f"{inp[0]:.2f}  {inp[1]:.2f}  {inp[2]:.4f}  {m:.1e}  refused by V2"); continue
        if q["mustar"] >= 1e16:
            left += 1; L.append(f"{inp[0]:.2f}  {inp[1]:.2f}  {inp[2]:.4f}  {m:.1e}  {q['mustar']:.2e}  left out (mu* at or above 1e16)"); continue
        C.append(q)
        L.append(f"{inp[0]:.2f}  {inp[1]:.2f}  {inp[2]:.4f}  {m:.1e}  {q['mustar']:.2e}   {q['part_h']:+.4f}     {q['part_s']:+.4f}      {q['c0']:.4f}      {q['h0']:+.2e}            " + "  ".join(f"{v:.4f}" for v in q["prof"]))
    c0 = np.array([q["c0"] for q in C])
    med = float(np.median(c0))
    gate = abs(med / 0.0204 - 1) <= 0.15
    L += ["", f"profiles used {len(C)}, left out {left}; derived c0: median {med:.4f}, from {c0.min():.4f} to {c0.max():.4f}; median over 0.0204 = {med / 0.0204:.3f}",
          f"parts: -h''/(3h') from {min(q['part_h'] for q in C):+.4f} to {max(q['part_h'] for q in C):+.4f}; -8 delta*/P from {min(q['part_s'] for q in C):+.4f} to {max(q['part_s'] for q in C):+.4f}",
          f"gate E1: {'PASS' if gate else 'FAIL'}"]
    print("\n".join(L))
    open("analysis/v04/derive_c0_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
