# Plan C (I-0004): second hold-out test of the forward model

Written and committed on 2026-12-09 before the run. `holdout_r2.py` asserts the SHA-256 of this file.

## Why a second run

The first run (`PLAN_forward.md`, `holdout_output.txt`, `READING.md`) agreed on 59 of 59 comparable points, but its script counted a point where
both calculations fail as a miss, against the plan's own rule, and printed two gates as failed. The rule is written here without room for that.

## Seen before this plan

The first run in full (60 points, seed 20261212): worst differences 0.0002 in n_s, 2.1 % in r, 0.0018 in the tilt; one point refused by both.
The 121 points at the central inputs. After the first run the V2 solver was changed to refuse where it has no root (package B, commit ad3a87a);
over 2000 input draws it refuses 0.65 %.

## Frozen

- `C0 = 0.0204` in `analysis/explore/forward.py`; `forward.py`, `alpha_scan.py`, `fastrun.py` and `efolds.py` do not change after this commit.
- Sample: 200 points from `numpy.random.default_rng(20261214)`, per point in this order: M_t ~ N(172.60, 0.54), M_h ~ N(125.13, 0.11),
  alpha_s ~ N(0.1180, 0.0009), xi log-uniform in [0.03, 1], alpha uniform in [0, 1], f_A log-uniform in [3e10, 3e11] GeV.
- Each point falls in exactly one class: **comparable** (both calculations return n_s and r), **refused** (both fail), **mismatch** (one returns
  a result and the other does not).

## Gates

| gate | passes if |
| --- | --- |
| H0 | no mismatch, and at most 10 of 200 points refused |
| H1 | at least 95 % of the comparable points have abs(dn_s) <= 0.0005 and abs(dr/r) <= 0.03 |
| H2 | every comparable point has abs(dn_s) <= 0.0015 and abs(dr/r) <= 0.08 |
| H3 | every comparable point has the forward tilt within 0.005 of the numerical tilt |

## What each outcome means

All pass: the forward model is confirmed on points fixed in advance and C-0034 stands with this run as its evidence. Any fails: the package stops;
the misses are analysed against L, alpha, xi and the inputs; a repair (a second constant in the tilt, 2/L - c0 - c1 L) is a new plan in a new file.

## Reproduce

`python analysis/v04/holdout_r2.py` (once); `holdout_r2_output.txt`, `holdout_r2.json`. `--smoke` runs three points of another seed and writes nothing.
