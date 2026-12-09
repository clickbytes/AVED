# Disclosure: what in analysis/v03 was planned and what was not

`PLAN_onoff.md` (prediction committed in ddfbde2 before the run) covers the first test (C-0019) only. Everything after it was found while
reading the results and was not planned: the e-fold expression of SMASH (efolds.py), the smooth quartic, the check of the end of inflation, the scans of
f_A and of the inputs (corrected.py, fa_scan.py, input_scan.py). The numbers of those scripts were seen before any tolerance was written for them.
They are recorded as exploratory computations (C-0020 to C-0022) with no gate; a gate for each belongs in the plan of the next iteration, written
before it is run again.

## Check of the inflation code against the large-xi limit (2026-12-09)

With a constant quartic and xi = 100 to 10000, prescription II, the inherited `inflation_xi.model` gives n_s = 0.9650 and r = 0.0035 at N = 55 (0.9616, 0.0042 at N = 50;
0.9678, 0.0030 at N = 60), and `efolds.model_smash` gives n_s = 0.9656, r = 0.0034 at N = 56.07. The leading formulas 1 - 2/N and 12/N^2 give 0.9636 and 0.0040 at N = 55;
they are the first term of an expansion and the exact end of inflation shifts N by about 3. The values 0.965 and 0.0035 at N = 55 are the ones usually quoted for
Higgs and Starobinsky inflation; this is from memory of the literature, not from a source read here, and no tolerance was set. It is a plausibility check, not a validation.

**Erratum on names, 2026-12-09 (I-0004):** in this file "prescription I" means the Jordan scale (mu = phi) and "prescription II" the Einstein scale (mu = phi/Omega). The literature numbers them the other way (S-0024: its prescription I is the Einstein-frame scale). No number of this file changes.
