"""The gate results of iteration 0.2 that the claims C-0015 to C-0018 cite, each recomputed at one point."""
import sys
import unittest
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
try:
    import numpy as np  # noqa: F401
    import pytest
    import scipy  # noqa: F401
except ImportError as e:
    raise unittest.SkipTest(f"analyses need numpy, scipy and pytest: {e}")
if not (ROOT / "related" / "dessert" / "src" / "dessert").is_dir():
    raise unittest.SkipTest("analyses need the engine clone related/dessert")
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "analysis" / "v02"))
warnings.filterwarnings("ignore")
rb = pytest.importorskip("robustness")
tl = pytest.importorskip("twoloop")
li = pytest.importorskip("lambda_i")
import fastrun as fr  # noqa: E402


def _k(point, combo):
    rb.COMBOS, saved = [combo], rb.COMBOS
    try:
        return [rb.k_job(("p", point, g))[2][combo] for g in ("default", "extended")]
    finally:
        rb.COMBOS = saved


def test_k_prescription_I_centre_is_not_a_grid_artefact():
    d, e = _k(rb.CENTRAL, ("I", 0.1, rb.FA))
    assert d["n_s"] == pytest.approx(e["n_s"], abs=1e-6) and d["r"] == pytest.approx(e["r"], abs=1e-6)
    assert e["n_s"] == pytest.approx(0.9759, abs=5e-4) and e["r"] == pytest.approx(0.0271, abs=5e-4)
    assert 20 < e["pivot_mbar"] < 30 and not d["clipped"]


def test_k_prescription_I_corner_was_a_grid_artefact():
    d, e = _k((172.60 - 0.54, 125.13, 0.1180 + 0.0009, 80.3625), ("I", 0.1, rb.FA))
    assert d["clipped"] and not e["clipped"]
    assert d["n_s"] == pytest.approx(0.9889, abs=1e-3) and d["r"] < 0.002
    assert e["n_s"] == pytest.approx(0.9758, abs=1e-3) and e["r"] == pytest.approx(0.0414, abs=1e-3)
    assert e["m_rho"] / d["m_rho"] > 5


def test_a2_slopes_300_draws():
    a = rb.run_a2(300, workers=1)
    slopes = a["delta_regression"]["slopes"]
    assert slopes[0] == pytest.approx(0.0288, rel=0.05)
    assert slopes[1] == pytest.approx(-0.0147, rel=0.08)
    assert slopes[2] == pytest.approx(-11.0, rel=0.05)
    assert a["gate_pass"] and a["sm_stable_fraction"] == 0.0
    assert a["n_no_root"] == 0


def test_a4_two_loop_shift_at_1e6():
    fast = fr.Fast(tl.CENTRAL)
    d1, _, x1, _, _ = tl.v2(fast, 1e6, "1-loop", 2e-10)
    d2, _, x2, _, _ = tl.v2(fast, 1e6, "2-loop", 2e-10)
    de = tl.v2(fast, 1e6, "ode-engine", 2e-10)[0]
    assert de == pytest.approx(float(fr.v2(fast, [1e6])[0]), rel=1e-5)
    assert d2 / d1 - 1 == pytest.approx(0.0316, abs=0.002)
    assert x2 - x1 == pytest.approx(-0.106, abs=0.01)
    assert abs(x2 - x1) > 0.1                                    # the gate of the plan fails


def test_g1_prime_shift_of_the_top_yukawa():
    assert li.lam_i(li.SMASH) == pytest.approx(1.483e11, rel=0.01)
    assert li.lam_i(li.SMASH, 1 - 0.008491) == pytest.approx(6.5e12, rel=0.05)
    assert li.lam_i((171.69,) + li.SMASH[1:]) == pytest.approx(6.5e12, rel=0.10)
