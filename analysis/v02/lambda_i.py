"""G1' of I-0002 (analysis/v02/PLAN.md): a diagnostic without a tolerance.

SMASH defines Lambda_I as this project does (the zero of the running Higgs quartic; analysis/facts/
smash_lambdaI_reheating.md, A1) but matches the Standard Model couplings at lower order (A3). Reported here: the
relative shift of y_t^2 at the matching scale M_t that moves the engine's Lambda_I at SMASH's inputs from its own
value to SMASH's 6.5e12 GeV, the same expressed as a shift of the top mass, and for comparison the shift of the
quartic alone that would do it."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import fastrun as fr  # noqa: E402

SMASH = (172.38, 125.09, 0.1185, 80.385)
TARGET = 6.5e12


def lam_i(inputs, yt2_scale=1.0, lam_shift=0.0):
    real = fr.matching.start

    def start(*a, **k):
        out = real(*a, **k)
        x = out[0].copy()
        x[3] *= yt2_scale
        x[4] += lam_shift
        return (x,) + tuple(out[1:])

    fr.matching.start = start
    try:
        v = fr.lambda_I(fr.Fast(inputs).sm)
        return v if v == v else 1e30                    # no zero on the grid: stable, counted as a very high scale
    finally:
        fr.matching.start = real


def main():
    lines = []
    base = lam_i(SMASH)
    x0 = fr.matching.start(*SMASH)[0]
    lines.append(f"engine at SMASH's inputs {SMASH}: Lambda_I = {base:.3e} GeV; SMASH prints {TARGET:.1e}")
    lines.append(f"couplings at M_t: y_t^2 = {x0[3]:.5f} (y_t = {math.sqrt(x0[3]):.5f}), lambda = {x0[4]:.5f}")
    f = lambda e: math.log(lam_i(SMASH, 1 + e) / TARGET)  # noqa: E731
    eps = brentq(f, -0.03, 0.0, xtol=1e-7)
    lines.append(f"shift of y_t^2(M_t) that gives 6.5e12: {eps:+.4%} (y_t: {(math.sqrt(1 + eps) - 1):+.4%}, "
                 f"delta y_t = {math.sqrt(x0[3]) * (math.sqrt(1 + eps) - 1):+.5f})")
    g = lambda m: math.log(lam_i((m,) + SMASH[1:]) / TARGET)  # noqa: E731
    mt = brentq(g, 169.0, SMASH[0], xtol=1e-5)
    lines.append(f"equivalent top mass in the engine: {mt:.2f} GeV (shift {mt - SMASH[0]:+.2f} GeV)")
    h = lambda d: math.log(lam_i(SMASH, 1.0, d) / TARGET)  # noqa: E731
    dl = brentq(h, 0.0, 0.01, xtol=1e-8)
    lines.append(f"or a shift of lambda(M_t) alone: {dl:+.5f} ({dl / x0[4]:+.2%})")
    out = dict(inputs=SMASH, target=TARGET, lambda_I_engine=base, yt2=float(x0[3]), lam=float(x0[4]),
               yt2_rel_shift=eps, mt_equivalent=mt, lam_shift=dl)
    print("\n".join(lines))
    (HERE / "lambda_i_output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (HERE / "lambda_i.json").write_text(json.dumps(out, indent=1, default=float) + "\n", encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
