"""The Planck test of the Jordan-scale prediction (C-0023): the valley quartic is frozen above a cut-off scale and inflation is recomputed.
V2 saturated, f_A 7e10 GeV, central inputs, corrected setup of analysis/v03/efolds.py (plateau end, smooth quartic, N from SMASH's expression).
The fixed point is found without a cut and kept. Exploratory: run before any plan (asked for by the reviews of 2026-12-09, WP1)."""
import sys
import warnings

import numpy as np

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import efolds as ef  # noqa: E402
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
M = ef.M
CUTS = (("none", None), ("30 Mbar", 30 * M), ("20 Mbar", 20 * M), ("10 Mbar", 10 * M), ("M_Pl = 5 Mbar", 1.22e19), ("3 Mbar", 3 * M), ("Mbar", M))


def frozen(lf, cut):
    return lf if cut is None else (lambda mu: lf(np.minimum(mu, cut)))


def run(xi, fast):
    q = ef.fixed_point(fast, "I", xi, smooth=True)
    m = q["m_rho"]
    d = float(fr.v2(fast, [m])[0])
    lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
    lf = ef.lamfun_cubic(lH, de, lsr, on, 0, fast.mus)
    rows = [(name, ef.model_smash(xi, frozen(lf, cut), "I")) for name, cut in CUTS]
    rows.append(("Einstein scale", ef.model_smash(xi, lf, "II")))
    return rows


if __name__ == "__main__":
    fast = fr.Fast((172.60, 125.13, 0.1180, 80.3625), mus=fr.extended_grid(300 * fr.MBAR))
    L = ["xi    quartic frozen above   n_s     r       phi*/Mbar  phi_end/Mbar  N     share of the n_s shift that survives"]
    for xi in (0.05, 0.1):
        rows = run(xi, fast)
        full, ein = rows[0][1]["n_s"], rows[-1][1]["n_s"]
        for name, a in rows:
            L.append(f"{xi:4.2f}  {name:20} {a['n_s']:.4f}  {a['r']:.4f}  {a['phi'] / M:6.1f}     {a['phi_end']:5.2f}       {a['N']:.1f}   {(a['n_s'] - ein) / (full - ein):+.2f}")
    print("\n".join(L))
    open("analysis/explore/planck_test_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
