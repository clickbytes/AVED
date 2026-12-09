"""Write tests/golden/extended_run.json: dessert's extended.run (the engine of I-0001, ~25 s) at the points the
fast driver is checked against, so that the routine tests need not rerun it. AVED_SLOW=1 makes the tests recompute it.
    python analysis/golden_extended.py"""
import json
import subprocess
import sys
import warnings
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "related" / "dessert" / "src"))
sys.path.insert(0, str(ROOT / "analysis"))
warnings.filterwarnings("ignore")
from dessert import extended, matching  # noqa: E402
from fastrun import MUS  # noqa: E402

ROW_A = (172.60, 125.20, 0.1180, 80.3692)


def compute():
    x0 = np.repeat(np.atleast_2d(matching.start(*ROW_A)[0]), len(MUS), axis=0)
    jump = extended.run(x0, ROW_A[0], MUS, steps=2000, M_J=1e6, dlam=0.0703)["x"][:, :5]
    smr = extended.run(x0, ROW_A[0], MUS, steps=2000)["x"][:, :5]
    return dict(jump_1e6_0p0703=jump.tolist(), sm=smr.tolist())


if __name__ == "__main__":
    out = compute()
    out["engine_commit"] = subprocess.run(["git", "-C", str(ROOT / "related" / "dessert"), "rev-parse", "HEAD"],
                                          capture_output=True, text=True).stdout.strip()
    p = ROOT / "tests" / "golden" / "extended_run.json"
    p.write_text(json.dumps(out, indent=0), encoding="utf-8")
    print("written", p)
