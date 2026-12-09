"""How close to a cancellation is the valley quartic at the inflationary scales? Exploratory (EXPLORATION.md).
valley quartic = lam_sigma(mu) * (1 - delta(mu)/lam_H(mu)); amplification A = (delta/lam_H) / (1 - delta/lam_H) is the relative change
of the valley quartic per relative change of lam_H (or of delta) at fixed other things."""
import sys
import warnings

import numpy as np

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import fastrun as fr  # noqa: E402
import efolds as ef  # noqa: E402

warnings.filterwarnings("ignore")
G = fr.extended_grid(300 * fr.MBAR)
fast = fr.Fast((172.60, 125.13, 0.1180, 80.3625), mus=G)
q = ef.fixed_point(fast, "I", 0.1, smooth=True)
m = q["m_rho"]; d = float(fr.v2(fast, [m])[0])
lH, de, lsr, on = fr.valley(fast.profiles([m], d), [m], d, fast.mus)
L = [f"central inputs, V2 saturated, m_rho {m:.3e}, delta0** {d:.4f}", "mu/M_bar   lam_H   delta(mu)  delta/lam_H  1-delta/lam_H  A"]
for x in (1e-4, 1e-2, 1, 3, 10, 20, 30):
    mu = x * fr.MBAR; i = int(np.argmin(abs(fast.mus - mu)))
    r = de[i, 0] / lH[i, 0]
    L.append(f"{fast.mus[i] / fr.MBAR:8.3g}  {lH[i, 0]:.4f}  {de[i, 0]:.4f}  {r:.4f}  {1 - r:.4f}  {r / (1 - r):.1f}")
print("\n".join(L)); open("analysis/v03/amplification_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
