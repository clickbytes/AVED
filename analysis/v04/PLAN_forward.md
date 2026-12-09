# Plan: a hold-out test of the forward model of the V2 valley

Written and committed on 2026-12-09 before the run. The script asserts the SHA-256 of this file.

## Question

Does the chain "V2 gives mu*; the tilt is 2/L - C0 with L = ln(mu/mu*); slow roll in closed form" (`analysis/explore/forward.py`) predict
n_s and r of the numerical calculation (`analysis/explore/alpha_scan.py`, the corrected setup of C-0020 and C-0021) at points it was not built on?

## What was seen before this plan (disclosure)

The forward model was built and compared on 121 points, all at the central inputs (M_t 172.60, M_h 125.13, alpha_s 0.1180) and f_A = 7e10 GeV:
n_s within 0.0001, r within 0.9 %. The constant C0 = 0.0204 was read off `analysis/explore/shape.py` (24 profiles: six input sets, four resident
masses). No comparison of the forward model with the numerical one was made at any other inputs or any other f_A.

## Frozen

- `C0 = 0.0204`; nothing in `forward.py` or `alpha_scan.py` changes after this commit.
- Hold-out sample: 60 points from `numpy.random.default_rng(20261212)`, drawn in this order per point: M_t ~ N(172.60, 0.54), M_h ~ N(125.13, 0.11),
  alpha_s ~ N(0.1180, 0.0009), xi log-uniform in [0.03, 1], alpha uniform in [0, 1], f_A log-uniform in [3e10, 3e11] GeV.
- A point where the numerical calculation returns no inflation, or where either calculation raises, is counted and listed, and counts as a miss
  unless both fail.

## Gates

| gate | passes if |
| --- | --- |
| H1 | at least 57 of 60 points (95 %) have abs(n_s forward - n_s numerical) <= 0.0005 and abs(r forward / r numerical - 1) <= 0.03 |
| H2 | every point has abs(dn_s) <= 0.0015 and abs(dr/r) <= 0.08 |
| H3 | the tilt s of the forward model is within 0.005 of the numerical tilt at every point |

## What each outcome means

- All pass: the forward model is a result (a claim with status computed and this plan as evidence), and C-0032 and C-0033 are no longer
  exploratory in what they say about the map from the inputs to (n_s, r) at a given alpha. Nothing about alpha itself follows.
- H1 or H2 fails: C0 is not universal, or the hyperbola with an offset is not enough away from the central inputs. The numbers after the failed
  gate are exploratory; the misses are analysed against L and the inputs; no tolerance is loosened.
- H3 fails with H1 passing: the agreement in n_s and r is partly accidental and is reported as such.

## Reproduce

`python analysis/v04/holdout.py`, output in `analysis/v04/holdout_output.txt` and `analysis/v04/holdout.json`.
