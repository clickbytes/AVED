"""C-0014: the fits of the V2 threshold and of the touching scale, and the slopes in the Standard Model inputs."""
import sys
import unittest
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
try:
    import numpy as np
    import pytest  # noqa: F401
    import scipy  # noqa: F401
except ImportError as e:
    raise unittest.SkipTest(f"analyses need numpy, scipy and pytest: {e}")
if not (ROOT / "related" / "dessert" / "src" / "dessert").is_dir():
    raise unittest.SkipTest("analyses need the engine clone related/dessert")
sys.path.insert(0, str(ROOT / "analysis"))
warnings.filterwarnings("ignore")
import fastrun as fr  # noqa: E402

MS = np.logspace(4, 8, 17)
L = np.log10(MS / 1e6)


def scan(mt=172.57, mh=125.20, a=0.1180):
    f = fr.Fast((mt, mh, a, 80.3692))
    d = fr.v2(f, MS)
    lH, de, _, on = fr.valley(f.profiles(MS, d), MS, d)
    mu = fr.MUS[np.argmin(np.where(on, lH - de, np.inf), axis=0)]
    return d, mu


def test_delta_fit():
    d, _ = scan()
    assert np.max(np.abs(0.0696 + 0.0110 * L - d)) < 1.2e-3


def test_mu_star_fit():
    _, mu = scan()
    assert np.max(np.abs(15.38 - 0.54 * L - np.log10(mu))) < 0.06


def test_delta_slopes():
    d0 = scan()[0][8]
    assert (scan(mt=173.07)[0][8] - d0) / 0.5 == pytest.approx(0.028, abs=0.003)
    assert (scan(mh=125.70)[0][8] - d0) / 0.5 == pytest.approx(-0.015, abs=0.002)
    assert (scan(a=0.1190)[0][8] - d0) / 0.001 == pytest.approx(-11.2, abs=1.0)
