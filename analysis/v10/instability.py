"""I-0010 (Q-0018): the Standard Model instability scale, lambda = 0 against lambda_eff = 0 (plan: analysis/v10/PLAN.md).

python analysis/v10/instability.py  ->  analysis/v10/output.txt
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fastrun  # noqa: E402
from dessert import matching, sm  # noqa: E402

P16 = 16 * math.pi ** 2
MUS = fastrun.MUS


def run(inputs, loops):
    """States (len(MUS), 5) on MUS, RK4 with `sub` steps per grid interval, `loops` loops in the beta functions."""
    x = matching.start(*inputs)[0].astype(float)
    t0, tg = 2 * math.log(inputs[0]), 2 * np.log(MUS)
    def step(x, a, b, n):
        h = (b - a) / n
        for _ in range(n):
            k1 = sm.beta(x, loops); k2 = sm.beta(x + h / 2 * k1, loops)
            k3 = sm.beta(x + h / 2 * k2, loops); k4 = sm.beta(x + h * k3, loops)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        return x
    x = step(x, t0, tg[0], 40)
    out = [x]
    for j in range(len(tg) - 1):
        x = step(x, tg[j], tg[j + 1], 8)
        out.append(x)
    return np.array(out)


def lam_eff(st):
    """One loop, Landau gauge, MS-bar, mu = h; Higgs/Goldstone terms and e^(4 Gamma) dropped (PLAN.md)."""
    G1, G2, Y, L = st[:, 0], st[:, 1], st[:, 3], st[:, 4]
    gp2 = 3 / 5 * G1
    terms = [(6, G2 / 4, 5 / 6), (3, (G2 + gp2) / 4, 5 / 6), (-12, Y / 2, 3 / 2)]
    return L + sum(n * k ** 2 * (np.log(k) - c) for n, k, c in terms) / P16


def scales(inputs, loops=3):
    st = run(inputs, loops)
    a, b = fastrun.lambda_I(st[:, 4]), fastrun.lambda_I(lam_eff(st))
    return math.log10(a), math.log10(b)


BUTTAZZO = (173.34, 125.15, 0.1184, 80.384)
SMASH = (172.38, 125.09, 0.1185, 80.385)


def main():
    lines = ["I-0010: log10 of the instability scale in GeV (plan analysis/v10/PLAN.md)", ""]
    # check of this driver against fastrun's (the value of C-0011)
    f = fastrun.Fast(SMASH)
    lines.append(f"driver check: fastrun.Fast lambda = 0 at SMASH inputs: {math.log10(fastrun.lambda_I(f.sm)):.3f}")
    ref_l = math.log10(2) + 9.5
    ref_e = math.log10(13) + 9.5
    l3, e3 = scales(BUTTAZZO)
    lines += ["", "Buttazzo reference point (M_t 173.34, M_h 125.15, alpha_s 0.1184, M_W 80.384), three loops:",
              f"  lambda = 0:      {l3:.3f}   target log10(2 x 10^9.5)  = {ref_l:.3f}   G1 {'pass' if abs(l3-ref_l)<=0.3 else 'FAIL'} ({l3-ref_l:+.3f}, tol 0.3)",
              f"  lambda_eff = 0:  {e3:.3f}   target log10(13 x 10^9.5) = {ref_e:.3f}   G2 {'pass' if abs(e3-ref_e)<=0.3 else 'FAIL'} ({e3-ref_e:+.3f}, tol 0.3)",
              f"  difference:      {e3-l3:.3f}   (Buttazzo et al.: log10(13/2) = {math.log10(6.5):.3f})"]
    s = math.log10(6.5e12)
    for loops in (3, 2):
        l, e = scales(SMASH, loops)
        lines += ["", f"SMASH inputs (M_t 172.38, M_h 125.09, alpha_s 0.1185, M_W 80.385), {loops} loops:",
                  f"  lambda = 0:      {l:.3f}   gap to SMASH {s:.3f}: {l-s:+.3f}",
                  f"  lambda_eff = 0:  {e:.3f}   gap to SMASH: {e-s:+.3f}",
                  f"  definition closes {e-l:.3f} of {s-l:.3f} decades"]
    lv = 9.5 + 0.7 * (125.09 - 125.15) - 1.0 * (172.38 - 173.34) + 0.3 * (0.1185 - 0.1184) / 0.0007
    lines += ["", f"Buttazzo eq. (67) at SMASH inputs: log10 Lambda_V = {lv:.3f}; Lambda_lambda ~ 2 Lambda_V: {lv+math.log10(2):.3f}; "
              f"Lambda_I ~ 13 Lambda_V: {lv+math.log10(13):.3f}"]
    text = "\n".join(lines) + "\n"
    (HERE / "output.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
