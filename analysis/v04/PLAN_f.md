# Plan F (I-0004): the forward model on a profile with the two-loop portal

Written and committed on 2026-12-09 before the run. `gates_f.py` asserts the SHA-256 of this file.

## Question

Gate A4 of I-0002 failed: with two-loop running of the portal and of the singlet quartic the V2 jump rises by about 3 % and mu* moves (C-0016).
Does the forward model (mu* from the profile, tilt 2/L - 0.0204, closed slow roll) still give the numerical n_s and r when the profile is the
two-loop one, with the same constant?

## Seen before this plan

C-0016 and C-0024 (central inputs: jump +2.8 to +3.6 %, n_s -0.00015, r -0.0005). The smoke test of the script at the central inputs, xi = 0.1,
Jordan scale: forward against numerical on the two-loop profile -0.0000 in n_s and -0.2 % in r; jump x 1.030; mu* x 0.796; n_s -0.0001 and
r -2.1 % against the one-loop profile; tilt over (2/L - 0.0204) 0.997 and 0.999 at L = 8 and 10.

## Frozen

24 points from `numpy.random.default_rng(20261221)`: M_t ~ N(172.60, 0.54), M_h ~ N(125.13, 0.11), alpha_s ~ N(0.1180, 0.0009), xi log-uniform
in [0.03, 1], alpha uniform in [0, 1]; f_A = 7e10 GeV. For each point the resident mass and the singlet quartic at it are those of the one-loop
fixed point (`alpha_scan.point`) and are kept; the two-loop V2 jump is found by `analysis/v02/twoloop.py::v2` (bracket 0.02 to 0.13); points
where either solver refuses are counted and left out. `gates_f.py` and the files it imports do not change after this commit.

## Gates

| gate | passes if |
| --- | --- |
| F1 | at every computed point, on the two-loop profile, the forward model is within 0.0005 in n_s and 3 % in r of the numerical calculation |
| F2 | reported, not a gate: the ratios two-loop over one-loop of the jump and of mu*, the shifts of n_s and r, and the tilt over (2/L - 0.0204) at L = 8 and 10 |

## What each outcome means

F1 passes: the chain holds at two loops with the same constant; the failure of A4 moves mu* and nothing else in the chain. F1 fails: the constant
depends on the loop order and the predictions carry that spread; the repair is a plan with the constant re-read on two-loop profiles.

## Reproduce

`python analysis/v04/gates_f.py` (once); `gates_f_output.txt`, `gates_f.json`.
