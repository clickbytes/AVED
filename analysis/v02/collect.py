"""Collects the gates of I-0002 into analysis/v02/results.json and output.txt, as analysis/v02/PLAN.md asks.

It computes nothing: it runs gate A1 (tests/test_mixing.py) and reads the files written by robustness.py (A2, K),
twoloop.py (A4) and lambda_i.py (G1'). Run those first."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FROZEN = "bb4c11e00459ea888c9a97b79240c74c1034746393888c1822c6b2119e05dfcd"   # commit 594d0be, before Amendment 1


def main():
    a1 = subprocess.run([sys.executable, "-m", "unittest", "tests.test_mixing"], cwd=ROOT, capture_output=True, text=True)
    rob = json.loads((HERE / "robustness.json").read_text(encoding="utf-8"))
    two = json.loads((HERE / "twoloop.json").read_text(encoding="utf-8"))
    lam = json.loads((HERE / "lambda_i.json").read_text(encoding="utf-8"))
    engine = subprocess.run(["git", "-C", str(ROOT / "related" / "dessert"), "rev-parse", "--short", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    now = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
    gates = {
        "A1": "pass" if a1.returncode == 0 else "fail",
        "K, prescription II": rob["verdicts"]["K"]["II"],
        "K, prescription I": rob["verdicts"]["K"]["I"],
        "A2": rob["verdicts"]["A2"].lower(),
        "A3": "not run",
        "A4": "pass" if two["passed"] else "fail",
        "G1'": "diagnostic, no tolerance",
    }
    out = dict(plan_sha256_frozen=FROZEN, plan_sha256_with_amendments=now, engine_commit=engine,
               inputs=rob["central"], sigma=rob["sigma"], seed=rob["seed"], gates=gates,
               A2=rob["A2"], K=rob["K"], A4=two, G1prime=lam)
    (HERE / "results.json").write_text(json.dumps(out, indent=1, default=float) + "\n", encoding="utf-8", newline="\n")
    text = [f"I-0002, gates of analysis/v02/PLAN.md (frozen {FROZEN[:12]}, with amendments {now[:12]}); engine {engine}",
            "", "gates: " + "; ".join(f"{k}: {v}" for k, v in gates.items()), "",
            "=== A1 (python -m unittest tests.test_mixing) ===", "\n".join(l for l in a1.stderr.strip().splitlines() if not l.startswith("Ran ")), ""]
    for name in ("robustness_output.txt", "twoloop_output.txt", "lambda_i_output.txt"):
        text += [f"=== {name} ===", (HERE / name).read_text(encoding="utf-8").rstrip(), ""]
    (HERE / "output.txt").write_text("\n".join(text), encoding="utf-8", newline="\n")
    print(json.dumps(gates, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Scale names (erratum of 2026-12-09, I-0004): "prescription I" / presc "I" in this file is the Jordan scale (mu = phi), "II" the Einstein scale
# (mu = phi/Omega); the literature numbers them the other way (S-0024).
