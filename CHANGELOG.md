# Changelog

What changed in what a reader is given, by version. Every entry says which way it cut for the hypothesis: `[for]`, `[against]` or `[neutral]`. A reader is told to weigh the authors' judgement by that ratio, and `python research.py stat` counts it. An entry says what was overturned, not only what was added.

Version numbers: `0.Y.Z`, where `Y` is the iteration and `Z` an erratum to it. Whether the formulation in HYPOTHESIS.md changed is not in the number: a decision record says so, and [VERSIONS.md](VERSIONS.md) shows it. `1.0.0` is reserved for the first formulation with explicit assumptions, its core claims derived, and at least one falsifiable prediction that was not put in by hand. Tooling and rules take no number. A version is in progress until this file has a section for it.

## Unreleased

- [neutral] Closure formulas: under V2, lam_Hsigma = -sqrt(delta/2) m_rho/f_A and the scalar-Higgs mixing is sqrt(2 delta) v/m_rho (C-0013, derived); in the engine delta0** = 0.0696 + 0.0110 log10(m_rho/1e6 GeV), with slopes in M_t, M_h, alpha_s, and log10 mu* = 15.38 - 0.54 log10(m_rho/1e6 GeV) (C-0014, exploratory fit).
- [against] Exploratory scan: prescription I (mu = phi) reads the running at 24-31 M_P, at the end of the RG grid; its n_s and r jump with the inputs (Q-0009). V2 does not single out the Peccei-Quinn field: any heavy singlet with this portal meets it (Q-0010). An earlier mixing angle was too small by a factor 2.

## 0.1.0 (2026-12-09)


- [neutral] The repository starts from the research boilerplate: records, one validator, generated views (D-0001). `main` is an index and each iteration is one branch `version/0.Y`; the README is compiled from the records and `VERSIONS.md` lists the released versions.
- [neutral] Step 1 of the master prompt recorded before any computation: the refutation condition (D-0002), the iteration split and the bootstrap commit (D-0003), assumptions C-0001 to C-0005, questions Q-0002 to Q-0007, sources S-0001 to S-0015 (two read as extracts, thirteen not read). Overturned in the prompt so far, pending the primary sources (Q-0002): PRL 118, 071802 is arXiv:1608.05414 per SEED E12, not 1610.01639; DESSERT P7 uses 172.60 GeV, not 172.57; the SMASH jump that gives F1 is 0.0112 to 0.0116, and P10's window starts at 10^8 GeV only because its scan does. Q-0006 asks whether the CMB fixes lambda_sigma at all without xi_sigma.
- [against] F1 (min lambda_H = 0 for the SMASH resident, C-0001) withdrawn: the valley quartic is negative from 5.4e10 GeV to 30 M_P (reproduced, C-0010). Replaced by FOUNDATION V2 with the HHSI branch (D-0004, C-0006, C-0007), owner-approved; V2 is SMASH's own HHSI stability boundary, a tree-level flat direction (C-0008), so its novelty is a reformulation, not a new model (T-0005).
- [for] Thermal PQ restoration in HHSI is possible: the Yukawa window is open at the V2 thresholds (C-0009), so the isocurvature kill of T-0004 is not triggered at leading order.
- [neutral] Iteration 0.1 (I-0001, plan frozen before the run): the dessert engine reproduces the parent's V2 thresholds delta0** = 0.059/0.070/0.081 to 0.1 % and the exact inflation limits (C-0010), and the m_rho fixed point converges at all 18 points (C-0012).
- [against] Gate G1 failed: at SMASH's inputs the engine's Standard Model instability scale is 1.5e11 GeV, 1.6 decades below SMASH's printed 6.5e12 GeV (C-0011); SMASH's scan regions are not overlaid on the engine's maps until the definition is checked. Q-0003 answered "fail on Lambda_I".
- [against] The prescription labels of the parent are the literature's reversed, and the ultraviolet argument on record (scale invariance with a dilaton, S-0019) favours the prescription mu = phi/Omega under which n_s ~ 0.964 (Q-0008).
