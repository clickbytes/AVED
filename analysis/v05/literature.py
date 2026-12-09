"""I-0005 (PLAN.md, frozen): this project's closed slow-roll expressions against numbers printed in arXiv:1408.4864, 2504.06002 and 2305.16208,
and the portal scale of arXiv:1505.07476 with its symbols. Run once; there is no smoke mode."""
import hashlib
import json
import math
import sys

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

PLAN_SHA = "af126c6c35f3f4fb174a8f4eba7e991c2c1eca2b350988b57a24ce4deb0e2cce"
assert hashlib.sha256(open("analysis/v05/PLAN.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
sys.path.insert(0, "analysis/explore")
import closed_form as cf  # noqa: E402

P2 = (16 * math.pi ** 2) ** 2
B = 0.5 / P2                                              # beta_2 = 0.5, c = 1
OUT, G = [], {}


def say(s=""):
    OUT.append(s)


# ---------------------------------------------------------------- this project's expressions, for lambda = lm + B ln^2 X
def ours(lm, xi):
    k = 1 + 6 * xi
    lam = lambda x: lm + B * (0.5 * math.log(x)) ** 2                    # noqa: E731   X = sqrt(x)
    s = lambda x: 2 * B * 0.5 * math.log(x) / lam(x)                     # noqa: E731   dln(lam)/dln(phi)
    g = lambda x: 4 / (1 + x) + s(x)                                     # noqa: E731
    eps = lambda x: xi * g(x) ** 2 * (1 + x) ** 2 / (2 * x * (1 + k * x))  # noqa: E731
    dN = lambda x: (1 + k * x) / (2 * xi * (1 + x) ** 2 * g(x))          # noqa: E731

    def ns(x):
        sp = 2 * B / lam(x) - s(x) ** 2
        gp = -8 * x / (1 + x) ** 2 + sp
        return 1 - 2 * eps(x) + xi * (1 + x) ** 2 * g(x) / (x * (1 + k * x)) * (2 * gp / g(x) + 4 * x / (1 + x) - 2 - 2 * k * x / (1 + k * x))
    U = lambda x: lam(x) * x ** 2 / (4 * (1 + x) ** 2 * xi ** 2)          # noqa: E731   M_P = 1
    return dict(lam=lam, eps=eps, dN=dN, ns=ns, U=U)


def theirs_eps(lm, xi, X):
    L = math.log(X)
    return 8 * xi / (X ** 2 + (1 + 6 * xi) * X ** 4) * (lm + B / 2 * L * (1 + X ** 2 + 2 * L)) ** 2 / (lm + B * L ** 2) ** 2


# H0
rng = np.random.default_rng(20261222)
worst = 0.0
for _ in range(20):
    X, xi, lm = float(math.exp(rng.uniform(math.log(1.2), math.log(1000)))), float(math.exp(rng.uniform(math.log(0.05), math.log(500)))), float(10 ** rng.uniform(-7, -4))
    worst = max(worst, abs(ours(lm, xi)["eps"](X * X) / theirs_eps(lm, xi, X) - 1))
G["H0"] = worst <= 1e-10
say(f"H0  epsilon of this project against the printed epsilon_V at 20 points: largest relative difference {worst:.1e}  -> {'PASS' if G['H0'] else 'FAIL'}")

# H1: the smallest lambda_min for which the bracket of U' stays non-negative
br = lambda X: B / 2 * (1 + X * X) * math.log(X) + B * math.log(X) ** 2      # noqa: E731
o = minimize_scalar(br, bounds=(0.05, 1.0), method="bounded", options=dict(xatol=1e-12))
lam0, X0 = -o.fun, o.x
G["H1"] = abs(math.log10(lam0) + 5.5) <= 0.15 and abs(X0 - 0.73) <= 0.02
say(f"H1  lambda_0 = {lam0:.3e} (log10 {math.log10(lam0):.2f}; printed about -5.5), saddle at phi_0/mu_min = {X0:.3f} (printed 0.73)  -> {'PASS' if G['H1'] else 'FAIL'}")

rows = []
for Xs, Np, xip in ((360.0, 50, 190.0), (790.0, 65, 240.0)):
    x = Xs * Xs
    xi = brentq(lambda z: ours(lam0, z)["U"](x) / (24 * math.pi ** 2 * ours(lam0, z)["eps"](x)) - 2.2e-9, 1.0, 1e5)
    q = ours(lam0, xi)
    Xe = math.sqrt(brentq(lambda y: q["eps"](y) - 1, 1.0001, 100.0))
    N = quad(q["dN"], 4.0, x, limit=400)[0]
    Ne = quad(q["dN"], Xe * Xe, x, limit=400)[0]
    rows.append(dict(X=Xs, N_printed=Np, xi_printed=xip, xi=xi, X_end=Xe, N_from_2=N, N_from_end=Ne, n_s=q["ns"](x), r=16 * q["eps"](x)))
G["H2"] = all(1.5 <= o_["X_end"] <= 2.5 for o_ in rows)
G["H3"] = all(abs(o_["N_from_2"] - o_["N_printed"]) <= 1.5 for o_ in rows)
G["H4"] = all(abs(o_["xi"] / o_["xi_printed"] - 1) <= 0.035 for o_ in rows)
say(f"H2  epsilon = 1 at X = {rows[0]['X_end']:.3f} and {rows[1]['X_end']:.3f} (printed about 2)  -> {'PASS' if G['H2'] else 'FAIL'}")
say("H3  N from X = 2: " + "; ".join(f"to {o_['X']:.0f}: {o_['N_from_2']:.2f} (printed {o_['N_printed']}; from epsilon = 1: {o_['N_from_end']:.2f})" for o_ in rows) + f"  -> {'PASS' if G['H3'] else 'FAIL'}")
say("H4  xi from A_s = 2.2e-9: " + "; ".join(f"at {o_['X']:.0f}: {o_['xi']:.1f} (printed {o_['xi_printed']:.0f}, {o_['xi'] / o_['xi_printed'] - 1:+.1%})" for o_ in rows) + f"  -> {'PASS' if G['H4'] else 'FAIL'}")
say("    reported: " + "; ".join(f"N {o_['N_printed']}: n_s {o_['n_s']:.4f}, r {o_['r']:.4f} (quadratic chaotic at the printed N: {1 - 2 / o_['N_printed']:.4f}, {8 / o_['N_printed']:.4f})" for o_ in rows))

# H5
say()
h5, ok5 = [], True
for xi in (1.0, 10.0, 100.0):
    for N in (50, 60):
        d = 0.001
        n1, r1 = cf.exact(xi, d, N)
        n0, r0 = cf.exact(xi, 1e-12, N)
        a, b = (n1 - n0) / (2 * xi * d / (1 + 6 * xi)), (r1 - r0) / (4 * d / N)
        ok5 &= abs(a - 1) <= 0.15 and abs(b - 1) <= 0.15
        h5.append(dict(xi=xi, N=N, ratio_ns=a, ratio_r=b))
G["H5"] = bool(ok5)
say("H5  shift of this project over the printed first-order shift (n_s; r): " + "; ".join(f"xi {o_['xi']:.0f} N {o_['N']}: {o_['ratio_ns']:.3f}; {o_['ratio_r']:.3f}" for o_ in h5) + f"  -> {'PASS' if G['H5'] else 'FAIL'}")

# I2: Table 1 of arXiv:2305.16208 (alpha, n_s, r, xi at mu_c)
T = [(1.7, 0.9857, 0.0239, 2.86e3), (1.5, 0.9852, 0.0177, 3.10e3), (1.4, 0.9843, 0.0143, 3.33e3), (1.3, 0.9825, 0.0110, 3.68e3), (1.2, 0.9794, 0.0080, 4.24e3),
     (1.1, 0.9744, 0.0053, 5.06e3), (1.0, 0.9668, 0.0031, 6.41e3), (0.9, 0.9561, 0.0017, 8.69e3), (0.8, 0.9417, 0.00077, 12.60e3), (0.7, 0.9235, 0.00031, 19.81e3),
     (0.6, 0.9017, 0.00011, 33.18e3), (0.5, 0.8767, 0.000034, 58.80e3), (0.4, 0.8488, 0.0000085, 120.68e3)]


def plateau(xi, s, N):
    k = 1 + 6 * xi
    nu = 2 * xi * s * N / k
    if abs(nu) < 1e-8:
        return 1 - 2 / N, 2 * k / (xi * N ** 2)
    return 1 - (4 * xi * s / k) / math.expm1(nu) - (xi * s ** 2 / k) / (1 - math.exp(-nu)) ** 2, (8 * xi * s ** 2 / k) / (1 - math.exp(-nu)) ** 2


Neff = 2 / (1 - 0.9668)
s0 = brentq(lambda z: plateau(5.06e3, z * (1 - 1.1), Neff)[0] - 0.9744, -2.0, -1e-4)
say()
say(f"I2  Table 1 of arXiv:2305.16208: N fitted on the row 1.0 = {Neff:.2f}; tilt fitted on the row 1.1: s0 = {s0:.4f}")
say("    alpha  printed n_s / r        plateau form n_s / r     dn_s      dr/r")
i2, okI = [], True
for a, n, r, xi in T:
    pn, pr = plateau(xi, s0 * (1 - a), Neff)
    i2.append(dict(alpha=a, n_s=pn, r=pr, dn=pn - n, dr=pr / r - 1))
    if a in (0.8, 1.3):
        okI &= abs(pn - n) <= 0.003 and abs(pr / r - 1) <= 0.25
    say(f"    {a:.1f}    {n:.4f} / {r:<9.3g}   {pn:.4f} / {pr:<9.3g}     {pn - n:+.4f}   {pr / r - 1:+.0%}" + ("   fitted" if a in (1.0, 1.1) else "   gate" if a in (0.8, 1.3) else ""))
G["I2"] = bool(okI)
say(f"    -> {'PASS' if G['I2'] else 'FAIL'}")

# K1
say()
k1, okK = [], True
for line in open("analysis/v03/portal_scale_output.txt", encoding="utf-8"):
    p = line.split()
    if len(p) == 9 and p[0] in ("I", "II"):
        m, lhs = float(p[2]), abs(float(p[4]))
        lhat = m / math.sqrt(2 * lhs)
        margin = lhs / (m ** 2 / (2 * 3.53e10 ** 2))
        okK &= margin >= 10
        k1.append(dict(scale="Einstein" if p[0] == "II" else "Jordan", xi=float(p[1]), lhat=lhat, margin=margin))
G["K1"] = bool(okK and len(k1) == 8)
say("K1  hat-Lambda = m_rho/sqrt(2|lam_Hsigma|) and the margin in lam_Hsigma against the instability scale 3.53e10 GeV: " + "; ".join(f"{o_['scale'][0]} xi {o_['xi']}: {o_['lhat']:.2e}, {o_['margin']:.0f}" for o_ in k1) + f"  -> {'PASS' if G['K1'] else 'FAIL'}")

# reported: alpha above 1 on this project's valley
say()
say("reported: this project's valley at the central inputs, alpha at and above 1")
sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import alpha_scan as al  # noqa: E402
ab = []
for xi in (0.1, 1.0):
    for a in (1.0, 1.2, 1.5):
        try:
            _, _, q = al.point((a, xi))
            ab.append(dict(alpha=a, xi=xi, n_s=None if q is None else q["n_s"], r=None if q is None else q["r"]))
            say(f"    alpha {a:.1f} xi {xi:.1f}: " + ("no inflation" if q is None else f"n_s {q['n_s']:.4f}, r {q['r']:.4f}"))
        except Exception as e:                                 # noqa: BLE001
            ab.append(dict(alpha=a, xi=xi, error=str(e)[:80]))
            say(f"    alpha {a:.1f} xi {xi:.1f}: failed ({type(e).__name__}: {str(e)[:60]})")
say()
say("gates: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in G.items()))
print("\n".join(OUT))
open("analysis/v05/literature_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(OUT) + "\n")
json.dump(dict(plan_sha256=PLAN_SHA, gates=G, lambda_0=lam0, saddle=X0, hamada=rows, h5=h5, i2=dict(N=Neff, s0=s0, rows=i2), k1=k1, above_one=ab),
          open("analysis/v05/literature.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
