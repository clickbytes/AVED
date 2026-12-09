"""analysis/v02/robustness.py (gates A2 and K of iteration 0.2): reproducibility and a short run of each pipeline."""
import math
import sys
import unittest
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
try:
    import numpy as np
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


def test_draws_reproducible():
    a, b = rb.make_draws(5), rb.make_draws(5)
    assert a.shape == (5, 3)
    assert np.array_equal(a[0], b[0])
    assert np.array_equal(a, rb.make_draws(8)[:5])


def test_a2_pipeline_short():
    a = rb.run_a2(12, workers=1)
    assert a["n_draws"] == 12 and a["n_with_root"] + a["n_no_root"] == 12
    for r in a["first_draws"]:
        if not r["no_root"]:
            assert math.isfinite(r["delta"]) and 0.03 < r["delta"] < 0.12
            assert math.isfinite(r["log10_mustar"])


def test_k_entry_centre_II_xi005():
    combo = [("II", 0.05, rb.FA)]
    # restrict to the one combo for speed
    rb.COMBOS, saved = combo, rb.COMBOS
    try:
        _, _, d = rb.k_job(("centre", rb.CENTRAL, "default"))
        _, _, e = rb.k_job(("centre", rb.CENTRAL, "extended"))
    finally:
        rb.COMBOS = saved
    x, y = d[combo[0]], e[combo[0]]
    assert x["status"] == "ok" and y["status"] == "ok"
    assert abs(y["n_s"] - x["n_s"]) <= 0.002 and abs(y["r"] - x["r"]) <= 0.005
    assert x["pivot_mbar"] < 100 and not x["clipped"]
