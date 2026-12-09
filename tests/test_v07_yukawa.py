"""I-0007: the V2 root against the neutrino Yukawas. Reads the records of the frozen runs and guards the addendum to the seal."""
import hashlib
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

try:
    import numpy  # noqa: F401
    import scipy  # noqa: F401
except ImportError:                                            # pragma: no cover
    raise unittest.SkipTest("numpy and scipy are needed")

ROOT = Path(__file__).resolve().parent.parent
V7 = ROOT / "analysis" / "v07"
ADD = ROOT / "sealed" / "ADDENDUM-2026-12.md"
PTS = ["0.0,0.1", "0.0,1.0", "1.0,0.1", "1.0,1.0"]


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _run(name, plan):
    d = json.loads((V7 / name).read_text(encoding="utf-8"))
    assert d["plan_sha256"] == _sha(V7 / plan), "the plan is not the one the run was made on"
    return d


def test_record_of_the_existence_scan():
    a, b = _run("yukawa.json", "PLAN.md"), _run("yukawa_r2.json", "PLAN_r2.md")
    assert all(a["gates"][k] for k in ("A0", "A1", "A2", "A3", "C1", "B0", "B1"))
    assert b["gates"]["R1"] is True and b["gates"]["R2"] is True
    for p in PTS:
        e = [b["end"][f"{p},{c}"] for c in ("1", "30", "300")]
        q = [b["pert"][f"{p},{c}"] for c in ("1", "30", "300")]
        assert e[0] >= e[1] >= e[2] and 0.0129 < e[2] < 0.0134 and 0.0159 < e[0] < 0.0169
        assert all(x < y for x, y in zip(q, e)) and 0.0104 < q[2] < 0.0111
    smash = [o["y4_smash"] for o in a["masses"] if o["fa"] == 7e10 and o["cut"] == "300"]
    assert len(smash) == 4 and all(0.031 < y < 0.036 for y in smash)


def test_record_of_the_sky_keeps_its_failure():
    b = _run("yukawa_r2.json", "PLAN_r2.md")
    assert b["gates"]["R3"] is False, "the failed gate must stay recorded as failed"
    j = sorted([o for o in b["sky"] if o["alpha"] == 0.0 and o["xi"] == 0.1], key=lambda o: o["y4"])
    assert -0.12 < min(o["dr"] for o in j) < -0.11 and j[-1]["dr"] > 0.3
    k = [o for o in b["sky"] if o["alpha"] == 0.0 and o["xi"] == 1.0]
    assert max(o["n_s"] for o in k if o["y4"] <= 0.004) < 0.986 < min(o["n_s"] for o in k if o["y4"] >= 0.006)
    assert 0.996 < max(o["n_s"] for o in k) < 0.998
    assert all(abs(o["dr"]) < 0.005 and abs(o["dn"]) < 0.0002 for o in b["sky"] if o["alpha"] == 1.0)
    a = _run("yukawa.json", "PLAN.md")
    assert all(0.7 < o["fall_solved"] / o["fall_kept"] < 1.15 for o in a["resolved"])


def test_record_of_the_neutrino_masses():
    a, b = _run("yukawa.json", "PLAN.md"), _run("yukawa_r2.json", "PLAN_r2.md")
    assert abs(a["smash"]["hier"] - 0.3) < 0.01 and abs(a["smash"]["degen"] - 0.8) < 0.02 and -46 < a["smash"]["g_ratio"] < -44
    s = [o for o in b["spectrum"] if o["which"] == "pert"]
    assert len(s) == 8 and not any(o["vanilla"] for o in b["spectrum"])
    assert 3.6e7 < min(o["M1_at_9"] for o in s) < 3.7e7 and 3.0e8 < max(o["M1_at_9"] for o in s) < 3.1e8
    assert 1.19 < min(o["x"] ** 0.5 for o in s) and max(o["x"] ** 0.5 for o in s) < 2.41


def test_addendum_has_the_recorded_hash_and_is_reproduced():
    row = re.search(r"\| ADDENDUM-2026-12\.md \| (\S+) \| ([0-9a-f]{40}) \| ([0-9a-f]{64}) \|", (ROOT / "sealed" / "README.md").read_text(encoding="utf-8"))
    assert row and row.group(3) == _sha(ADD), "the addendum was changed after it was hashed"
    before = ADD.read_bytes()
    try:
        subprocess.run([sys.executable, "analysis/v07/addendum.py"], cwd=ROOT, check=True, capture_output=True)
        assert ADD.read_bytes() == before, "the result files no longer give the addendum"
    finally:
        ADD.write_bytes(before)
