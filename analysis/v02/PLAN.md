# Plan of iteration 0.2 (I-0002): do the numbers the map would stand on survive our own more accurate calculations?

Written and committed on 2026-12-09 before any gate of this iteration is run. Its SHA-256 is recorded in the commit that freezes it and in `results.json`. Amendments are dated sections below; nothing above them is edited.

## Seen before this plan (not predictions)

Exploratory scans of 2026-12-09 (`analysis/explore/`, C-0014, Q-0009): δ₀** and μ* against m_ρ and their fits; slopes of δ₀** in M_t, M_h, α_s at 172.57/125.20/0.1180; a 300-draw scan with input uncertainties from memory (δ₀** 0.057–0.082, μ* 4 × 10¹⁴–1.3 × 10¹⁶ GeV, the Standard Model unstable in 300 of 300); n_s and r of the fixed points on the default grid at six input points, with the pivot of prescription I at 24–31 M̄_P. The facts files of the first wave (`analysis/facts/`) were read before this plan; no gate below had been run.

## Instrument and inputs

- Engine: `related/dessert` at 4e3de7d through `analysis/fastrun.py` and `analysis/closure.py` (bit-identical to `tests/golden/`); inflation code `analysis/gate/inflation_xi.py` unchanged (A_s = 2.1 × 10⁻⁹, N = 55).
- Central inputs and uncertainties, from `analysis/facts/inputs_and_literature.md` (PDG 2026 summary tables, listing-page level): M_t = 172.60 ± 0.27 GeV (direct), M_h = 125.13 ± 0.11 GeV, α_s(M_Z) = 0.1180 ± 0.0009, M_W = 80.3625 GeV (fixed). Gaussian, uncorrelated. Seed 20261210.
- Default grid: 361 points, 300 GeV to 30 M̄_P. Extended grid: `fastrun.extended_grid(300 * MBAR)`, the same points continued with the same step.

## Gates

| gate | what | statistic | tolerance | if it fails |
|---|---|---|---|---|
| A1 | mixing angle of C-0013 against the exact angle of the tree-level mass matrix (`tests/test_mixing.py`) | θ_exact/θ_formula − 1 at five points | 1 % | C-0013 corrected |
| K | fixed points at f_A = 7 × 10¹⁰ GeV, ξ ∈ {0.05, 0.1, 0.3, 1}, both prescriptions, on the default and on the extended grid, at the central inputs and at the four corners defined below | change of n_s and of r between the grids, per point | ≤ 0.002 and ≤ 0.005 | the point's default-grid numbers were artefacts of the grid end |
| A2 | 2000 draws: δ₀** and μ* at m_ρ = 10⁶ GeV; linear regression of δ₀** on (M_t, M_h, α_s) | slopes against C-0014's (+0.028 /GeV, −0.015 /GeV, −11 per unit) | each within 15 % | C-0014's slopes replaced by the regression's |
| A3 | one-loop threshold correction to δ | — | — | **not run**: no closed-form one-loop matching of the Higgs quartic was found in the sources read (facts file, item 4); it becomes a task. No formula is derived here without a source or a proof record. |
| A4 | two-loop terms in the running of λ_Hσ and λ_σ above m_ρ (SMASH Appendix), at m_ρ = 10⁵, 10⁶, 10⁷ GeV, central inputs | change of log₁₀ μ* and of δ₀** | \|Δ log₁₀ μ*\| < 0.1 (δ₀** reported, relative change expected below 2 %) | C-0014's μ* fit redone with two-loop running |
| G1' | diagnostic, no tolerance: the facts file shows SMASH defines Λ_I as this project does (zero of the running quartic) but matches at lower order (one-loop electroweak and three-loop QCD for y_t, two-loop effective potential for λ, two-loop running). Reported: the relative shift of y_t²(M_t) in the engine that moves its Λ_I at SMASH's inputs to 6.5 × 10¹² GeV | — | — | — |

K's corner points: (M_t, α_s) = (172.60 ± 0.54, 0.1180 ∓ 0.0009) and (172.60 ± 0.54, 0.1180 ± 0.0009), M_h central (two standard deviations of M_t, one of α_s; the exploratory scan used similar corners). K is reported per point; the verdict for prescription I is "robust" if every central-input point passes, "robust only at the centre" if corners fail, "artefact" if central points fail. For every point the pivot scale μ/M̄_P is printed. A point whose pivot exceeds 200 M̄_P or whose N = 55 is not reached is reported as such.

What K cannot decide: whether running read at μ above M̄_P means anything. That is a decision (Q-0009, part 2), taken after the result: predictions whose pivot lies above a stated μ_max are reported as outside the model's validity.

## Outputs

`analysis/v02/output.txt`, `analysis/v02/results.json` (each gate with pass/fail/not run, this plan's SHA-256, the engine commit, the inputs). Commands: `python analysis/v02/robustness.py` (A2, K), `python analysis/v02/twoloop.py` (A4), `python analysis/v02/lambda_i.py` (G1'), `python -m unittest tests.test_mixing` (A1).

## What each outcome means

- K robust: the prescription-I numbers of I-0001 are properties of the model as computed, and the open issue is only physical validity above M̄_P. K artefact: the row "prescription I: n_s 0.971–0.983, r ≈ 0.03" is withdrawn from every table.
- A2 within 15 %: C-0014 becomes a result of this plan at the sourced inputs. Otherwise its slopes are replaced.
- A4 below 0.1: the one-loop portal running is adequate for the map. Otherwise the map of 0.3 uses two-loop running.
- G1': if the needed shift of y_t² is of the size of the corrections SMASH's matching leaves out (to be compared with the literature in the record, not here), C-0011 is explained as a difference of matching; if it is much larger, it stays unexplained.

## Amendment 1 (2026-12-09, after the freeze at bb4c11e0..., before any gate was run)

Nothing above is changed. Disclosure only: after the freeze the author pasted a handoff report of another assistant (`reviews/2026-12-09-handoff-sessions-7-9-december.md`). It holds results that overlap two gates, computed with the parent code on the same engine: its A1 (the mixing angle of C-0013 against numerical diagonalisation, agreement better than 2 × 10⁻⁶) and its A4 (at m_ρ = 10⁶ GeV, one input varied at a time around 172.60/125.20/0.1180: ∂δ₀**/∂M_t = +0.0284 per GeV, ∂δ₀**/∂M_h = −0.0144 per GeV, ∂δ₀**/∂α_s = −10.75; log₁₀ μ* moving by ∓0.87 per ±0.5 GeV of M_t). Gates A1 and A2 of this plan are therefore not blind to those numbers; their tolerances and statistics stay as frozen. Gates K, A4 (two-loop portal) and G1' have no counterpart in the report.
