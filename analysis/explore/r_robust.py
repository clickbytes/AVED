"""EXPLORATORY: r and n_s of the V2 fixed points against M_t and alpha_s (f_A 7e10 GeV). L0 inputs, as unknown.py."""
import sys, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent)); warnings.filterwarnings("ignore")
import closure as cl

if __name__ == "__main__":
    C = [(p, xi, 7e10) for p in ("I", "II") for xi in (0.03, 0.1, 0.3, 1.0)]
    for mt in (171.99, 172.57, 173.15):
        for a in (0.1171, 0.1189):
            res = cl.fixed_points(C, inputs=(mt, 125.20, a, 80.3692))
            s = "  ".join(f"{p}{xi}: ns {r['path'][-1][3]:.4f} r {r['path'][-1][4]:.4f}" if r["converged"] else f"{p}{xi}: --"
                          for (p, xi, _), r in zip(C, res))
            print(f"M_t {mt} a_s {a}: {s}")
