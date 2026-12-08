"""Thermal Peccei-Quinn restoration in the HHSI branch (lambda_Hsigma < 0): is there a Yukawa window?

Formulas from SMASH, arXiv:1610.01639 (S-0002), read at full text on 2026-12-09:
- leading thermal mass of sigma, eq. (deltaT):
      Delta mu_sigma^2 / T^2 = lambda_sigma/3 + lambda_Hsigma/3 + y^2/4 + sum_i Y_ii^2/24
- critical temperature of the (second-order) PQ transition in the high-T expansion, eq. (TC):
      T_c / f_A = 2 sqrt(6 lambda_sigma) / sqrt(8 (lambda_sigma + lambda_Hsigma) + sum_i Y_ii^2 + 6 y^2)
- stability of the rho direction up to 30 M_P, eq. (SSMY33) (with the 6 y^4 of eq. b1 kept):
      sum_i Y_ii^4 + 6 y^4 <~ 16 pi^2 lambda_sigma / ln(30 M_P / m_rho)

With lambda_Hsigma < 0 the portal lowers the thermal mass; restoration needs the Yukawas above a floor, while stability
caps them. This script finds the window. Leading order in the high-temperature expansion; exploratory (no plan).

    python analysis/pq_window.py
"""
from __future__ import annotations

import math

M_P = 2.435e18  # reduced Planck mass, GeV


def yukawa_window(delta: float, lam_s: float, m_rho: float, ratios=(1.0, 3.0, 3.0), y_ratio: float = 1.0):
    """Window in Y11 for a Yukawa pattern Y_ii = ratios[i] * Y11, y = y_ratio * Y11.

    Returns (lo, hi): thermal-mass floor and stability cap on Y11; the window is open when lo < hi."""
    lam_hs = -math.sqrt(delta * lam_s)
    s2 = sum(r ** 2 for r in ratios) / 24 + y_ratio ** 2 / 4          # coefficient of Y11^2 in Delta mu^2/T^2
    s4 = sum(r ** 4 for r in ratios) + 6 * y_ratio ** 4               # coefficient of Y11^4 in the stability sum
    need = -(lam_s + lam_hs) / 3                                       # Delta mu^2/T^2 must exceed 0
    lo = math.sqrt(max(need, 0.0) / s2)
    L = math.log(30 * M_P / m_rho)
    hi = (16 * math.pi ** 2 * lam_s / (L * s4)) ** 0.25
    return lo, hi


def t_c_over_fa(delta: float, lam_s: float, y11: float, ratios=(1.0, 3.0, 3.0), y_ratio: float = 1.0) -> float:
    """Eq. (TC); nan when the thermal mass coefficient is not positive (no restoration)."""
    lam_hs = -math.sqrt(delta * lam_s)
    den = 8 * (lam_s + lam_hs) + sum((r * y11) ** 2 for r in ratios) + 6 * (y_ratio * y11) ** 2
    return 2 * math.sqrt(6 * lam_s) / math.sqrt(den) if den > 0 else float("nan")


def delta_max(lam_s: float, m_rho: float, ratios=(1.0, 3.0, 3.0), y_ratio: float = 1.0) -> float:
    """Largest delta for which the window is open (solve lo = hi; lam_s/3 neglected against |lam_Hsigma|/3)."""
    a, b = 1e-6, 10.0
    for _ in range(200):
        m = math.sqrt(a * b)
        lo, hi = yukawa_window(m, lam_s, m_rho, ratios, y_ratio)
        a, b = (m, b) if lo < hi else (a, m)
    return math.sqrt(a * b)


if __name__ == "__main__":
    print("V2 points of the parent branch (S-0016, closure table): delta0**, lambda_sigma, m_rho")
    for delta, lam_s, m_rho, fa in ((0.068, 1.8e-10, 1.2e6, 7e10), (0.075, 2.5e-10, 1.5e6, 7e10),
                                     (0.075, 8.5e-10, 3e6, 7e10), (0.080, 2e-8, 1.5e7, 7e10)):
        lo, hi = yukawa_window(delta, lam_s, m_rho)
        ymid = math.sqrt(lo * hi)
        tc = t_c_over_fa(delta, lam_s, ymid)
        print(f"  delta {delta:.3f} lam_s {lam_s:.1e} m_rho {m_rho:.1e}: Y11 window [{lo:.2e}, {hi:.2e}] "
              f"open={lo < hi}; at geometric middle T_c/f_A = {tc:.3g}, T_c = {tc * fa:.2e} GeV; "
              f"delta_max = {delta_max(lam_s, m_rho):.2f}")
