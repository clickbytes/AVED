"""I-0011: the closed-form n_s of the valley (analysis/explore/forward.py, closed_form.py, C-0033) against a finite difference.

n_s = 1 - 2 eps + d ln(eps)/dN with N counted before the end of inflation. In the closed form this is
n_s = 1 - 2 eps + [xi (1+x)^2 g / (x (1+kx))] * [2 g'/g + 4x/(1+x) - 2 - 2kx/(1+kx)], with g' = dg/d ln(phi) and the bracket
equal to d ln(eps)/d ln(phi), that is TWICE d ln(eps)/d ln(x), x = xi phi^2/Mbar^2. Written with d ln(eps)/d ln(x) and the same prefactor
the expression is wrong by that factor 2 (0.9875 for 0.9782 at xi = 0.1, Jordan scale). It was so in a spoken summary of 2026-12-09, not in the code;
this test makes sure the factor cannot go missing in the code unnoticed."""
import math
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
for p in ("analysis", "analysis/v03", "analysis/explore"):
    sys.path.insert(0, str(ROOT / p))
warnings.filterwarnings("ignore")
fw = pytest.importorskip("forward")
cf = pytest.importorskip("closed_form")

CASES = [(0.1, 0.0, 1.04e15), (1.0, 0.0, 2.97e14), (1.0, 1.0, 4.4e14), (0.1, 0.5, 1.04e15)]      # xi, alpha, mu*


def _pieces(xi, alpha, xs, c0=fw.C0):
    k = 1 + 6 * xi
    lnmu = lambda x: 0.5 * math.log(x / xi) + math.log(fw.M) - 0.5 * alpha * math.log1p(x)      # noqa: E731
    w = lambda x: 1 - alpha * x / (1 + x)                                                       # noqa: E731
    g = lambda x: 4 / (1 + x) + (2 / (lnmu(x) - xs) - c0) * w(x)                                 # noqa: E731
    eps = lambda x: xi * g(x) ** 2 * (1 + x) ** 2 / (2 * x * (1 + k * x))                        # noqa: E731
    dNdx = lambda x: (1 + k * x) / (2 * xi * (1 + x) ** 2 * g(x))                                # noqa: E731
    return eps, dNdx, g


@pytest.mark.parametrize("xi,alpha,mu", CASES)
def test_n_s_is_one_minus_two_eps_plus_dln_eps_dN(xi, alpha, mu):
    xs = math.log(mu)
    q = fw.slow_roll(xi, alpha, xs)
    x = q["x"]
    eps, dNdx, g = _pieces(xi, alpha, xs)
    h = 1e-5 * x
    dlne_dx = (math.log(eps(x + h)) - math.log(eps(x - h))) / (2 * h)
    assert abs(q["n_s"] - (1 - 2 * eps(x) + dlne_dx / dNdx(x))) < 1e-5
    assert abs(q["eps"] - eps(x)) < 1e-12


@pytest.mark.parametrize("xi,alpha,mu", CASES)
def test_the_bracket_is_dln_eps_dlnphi_and_the_missing_factor_2_would_show(xi, alpha, mu):
    xs = math.log(mu)
    x = fw.slow_roll(xi, alpha, xs)["x"]
    eps, dNdx, g = _pieces(xi, alpha, xs)
    k = 1 + 6 * xi
    h = 1e-5 * x
    dlne_dlnphi = 2 * x * (math.log(eps(x + h)) - math.log(eps(x - h))) / (2 * h)               # d ln eps/d ln phi = 2 d ln eps/d ln x
    gp = 2 * x * (g(x + h) - g(x - h)) / (2 * h)                                                # dg/d ln phi
    bracket = 2 * gp / g(x) + 4 * x / (1 + x) - 2 - 2 * k * x / (1 + k * x)
    assert abs(bracket - dlne_dlnphi) < 1e-5 * max(1.0, abs(bracket))
    n_s = 1 - 2 * eps(x) + xi * (1 + x) ** 2 * g(x) / (x * (1 + k * x)) * bracket
    wrong = 1 - 2 * eps(x) + xi * (1 + x) ** 2 * g(x) / (x * (1 + k * x)) * bracket / 2
    q = fw.slow_roll(xi, alpha, xs)
    assert abs(n_s - q["n_s"]) < 1e-5 and abs(wrong - q["n_s"]) > 1e-3
