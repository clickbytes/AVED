"""I-0006: the e-folds, the data, the ingredients and the seal. Reads the records of the frozen runs and guards the sealed file."""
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
V6 = ROOT / "analysis" / "v06"
SEAL = ROOT / "sealed" / "PREDICTIONS-2026-12.md"


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _run(name, plan):
    d = json.loads((V6 / name).read_text(encoding="utf-8"))
    assert d["plan_sha256"] == _sha(V6 / plan), "the plan is not the one the run was made on"
    return d


def test_sealed_file_has_the_recorded_hash():
    row = re.search(r"\| PREDICTIONS-2026-12\.md \| (\S+) \| ([0-9a-f]{40}) \| ([0-9a-f]{64}) \|", (ROOT / "sealed" / "README.md").read_text(encoding="utf-8"))
    assert row and row.group(3) == _sha(SEAL), "the sealed file was changed after it was sealed"


def test_generator_still_writes_the_sealed_bytes():
    before = SEAL.read_bytes()
    try:
        subprocess.run([sys.executable, "analysis/v06/seal.py"], cwd=ROOT, check=True, capture_output=True)
        assert SEAL.read_bytes() == before, "the result files no longer give the sealed predictions"
    finally:
        SEAL.write_bytes(before)


def test_record_of_the_efold_grid():
    d = _run("grid.json", "PLAN.md")
    assert d["gate"] is True and abs(d["shift"] + 0.525) < 0.005 and len(d["new"]) == 121
    dn = [n["n_s"] - o["n_s"] for o, n in zip(d["old"], d["new"])]
    assert -0.0004 < min(dn) and max(dn) < -0.0001


def test_record_of_the_data_comparison():
    a, b = _run("data.json", "PLAN.md"), _run("data_r2.json", "PLAN_m_r2.md")
    assert a["gate"] is True and 0.020 < a["r_centre"] < 0.022
    out = {s["name"]: s["einstein_out_both"] for s in b["sets"]}
    assert out == {"Planck 2018": False, "P-ACT": False, "P-ACT-LB": True, "P-ACT-LB, DESI DR2": True, "CMB-SPA + DESI": True}
    w = {s["name"]: s["window_both"] for s in b["sets"]}
    assert w["Planck 2018"] is None and 0.04 < w["P-ACT-LB"][0] < w["P-ACT-LB"][1] < 0.09


def test_record_of_the_ingredients_keeps_its_failures():
    a, b = _run("ingredients.json", "PLAN.md"), _run("ingredients_r2.json", "PLAN_o2_r2.md")
    assert a["gates"] == {"O1": True, "O2a": False, "O2b": False, "O2c": True}
    assert b["gates"] == {"O2a-r": True, "O2c-r": True, "O2d-r": True}
    j = [o for o in b["o2"] if o["alpha"] == 0.0 and o["xi"] == 0.1 and "dr" in o]
    assert len(j) == 5 and -0.12 < min(o["dr"] for o in j) < -0.10
    assert all(abs(o["dr"]) < 0.005 for o in b["o2"] if o["alpha"] == 1.0 and "dr" in o)
    assert 4.0 < a["o4"]["rows"][0]["in_sigma"] < 4.6 and 0.3 < a["o4"]["rows"][2]["in_sigma"] < 0.5
