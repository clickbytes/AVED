# Plan M, round 2 (I-0006): a second construction of the r likelihood, as a bracket

Written and committed on 2026-12-09 after `data.py` was run and before `data_r2.py` was run.

## What round 1 showed

Gate M0 passed. The r likelihood frozen in `PLAN.md` (a Gaussian of width 0.009 truncated at zero with its 95 % point at 0.036) has its centre at r = 0.021.
That is a consequence of using only the two numbers of the abstract of arXiv:2110.00483, and it is not the published best fit: it favours r near 0.02 and adds up
to 3.6 to the chi-squared of points with r below 0.01. So the chi-squared values of round 1 that include r overstate the case against small r
(the Einstein end) and for r near 0.02. The numbers "n_s alone" of round 1 are not affected. Round 1 is kept as run.

## Frozen

A second construction at the other extreme: a half-Gaussian centred at r = 0 whose 95 % point is 0.036 (width 0.036/1.960 = 0.01837). It never favours a
non-zero r. The published likelihood lies between the two. `data_r2.py` reports the same table as round 1 with this construction, and for each data set the
statements that hold under both: the window of xi at the Jordan scale (the intersection of the two windows), and whether the Einstein end is beyond
Delta chi-squared = 4 from the grid's best under both.

No gate: this round only brackets. A statement is carried into the records and the seal only if it holds under both constructions or is about n_s alone.

## Reproduce

`python analysis/v06/data_r2.py` (once); `data_r2_output.txt`, `data_r2.json`.
