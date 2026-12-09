# Exploratory scans (no frozen plan)

Nothing here is a result. These scans were run without a plan fixed in advance, so their numbers enter no claim; they raised Q-0009 and Q-0010 and will count as "seen before the plan" in the plan of the iteration that turns them into results. Input uncertainties are from memory (L0).

| script | output | what it looked at |
|---|---|---|
| `unknown.py` | `unknown_output.txt`, `unknown.json` | 300 draws over M_t, M_h, α_s: Standard Model stability, Λ_I, δ₀**, the touching scale μ*; δ₀** against m_ρ; fixed points over ξ with the scalar's couplings and mixing |
| `r_robust.py` | `r_robust_output.txt` | n_s and r of the fixed points against M_t and α_s, both prescriptions |
| `pivot_check.py` | `pivot_check_output.txt` | where the pivot sits relative to the grid end, 30 M̄_P |
| `viz_data.py` | `viz_data.json` | data of the explainer chart (Higgs quartic against energy, SM and V2, 68 % bands); published as a private artifact |
