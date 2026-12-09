# Analysis guide

How a reader reproduces each number. Every calculation the records or the manuscript quote has a row here: the claim, the script, its inputs, the command and what a run verifies. For a new or revised calculation, update its row in the same change.

## Rules for a calculation

- **Every random computation takes an explicit seed**, written in the script and in the iteration's method.
- **A table is written by its script and never typed.** A test regenerates it and compares it with the saved file; where a second implementation can check the result, it checks the newly generated table, not the saved one.
- **A figure that displays data is generated from the data**, not drawn.
- **An input records where it came from**: its source, its version or access date, and a checksum. Inputs that are not committed are listed in [`data/inputs.tsv`](../data/inputs.tsv).
- **A number is quoted with its denominator, its unit and its date.** A number with a time in it names what the time was.
- **Examples and self-tests are labelled as such**, and a missing input is named, not worked around.

## Guide

One table row per calculation, with these columns: the claim, the script, its inputs, the command, and what a run verifies.

| claim | script | inputs | command | what a run verifies |
| --- | --- | --- | --- | --- |
| C-0052 | `analysis/v11/grid.py` | `analysis/explore/forward.py` (unchanged), the engine `related/dessert`, `analysis/v06/grid.json` (the seal's grid); central inputs, no random numbers | `python analysis/v11/grid.py` | the 44 points of both branches and both c0; at c0 = 0.0204 the 22 points equal the sealed grid to 0.0005 in n_s and 1 % in r |
| C-0053, C-0054 | `analysis/v11/compare.py` | `analysis/v11/grid.json`; the data values as read in arXiv:2512.05108, 2503.14452, 2503.14454, 2110.00483 (S-0027, S-0031, S-0009), typed in the script with their places | `python analysis/v11/compare.py` | sigma in n_s, joint chi-squared with the BICEP/Keck half-Gaussian, the kill lines; `tests/test_v11_frame.py` regenerates both outputs byte for byte |
| C-0055, C-0056, C-0057 | `analysis/v12/reproduce.py` | the engine `related/dessert`, `analysis/fastrun.py`, `analysis/gate/inflation_xi.py`, `analysis/v03/efolds.py`; the inputs of the H-001 prompt (S-0032) and AVED's central inputs; no random numbers | `python analysis/v12/reproduce.py` | the outside numbers of sections 3.1 and 3.2 against AVED's model, gated (plan `analysis/v12/PLAN.md`), and AVED's choices one at a time |
| C-0059 | `analysis/v14/running.py`, `analysis/v14/addendum.py` | `analysis/explore/forward.py` (unchanged), `analysis/gate/inflation_xi.py`, `analysis/explore/alpha_scan.py`, the engine `related/dessert`; central inputs; no random numbers | `python analysis/v14/running.py`, then `python analysis/v14/addendum.py` | the gates G1, G2 of `analysis/v14/PLAN.md`, the running over the wedge, and the second addendum byte for byte |


## Simulations

A simulation lives in `simulations/<model>/` with a README that states the question it answers, its parameters, the command and the check. Report what the model shows and how sensitive that is to its parameters separately from empirical support: a simulation changes the status of no observation.
