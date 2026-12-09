"""I-0008: the KSVZ quark in the running of the gauge couplings. Reads the record of the frozen run."""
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
V8 = ROOT / "analysis" / "v08"


def test_record_of_the_ksvz_run_keeps_its_failure():
    d = json.loads((V8 / "ksvz.json").read_text(encoding="utf-8"))
    assert d["plan_sha256"] == hashlib.sha256((V8 / "PLAN.md").read_bytes()).hexdigest(), "the plan is not the one the run was made on"
    assert d["gates"] == {"K0": True, "K1": True, "K2": True, "K3": True, "K4": False}, "the failed gate must stay recorded as failed"
    assert not any("err" in o for o in d["runs"]), "V2 kept its solution at every point"
    q = [o for o in d["runs"] if o["m_Q"] is not None]
    j = [o for o in q if o["alpha"] == 0.0]
    assert len(q) == 18 and -0.045 < min(o["dr"] for o in j) and max(o["dr"] for o in j) < -0.014
    assert all(-0.25 < o["in_sigma"] < -0.11 for o in j), "a quarter of a standard error of alpha_s or less, and of the opposite sign"
    assert all(abs(o["dr"]) < 0.002 and abs(o["dn"]) < 0.0001 for o in q if o["alpha"] == 1.0)
    base = {(o["alpha"], o["xi"]): o for o in d["runs"] if o["kind"] == "wrapper" and o["m_Q"] is None}
    assert all(0.00005 < base[(o["alpha"], o["xi"])]["jump"] - o["jump"] < 0.0062 for o in q)
