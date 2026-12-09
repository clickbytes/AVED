#!/usr/bin/env python3
"""One entry point for the whole repository. Standard library only.

    python build.py            validate, then write every generated file
    python build.py --check    validate, and compare the generated files with the sources; writes nothing
    python build.py --test     run every test suite, each as its own process; stops at the first that fails

Order matters: validate before building, because a build from invalid sources
produces a document that looks finished and is not.
"""

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))

# Each suite is its own process and only its exit code is read. Never pipe one
# through a filter: a pipe returns the exit code of the filter.
SUITES = [
    ("validator and tools", ["-m", "unittest", "discover", "-s", "tests", "-t", "."]),
    ("release", ["tools/release.py", "--self-test"]),
    ("init", ["init.py", "--self-test"]),
    # The analyses' tests are pytest functions, which unittest discovery skips without a word; they run here.
    ("analyses", ["-m", "pytest", "-q", "-p", "no:cacheprovider", "tests/test_fastrun.py", "tests/test_pq_window.py", "tests/test_fits.py", "tests/test_v02_beta2.py", "tests/test_v02_robustness.py", "tests/test_v02_gates.py", "tests/test_v03_onoff.py", "tests/test_v03_corrected.py", "tests/test_v04_gates.py", "tests/test_v05_literature.py", "tests/test_v06_seal.py", "tests/test_v07_yukawa.py", "tests/test_v08_ksvz.py", "tests/test_v09_account.py", "tests/test_v10_instability.py", "tests/test_v11_frame.py", "tests/test_ns_closed_form.py", "tests/test_v12_reproduce.py", "tests/test_v13_v3.py", "tests/test_v14_running.py"]),
]


def analyses_available():
    """The analyses' suite needs packages and a local clone that the framework itself does not."""
    if not os.path.isdir(os.path.join(ROOT, "related", "dessert", "src", "dessert")):
        return False
    probe = subprocess.run([sys.executable, "-c", "import numpy, scipy, pytest"], cwd=ROOT, capture_output=True)
    return probe.returncode == 0


def run(label, args):
    print("\n=== %s ===" % label, flush=True)
    return subprocess.run([sys.executable] + args, cwd=ROOT).returncode


def main(argv):
    if argv == ["--check"]:
        return run("validate and compare", ["tools/check.py"])
    if argv == ["--test"]:
        for label, args in SUITES:
            if label == "analyses" and not analyses_available():
                print("\n=== %s ===\nskipped: needs numpy, scipy, pytest and the engine clone related/dessert" % label)
                if os.environ.get("AVED_REQUIRE_ANALYSES") == "1":
                    # The pipeline sets this: there a skipped suite is a failure, so that it cannot pass as green (T-0020).
                    print("\nFAILED: %s (skipped where AVED_REQUIRE_ANALYSES=1 requires it)" % label)
                    return 1
                continue
            code = run(label, args)
            if code:
                print("\nFAILED: %s" % label)
                return code
        print("\nevery suite passed")
        return 0
    if argv:
        print(__doc__)
        return 1
    code = run("validate", ["tools/check.py", "--no-generated"])
    if code:
        return code
    code = run("generate", ["tools/generate.py"])
    if code:
        return code
    return run("compare", ["tools/check.py"])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
