"""Checks of analysis/pq_window.py (C-0009): the Yukawa window for thermal PQ restoration in HHSI."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
import pq_window as pw  # noqa: E402


def test_window_open_at_v2_points():
    for delta, lam_s, m_rho in ((0.068, 1.8e-10, 1.2e6), (0.075, 8.5e-10, 3e6), (0.080, 2e-8, 1.5e7)):
        lo, hi = pw.yukawa_window(delta, lam_s, m_rho)
        assert lo < hi


def test_delta_max_above_v2_range():
    for lam_s, m_rho in ((1.8e-10, 1.2e6), (2e-8, 1.5e7)):
        assert 0.2 < pw.delta_max(lam_s, m_rho) < 0.4


def test_no_restoration_without_yukawas():
    assert math.isnan(pw.t_c_over_fa(0.07, 2e-10, 0.0))


def test_tc_matches_closed_form_when_portal_vanishes():
    # delta -> 0: T_c/f_A = 2 sqrt(6 lam)/sqrt(8 lam + 25 Y^2) for ratios (1,3,3), y = Y
    lam, y = 1e-10, 1e-3
    expect = 2 * math.sqrt(6 * lam) / math.sqrt(8 * lam + (1 + 9 + 9) * y ** 2 + 6 * y ** 2)
    assert abs(pw.t_c_over_fa(1e-30, lam, y) / expect - 1) < 1e-6
