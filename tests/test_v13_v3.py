"""I-0013 (T-0022 a, b): the general FOUNDATION V3 reduces to V1 and V2, and the exponent of the tilt is the order of the zero.

V3: for fields with squared magnitudes a_i >= 0 and the quartic V4 = a^T Lambda a, min over mu of [min over the simplex of a^T Lambda(mu) a] = 0.
With V = lambda_H/4 h^4 + lambda_Hsigma/2 h^2 rho^2 + lambda_sigma/4 rho^4 and a = (h^2, rho^2), Lambda = (1/4) [[lambda_H, lambda_Hsigma], [lambda_Hsigma, lambda_sigma]]."""
import math
import unittest

try:
    import numpy as np
except ImportError as e:
    raise unittest.SkipTest(f"needs numpy: {e}")


def simplex_min_2(p, q, s, n=200001):
    a = np.linspace(0.0, 1.0, n)
    return float(np.min(p * a * a + 2 * q * a * (1 - a) + s * (1 - a) ** 2))


def test_two_fields_with_a_negative_portal_give_v2():
    rng = np.random.default_rng(20261209)
    worst = 0.0
    for _ in range(2000):
        lh, ls = rng.uniform(0.01, 1.0, 2)
        lhs = -rng.uniform(0.0, 1.2) * math.sqrt(lh * ls)               # both signs of det Lambda
        p, q, s = lh / 4, lhs / 4, ls / 4
        closed = (p * s - q * q) / (p + s - 2 * q)                      # interior minimum, a* = (s - q)/(p + s - 2q) in (0, 1)
        a_star = (s - q) / (p + s - 2 * q)
        assert 0 < a_star < 1
        worst = max(worst, abs(simplex_min_2(p, q, s) - closed))
        lt = lh - lhs ** 2 / ls                                          # lambda_tilde_H
        assert math.copysign(1, closed) == math.copysign(1, lt) or abs(lt) < 1e-12
        assert abs(closed - (ls / 4) * lt / (4 * (p + s - 2 * q))) < 1e-12  # min = lambda_sigma lambda_tilde_H / (16 (p+s-2q))
    assert worst < 1e-9


def test_one_field_and_a_non_negative_portal_give_v1():
    """With lambda_Hsigma >= 0 the minimum over the simplex is not min(lambda_H, lambda_sigma), but it is zero exactly when one of them is:
    the zero set of V3 is that of V1. One field: the simplex is a point and the minimum is lambda_H/4."""
    for lh, ls, lhs in ((0.13, 0.4, 0.05), (0.02, 0.3, 0.0), (0.5, 0.01, 0.2)):
        p, q, s = lh / 4, lhs / 4, ls / 4
        assert 0 < simplex_min_2(p, q, s) <= min(p, s) + 1e-15
    for ls, lhs in ((0.4, 0.05), (0.01, 0.2)):
        assert abs(simplex_min_2(0.0, lhs / 4, ls / 4)) < 1e-15       # lambda_H = 0: on the boundary


def test_the_exponent_of_the_tilt_is_the_order_of_the_zero():
    L = np.array([1e-3, 1e-2, 0.1, 0.3])
    for a, b, c in ((0.7, 0.2, -0.1), (2.0, -1.0, 0.5), (1e-3, 4e-4, 1e-5)):
        m = lambda x: a * x * x + b * x ** 3 + c * x ** 4               # noqa: E731
        h = 1e-7
        d = (np.log(m(L + h)) - np.log(m(L - h))) / (2 * h)
        c0 = -b / a                                                       # d ln m/dL = 2/L + b/a + (2c/a - b^2/a^2) L + O(L^2)
        k1 = 2 * c / a - (b / a) ** 2
        assert np.all(np.abs(d - (2 / L - c0) - k1 * L) < 3 * (abs(b / a) ** 3 + abs(b * c) / a ** 2 + 1) * L * L + 1e-5)
    m4 = lambda x: 0.5 * x ** 4 + 0.1 * x ** 5                            # noqa: E731
    x = 1e-3
    assert abs((math.log(m4(x + 1e-9)) - math.log(m4(x - 1e-9))) / 2e-9 - 4 / x) < 1.0   # degenerate tangency: 4/L
