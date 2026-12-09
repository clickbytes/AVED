"""I-0009: the forward model on profiles changed by alpha_s, the KSVZ quark and the Yukawas. Reads the record of the frozen run."""
import hashlib
import json
import unittest
from pathlib import Path

try:
    import numpy  # noqa: F401
    import scipy  # noqa: F401
except ImportError:                                            # pragma: no cover
    raise unittest.SkipTest("numpy and scipy are needed")

ROOT = Path(__file__).resolve().parent.parent
V9 = ROOT / "analysis" / "v09"


def test_record_of_the_account_keeps_its_failures():
    d = json.loads((V9 / "account.json").read_text(encoding="utf-8"))
    assert d["plan_sha256"] == hashlib.sha256((V9 / "PLAN.md").read_bytes()).hexdigest(), "the plan is not the one the run was made on"
    assert d["gates"] == {"E1": True, "E2": True, "E3": True, "E4": False, "E5": False}, "the failed gates must stay recorded as failed"
    g, y = d["gauge"], d["yukawa"]
    assert len(g) == 12 and all(abs(c["fixed"]["r"] / c["r"] - 1) < 0.016 and abs(c["fixed"]["n_s"] - c["n_s"]) < 0.0002 for c in g)
    assert all(0.020 < c["c0"] < 0.023 for c in g)
    c0 = [c["c0"] for c in y if c["xi"] == 0.1]
    assert all(a > b for a, b in zip(c0[1:-1], c0[2:])) and c0[0] > 0.020 and c0[-1] < -0.014, "c0 falls along y4 and changes sign"
    last = [c for c in y if c["y4"] == 0.012]
    assert all(c["local"]["r"] / c["r"] - 1 < -0.2 for c in last) and all(abs(c["local"]["r"] / c["r"] - 1) < abs(c["fixed"]["r"] / c["r"] - 1) for c in last)
