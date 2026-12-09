# Reading of the hold-out run (written after it)

The run was made once, on the frozen plan (`PLAN_forward.md`, SHA-256 b65b7672...). `holdout_output.txt` is kept as printed.

**A disagreement between the script and the plan.** The script printed `H1 PASS, H2 FAIL, H3 FAIL`. The plan says that a point where both
calculations fail is listed and is not a miss. One of the 60 points is such a point (M_t 171.84, M_h 125.22, alpha_s 0.1201, xi 0.55,
alpha 0.97, f_A 1.6e11): neither calculation produced a profile. The script's lines for H2 and H3 compare the number of points within
tolerance (59) with 60, not with the 59 comparable ones; that is an error in the script, made before the run, against the rule of the plan.
Read by the plan's own rule: H1 59 of 60 (needs 57), H2 59 of 59, H3 59 of 59, worst dn_s 0.0002, dr/r 2.1 %, ds 0.0018.
The printed verdict stands in the output file; this note is the reading, and the claim (C-0034) states both.

**The point that failed.** At these inputs (top mass 1.4 sigma low, strong coupling 2.4 sigma high) the Standard Model is almost stable
(instability scale 9e15 GeV) and the V2 solver returns a jump of 0.18 to 0.20, far from the 0.06 to 0.09 of every other point; the profile
then holds non-finite values. This is a limit of the V2 solver (its bracket), not of the forward model, and it is task T-0018.

Nothing was rerun and no tolerance was changed.
