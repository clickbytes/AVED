"""Checks of analysis/v02/beta2.py (two-loop scalar beta functions of SMASH)."""

import sys
import unittest
from pathlib import Path

try:
    import numpy as np
except ImportError as e:
    raise unittest.SkipTest(f"analyses need numpy: {e}")

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis" / "v02"))

import beta2  # noqa: E402

K = 16 * np.pi ** 2


def _points():
    rng = np.random.default_rng(12345)
    pts = []
    for _ in range(3):
        g1sq, g2sq, g3sq, ytsq = rng.uniform(0.1, 1.0, 4)
        lam_H, lam_Hs, lam_s = rng.uniform(-0.2, 0.3, 3)
        pts.append((g1sq, g2sq, g3sq, ytsq, lam_H, lam_Hs, lam_s))
    return pts


def test_one_loop_lam_Hsigma():
    for g1sq, g2sq, g3sq, ytsq, lH, lHs, ls in _points():
        got = beta2.beta_lam_Hsigma(g1sq, g2sq, g3sq, ytsq, lH, lHs, ls, loops=1)
        want = (lHs * (12 * lH + 8 * ls + 6 * ytsq - 4.5 * g2sq - 0.9 * g1sq) + 8 * lHs ** 2) / K
        assert np.isclose(got, want, rtol=1e-13, atol=0)


def test_one_loop_lam_sigma():
    for g1sq, g2sq, g3sq, ytsq, lH, lHs, ls in _points():
        got = beta2.beta_lam_sigma(g1sq, g2sq, g3sq, ytsq, lH, lHs, ls, loops=1)
        assert np.isclose(got, (8 * lHs ** 2 + 20 * ls ** 2) / K, rtol=1e-13, atol=0)


def test_one_loop_lam_H_extra():
    for g1sq, g2sq, g3sq, ytsq, lH, lHs, ls in _points():
        got = beta2.beta_lam_H_extra(g1sq, g2sq, g3sq, ytsq, lH, lHs, ls, loops=1)
        assert np.isclose(got, 4 * lHs ** 2 / K, rtol=1e-13, atol=0)


def test_two_loop_structure():
    for g1sq, g2sq, g3sq, ytsq, lH, lHs, ls in _points():
        for q in (-1 / 3, 2 / 3):
            # lam_Hsigma: every surviving two-loop term is proportional to lam_Hs
            b = beta2.two_loop_parts(g1sq, g2sq, g3sq, ytsq, lH, 0.0, ls, q=q)
            assert b[2] == 0.0
            # lam_sigma at lam_Hs = 0: only -240 lam_s^3
            assert np.isclose(b[1], -240 * ls ** 3 / K ** 2, rtol=1e-13, atol=0)
            # lam_H extra at lam_Hs = 0 does NOT vanish: the pure q^2 term survives
            want = (18 / 125) * g1sq ** 2 * q ** 2 * (25 * lH - 6 * g1sq - 10 * g2sq) / K ** 2
            assert np.isclose(b[0], want, rtol=1e-13, atol=0)
            # ... and vanishes with q = 0 as well
            b0 = beta2.two_loop_parts(g1sq, g2sq, g3sq, ytsq, lH, 0.0, ls, q=0.0)
            assert b0[0] == 0.0
        # loops=2 is the sum of the parts
        a = (g1sq, g2sq, g3sq, ytsq, lH, lHs, ls)
        one, two = beta2.one_loop_parts(*a), beta2.two_loop_parts(*a)
        assert np.isclose(beta2.beta_lam_Hsigma(*a), one[2] + two[2], rtol=1e-13, atol=0)
        assert np.isclose(beta2.beta_lam_sigma(*a), one[1] + two[1], rtol=1e-13, atol=0)
        assert np.isclose(beta2.beta_lam_H_extra(*a), one[0] + two[0], rtol=1e-13, atol=0)


def test_arrays_equal_scalars():
    pts = _points()
    cols = [np.array([p[i] for p in pts]) for i in range(7)]
    for f in (beta2.beta_lam_H_extra, beta2.beta_lam_sigma, beta2.beta_lam_Hsigma):
        for loops in (1, 2):
            arr = f(*cols, loops=loops)
            assert arr.shape == (3,)
            for j, p in enumerate(pts):
                assert np.isclose(arr[j], f(*p, loops=loops), rtol=1e-13, atol=0)


def test_typical_point_print():
    a = (0.25, 0.30, 0.40, 0.25, 0.08, -4e-6, 2e-10)
    one, two = beta2.one_loop_parts(*a), beta2.two_loop_parts(*a)
    for name, o, t in zip(("lam_H_extra", "lam_sigma", "lam_Hsigma"), one, two):
        print(f"{name}: one-loop = {o:.6e}  two-loop = {t:.6e}  ratio two/one = {t / o:.6e}")
    assert all(np.isfinite(x) for x in one + two)
