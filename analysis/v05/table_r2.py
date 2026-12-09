"""I-0005, round 2 of gate I2 (PLAN_i2_r2.md, frozen): Table 1 of arXiv:2305.16208 with w = 1 - alpha x/(1+x) at the printed pivot."""
import hashlib
import json
import math

from scipy.optimize import fsolve

PLAN_SHA = "4dda80c26397c81adeea1a02acef812623bb79c2e09b4399e89568bab89d2e82"
assert hashlib.sha256(open("analysis/v05/PLAN_i2_r2.md", "rb").read()).hexdigest() == PLAN_SHA, "the plan changed after it was frozen"
# alpha, n_s, r, phi(57) in 1e9 GeV, xi at mu_c
T = [(1.7, 0.9857, 0.0239, 3.80, 2.86e3), (1.5, 0.9852, 0.0177, 2.99, 3.10e3), (1.4, 0.9843, 0.0143, 2.58, 3.33e3), (1.3, 0.9825, 0.0110, 2.17, 3.68e3),
     (1.2, 0.9794, 0.0080, 1.78, 4.24e3), (1.1, 0.9744, 0.0053, 1.42, 5.06e3), (1.0, 0.9668, 0.0031, 1.09, 6.41e3), (0.9, 0.9561, 0.0017, 0.82, 8.69e3),
     (0.8, 0.9417, 0.00077, 0.59, 12.60e3), (0.7, 0.9235, 0.00031, 0.42, 19.81e3), (0.6, 0.9017, 0.00011, 0.29, 33.18e3), (0.5, 0.8767, 0.000034, 0.20, 58.80e3),
     (0.4, 0.8488, 0.0000085, 0.13, 120.68e3)]


def plateau(xi, s, N):
    k = 1 + 6 * xi
    nu = 2 * xi * s * N / k
    if abs(nu) < 1e-8:
        return 1 - 2 / N, 2 * k / (xi * N ** 2)
    return 1 - (4 * xi * s / k) / math.expm1(nu) - (xi * s ** 2 / k) / (1 - math.exp(-nu)) ** 2, (8 * xi * s ** 2 / k) / (1 - math.exp(-nu)) ** 2


def w(a, phi, xi):
    x = xi * (phi * 1e9) ** 2 / 1e20
    return 1 - a * x / (1 + x), x


row = {t[0]: t for t in T}
f = lambda v: [plateau(row[a][4], v[1] * w(a, row[a][3], row[a][4])[0], v[0])[0] - row[a][1] for a in (1.0, 1.1)]   # noqa: E731
N, s0 = fsolve(f, [60.0, -0.27], xtol=1e-12)
assert max(abs(v) for v in f([N, s0])) < 1e-9
L = [f"N = {N:.2f} and s0 = {s0:.4f}, fitted on the n_s of the rows 1.0 and 1.1", "alpha  x      w        printed n_s / r        plateau form n_s / r     dn_s      dr/r"]
R, ok = [], True
for a, n, r, phi, xi in T:
    ww, x = w(a, phi, xi)
    pn, pr = plateau(xi, s0 * ww, N)
    R.append(dict(alpha=a, x=x, w=ww, n_s=pn, r=pr, dn=pn - n, dr=pr / r - 1))
    if a in (0.8, 1.3):
        ok &= abs(pn - n) <= 0.003 and abs(pr / r - 1) <= 0.25
    L.append(f"{a:.1f}    {x:5.0f}  {ww:+.4f}  {n:.4f} / {r:<9.3g}   {pn:.4f} / {pr:<9.3g}     {pn - n:+.4f}   {pr / r - 1:+.0%}" + ("   fitted" if a in (1.0, 1.1) else "   gate" if a in (0.8, 1.3) else ""))
L += ["", f"gate I2r: {'PASS' if ok else 'FAIL'}"]
print("\n".join(L))
open("analysis/v05/table_r2_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
json.dump(dict(plan_sha256=PLAN_SHA, gate=bool(ok), N=float(N), s0=float(s0), rows=R), open("analysis/v05/table_r2.json", "w", encoding="utf-8", newline="\n"), indent=1, default=float)
