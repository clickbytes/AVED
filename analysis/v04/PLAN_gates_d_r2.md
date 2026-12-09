# Plan D, round 2 (I-0004): repair of the failed gates D1 and D4

Written and committed on 2026-12-09 before the run. `gates_d_r2.py` asserts the SHA-256 of this file. Round 1 (`PLAN_gates_d.md`,
`gates_d_output.txt`) stands as run: D1 and D4 failed, the other five gates passed. No tolerance of round 1 is changed; this plan tests narrower
or different statements on new samples.

## What round 1 showed (all of it seen before this plan)

- D1: the share of the n_s shift that survives a cut at 1.22e19 GeV was +0.019 to +0.273 over 40 points; by xi: 0.02 to 0.04 for xi below 0.15,
  0.03 to 0.06 for 0.15 to 0.3, 0.05 to 0.12 for 0.3 to 0.6, 0.10 to 0.27 for 0.6 to 1 (correlation with ln xi 0.71). Reading: at large xi a good
  part of the e-folds is spent with mu below the cut, where the quartic still runs; that changes the relation between N and the field and moves the pivot.
- D4: 148 of 149 values of the tilt over (2/L - 0.0204) were within 0.981 to 1.012; one was 0.9688, at L = 6 on a profile with mu* = 3.3e17 GeV
  (M_t 171.38), next to where the V2 solver refuses. For mu* below 1e16 GeV all 141 values were within 0.993 to 1.012.

**Seen in the smoke test of the script** (seeds 11 and 12, two points per part, before the hash was fixed): the forward model with the cut within
0.0000 in n_s and 0.1 % in r of the numerical one at two points with xi below 0.15; surviving shares 0.027 and 0.036; seven tilt ratios from 0.9955 to 1.0057.

## Frozen

Inputs as in round 1; f_A = 7e10 GeV; the cut is 1.22e19 GeV. `analysis/v04/forward_cut.py` (the forward model with the tilt set to zero above the
cut) and every file of `analysis/explore/` do not change after this commit. Points refused by the V2 solver are counted and left out.

- **D1r, the cut explained.** 60 points, seed 20261218, Jordan scale, xi log-uniform in [0.03, 1]. For each: the numerical calculation with the
  quartic frozen above the cut (as in round 1) and the forward model with the cut, with mu* taken from the profile at the Jordan-scale fixed point.
- **D4r, the hyperbola where V2 is not at the edge.** 80 profiles, seed 20261219, m_rho log-uniform in [5e5, 5e7] GeV; values at L = 6, 8, 10, 12.

## Gates

| gate | passes if |
| --- | --- |
| D1r-a | at every point the forward model with the cut is within 0.0005 in n_s and 3 % in r of the numerical calculation with the cut |
| D1r-b | at every point with xi <= 0.15 the surviving share is below 0.06 |
| D1r-c | the surviving share rises with xi: its rank correlation with xi is above 0.5 |
| D4r-a | for every profile with mu* below 1e16 GeV the tilt is within 3 % of 2/L - 0.0204 at every L listed |
| D4r-b | reported, not a gate: the range of the ratio for mu* at or above 1e16 GeV, and how many profiles that is |

## What each outcome means

All pass: C-0029 is replaced by a claim that says how much survives as a function of xi and why, and the hyperbola claim is stated with its domain
(mu* below 1e16 GeV). D1r-a failing means the survival is not understood by the forward model and the Planck test stays a number without an
explanation. A further failure is the second and last repair round for that gate.

## Reproduce

`python analysis/v04/gates_d_r2.py` (once); `gates_d_r2_output.txt`, `gates_d_r2.json`. `--smoke`: two points per part, other seeds, writes nothing.
