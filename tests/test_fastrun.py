"""analysis/fastrun.py against dessert's own extended.run (the engine of I-0001) and against I-0001's results."""
import sys
import warnings
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
sys.path.insert(0, str(ROOT / "related" / "dessert" / "src"))
warnings.filterwarnings("ignore")
fr = pytest.importorskip("fastrun")
from dessert import extended, matching  # noqa: E402

ROW_A = (172.60, 125.20, 0.1180, 80.3692)


@pytest.fixture(scope="module")
def fast():
    return fr.Fast(ROW_A)


def test_profile_matches_extended_run(fast):
    """Every coupling on the grid, Standard Model and with a jump of 0.0703 at 1e6 GeV, within 1e-6 of extended.run."""
    x0 = np.repeat(np.atleast_2d(matching.start(*ROW_A)[0]), len(fr.MUS), axis=0)
    slow = extended.run(x0, ROW_A[0], fr.MUS, steps=2000, M_J=1e6, dlam=0.0703)["x"][:, :5]
    st = fast.profiles(1e6, 0.0703)[:, :, 0]
    assert np.max(np.abs(st - slow)) < 1e-6
    sm = extended.run(x0, ROW_A[0], fr.MUS, steps=2000)["x"][:, 4]
    assert np.max(np.abs(fast.sm - sm)) < 1e-6


def test_v2_matches_iteration_0_1(fast):
    """delta0** at m_rho 1e5, 1e6, 1e7 as computed with extended.run in I-0001 (analysis/gate/output.txt)."""
    d = fr.v2(fast, [1e5, 1e6, 1e7])
    assert np.allclose(d, [0.05904, 0.07029, 0.08146], rtol=2e-4)


def test_lambda_I_row_A(fast):
    assert fr.lambda_I(fast.sm) == pytest.approx(4.045e10, rel=1e-3)


def test_lambda_I_smash_inputs():
    """G1 of I-0001: at SMASH's inputs (1610.01639 s.5.4) the engine's instability scale is 1.48e11 GeV, not 6.5e12."""
    f = fr.Fast((172.38, 125.09, 0.1185, 80.385))
    assert fr.lambda_I(f.sm) == pytest.approx(1.483e11, rel=2e-3)


def test_fixed_point_one_point(fast):
    """F1 of I-0001: prescription II, xi 0.05, f_A 7e10 GeV converges to m_rho 1.324e6 GeV, delta0** 0.0713."""
    sys.path.insert(0, str(ROOT / "analysis" / "gate"))
    import inflation_xi as inf
    m = 1e6
    for _ in range(30):
        d = fr.v2(fast, m)[0]
        lH, de, lsr, on = fr.valley(fast.profiles(m, d), m, d)
        f = np.where(on[:, 0], (1 - de[:, 0] / lH[:, 0]) * lsr[:, 0], 1.0)
        lamfun = lambda mu: np.interp(np.log(np.clip(mu, fr.MUS[0], fr.MUS[-1])), np.log(fr.MUS), f)
        q = inf.model(0.05, lamfun, "II")[55]
        new = np.sqrt(2 * q["lam0"]) * 7e10
        step, m = abs(np.log(new / m)), new
        if step < 1e-3:
            break
    assert m == pytest.approx(1.324e6, rel=5e-3)
    assert d == pytest.approx(0.0713, abs=2e-4)
