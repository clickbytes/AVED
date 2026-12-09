"""Q-0011: the scale of Ballesteros and Tamarit (arXiv:1505.07476, section 5.2, eq. 5.23) against the V2 fixed points.
Lhat^2 = 2 |m_S^2| / lam_SH, with |m_S^2| identified with m_rho^2 / 2 and lam_SH with |lam_Hsigma| (the identification is this project's, from the
mass term of the Mexican hat; the PDF text lost its symbols, so the factors of order one are uncertain). Stabilisation needs Lhat below the instability scale.
Exploratory (EXPLORATION.md)."""
import math
import sys
import warnings

sys.path.insert(0, "analysis")
sys.path.insert(0, "analysis/v03")
import fastrun as fr  # noqa: E402
import efolds as ef  # noqa: E402

warnings.filterwarnings("ignore")
fast = fr.Fast((172.60, 125.13, 0.1180, 80.3625), mus=fr.extended_grid(300 * fr.MBAR))
LI = float(fr.lambda_I(fast.sm, fast.mus))
L = [f"SM instability scale at the central inputs: {LI:.2e} GeV",
     "presc xi    m_rho     delta   lam_Hs      Lhat=m_rho/sqrt|lam_Hs|  Lhat/Lambda_I  |lam_Hs| needed for Lhat=Lambda_I  margin"]
for presc in ("II", "I"):
    for xi in (0.05, 0.1, 0.3, 1.0):
        q = ef.fixed_point(fast, presc, xi, smooth=True)
        m = q["m_rho"]; d = float(fr.v2(fast, [m])[0])
        lhs = -math.sqrt(d / 2) * m / 7e10
        Lh = m / math.sqrt(abs(lhs)); need = (m / LI) ** 2
        L.append(f"{presc:3} {xi:5.2f} {m:.2e} {d:.4f} {lhs:+.2e}   {Lh:.2e}   {Lh / LI:.4f}   {need:.1e}   {abs(lhs) / need:.0f}")
print("\n".join(L)); open("analysis/v03/portal_scale_output.txt", "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
