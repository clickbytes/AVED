"""I-0011 (Q-0019): the two frame branches against the data, and the kill lines. Reads the records of the run, regenerates them and guards the prediction."""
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
V11 = ROOT / "analysis" / "v11"
PRED_SHA = "f2e05dab0d5b03d7376c0b7abe41bd51b19cf82399daf795bca9eefa756298ad"


def _load(name):
    return json.loads((V11 / name).read_text(encoding="utf-8"))


def test_prediction_is_the_text_that_was_committed():
    """The prediction section of I-0011 is the one committed before the run (b57b9e1); the scripts assert the same hash."""
    t = (ROOT / "iterations" / "I-0011.md").read_text(encoding="utf-8")
    m = re.search(r"## Prediction, written before the result\n(.*?)\n## Method", t, re.S)
    assert hashlib.sha256(m.group(1).encode()).hexdigest() == PRED_SHA
    assert _load("grid.json")["prediction_sha256"] == PRED_SHA and _load("compare.json")["prediction_sha256"] == PRED_SHA


def test_method_reproduces_the_seal_at_the_first_c0():
    """The method check of the prediction: at c0 = 0.0204 the grid equals the sealed grid to 0.0005 in n_s and 1 % in r."""
    g = _load("grid.json")
    assert g["method_check"] is True and len(g["points"]) == 44
    seal = {(o["alpha"], round(o["xi"], 9)): o for o in json.loads((ROOT / "analysis" / "v06" / "grid.json").read_text(encoding="utf-8"))["new"] if "err" not in o}
    for o in g["points"]:
        if o["c0"] == 0.0204:
            s = seal[(o["alpha"], round(o["xi"], 9))]
            assert abs(o["n_s"] - s["n_s"]) < 5e-4 and abs(o["r"] / s["r"] - 1) < 0.01


def test_ranges_and_the_c0_band():
    c = _load("compare.json")
    J, E = c["ranges"]["Jordan"], c["ranges"]["Einstein"]
    assert [round(v, 4) for v in J["n_s"]] == [0.9702, 0.9855] and [round(v, 4) for v in J["r"]] == [0.0256, 0.0345]
    assert [round(v, 4) for v in E["n_s"]] == [0.9644, 0.9653] and [round(v, 4) for v in E["r"]] == [0.0040, 0.0209]
    assert c["c0_band"]["max_dn"] < 0.0002
    assert -0.031 < min(c["c0_band"]["dr"]["Jordan"]) < -0.029 and -0.006 < max(c["c0_band"]["dr"]["Jordan"]) < -0.004
    assert abs(min(c["c0_band"]["dr"]["Einstein"])) < 1e-3 and abs(max(c["c0_band"]["dr"]["Einstein"])) < 1e-3


def test_distances_in_sigma_split_by_bao():
    """Einstein: under 1.5 sigma from the CMB without BAO, 2.9 to 3.4 sigma from every set with DESI. Jordan: at most 1.2 sigma from all."""
    rows = {r["label"].split(" [")[0]: r for r in _load("compare.json")["n_s_alone"]}
    assert len(rows) == 7
    for k, r in rows.items():
        assert r["Jordan"] <= 1.2
        if r["bao"] == "none":
            assert r["Einstein"] <= 1.5, k
        else:
            assert 2.9 <= r["Einstein"] <= 3.4, k
    assert round(rows["CMB-SPA"]["Einstein"], 2) == 1.40 and round(rows["CMB-SPA + DESI"]["Einstein"], 2) == 3.38


def test_joint_reading():
    """With BAO the Einstein branch is beyond Delta chi2 = 4 of the best Jordan point; without it neither is, except Planck PR3, where the Jordan branch is."""
    J = _load("compare.json")["joint"]
    for j in J:
        bao = j["label"] not in ("Planck PR3", "P-ACT", "CMB-SPA")
        if bao:
            assert j["delta"] > 4, j["label"]
        elif j["label"] == "Planck PR3":
            assert j["delta"] < -4
        else:
            assert abs(j["delta"]) < 4, j["label"]


def test_kill_lines():
    c = _load("compare.json")
    K = {(k["sigma"], k["k"]): k for k in c["kill_lines_n_s"]}
    assert round(K[(0.0025, 3)]["einstein_above"], 4) == 0.9728 and round(K[(0.003, 3)]["einstein_above"], 4) == 0.9743
    assert round(K[(0.0025, 3)]["jordan_below"], 4) == 0.9627 and round(K[(0.003, 3)]["jordan_below"], 4) == 0.9612
    crossed = sorted(x["label"].split(" [")[0] for x in c["einstein_line_by_set"] if x["killed_k3"])
    assert crossed == ["CMB-SPA + DESI", "P-ACT-LB2 (DESI DR2)"]
    assert all(x["bao"] != "none" for x in c["einstein_line_by_set"] if x["killed_k3"])


def _close(a, b, rel=1e-9):
    """Equal as numbers within rel (floating-point noise differs between platforms); equal as everything else."""
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(_close(a[k], b[k], rel) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(_close(x, y, rel) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        return abs(a - b) <= rel * max(1.0, abs(a), abs(b))
    return a == b


def _text(path):
    """The printed table with the sign of a printed zero removed: -0.00000 and +0.00000 are one number."""
    return re.sub(r"[+-](0\.0+%?)(?=\s|$)", r"\1", Path(path).read_text(encoding="utf-8"), flags=re.M)


def _rerun(script, outputs):
    before = {o: (V11 / o).read_text(encoding="utf-8") for o in outputs}
    saved = {o: (_load(o) if o.endswith(".json") else _text(V11 / o)) for o in outputs}
    subprocess.run([sys.executable, str(V11 / script)], cwd=ROOT, check=True, capture_output=True)
    return saved, {o: (_load(o) if o.endswith(".json") else _text(V11 / o)) for o in outputs}, before


def test_tables_are_regenerated_by_their_scripts():
    """A table is written by its script: a rerun gives the saved numbers (to 1e-9; the sign of a printed zero is noise), and the printed table text is the same."""
    for script, outs in (("grid.py", ["grid_output.txt", "grid.json"]), ("compare.py", ["compare_output.txt", "compare.json"])):
        saved, new, _ = _rerun(script, outs)
        for o in outs:
            assert _close(saved[o], new[o]) if o.endswith(".json") else saved[o] == new[o], (script, o)
