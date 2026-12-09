# Plan of I-0012: the outside numbers of the H-001 prompt, sections 3.1 and 3.2, in AVED's own model

Frozen before any run of `analysis/v12/reproduce.py`. The script checks the SHA-256 of this file.

## What is reproduced

The prompt (`reviews/2026-12-09-h001-full-prompt-v1.md`) prints, from code outside this repository (`analysis/outside/nowe-repo-f8e7e8b/`):

- 3.1: delta0** = 0.05904, 0.07029, 0.08146 and mu* = 8.0e15, 2.1e15, 6.2e14 GeV at m_rho = 1e5, 1e6, 1e7 GeV;
- 3.2, at m_rho = 1e6 and N* = 56.5 (interpolated between 55 and 60): n_s and r in three columns (Jordan scale with running, Jordan scale with a constant quartic, Einstein scale with running) at xi = 0.03, 0.05, 0.07, 0.10, 0.15; at the Jordan pivot lambda_H, delta, lambda_tilde and beta_eff = d ln lambda_tilde / d ln mu (0.177 to 0.179).

Disclosure: before this plan the outside code itself was run once on the pinned engine for 3.1 and gave the printed numbers (T-0024, 2026-12-09). Nothing of 3.2 has been run here.

## Part A: the same inputs and the same choices, AVED's code (gated)

Inputs of the prompt: M_t 172.60, m_h 125.20, alpha_s 0.1180, M_W 80.3692. Engine: `analysis/fastrun.py` (`Fast`, `v2`, `valley`, default grid of 361 scales from 300 GeV to 30 reduced Planck masses). Inflation: `analysis/gate/inflation_xi.py::model`, which makes the same choices as the outside code (end of inflation at the first slow-roll point from small fields, N* fixed, A_s 2.1e-9), with the quartic from `analysis/closure.py::_lamfun`. N* = 56.5 by linear interpolation of the results at 55 and 60, as the prompt does. beta_eff by `numpy.gradient` of ln(lambda_H - delta) on the grid, read at mu = phi of the Jordan pivot by linear interpolation in ln mu.

Gates (fixed now, from section 4 item 3 of the prompt):

- A1: delta0** within 0.0005 of the printed value at each of the three m_rho; mu* within a factor 10^(1/40) (one grid step of the 361-point grid is a factor 1.087; the tolerance is half of it, rounded up to one-fortieth of a decade, 5.9 %).
- A2: each of the 30 printed n_s within 0.0005; each of the 30 printed r within 3 % (relative).
- A3: beta_eff within 3 % of the printed range at each xi (inside [0.177 x 0.97, 0.179 x 1.03]).

If a gate fails: stop, record the failure, and find which side is wrong by running the outside code (copy in `analysis/outside/`) on the same engine, point by point. A repair is a new plan, `PLAN_r2.md`; at most two rounds.

## Part B: AVED's own choices (readings, not gated)

The same table with, one change at a time: (1) AVED's central inputs (m_h 125.13, M_W 80.3625); (2) the end of inflation on the plateau (C-0020); (3) N* from SMASH's expression with the corrected constant (`analysis/v03/efolds.py::model_smash`, C-0021, C-0042). Reported as differences from Part A. Also: the closed form 2/L - c0 at the Jordan pivot against beta_eff (the prompt says about 2 %).

## Outputs

`analysis/v12/reproduce.py` writes `analysis/v12/reproduce.json` and `analysis/v12/reproduce_output.txt`; `tests/test_v12_reproduce.py` checks the plan hash, the gates as recorded, and regenerates nothing heavy.
