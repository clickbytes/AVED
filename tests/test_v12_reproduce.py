"""Gates of iteration I-0012 (analysis/v12): the outside numbers of the H-001 prompt (sections 3.1, 3.2) in AVED's own model."""
import hashlib
import json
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
for p in ("analysis", "analysis/gate", "analysis/v03"):
    sys.path.insert(0, str(ROOT / p))
warnings.filterwarnings("ignore")
fr = pytest.importorskip("fastrun")
V12 = ROOT / "analysis" / "v12"
OUT = json.loads((V12 / "reproduce.json").read_text(encoding="utf-8"))


def test_the_plan_is_the_frozen_one():
    sha = hashlib.sha256((V12 / "PLAN.md").read_bytes()).hexdigest()
    assert OUT["plan_sha256"] == sha and sha in (V12 / "reproduce.py").read_text(encoding="utf-8")


def test_every_gate_of_part_a_passed_as_recorded():
    assert OUT["gates"] == {"A1": True, "A2": True, "A3": True}
    assert all(v["passed"] for v in OUT["A1"].values())
    cells = [r[c] for r in OUT["A"] for c in ("jordan_running", "jordan_const", "einstein_running")]
    assert len(cells) == 15 and all(c["passed"] for c in cells)
    assert all(r["beta_passed"] for r in OUT["A"])


def test_delta0_and_mu_star_at_1e6_recomputed():
    fast = fr.Fast((172.60, 125.20, 0.1180, 80.3692))
    d = float(fr.v2(fast, [1e6])[0])
    _, mu = fr.valley_min(fast, [1e6], [d])
    assert abs(d - 0.07029) < 5e-6 and abs(mu[0] / 2.11e15 - 1) < 0.01


def test_the_node_artifact_and_the_smooth_quartic():
    """C-0056: linear interpolation of the quartic between grid nodes spikes eta at an isolated pivot."""
    import closure as cl
    import efolds as ef
    import inflation_xi as inf
    fast = fr.Fast((172.60, 125.13, 0.1180, 80.3625))
    d0 = float(fr.v2(fast, [1e6])[0])
    lH, de, lsr, on = fr.valley(fast.profiles([1e6], d0), [1e6], d0, fast.mus)
    lin = inf.model(0.1, cl._lamfun(lH, de, lsr, on, 0, fast.mus), "I")[60]["n_s"]
    cub = inf.model(0.1, ef.lamfun_cubic(lH, de, lsr, on, 0, fast.mus), "I")[60]["n_s"]
    assert lin > 1.0 and 0.975 < cub < 0.985
