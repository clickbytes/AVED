"""Test 'V2 on / off' (analysis/v03/PLAN_onoff.md): one point of each prescription."""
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
sys.path.insert(0, str(ROOT / "analysis" / "v03"))
warnings.filterwarnings("ignore")
oo = pytest.importorskip("onoff")
import fastrun as fr  # noqa: E402


@pytest.fixture(scope="module")
def fast():
    return fr.Fast(oo.CENTRAL, mus=fr.extended_grid(300 * fr.MBAR))


def test_prescription_II_does_not_see_the_portal(fast):
    ref, v2, hi = (oo.point(fast, "II", 0.1, s) for s in (0.0, 1.0, 1.5))
    assert abs(v2["n_s"] - ref["n_s"]) < 0.0005 and abs(hi["n_s"] - v2["n_s"]) < 0.0005
    assert abs(hi["r"] / v2["r"] - 1) < 0.02
    assert v2["m_rho"] / hi["m_rho"] > 2


def test_prescription_I_depends_on_the_portal(fast):
    a, b = oo.point(fast, "I", 0.1, 1.0), oo.point(fast, "I", 0.1, 1.2)
    assert a["n_s"] - b["n_s"] > 0.002 and b["r"] / a["r"] < 0.7


def test_below_the_threshold_there_is_no_inflation(fast):
    assert oo.point(fast, "II", 0.1, 0.8)["status"].startswith("no inflation")
