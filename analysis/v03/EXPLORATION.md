# Disclosure: what in analysis/v03 was planned and what was not

`PLAN_onoff.md` (prediction committed in ddfbde2 before the run) covers the first test (C-0019) only. Everything after it was found while
reading the results and was not planned: the e-fold expression of SMASH (efolds.py), the smooth quartic, the check of the end of inflation, the scans of
f_A and of the inputs (corrected.py, fa_scan.py, input_scan.py). The numbers of those scripts were seen before any tolerance was written for them.
They are recorded as exploratory computations (C-0020 to C-0022) with no gate; a gate for each belongs in the plan of the next iteration, written
before it is run again.
