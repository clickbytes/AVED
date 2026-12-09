# Plan I2, round 2 (I-0005): Table 1 of arXiv:2305.16208 with the pivot at its printed field value

Written and committed on 2026-12-09 after the run of `PLAN.md` and before `table_r2.py` was run. Tolerances as in round 1.

## What round 1 showed

Gate I2 failed: with the tilt taken as s0 (1 - alpha), the row alpha = 0.8 is off by +0.0034 in n_s (limit 0.003) and +29 % in r (limit 25 %); the row 1.3 by
+0.0028 and +25 %. Every row of the table has now been seen against that form. The misses grow away from alpha = 1 and are all of one sign.

## What is changed, and why (reasoned before any computation of it)

The factor 1 - alpha is the limit of w = 1 - alpha x/(1+x) for x = xi phi^2/M_0^2 going to infinity. The table prints phi at N = 57 and xi at mu_c, so x is known
for each row: about 76 at alpha = 1.0, 44 at 0.8, 173 at 1.3. Then w is 0.218 at alpha = 0.8 (not 0.2) and -0.293 at 1.3 (not -0.3): a larger pull at 0.8 and a
smaller one at 1.3, both in the direction of the misses. No number was computed with it.

## Frozen

s = s0 (1 - alpha x/(1+x)) with x = xi(mu_c) phi(57)^2 / M_0^2 from the printed columns, M_0 = 1e10 GeV; the plateau form of round 1 otherwise. N and s0 are fitted
together on the n_s of the rows 1.0 and 1.1 (two numbers, two unknowns).

| gate | passes if |
| --- | --- |
| I2r | the rows alpha = 0.8 and 1.3 are within 0.003 in n_s and 25 % in r |

Reported: every row. The rows were all seen in round 1, so what is new here is only the model; a pass is weaker evidence than a first-round pass would have been.

## What each outcome means

Pass: the dependence on alpha of that paper's table is the dependence of the tilt through w(x), near alpha = 1. Fail: the plateau form with one constant tilt does
not describe that table beyond about 0.2 from alpha = 1, and no further repair is tried (the couplings of each row differ, and the paper's potential has one-loop constants this form does not have).

## Reproduce

`python analysis/v05/table_r2.py` (once); `table_r2_output.txt`, `table_r2.json`.
