"""Where the factor 0.89 of C-0032 comes from: R(L) = (L/2) dln(f)/dL for the valley factor f(mu) at V2, L = ln(mu/mu*).
A parabola gives R = 1. Computed on the profile alone (no inflation), for several inputs and resident masses. Exploratory."""
import sys
import warnings

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

sys.path.insert(0, "analysis")
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
G = fr.extended_grid(300 * fr.MBAR)
LS = (4.0, 6.0, 8.0, 10.0, 11.0, 12.0)


def shape(inputs, m):
    """mu* (refined between grid nodes) and R at the values LS; also R of the two factors separately."""
    fast = fr.Fast(inputs + (80.3625,), mus=G)
    d = float(fr.v2(fast, [m])[0])
    lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
    k = on[:, 0]
    x = np.log(fast.mus[k])
    crit = CubicSpline(x, (1 - de[k, 0] / lH[k, 0]))
    i = int(np.argmin(crit(x)))
    xs = brentq(crit.derivative(), x[max(i - 2, 0)], x[min(i + 2, len(x) - 1)])
    lsig = CubicSpline(x, np.log(lsr[k, 0]))
    out = []
    for L in LS:
        y = xs + L
        if y > x[-1]:
            out.append((np.nan, np.nan)); continue
        c = crit(y) - crit(xs) * 0          # V2: crit(xs) is zero up to the tolerance of the root finding
        out.append((0.5 * L * crit(y, 1) / c, 0.5 * L * lsig(y, 1)))
    return float(np.exp(xs)), out


if __name__ == "__main__":
    L = ["R(L) = (L/2) dln/dL of the cancelled factor (1 - delta/lambda_H); in brackets the same for the singlet quartic; their sum is the ratio of C-0032",
         "inputs                 m_rho   mu*        " + "  ".join(f"L={v:4.1f}        " for v in LS)]
    for inp in ((172.60, 125.13, 0.1180), (172.06, 125.13, 0.1180), (173.14, 125.13, 0.1180), (172.60, 125.13, 0.1189), (172.60, 125.13, 0.1171), (172.60, 125.35, 0.1180)):
        for m in (1e6, 3e6, 1e7, 3e7):
            ms, out = shape(inp, m)
            L.append(f"{inp[0]:.2f} {inp[1]:.2f} {inp[2]:.4f}  {m:.0e}  {ms:.2e}   " + "  ".join(f"{a:.3f} ({b:+.3f})" for a, b in out))
    print("\n".join(L))
    open("analysis/explore/shape_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
