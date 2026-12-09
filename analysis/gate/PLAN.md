# Plan of iteration 0.1 (I-0001): gate of the dessert engine for SMASH, and reproduction of the parent's V2 branch

Written and committed on 2026-12-09, before any run of this directory's code. Its SHA-256 is recorded in the commit that freezes it and in `results.json` of every run. Amendments are dated sections below, each with a new freeze; nothing above them is edited.

**Exploratory numbers already seen.** The parent conversation's numbers (S-0016) were seen before this plan: V1 range, δ₀** table, inflation table, fixed-point table. They are reproduction targets here, not predictions. The gates G1 and G2 compare with numbers the parent never computed (G1) or with exact formulas (G2).

## Instrument

- Engine: `related/dessert/src/dessert` at commit 4e3de7d (`extended.run`, three-loop Standard Model running, tree-level jump `dlam` at `M_J`; `matching.start` from Buttazzo et al. fits).
- Portal and λ_σ running above m_ρ: one loop, as in `obliczenia.py` of S-0016 (16π² d ln λ_Hσ/d ln μ = 12λ_H + 6y_t² − 9/2 g₂² − 9/10 g₁², g₁ SU(5)-normalised; 16π² dλ_σ/d ln μ = 8λ_Hσ²). Right-handed neutrino and KSVZ Yukawas left out (C-0009 shows they must be ~10⁻³, whose effect on λ_σ is bounded by SMASH eq. SSMY33 and is not included here).
- Grid: 361 points log-spaced from 300 GeV to 30 M̄_Pl = 7.305 × 10¹⁹ GeV; RK4 with 2000 steps per run (the parent's settings).
- Convention map (C-0004, S-0002 eq. scalar_potential): SMASH's λ_H is DESSERT's λ (V = λ|H|⁴ at large fields, m_h² = 2λv²); δ = λ_Hσ²/λ_σ is the tree-level jump `dlam` at `M_J` = m_ρ = √(2λ_σ) f_A.
- Inflation: `inflation_xi.py` of S-0016 (single field, metric, slow roll; prescriptions I: μ = φ, II: μ = φ/Ω), copied unchanged into this directory with its checksum recorded.

## Gates (a failed gate stops the run; tolerances are not changed after a result)

| gate | what | source of the target | statistic | tolerance |
|---|---|---|---|---|
| G1 | Standard Model instability scale Λ_I at m_t = 172.38, m_h = 125.09, α_s(m_Z) = 0.1185, m_W = 80.385 GeV | S-0002 §5.4: "m_t = 172.38 GeV, which corresponds to Λ_I ≃ 6.5 × 10¹² GeV" (two-loop RGEs, their matching) | log₁₀ Λ_I(engine) − log₁₀(6.5 × 10¹²) | within ±0.5 |
| G1b | V2 threshold δ₀** at the same inputs, m_ρ = 10⁶ GeV | S-0001 l. 145: stability to 30 M_P needs δ "above 10⁻³–10⁻¹, depending on the top mass"; V2 is that minimum δ for λ̃_H, with the same upper end 30 M_P | δ₀** | inside [10⁻³, 10⁻¹] |
| G2a | quartic limit, ξ = 10⁻⁶, constant λ, N = 55 | exact slow roll for V = λφ⁴/4: n_s = 1 − 3/(N+1), r = 16/(N+1) | relative error of 1 − n_s and of r | ≤ 1 % |
| G2b | plateau limit, ξ = 10⁴, constant λ, N = 55 | S-0002 eq. slowrollxigg1 with N = (3/4)[(x − x_e) − ln(x/x_e)], x_e = 1 + 2/√3 (ε = 1) | relative error of 1 − n_s and of r | ≤ 2 % |

G1 is expected to be at risk: DESSERT's matching and three-loop running differ from SMASH's (two-loop running, one-loop electroweak matching of y_t); a known spread of the instability scale between analyses is about a decade. The tolerance (±0.5 in log₁₀) is set here, before the run, at half that spread. A G1 failure is recorded as "the engine and SMASH do not share Λ_I to ±0.5 decades" and stops the comparison with SMASH's numbers, not the reproduction of the parent (R1–R5), which uses the engine only against itself.

## Reproductions of the parent (S-0016), inputs P7 row A (172.60, 125.20, 0.1180, 80.3692)

| id | target | tolerance | if it misses |
|---|---|---|---|
| R1 | V1 (δ = 0.01048 at m_ρ = 10⁶ GeV): valley quartic λ_H − δ(μ) negative from 5.4 × 10¹⁰ GeV to the grid end | lower end within a factor 1.5; negative at the grid end | stop: the engine or the code is not the parent's |
| R2 | V2 δ₀** = 0.0590 / 0.0703 / 0.0815 at m_ρ = 10⁵ / 10⁶ / 10⁷ GeV | each within 1 % | stop, as R1 |
| R3 | valley critical scale 8.0 × 10¹⁵ / 2.1 × 10¹⁵ / 6.2 × 10¹⁴ GeV | each within a factor 2 | recorded, not a stop |
| R4 | inflation, N = 55, m_ρ = 10⁶ GeV: II, ξ = 0.05: n_s 0.964–0.965; I, ξ = 0.05: 0.971–0.972; I, ξ = 0.1: 0.976 | each within ±0.002 | recorded, not a stop |
| R5 | C-0006's gap: min λ_H below m_ρ positive at each R2 point | sign | if negative, C-0006 needs a new statement |

## New computation

- F1, the m_ρ fixed point (no code exists, S-0016): for prescription P ∈ {I, II}, ξ ∈ {0.05, 0.1, 1}, f_A ∈ {3 × 10¹⁰, 7 × 10¹⁰, 1.2 × 10¹¹} GeV: start at m_ρ = 10⁶ GeV; at each step take δ₀**(m_ρ) from V2, λ_σ(m_ρ) from A_s = 2.1 × 10⁻⁹ (as the parent; S-0002 eq. cmb3 gives 2.207 ± 0.103 × 10⁻⁹ — the parent's value is kept for reproduction, the effect of the other is reported) at N = 55, then m_ρ ← √(2λ_σ(m_ρ)) f_A. Converged when |Δ ln m_ρ| < 10⁻³ within 30 steps. Report m_ρ, δ₀**, λ_σ, λ_Hσ = −√(δ₀** λ_σ). Non-convergence is a result, not a stop.
- Compared with the parent's fixed-point table (S-0016) within a factor 2 in m_ρ; differences are reported, not tuned.
- Also reported, without a tolerance: N = 60 (SMASH's 59–62, S-0001 l. 122) for the R4 points.

## Outputs

`analysis/gate/output.txt` (all printed numbers), `analysis/gate/results.json` (each gate and reproduction with pass/fail, the plan's SHA-256, the engine commit, the inputs). Command: `python analysis/gate/run.py`. Nothing random; no seed.

## What each outcome means

- G1 and G1b pass: the engine is accepted for SMASH's threshold physics at the precision of ±0.5 decades in Λ_I; Q-0003 is answered "pass".
- G1 fails, G1b passes: the engine's Λ_I differs from SMASH's by more than half a decade; maps in 0.2 carry the engine's Standard Model running as an explicit choice, and SMASH's printed scan regions cannot be overlaid without conversion. Q-0003 answered "fail on Λ_I".
- G2 fails: the inflation code is not accepted; F1 and R4 are not reported as results.
- R1 or R2 fail: the parent's numbers are not reproduced; D-0004's numbers are withdrawn as unreproduced.

## Amendment 1 (2026-12-09, after the run)

The run above was made with the planned code (`run.py` calling `dessert.extended.run`), about 40 minutes. Its results stand as recorded. For later iterations `analysis/fastrun.py` replaces `extended.run` for profiles with one tree-level jump: the same `sm.beta` and `matching.start`, one shared Standard Model trajectory, all (m_ρ, δ) pairs in one array, RK4 with one step per grid interval and a node at m_ρ. It agrees with `extended.run` to 10⁻⁶ in every coupling and gives the same δ₀** to 2 × 10⁻⁴ (`tests/test_fastrun.py`); one δ₀** takes about 4 s instead of about 4 minutes, and 40 values of m_ρ take 7 s. No tolerance or gate of this plan is changed by it.

## Amendment 2 (2026-12-09, after the run)

The outputs of `analysis/fastrun.py`'s numpy path were frozen in `tests/golden/fastrun.json` (written by `analysis/golden_fastrun.py`) before any further change. Then: the shared Standard Model trajectory runs on plain floats; RK4 runs in a numba kernel (`analysis/fastkernel.py`), its beta function derived mechanically from `dessert.sm.beta`'s source, compiled without fastmath, with powers n ≥ 3 through the C library's `pow` as numpy does; the m_ρ fixed points advance in one batch (`analysis/closure.py`). Every frozen output (Standard Model states, Λ_I, a profile, δ₀** at 3 and 40 values of m_ρ, all 18 fixed-point paths step by step) is reproduced bit for bit (`tests/test_fastrun.py::test_golden`, `::test_golden_fixed_points`). F1 takes 1.5 s, against about 35 minutes in the run above. No tolerance or gate of this plan is changed.
