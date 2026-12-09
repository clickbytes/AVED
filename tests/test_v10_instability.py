"""I-0010: the Standard Model instability scale, lambda = 0 against lambda_eff = 0 (analysis/v10/PLAN.md). Recomputes."""
import math
import sys
import unittest
from pathlib import Path

try:
    import numpy  # noqa: F401
except ImportError:                                            # pragma: no cover
    raise unittest.SkipTest("numpy is needed")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis" / "v10"))
import instability as ins  # noqa: E402


def test_gates_against_buttazzo_reference_point():
    """G1, G2: Lambda_lambda ~ 2 x 10^9.5 and Lambda_I(lambda_eff) ~ 13 x 10^9.5 GeV (1307.3536 eq. 67, s.4.3), tol 0.3."""
    l, e = ins.scales(ins.BUTTAZZO)
    assert abs(l - (9.5 + math.log10(2))) <= 0.3
    assert abs(e - (9.5 + math.log10(13))) <= 0.3


def test_definition_does_not_close_the_smash_gap():
    """At SMASH's inputs lambda_eff = 0 is 0.79 decades above lambda = 0 and still 0.85 below SMASH's 6.5e12 GeV."""
    l, e = ins.scales(ins.SMASH)
    assert abs(l - 11.171) < 0.005 and abs(e - 11.959) < 0.005
    assert math.log10(6.5e12) - e > 0.5
