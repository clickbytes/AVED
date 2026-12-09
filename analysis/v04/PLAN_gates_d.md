# Plan D (I-0004): the exploratory statements of C-0029 to C-0032 under gates

Written and committed on 2026-12-09 before the run. `gates_d.py` asserts the SHA-256 of this file.

## Seen before this plan

C-0029 (Planck test at the central inputs, xi 0.05 and 0.1: 2 % of the n_s shift survives a cut at 1.22e19 GeV); C-0030 and C-0031 (grids at the
central inputs: low edge of the wedge at xi = 1; running of the index -0.00036 to -0.00063); C-0032 and `shape.py` (20 fixed points and 24 profiles);
the first hold-out run, whose 59 points include two with r above 0.036 (0.0402 and 0.0361, both at low alpha with inputs away from the centre) and
two near the low edge (n_s 0.9733, r 0.0076; n_s 0.9721, r 0.0071), both above it. So the upper limit r = 0.034 of C-0031 is known not to hold away
from the central inputs, and gate D2 is written with that knowledge.

**Seen in the smoke test of the script** (seeds 1, 2, 3; two points per part; written before the hash was fixed): D1 gave surviving shares of
+0.023 and +0.148, so one of two points is over the 0.10 of gate D1. The gate is kept as it was written in the prediction of I-0004 (committed
at 15b59cc, before this was seen); it is now expected to fail at some points, and this plan says so before the run. The other parts of the smoke
test were inside their gates (running differing by 0.0002; tilt ratio 0.994 to 1.006; two wedge points far above the low edge).

## Frozen

Inputs everywhere: M_t ~ N(172.60, 0.54), M_h ~ N(125.13, 0.11), alpha_s ~ N(0.1180, 0.0009); xi log-uniform in [0.03, 1]; f_A = 7e10 GeV.
Points where the V2 solver refuses are counted and left out. No file of `analysis/` outside `analysis/v04/` changes after this commit.

- **D1, Planck test.** 40 points, seed 20261215, Jordan scale (alpha = 0). For each: the fixed point; n_s with the quartic frozen above
  1.22e19 GeV; n_s at the Einstein scale with the same profile. Surviving share = (n_s cut - n_s Einstein) / (n_s Jordan - n_s Einstein).
- **D2, wedge.** 300 points, seed 20261216, alpha uniform in [0, 1]. The low edge is the line through the central-input points at xi = 1 of
  `analysis/explore/alpha_band_output.txt` (n_s, r) = (0.9656, 0.0039), (0.9709, 0.0055), (0.9751, 0.0074), (0.9784, 0.0095), (0.9807, 0.0118),
  (0.9826, 0.0145), (0.9838, 0.0171), (0.9848, 0.0200), (0.9853, 0.0228), (0.9857, 0.0256), (0.9858, 0.0288), interpolated linearly in n_s, held
  constant below 0.9656.
- **D3, running of the index.** The 40 points of D1, at alpha = 0 and alpha = 1.
- **D4, hyperbola.** 40 profiles, seed 20261217, m_rho log-uniform in [5e5, 5e7] GeV. At L = 6, 8, 10, 12 (where inside the grid) the tilt of the
  valley factor, dln(f)/dL from `shape.py`, against 2/L - 0.0204.

## Gates

| gate | passes if |
| --- | --- |
| D1 | at every point with n_s Jordan - n_s Einstein > 0.003 the surviving share is below 0.10 in absolute value |
| D2a | no point with n_s >= 0.9725 has r < 0.006 |
| D2b | every point has r >= 0.85 times the low edge at its n_s |
| D2c | no point has n_s > 0.9875 |
| D2d | at most 8 % of the points have r > 0.036 (reported with the alpha and inputs of those points) |
| D3 | abs(running at alpha 0 - running at alpha 1) < 0.001 at every point, and both within 0.001 of -2/N^2 |
| D4 | the tilt is within 3 % of 2/L - 0.0204 at every profile and every L listed |

## What each outcome means

A gate that passes turns its claim from exploratory to a result of this plan (a note in the claim with this file as evidence). A gate that fails:
its claim gets status `refuted` and a new claim states what the run shows; D2d failing means the upper side of the wedge is not a bound at all
and only the low edge is kept. No tolerance is changed after the run.

## Reproduce

`python analysis/v04/gates_d.py` (once); `gates_d_output.txt`, `gates_d.json`. `--smoke` runs two points per part with other seeds and writes nothing.
