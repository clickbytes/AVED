"""I-0005: the closed expressions against numbers printed in the literature. Reads the records of the frozen runs and repeats the cheap parts."""
import hashlib
import json
import math
import sys
import unittest
from pathlib import Path

try:
    import numpy  # noqa: F401
    import scipy  # noqa: F401
except ImportError:                                            # pragma: no cover
    raise unittest.SkipTest("numpy and scipy are needed")

ROOT = Path(__file__).resolve().parent.parent
V5 = ROOT / "analysis" / "v05"
sys.path.insert(0, str(ROOT / "analysis" / "explore"))


def _sha(name):
    return hashlib.sha256((V5 / name).read_bytes()).hexdigest()


def test_record_of_the_run_against_the_literature():
    d = json.loads((V5 / "literature.json").read_text(encoding="utf-8"))
    assert d["plan_sha256"] == _sha("PLAN.md"), "the plan is not the one the run was made on"
    assert d["gates"] == dict(H0=True, H1=True, H2=True, H3=True, H4=True, H5=True, I2=False, K1=True)
    a, b = d["hamada"]
    assert abs(a["N_from_2"] - 50) < 0.5 and abs(b["N_from_2"] - 65) < 0.5
    assert abs(a["xi"] / 190 - 1) < 0.02 and abs(b["xi"] / 240 - 1) < 0.02
    assert min(o["margin"] for o in d["k1"]) > 250


def test_record_of_the_second_round_keeps_its_failure():
    d = json.loads((V5 / "table_r2.json").read_text(encoding="utf-8"))
    assert d["plan_sha256"] == _sha("PLAN_i2_r2.md")
    assert d["gate"] is False
    near = [o for o in d["rows"] if o["alpha"] in (0.9, 1.2)]
    assert all(abs(o["dn"]) < 0.002 and abs(o["dr"]) < 0.13 for o in near)


def test_critical_quartic_and_saddle_of_hamada_et_al():
    """lambda_0 ~ 10^-5.5 and phi_0 = 0.73 mu_min for beta_2 = 0.5, c = 1 (arXiv:1408.4864, section V B)."""
    from scipy.optimize import minimize_scalar
    B = 0.5 / (16 * math.pi ** 2) ** 2
    o = minimize_scalar(lambda X: B / 2 * (1 + X * X) * math.log(X) + B * math.log(X) ** 2, bounds=(0.05, 1.0), method="bounded")
    assert abs(math.log10(-o.fun) + 5.5) < 0.1 and abs(o.x - 0.73) < 0.01


def test_first_order_shifts_of_gialamas_et_al():
    """n_s shifts by 2 xi delta/(1 + 6 xi) and r by 4 delta/N (arXiv:2504.06002, its appendix B)."""
    import closed_form as cf
    for xi in (1.0, 100.0):
        n1, r1 = cf.exact(xi, 1e-3, 50)
        n0, r0 = cf.exact(xi, 1e-12, 50)
        assert abs((n1 - n0) / (2 * xi * 1e-3 / (1 + 6 * xi)) - 1) < 0.05
        assert abs((r1 - r0) / (4e-3 / 50) - 1) < 0.08
