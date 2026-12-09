"""Is the tilt of the V2 valley quartic a hyperbola? If the valley quartic touches zero at mu* (V2) and is a parabola in ln(mu) around it,
lambda ~ (c/2) ln^2(mu/mu*), then dln(lambda)/dln(mu) = 2 / ln(mu/mu*), with no coupling left in it. Checked on the profiles at the Jordan-scale
fixed points, for several xi and input corners. Exploratory."""
import math
import sys
import warnings

import numpy as np

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
sys.path.insert(0, "analysis/explore")
import alpha_scan as al  # noqa: E402
import efolds as ef  # noqa: E402
import fastrun as fr  # noqa: E402

warnings.filterwarnings("ignore")
M = ef.M
G = fr.extended_grid(300 * fr.MBAR)


def row(inputs, xi):
    fast = fr.Fast(inputs + (80.3625,), mus=G)
    q = ef.fixed_point(fast, "I", xi, smooth=True)
    m = q["m_rho"]
    d = float(fr.v2(fast, [m])[0])
    lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
    lam = np.where(on[:, 0], lH[:, 0] - de[:, 0], np.nan)
    mustar = fast.mus[int(np.nanargmin(lam))]
    lf = ef.lamfun_cubic(lH, de, lsr, on, 0, fast.mus)
    a = al.model_alpha(xi, lf, 0.0)
    mu = a["phi"] * M
    return m, mustar, mu, a["s"], 2 / math.log(mu / mustar), a["n_s"], a["r"]


if __name__ == "__main__":
    L = ["inputs (M_t, M_h, alpha_s)     xi    m_rho    mu*       pivot mu  tilt s   2/ln(mu/mu*)  ratio   n_s     r"]
    for inp in ((172.60, 125.13, 0.1180), (172.06, 125.13, 0.1180), (173.14, 125.13, 0.1180), (172.60, 125.13, 0.1189), (172.60, 125.13, 0.1171)):
        for xi in (0.05, 0.1, 0.3, 1.0):
            m, ms, mu, s, h, n, r = row(inp, xi)
            L.append(f"{inp[0]:.2f} {inp[1]:.2f} {inp[2]:.4f}   {xi:4.2f}  {m:.1e}  {ms:.2e}  {mu:.2e}  {s:.4f}   {h:.4f}        {s / h:.3f}   {n:.4f}  {r:.4f}")
    print("\n".join(L))
    open("analysis/explore/hyperbola_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
