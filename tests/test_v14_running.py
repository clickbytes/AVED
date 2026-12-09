"""Gates and the addendum of iteration I-0014 (analysis/v14): the running of the spectral index across the wedge."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
V14 = ROOT / "analysis" / "v14"
OUT = json.loads((V14 / "running.json").read_text(encoding="utf-8"))
ADDENDUM_SHA = "4373ab5dcb1dac1d45251e17268e2d48e1c169cf8b28bcfc30d105f16135a978"


def test_the_plan_is_the_frozen_one():
    sha = hashlib.sha256((V14 / "PLAN.md").read_bytes()).hexdigest()
    assert OUT["plan_sha256"] == sha and sha in (V14 / "running.py").read_text(encoding="utf-8")


def test_both_gates_passed_as_recorded():
    assert OUT["gates"] == {"G1": True, "G2": True}
    assert all(g["passed"] for g in OUT["G1"] + OUT["G2"])
    assert max(abs(g["method"] - g["numerical"]) for g in OUT["G2"]) < 1e-5


def test_the_running_on_the_wedge():
    G = [p for p in OUT["grid"] if "run" in p]
    assert len(G) == 242
    for c in (0.0204, 0.0222):
        v = [p["run"] for p in G if p["c0"] == c]
        assert -0.00065 < min(v) and max(v) < -0.00036
    j = {p["xi"]: p["run"] for p in G if p["c0"] == 0.0204 and p["alpha"] == 0.0}
    e = {p["xi"]: p["run"] for p in G if p["c0"] == 0.0204 and p["alpha"] == 1.0}
    assert max(abs(j[x] - e[x]) for x in j) < 0.00025


def test_the_addendum_is_sealed_and_regenerated_byte_for_byte():
    f = ROOT / "sealed" / "ADDENDUM-2026-12-b.md"
    before = f.read_bytes()
    assert hashlib.sha256(before).hexdigest() == ADDENDUM_SHA
    subprocess.run([sys.executable, "analysis/v14/addendum.py"], cwd=ROOT, check=True)
    assert f.read_bytes() == before
