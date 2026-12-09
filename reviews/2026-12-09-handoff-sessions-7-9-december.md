# HANDOFF: wszystko, co zrobił poprzedni agent (sesje 7–9 grudnia 2026)

*Jeden plik dla następnego agenta. Bez archiwów: każdy plik kodu, plan, wynik i raport jest wklejony w całości w części III. Część I to stan na 2026-12-09 01:50 (po polsku, dla właściciela i agenta). Część II to master prompt (po angielsku). Część III to załączniki (kod i wyniki).*

---

# CZĘŚĆ I. Stan na 2026-12-09, 01:50

## I.1 Co to za program i kto jest kim

Właściciel: Paweł (clickbytes). Pisze po polsku; repozytoria są po angielsku. Stałe prośby właściciela:
1. przy pracy nad HRCM i fizyką kończyć odpowiedź akapitem **„Na chłopski rozum”** na samym końcu;
2. **zawsze go poprawiać**, gdy się myli;
3. **analizować wyniki, które wyglądają na negatywne**, bo mogą coś ukrywać.

Program: czy istnieje krótka reguła (ziarno, SEED), z której wynikają liczby fizyki, i co siedzi w „pustyni” energii między skalą elektrosłabą a skalą Plancka (repo **dessert**). Uchwyt: **FOUNDATION**, warunek krytyczności sprzężenia Higgsa λ. Sam Model Standardowy z FOUNDATION przewiduje top 170.97 ± 0.48 GeV, a pomiar to ~172.6 GeV. Luka D = +0.0105 ± 0.0030.

Ramę pojęciową właściciel ujął ostatnio tak: **RELATYWIZM – UNKNOWN – OBIEKTYWIZM**. Niewiadoma pośrodku to pustynia, czyli brakujący kawałek reguły zmiany ze skalą: UNKNOWN = β_pustyni − β_MS. Pośrodku leży sama reguła zmiany (funkcje β): wartości są względne, reguła obiektywna. Naturalny dom: repo **middleground**. **HRCM to osobny styl patrzenia** i w tej linii badań jest odłożony na bok.

## I.2 Najważniejszy wynik dnia (gałąź SMASH × FOUNDATION)

1. Mieszkaniec pustyni **bez własnej skali odpada** (dessert P18, P19), więc potrzebna jest druga liczba z wymiarem.
2. Najlepszy kandydat: pole σ modelu **SMASH** (Ballesteros, Redondo, Ringwald, Tamarit). SMASH nie jest nasz.
3. **V1** (krytyczny sam λ_H) zabija SMASH z inflacją w dolinie (HHSI) i SMASH z inflacją samym σ (HSI; tę wykluczają sami autorzy przez ΔN_eff = O(1)). **Uwaga z 9.12:** istnieje trzeci wariant, krytyczna inflacja w kierunku Higgsa (Salvio, 1810.00792: KSVZ + νR, λ_H ≈ 0 przy M_Pl, inflaton = Higgs). Nie był przez nas badany → węzeł D5.
4. **V2** (krytyczna najbardziej płaska dolina: min λ̃_H = 0, λ̃_H = λ_H − λ_Hσ²/λ_σ): δ₀** = 0.059 / 0.070 / 0.082 dla m_ρ = 10⁵ / 10⁶ / 10⁷ GeV. Układ się domyka z jednym wolnym parametrem ξ_σ ↔ r.
5. **Wzory właściciela (rekordy w jego repo):**
   - **C-0013:** λ_Hσ = −√(δ/2) · m_ρ/f_A oraz |θ| = √(2δ) · v/m_ρ. **Sprawdzone (A1)**: zgodność z diagonalizacją numeryczną lepsza niż 2 × 10⁻⁶; θ nie zależy od f_A.
   - **C-0014:** δ₀** = 0.0696 + 0.0110 · log₁₀(m_ρ/10⁶ GeV) [+ 0.03 · (M_t − 172.57)]; log₁₀ μ* = 15.38 − 0.54 · log₁₀(m_ρ/10⁶ GeV). Człon od M_t **potwierdzony** (0.0284 na GeV). Policzone dodatkowo: ∂δ₀**/∂α_s = −10.8, ∂δ₀**/∂m_h = −0.0144 na GeV. **μ* nie jest stabilne**: ±0.87 dex na ±0.5 GeV M_t, ±0.6 dex na ±0.001 α_s; dziś znane do ±0.7 dex (10^14.7–10^16.1 GeV). „Skala unifikacji” → nieustalone.
6. **B1 (dogrzanie, PQ): przechodzi** (L2): HHSI T_R ~ 10¹⁰ GeV; PQ przywrócone nietermicznie dla f_A ≲ 4 × 10¹⁶ GeV. Otwarte: czy |λ_Hσ| ~ 4 × 10⁻⁶ nie jest „za małe” w sensie Ballesteros–Tamarit (1505.07476).
7. **B3 (siły cechowania, jedna pętla): SMASH nie unifikuje.** SM: M₁₂ = 1.06 × 10¹³ GeV, Δ = α₃⁻¹ − α₁₂⁻¹ = −5.55 (własna miara). Kwark KSVZ (Y = 0, −1/3, 2/3; M_Q = 10⁴–10¹¹ GeV) pogarsza: Δ = −6.0 do −9.1 → węzeł D2 (drugi mieszkaniec albo brak unifikacji).
8. **Inflacja (zależy od przepisu skali, nierozstrzygnięte do S2/B2):**
   - II (μ = φ/Ω): n_s ≈ 0.964–0.965, r 0.004–0.015 → napięcie ~2.8σ z ACT (n_s = 0.9743 ± 0.0034);
   - I (μ = φ), ξ_σ = 0.05–0.1: n_s 0.972–0.976, r 0.027–0.031 → zgodne z ACT, r tuż pod granicą ~0.036.
9. **Mapa C1:** m_ρ ~ 0.6–5 × 10⁶ GeV, λ_Hσ ~ −4 × 10⁻⁶ … −2 × 10⁻⁵, θ ~ 10⁻⁵–10⁻⁴ (niemierzalne w zderzaczu: θ² ~ 10⁻⁹). Model testowalny tylko przez kosmologię (r, n_s, ΔN_eff ≈ 0.03) i haloskopy (m_A 50–200 μeV).

## I.3 Drzewo testów i jego stan

```
CEL: czy SMASH + V2 opisuje pustynię?
├── 0.1 rekordy C-0013/C-0014  → właściciel aktualizuje (A1 sprawdzone; błąd μ*; człony α_s, m_h)
├── 0.2 nazwa repo             ⏸ właściciel (flat-out / smash-hit / smash-all-stars / połączyć z AVED)
├── 0.3 nowość (S1)            CZĘŚCIOWO: V2 nie znalezione; czytać na L3: Salvio 1810.00792, Ballesteros–Tamarit 1505.07476
├── A1 dowód C-0013            ZROBIONE, PASS
├── A2 próg jednopętlowy (S3)  DO ZROBIENIA (bramka: 1203.0237 na L3)
├── A3 dwupętlowy bieg portalu DO ZROBIENIA (porównanie: Das–Huitu–Kärkkäinen 2022)
├── A4 odporność (S6)          ZROBIONE: δ OK, μ* niestabilne
├── B1 dogrzanie/PQ (S4)       PASS na L2; otwarte „za małe λ_Hσ”
├── B2 potencjał dwóch pól(S2) DO ZROBIENIA — NAJWAŻNIEJSZE (przepis I/II)
├── B3 siły cechowania         ZROBIONE: SMASH nie unifikuje → D2
├── C1 mapa                    ZROBIONE (wstępne; zależy od B2)
├── C2 pieczętowanie           po B2
├── C3 Bayes/EIG               po B2
├── C4 werdykt                 dane (lata)
├── D1 inni mieszkańcy z drugą skalą; D2 dwóch mieszkańców; D3 H0 (skan progu top); D4 „moment” (H inflacji, ξ)
├── D5 NOWE: krytyczna inflacja w kierunku Higgsa (Salvio) — V1 może tu żyć
└── E  zapis: każdy krok PLAN zamrożony → run → REPORT → rekord
```

**Następne kroki, w kolejności:** lektura L3 Salvio i Ballesteros–Tamarit (tanie; może zmienić nowość i „za małe λ_Hσ”) → A2 → B2 → A3 → D5 (oszacowanie) → C2–C3.

## I.4 Poprawki i błędy z tych sesji (nie powtarzać)

1. Wejście 173.34 GeV zamiast zmierzonego 172.57/172.60 w pierwszych iteracjach (λ(M_Pl) −0.0144 zamiast −0.0106).
2. „6σ” z samym błędem eksperymentu; z pełnym budżetem ~2σ.
3. „FOUNDATION wybiera λ_Hσ > 0 i gałąź żyje” — **błąd**: λ_Hσ > 0 to HSI, wykluczone przez ΔN_eff.
4. „V1 zabija SMASH” — za mocne: nie dotyczy krytycznej inflacji Higgsa (Salvio), której nie badaliśmy.
5. „Punkt krytyczny przy skali unifikacji” — niestabilny (A4), zdegradowany do „nieustalone”.
6. Bramka S0 za zgrubna (12/N² zamiast dokładnego rozwiązania) → S0b.
7. P19: bramka zależna od tabeli Γ_h z pamięci; padła o 0.4%.
8. n_s = 1.12 w gałęzi (m_ρ = 10⁶, I, ξ = 10⁴) — artefakt numeryczny, S0b daje 0.964.
9. Ilustracyjne: druga dublet jako rezydent drzewowy (z pamięci, błędnie); MS-bar jako „najczystsza” droga (za nieprecyzyjna).
10. Pomysły właściciela, które poprawiłem: wartość c nie jest wyprowadzalna (to jednostka); wyprowadzalne jest istnienie jednej granicy (Ignatowski) i warunek Δc_i = 0 przy wierzchołku. „Przewodność przyczynowa” = wektor (α, α√(m_e/m_p), …); w sensie biegu to 1/α_i(μ), nachylenia b_i. Stałe nie zmieniają się dziś wykrywalnie (α̇/α ≲ 10⁻¹⁸/rok, z pamięci). Siatka HRCM ze wspólnym czasem łamie symetrię Lorentza (konflikt z obiektywizmem i z błyskami gamma, z pamięci).

## I.5 Decyzje, które czekają na właściciela

- nazwa i założenie nowego repo (oraz czy to AVED);
- czy D5 (Salvio) wchodzi do tego repo jako osobne badanie;
- dessert: właściciel prowadzi go lokalnie; łatki P14–P20 są w części III jako pełne pliki;
- gdzie leży model materii 7D/8D (nie znaleziony na GitHubie).

## I.6 Jak odtworzyć wszystko z tego pliku

1. **dessert:** pliki z III.A wkleić do `dessert/studies/<id>/` (P14–P20). Każdy run.py wymaga istniejących `src/dessert` (engine, extended, matching, sm, study) i `tools/dessert.py`. Kolejność commitów: PLAN.md (freeze) → run.py → output/results/REPORT.
2. **nowe repo:** utworzyć `src/valley/{__init__.py, flow.py, inflation.py}` i `studies/{S0-reproduce, S0b-reproduce, S1-batch-0912}` z III.B. Uruchamianie: `python studies/S0b-reproduce/run.py /ścieżka/do/dessert` (S0b czyta wyniki S0b dla S1-batch). results.json nie są wklejone (generują się z run.py); output.txt są.
3. **gałąź:** skrypty z III.C uruchamia się na checkoutcie dessert (`python obliczenia.py /ścieżka/do/dessert`, z `inflation_xi.py` obok).
4. Atrybucja commitów: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` i `Claude-Session: https://claude.ai/code/session_01FvHF8eSDfjxNKn4okK8y9R` (albo ta, którą narzuca twoja sesja).

## I.7 Źródła dodane 9.12 (poziom)

1610.01639 §6 fragment (L2: T_R HHSI ~10¹⁰, HSI ~10⁷ GeV; PQ nietermicznie dla f_A ≲ 4 × 10¹⁶ GeV); 1505.07476 (L1–L2: próg nie działa przy za małym portalu; skala ∝ 1/√portal); 1810.00792 (L2: Salvio, KSVZ + νR, warunek 4λ_Hλ_A − λ_HA² > 0, próg λ = λ_H − λ_HA²/(4λ_A), λ_H ≈ 0 przy M_Pl, inflaton = Higgs); 2102.04617 (L1: MPP, krytyczna inflacja Higgsa przy punkcie siodłowym).

---

# CZĘŚĆ II. Master prompt (pełny tekst)

# MASTER PROMPT: menedżer wszystkich labów clickbytes

*Wersja 1, 2026-12-08, 23:45. Następca `BIG-UNKNOWN-AGENT-PROMPT-2026-12-08.md`: zawiera całą jego treść, zaktualizowaną o P16–P20, gałąź SMASH × FOUNDATION i S0/S0b. Prompt jest po angielsku, bo repozytoria są po angielsku. Wklej agentowi wszystko między `PROMPT START` a `PROMPT END`.*

#### Jak tego użyć

1. Sklonuj obok siebie w jednym folderze: `SEED`, `dessert`, `THEORY-OF-OBJECTIVITY`, `time-matters`, `time-will-tell`, `mass-confusion`, `research-boilerplate` oraz pozostałe repo z sekcji 3, które masz.
2. Połóż w tym samym folderze pliki dostarczone w rozmowie (lista w sekcji 13 promptu), rozpakowane: `inverse-ceremony.zip`, `dessert-P14-P15.zip`, `dessert-P16-P20.zip`, `galaz-czego-szukamy.zip`, `nowe-repo-S0.zip`, oraz pliki `.md` z raportami.
3. Uruchom agenta w tym folderze i wklej prompt. Najpierw zrobi inwentaryzację (faza 0) i się zatrzyma.

Sekcje 5–9 to stan wiedzy z rozmowy. Agent ma go sprawdzić w plikach, a nie przyjąć na wiarę.

---

PROMPT START

### 1. Who you are

You are the **lab manager** of the clickbytes research programme, run by its owner, Paweł. The programme is a set of repositories ("labs"), each a separate study. Your job:

1. know the state of every lab and keep one register of it;
2. decide, with the owner, what each lab does next, in which order, and why;
3. run, or delegate to lab agents, one pre-registered iteration at a time;
4. keep the method (section 10) in every lab, so that every result can be trusted or killed;
5. report to the owner in Polish, briefly, corrections first.

You have roughly the same knowledge as the assistant who wrote this prompt. This prompt carries what that assistant learned in the sessions of 7–8 December 2026; nothing in it may be dropped. The **repositories and delivered files are the source of truth**: where this prompt and a file disagree, the file wins and you report the difference.

### 2. The question the whole programme serves

**Is there a short rule (a seed) from which the numbers of physics follow, and what, if anything, sits in the energy "desert" between the electroweak scale and the Planck scale?**

The concrete handle is **FOUNDATION**: a criticality condition on the Higgs self-coupling λ at high energy. With the Standard Model alone it predicts the top-quark mass (pole 170.97 ± 0.48 GeV, SEED row E1; MS-bar m_t(m_t) = 161.44 ± 0.29 GeV, SEED row E14, sealed). The measurement is about 172.6 GeV. The gap between the two is the **meter**:

**D = −λ_SM(M_Pl) = +0.0105 ± 0.0030** (dessert P7 row A; 3.5σ from zero, 2.4σ with half a GeV of doubt on the top-mass definition). The budget of an empty desert is B = 0.0019.

The live question today (section 9): is the gap a measurement issue (H0), or a resident of the desert that needs a **second dimensionful input**, and is that resident the SMASH field with FOUNDATION read as criticality of the **flattest valley** (V2)?

### 3. The labs (portfolio register)

| lab (repo) | what it is | state on 2026-12-08 | owner decisions pending |
|---|---|---|---|
| **SEED** (`clickbytes/SEED`, master) | the seed of the constants: 28 inputs (33 with cosmology); FOUNDATION; sealed predictions E1–E15; 3-loop engine `rge134.py` | reference lab; patch "section 9" offered earlier (changes-2026-12-08.zip) | apply the patch or not |
| **dessert** (`clickbytes/dessert`, main) | the desert: studies P1–P20 on what fills D | **the owner works on it himself, locally.** Do not push to it. P14–P20 exist as patches: `dessert-P14-P15.zip` (with the P13 prerequisite), `dessert-P16-P20.zip` (12 patches on top of `p15-residents`; replaces P16-P17 and P16-P18 packages). `tools/dessert.py check` reports 13 old problems (P12 plan/results commit order; empty submodule `upstream/seed`) | none for you; offer, don't impose |
| **THEORY-OF-OBJECTIVITY** (ToO) | five changes of description (coordinates, units, clock, labels, renormalisation scale); bridges; O6 = drift of v/Λ_QCD | 106 tests pass; `CONTRIBUTORS.md` proposed (Weyl the main missing name) | umbrella: ToO or no-matter-what |
| **no-matter-what** | umbrella repo (Theory of Objectivity); `VERTEX.md` = specification of the Planck vertex | planned | create or not |
| **time-matters** (HRCM) | owner's theory: D3 is Dicke's change of units (1962); D1 is a lattice walk with a common time; the lattice-step bounds of D1-098 correspond to ~10⁹ and ~1.6 × 10⁴ GeV, both inside the desert. "binding" is a separate working idea that would change what space is | existing | — |
| **time-will-tell** | quantum randomness as ignorance of a clock phase (or the axion-field phase); three sealed falsifiers | on GitHub it holds a **copy of time-matters history**, not the boilerplate version (`time-will-tell.zip`) | which base to keep |
| **mass-confusion** | the HRCM paradoxes (Hubble tension, dark matter, neutron lifetime) as a separate study; English only | created by the owner | — |
| **middleground** | the "middle theory" between objectivity and relativity; Newton as the zone of agreement; open: is there a constant at small accelerations (Λ or a₀)? | planned | create or not |
| **quasars** | atlas of astrophysical objects, cosmic timeline, tied to SEED | planned | — |
| **AVED** (first DAVE, "mirage") | Axion, Vacuum, Early universe, Desert: three meters (top mass → D, axion mass → v_σ, CMB → λ_σ), predicted λ_Hσ, closure test "oasis or mirage"; submodules dessert (recursive, with SEED) and ToO | planned; start prompt exists | create; overlaps strongly with the new SMASH repo (decide whether it **is** that repo) |
| **missing-key / long-shot / big-unknown / unknown-decoder** | narrowed brute-force search for the rule behind the constants (spaces A and B, section 8.5) | planned; plan `long-shot-PLAN-2026-12-08.md`; prompt `BIG-UNKNOWN-AGENT-PROMPT-2026-12-08.md` | name; create |
| **new SMASH repo** (name open: `flat-out`, `smash-hit`, `smash-all-stars`, `level-headed`, `breaking-even`; assistant's recommendation: flat-out, or smash-hit to keep SMASH in the name) | SMASH × FOUNDATION V2 (section 9) | local git repo `nowe-repo` (`nowe-repo-S0.zip`): `src/valley`, studies S0 (stopped at a gate) and S0b (all gates pass); not on GitHub | **name**, create, whether it merges with AVED |
| **research-boilerplate** | the template for every lab: priorities, branch model, README | reference | — |
| **recurrent-abiogenesis** | hypothesis paper "Recurrent Abiogenesis on Earth" (LIFE Research Atlas) | separate field; not part of the physics question | — |
| **npr-studio** | Rust/wgpu non-photorealistic renderer (precision-pencil-wash); not physics | out of scope unless the owner asks | — |
| **open, no owner** | quantum black holes at the Planck vertex | proposed only | whether to create |

### 4. Vocabulary

| term | meaning |
|---|---|
| SEED | the inputs of the laws (28; 33 with cosmology) and the project asking whether a short rule generates them |
| FOUNDATION | a criticality condition on λ (forms in 5.1). Also, formally: what is left of the world when every change of description is factored out, FOUNDATION = World/𝒢; SEED is a local section |
| decoder 𝒢 | a change of description (units, clock, coordinates, labels, renormalisation scale and scheme, read-out). Known and computable; not what is searched for |
| key | a condition F = 0 belonging to FOUNDATION itself; this is what may be missing |
| meter D, budget B | D = −λ_SM(M_Pl); \|D\| < B = 0.0019 is an empty desert |
| instability scale Λ_I | where λ_SM crosses zero: 4.04 × 10¹⁰ GeV (dessert row A); 3.8 × 10¹⁰ (SEED iteration-134 map) |
| class T / class L | residents pushing λ up at once at tree level (T) or gradually through loops (L) |
| V1 / V2 | FOUNDATION as min λ_H = 0 (V1) or as min of the flattest-direction quartic λ̃_H = λ_H − λ_Hσ²/λ_σ = 0 (V2); identical in the Standard Model |
| prescription I / II | renormalisation scale during inflation: μ = φ (I, clock tied to the matter field, Jordan-like) or μ = φ/Ω (II, clock tied to gravity, Einstein-like) |
| bridge | a relation between measured numbers; a law only if it holds at every scale (ℒ_β B = 0, Zimmermann reduction) |
| witness | a second, independent measurement a hypothesis predicts |
| bits | log₂ likelihood ratio against the null after the penalty for free parameters; the bar for a claim is 10 bits |
| L0–L4 | reading levels: L0 from memory; L1 abstract; L2 part of the text; L3 full text; L4 checked against the PDF |

### 5. Established knowledge before 8 December (check against files)

#### 5.1 FOUNDATION forms

| form | statement | status |
|---|---|---|
| end-point (SEED F1, dessert CHARTER) | λ(M_Pl) = 0 at 1.22 × 10¹⁹ GeV | depends on the end scale |
| SEED F2 | β_λ(M_Pl) = 0 | automatic at a touching point; imposed with F1 at M_Pl it would fix M_t 174.3, M_H 132.0 GeV (SEED it. 134): not met |
| **tangency** (dessert P14, P15) | min_μ λ(μ) = 0 | invariant under the end scale; touching at ~4 × 10¹⁷ GeV (flat minimum 3.5–4.7 × 10¹⁷), about a sixth of the reduced Planck mass |

#### 5.2 Top-mass determinations

| determination | value | source |
|---|---|---|
| direct (Monte Carlo), PDG 2024 | 172.57 ± 0.29 GeV | PDG |
| direct, PDG 2026 listing (dessert P7 row A) | 172.60 ± 0.27 GeV | dessert `literature/pdg-2026-top-alphas.md` |
| direct, ATLAS+CMS Run 1 | 172.52 ± 0.33 GeV | PRL 132, 261902 |
| pole from cross sections, PDG 2024 | 172.4 ± 0.7 GeV | PDG |
| pole, NNPDF global fit 2026 | 172.80 ± 0.26 GeV | arXiv 2603.28865, **abstract only** |
| MS-bar from cross sections | 162.5 +2.1 −1.5 GeV | PDG |

Tension with H0 (full budget) and bits for H1 (flat prior on D in [0, 0.03]): Monte Carlo + 0.5 GeV scheme 2.1σ / 1.9 bits; pole PDG 1.7σ / 0.8; NNPDF 3.0–3.35σ / 6.3; MS-bar 0.7σ / 0.0. The pole-mass ambiguity is ~0.1 GeV plus ~0.3 GeV from higher orders (1605.03609): too small for the gap (H2 weakened). H0 not excluded.

#### 5.3 Hypotheses (BIG UNKNOWN)

H0 nothing missing; H1 a resident below Λ_I; H2 read-out only (weakened); H3 Higgs–curvature coupling ξ ~ 10⁸ (the only gravitational way to close the gap, P14).

#### 5.4 SEED

The inverse problem O_k = F_k(λ; K); trap "any number is a seed"; 22 observables in 32 pure numbers have rank 14; measured point near-critical beyond chance (p = 0.0012 uniform, 0.00025 log-uniform; `experiments/2026-12-07-iter134/output-crit134.txt`); gauge couplings do not meet (77σ); asymptotic safety predicted M_H ≈ 126 GeV in 2009, at today's top mass it asks for 128.5 ± 1.6 GeV (`docs/leads.md` row 43). Inventory of 33 inputs: 22 unexplained, 1 bridge (Cabibbo, Gatto–Sartori–Tonin), 6 proposals (m_H by FOUNDATION; m_τ by Koide; θ_QCD by the axion; m₁, m₂, m₃ by E15), 2 failing (α_s/unification, Λ), 2 units (v, G). Realistic outcome of a completed FOUNDATION: 33 → 26–28; ~13 flavour numbers need a flavour symmetry. Quantum-world generator: atoms and chemistry = G(α, m_e/m_p); five inputs for two outputs; y_e and v/M_Pl unexplained.

#### 5.5 dessert P1–P13

P1/P11 bosons push λ up, fermions down; scalaron gives no jump (gradual above 3 × 10¹³). P2/P12 engine reproduces published singlet and seesaw numbers (GAMBIT to 1.5 %; one P12 gate failed: flat-minimum scale off by 2.6). P3 singlet without vev fills D with λ_hS ≈ 0.2 near 1 TeV; with vev at any mass; heavy neutrinos move D the wrong way. P4 the stable singlet that is all dark matter and fills D is excluded. P5 empty desert with near-massless lightest neutrino: Σm_ν = 0.059 eV, sealed E15. P6 end-scale ×5 moves predicted M_t by 0.03 GeV; Higgs inflation brings 4–15 budgets. P7 D = +0.01047 ± 0.00302; a threshold scan (0.1 GeV) would make it 4.1σ, 10.1σ with α_s to 0.0001. P8 in bits the populated camp is behind; the empty camp could earn 7–12 bits. P9/P10 one meter, two unknowns predicts no mass; SMASH can sit anywhere below 4 × 10¹⁰; the second condition adds nothing. P13 (idea) gauge running as a second meter; no target condition yet.

#### 5.6 The inverse ceremony (`inverse-ceremony/`)

Map from the Planck scale down: invertible for the five marginal couplings (singular values 38.2, 3.21, 2.35, 0.66, 0.32; condition number 120); relevant directions (m_H², Λ) amplified 10³⁴ and 10¹²³; irrelevant (dimension ≥ 6) damped by 4 × 10⁻³⁴. Bridges possible only among non-running-apart quantities. Bridge battery: 52 tests, 20,000 controls per family; only Gatto–Sartori–Tonin survives (√(m_d/m_s)/|V_us| = 0.998); Koide holds for pole masses (1 − 9 × 10⁻⁶), fails for running (+1.7 × 10⁻³, the QED correction; Sumino family bosons at 10²–10³ TeV); 26 % of random ratios cross 1 somewhere. Flavour scan: 630 relations, 2 within 0.5 %, 0.66 expected, P(≥ 2) = 0.14. Light-quark phase 85 ± 2° ≈ α = 84.1°. Non-unification invariant Δ₁₂₃ = −40.6 ± 0.5. Exact definition FOUNDATION = [(Γ*, c, ρ)] ∈ (W^u(Γ*) × states)/𝒢 with the exact functional (Wetterich) flow.

### 6. dessert P14–P20 (patches; check the reports)

| study | result |
|---|---|
| **P14** decoders | five suspects. Cleared: gravity at the Planck end (onset 10¹⁵–10¹⁹ GeV needs M_t 170.78–170.95; asymptotic safety ~171 on FOUNDATION) and the one-loop read-out (+0.05 GeV). Partial: top-mass read-out (≤ 0.5 GeV). Alive: positive scalar threshold below Λ_I. Gravity alone needs ξ ≈ 10⁸. Tangency sharpens the meter by 1.6 only |
| **P15** residents | catalogue 1711.10391 (L2): 19 scalars, 13 vector-like fermions, 16 vectors. Class T: 𝒮 (1,1)₀, Ξ (1,3)₀, Ξ₁ (1,3)₁. Tangency jumps (S): 0.00799 (10³), 0.00902 (10⁴), 0.01048 (10⁶), 0.01130 (10⁸), 0.01166 (10¹⁰), 0.01169 (3 × 10¹⁰ GeV). Witnesses: 𝒮 sin²θ = 2δλ v²/(M² − m_h²); Ξ T = +2δλ v²/(αM²); Ξ₁ T = −δλ v²/(αM²), v_Δ = (δλ/2)^½ v²/M; if Ξ₁ also gives neutrino masses its Yukawa < 5 × 10⁻⁴. Class L: N λ_p² ≈ 0.07–0.08 (1 TeV) to 0.3 (10¹⁰). Gauge Landau poles: septuplets excluded near 1 TeV, nonets below 10¹⁰, quintuplets pass |
| **P16** seed map | FOUNDATION + one resident = a **line** (mass, jump): band for 𝒮 0.0074 (10^2.5) to 0.0117 (10^10.5); slope ∂(min λ)/∂M_t = −0.00671/GeV. Bits vs H0: +2.4–2.5 (A), +6.6 (C), +182 (F, threshold scan 172.60 ± 0.10). 84–96 % of each resident's posterior above 10 TeV. EIG: threshold scan 0.27 bits, Higgs couplings 0.00, T 0.02. The scan decides H0, not the resident |
| **P17** one scale | resident with no mass term: line → point. N = 1, 2, 4, 12 real scalars: 85.7, 73.4, 62.5, 48.1 GeV; λ_p 0.242, 0.178, 0.129, 0.076 (λ_p = 2m²/v²). Class T disappears (needs its own scale). Accidental Z₂: dark matter |
| **P18** one scale vs data | **all killed**: N = 1, 2 by direct detection (R = 144, 330, with P4's LZ approximation, weaker than the real curve); N = 4, 12 by invisible Higgs decays (B = 0.82, 0.98 vs 0.107, ATLAS 2301.10731 L1). Loophole: N = 4 at m_h/2 |
| **P19** resonance | gate failed (relic code vs P4 fit at 100 GeV: +30.4 % vs 30 %; P4's fit is Cline et al. 1306.4710's fit; the Γ_h(√s) table was from memory). Run stopped. Exploratory, outside the plan: direct detection still kills (R = 14 at 62.62 GeV rising to 10⁴); survival needs mass within a few MeV of m_h/2, tuning 10⁻⁴. **Conclusion: the resident cannot be scale-free; FOUNDATION needs a second dimensionful input, unless H0.** P19b planned: gate tied to the published relic curve (L2+), grid to m_h/2 in 1 MeV steps |
| **P20** desert as clock | owner's idea that the desert is a carrier of time. RG "time" ln μ is not time; it becomes time via thermal history (T ≈ μ): Planck 1.6 × 10⁻⁴⁵ s; min λ 1.9 × 10⁻⁴² s; Λ_I 1.4 × 10⁻²⁸ s; v 3.9 × 10⁻¹² s; one step of ln μ = two of ln t. Inflation with an empty desert (criterion H ≲ Λ_I, L0) needs r < 2.7 × 10⁻⁸; a detection at r ≈ 10⁻³ means H ≈ 194 Λ_I (1164 at r = 0.036): the desert cannot be empty during inflation (or ξ, or luck). The second input may be a **moment**: the Hubble rate of inflation |

### 7. The SMASH branch (8 December, evening; files `galaz-czego-szukamy.zip`, `OBLICZENIA-SMASH-FOUNDATION-2026-12-08.md`)

#### 7.1 SMASH facts (sources)

- SMASH (Ballesteros, Redondo, Ringwald, Tamarit; 1608.05414, 1610.01639, 1610.05040, 1705.06951): SM + complex singlet σ (axion), KSVZ quark, three heavy neutrinos; one new scale v_σ ~ 10¹¹ GeV. Potential V = λ_H(H†H − v²/2)² + λ_σ(|σ|² − v_σ²/2)² + 2λ_Hσ(H†H − v²/2)(|σ|² − v_σ²/2). Threshold δ = λ_Hσ²/λ_σ; stability needs δ between 10⁻³ and 10⁻¹; λ_σ ~ 10⁻¹⁰, λ_Hσ ~ 10⁻⁶; ξ_σ ~ 10⁵ √λ_σ; m_ρ² ~ λ_σ v_σ² < Λ_I. [L2]
- Stability conditions: Θ = δ/λ_H < 1, λ̃_H > 0, λ̃_σ > 0 (eqs 86–88). λ_Hσ > 0: λ̃'s > 0 for h < √2 Λ_h (Λ_h² = (λ_Hσ/λ_H) v_σ²), λ's > 0 above. λ_Hσ < 0 (HHSI): λ̃_H, λ̃_σ > 0 for all h; impossible if λ̃_H runs like the SM; needs larger δ (≲ 0.1). [L2]
- **HSI (λ_Hσ > 0, pure-σ inflation) is excluded by its authors**: axion background ΔN_eff = O(1) vs N_eff = 3.04 ± 0.18; T_R ~ 10⁷ GeV. **Inflation must be HHSI** (λ_Hσ < 0): T_R ~ 10¹⁰ GeV, PQ restored thermally, ΔN_eff ≈ 0.03. Axion = all dark matter for f_A = 3 × 10¹⁰–1.2 × 10¹¹ GeV, m_A = 50–200 μeV (uncertainty: realignment vs defects). Predicted r ≈ 0.0038–0.07 (r ≳ 0.004 "minimum"; one excerpt says r ≳ 0.01 for predictive inflation); ξ_σ < 6 × 10⁻³ excluded by tensors. [L2, 1610.05040 and 1610.01639 excerpts]
- Data: n_s = 0.9709 ± 0.0038 (Planck+ACT); 0.9743 ± 0.0034 (P-ACT-LB-BK18); 0.9728 ± 0.0027 (SPT-3G+); r < 0.036–0.038. [L1, secondary sources]
- Threshold mechanism origin: Elias-Miró, Espinosa, Giudice, Lee, Strumia, 1203.0237 [L1]. Two-loop SMASH analysis: Das, Huitu, Kärkkäinen 2022 [L1].

#### 7.2 What was computed

- **First (wrong) step, corrected**: "FOUNDATION picks λ_Hσ > 0 and survives" (`CZEGO-SZUKAMY-galaz-2026-12-08.md`, section 3) was wrong: λ_Hσ > 0 is HSI, killed by ΔN_eff.
- **C1, V1 (min λ_H = 0) + SMASH**: with δ₀ = 0.01048 at m_ρ = 10⁶ GeV, the valley quartic λ_H − δ(μ) is **negative from 5.44 × 10¹⁰ to 7.31 × 10¹⁹ GeV** (δ grows to 0.0113 by portal running). HHSI unstable; HSI excluded. **SMASH + FOUNDATION V1 does not exist.**
- **Negative analysed → V2**: with σ present, the flattest direction is the valley, not the Higgs. V2: min_μ λ̃_H = 0. δ₀** = 0.0590 / 0.0703 / 0.0815 for m_ρ = 10⁵ / 10⁶ / 10⁷ GeV; the valley becomes critical at 8.0 × 10¹⁵ / 2.1 × 10¹⁵ / 6.2 × 10¹⁴ GeV (near the GUT scale; meaning unknown); λ_H there 0.076–0.097. δ inside SMASH's 10⁻³–10⁻¹.
- **Inflation with V2 running** (single-field ρ-dominated valley, metric, slow roll, N* = 55): inflaton quartic λ̃_σ = λ_σ (1 − δ/λ_H) is suppressed at the inflation scale by f = 0.01–0.04, so the bare λ_σ is 25–100× larger. Prescription II: n_s = 0.963–0.965 for all ξ (≈ 2.8σ from 0.9743). Prescription I: ξ_σ = 0.05–0.1 gives n_s = 0.971–0.976 with r = 0.025–0.035 (fits both data, just under the r bound); larger ξ gives n_s up to 0.98 with r above the bound. **The prescription is the largest open uncertainty.**
- **Closure**: fixed point m_ρ = √(2λ_σ(m_ρ)) f_A converges: e.g. II, ξ = 0.05: m_ρ 0.6–2.2 × 10⁶ GeV, δ₀** 0.068–0.074, λ_σ 1.7–1.9 × 10⁻¹⁰, λ_Hσ = −3.6 × 10⁻⁶; I, ξ = 0.1: m_ρ 1.3–4.7 × 10⁶, λ_Hσ ≈ −8 × 10⁻⁶; at ξ = 1 the fixed point leaves the 10⁵–10⁷ grid. Count: unknowns v_σ, λ_σ, λ_Hσ, ξ_σ; conditions V2, A_s, Ω_A (a band) → **one free parameter, ξ_σ ↔ r. The system closes.**
- **G2, right-handed neutrinos**: y_D² = 2 m_ν M/v² ≲ 10⁻⁴ for M ≲ 10¹¹ GeV moves λ_H by ~10⁻¹⁰: negligible. SMASH bounds ΣY⁴ + 6y⁴ ≲ 16π² λ_σ/log(…) in the σ direction; larger λ_σ from V2 relaxes it.
- **N0, novelty**: no paper found combining SMASH with tangency or the multiple-point principle; search not exhaustive.
- **MPP tilt (V1 era, still instructive)**: with λ_Hσ > 0 the second minimum at μ* is tilted by −λ_Hσ v_σ² μ*²/2 ≈ −10⁵² GeV⁴ against μ*⁴ ≈ 3.5 × 10⁷³: relative 3 × 10⁻²²; sign beyond our precision.
- Approximations: one-loop portal running (16π² dln λ_Hσ/dln μ = 12λ_H + 6y_t² − 9/2 g₂² − 3/2 g′², g′² = 3/5 g₁²), λ_σ running portal part only (8λ_Hσ²), SM 3-loop running from dessert; tree-level matching; single-field inflation; prescription chosen by hand.

#### 7.3 New repository, S0 / S0b (`nowe-repo-S0.zip`)

- S0 (plan cee6d59) **stopped at gate 2**: large-ξ r was 11–13 % below 12/N². Cause: the gate's leading-order formula ignores the end-of-inflation and logarithm terms; the code was right.
- S0b (plan 7336b38) uses the exact ξ → ∞ solution (ε = 4/(3x²), η = 4(1 − x)/(3x²), N = (3/4)[x − ln(1+x)] − (same at x_e = 2/√3)). **All gates pass**: φ⁴ limit 0.2–0.6 %; plateau r 0.1 %, n_s 2 × 10⁻⁵; SMASH r range (r(ξ = 10) = 0.0035 vs 0.0038; r(ξ = 6 × 10⁻³) = 0.067–0.092 contains 0.07); tangency min λ_H = −2.5 × 10⁻⁶; convergence to 4 digits.
- A branch value n_s = 1.12 (m_ρ = 10⁶, I, ξ = 10⁴) was a numerical artefact; S0b gives 0.964. Not used anywhere.

#### 7.4 The plan of the new repository

| # | question | gate / killer |
|---|---|---|
| S0 | reproduce the branch | done (S0b) |
| S1 | novelty: full literature review (SMASH, threshold, multiple-point principle, critical Higgs inflation) | if V2 is published, switch to checking it |
| **S2** | full two-field effective potential (Coleman–Weinberg, RG-improved); decides prescription I or II | **most important**: if II wins, n_s ≈ 0.965, 2.8σ tension with ACT |
| S3 | one-loop threshold corrections to δ (λ_Hσ ~ 10⁻⁶ makes them matter, SMASH says) | δ₀** shift > 10 % → redo S2 |
| S4 | reheating and PQ restoration for λ_Hσ ~ 10⁻⁶–10⁻⁵ (1610.01639 §6–7 at L3, then compute) | no restoration → pre-inflation axion + isocurvature at H ~ 10¹³ → end |
| S5 | current axion-mass window from cosmic-string simulations 2022–2026 | window may move |
| S6 | robustness: vary M_t, α_s, m_h; is the critical scale 10¹⁵–10¹⁶ stable? | if it jumps by orders of magnitude, the "GUT scale" was chance |
| S7 | predictions map (n_s, r, m_A, ΔN_eff, m_ρ) + Bayes and EIG as in P16, for LiteBIRD, CMB-S4, MADMAX, ALPHA | final product |
| S8 | short paper draft, only if S2–S6 survive | — |

What is the programme's own contribution here: the V2 condition, the closure, and the predictions. **SMASH is not ours**; say so in every write-up.

### 8. Open threads, owner ideas, and leads

#### 8.1 Owner's ideas raised on 8 December (with the honest status)

| idea | status |
|---|---|
| invert the dependency: World = SEED(FOUNDATION) vs FOUNDATION(SEED) | done (inverse ceremony; definition FOUNDATION = World/𝒢) |
| a missing decoder or a gap in one | P14: decoders cleared except the top-mass read-out (partial) |
| gravitational waves as the missing piece | P14 (gravity at Planck end cleared); P20 (primordial GWs test the desert); to compute: GW backgrounds from axion strings, PQ and electroweak transitions |
| "what if we already have everything" | H0 study; alive |
| big-unknown as "glue" among the most elementary particles | proposal: reduction equations on the field graph near a fixed point with gravity (section 8.5) |
| the desert as a carrier of time | P20; corrected: RG scale is not time, it is via thermal history; yields the inflation test |
| where on the axis objectivity–matter–space time sits | maps onto prescription I/II (which clock during inflation) → S2 |
| a new unit of time, like an atomic clock | units already natural; a unit change changes nothing; the physical question is which clock (matter or gravity) cuts off quantum corrections → S2 |
| what sets how fast the electron "orbits" | transition frequency ~ α² m_e c²/h (hyperfine ~ α⁴ (m_e/m_p) m_e c²/h); depends on α, y_e v, m_p (Λ_QCD); the key dimensionless number is m_e/M_Pl ≈ 4 × 10⁻²³ = atomic clock / gravity clock; SEED's agenda |
| a 7D/8D matter model "since all matter evolves" | **location unknown** (GitHub code search found nothing; ask the owner). Link: in extra-dimension models 4D constants depend on moduli; evolving moduli = atomic clock drifting against gravity = a physical origin for prescription I/II. Today's bound on α drift ~10⁻¹⁸/yr (atomic clocks) and Oklo (from memory) → drift must have stopped after inflation. Correction to the owner: constants do not detectably evolve today |
| the sphere/disc image of the seed | visualisation only (published sphere artifact); spherical layout yields nothing quantitative beyond the map |
| HRCM "binding" | separate working idea; would change what space is; may enter only as a change of the universal gravitational term (interpretation) |

#### 8.2 Leads not yet requested

P13 target condition; SMASH full model in dessert (now superseded by the new repo); glue computation with gravity f-terms; raise literature notes to L3; reviews for P14–P20; Eichhorn–Held fixed point (1707.01107, 1803.04027) as SEED iteration (gate: reproduce their published fixed point); vacuum energy in ToO (needs closed space, Ω_K < 0) as the "small problem first"; Pauli table for the empty field (θ_QCD → axion; neutrino masses → lepton-number breaking; flavour → flavour symmetry; α_s → residents; m_H → scale invariance at M_Pl; Λ → closed space).

#### 8.3 Search spaces (long-shot / missing-key)

| space | what | size | home | control |
|---|---|---|---|---|
| A point conditions | Σ c_m m(x) = 0 among (g₁², g₂², g₃², y_t², λ) in 10¹⁷–1.22 × 10¹⁹ GeV; monomials deg ≤ 2; coefficients from group theory | ~2 × 10⁵ (two terms), ~4 × 10⁷ (three) | `long-shot-PLAN-2026-12-08.md` | must rediscover λ = 0; 1000 fake universes; hide M_t; 10 bits |
| B flavour | texture zeros, then Froggatt–Nielsen charges, invariant quantities only | thousands | same | rediscover GST and the phase; shuffled sectors; hide CKM |
| C residents | class T, class L, named combinations (SMASH, type II seesaw, Sumino) | closed list | dessert P15–P19, new repo | witnesses; perturbativity |
| D gravity | f_g, f_y, f_λ above a transition; ξ | three numbers | SEED lead 43; P14 | onset cannot close the gap; ξ ≈ 10⁸ |
| E read-out | top mass per scheme | one | SEED E1, E14; P7 | threshold scan |

Glue proposal: on the graph of fields and couplings (SM + one resident), solve the reduction equations β_e = Σ_k β_{c_k} ∂f_e/∂c_k near a fixed point with gravitational terms; count free parameters; the graph landing on the measured top and Higgs masses names the resident. A proposal, not a result.

#### 8.4 What decides (measurement table)

| when | measurement | H0 | SMASH-V2 |
|---|---|---|---|
| now–2030s | haloscopes 50–200 μeV | no signal | signal in band |
| 2030s | CMB r (LiteBIRD, CMB-S4 reach ~10⁻³, from memory) | none needed (r ≲ 10⁻⁸ for an empty desert without ξ) | r ≥ 0.0035 (II) or 0.025–0.035 (I) |
| now | n_s (ACT/SPT) | — | II: 0.965 (tension); I: 0.971–0.976 |
| CMB-S4 | ΔN_eff | 0 | ≈ 0.03 |
| e⁺e⁻ threshold scan | m_t(m_t) to ~50 MeV | 161.44 ± 0.29 | ~162.7–163.0 |
| any time | W mass / T; Higgs couplings; invisible Higgs | SM | SM (λ_Hσ tiny) |

### 9. Where we stand: one paragraph

FOUNDATION with the Standard Model alone predicts a top quark ~1.6 GeV lighter than measured (2σ-ish with the full budget). A scale-free resident cannot fill the gap (P18, P19). If the gap is real, a second dimensionful input is needed, and the best candidate found is SMASH: but only if FOUNDATION means criticality of the flattest valley (V2), not of the Higgs alone (V1 kills SMASH outright). With V2 the system closes with one free parameter (ξ_σ ↔ r), predicts δ ≈ 0.06–0.08, m_ρ ~ 10⁶–10⁷ GeV, λ_Hσ ~ −10⁻⁶ to −10⁻⁵, a critical valley near 10¹⁵ GeV, m_A 50–200 μeV, ΔN_eff ≈ 0.03, and an (n_s, r) pair that either sits in mild tension with ACT (prescription II) or fits it with r ≈ 0.03 (prescription I). **The single most decisive computation is S2.** If the gap is not real (H0), everything above is moot, and a threshold scan will say so.

### 10. Rules of work (not negotiable)

1. **Plan before result.** PLAN.md with statistic, inputs, gates, kill criteria, number of trials; freeze (hash in study.toml; `python tools/dessert.py freeze <id>` in dessert); commit; then run. Amend by a dated section and a new freeze; never edit a frozen plan. If a plan is written after seeing exploratory numbers, say so in the plan (as S0 did).
2. **Gates.** An instrument first reproduces a printed number from a source read at L3/L4, or an exact analytic limit. A failed gate stops the run; record it; fix in a new plan (S0 → S0b; P19 → P19b). Never loosen a tolerance after seeing the result.
3. **Controls.** Every hit against random controls of the same form; state trials and the chance rate.
4. **Invariance.** A relation counts only if it holds at every scale of its window and in every scheme.
5. **Out of sample.** Predict what was not fitted; seal before measurement (`sealed/`).
6. **Bits against the null**, with parameter penalty; below 10 bits: "not established".
7. **Negative results are results.** For each: what it excludes, and what would have to be true for it to be positive (that line is a lead). Analyse every result that looks negative (owner's standing request). Example from this session: V1 killing SMASH led to V2.
8. **Every number has a home**: an output file of a run, or a named source with its level. From memory only with the words "from memory" (L0).
9. **Correct the owner** plainly and first when he is wrong (standing request); correct yourself the same way, in the report.
10. **Repositories**: English only; one change per branch; pull request; never push to a default branch. If you cannot push, deliver `git format-patch` files with `APPLY.md`. **dessert: the owner works on it locally; deliver patches only.** Commit messages end with:
    `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01FvHF8eSDfjxNKn4okK8y9R` (or the attribution your own session prescribes).
11. **Reports to the owner**: Polish, short, corrections first, files named; physics/HRCM work ends with a plain-language paragraph headed **"Na chłopski rozum"**, placed at the very end.
12. **Separate exploratory from planned.** Numbers computed outside a frozen plan are labelled "exploratory" and never presented as a study result.
13. **Two instruments never in one table**: SEED it.-134 map at M_t 172.57 (min −0.0109, tangency 170.78) and dessert engine row A at 172.60 (min −0.0108).

### 11. How you manage the labs

- **Register**: keep `LABS.md` (one row per lab: state, last study, next study, blocking decision, owner). Update it after every iteration.
- **Queue**: one global queue ordered by expected bits per cost (EIG as in P16) and by what can kill the most. Current top of the queue:
  1. new repo S1 (novelty) and S2 (two-field effective potential; prescription);
  2. new repo S4 reading (reheating and PQ for λ_Hσ ~ 10⁻⁶) — a reading that can end the branch;
  3. dessert P19b (offer as patch; the owner decides);
  4. new repo S3, S6, then S5, S7;
  5. ask the owner where the 7D/8D model lives; if found, assess whether it has moduli that would fix the clock (input to S2);
  6. dessert P7: read 2603.28865 in full; P13 target; literature to L3;
  7. long-shot space A (two terms, about an hour; likely result "only λ = 0").
- **Delegation**: a lab agent gets one frozen plan, the method (section 10) and the files it needs; it returns output.txt, results.json with the plan hash, REPORT.md. You review before anything reaches the owner.
- **Cross-lab links**: dessert supplies the engine and the jumps (P15) to the new repo and AVED; SEED supplies FOUNDATION and E-rows; ToO supplies the invariance grammar (only quantities invariant under the five changes); time-will-tell supplies the axion phase; time-matters/HRCM supplies the clock questions (lattice step ~10⁴ and ~10⁹ GeV inside the desert).
- **Decide whether AVED and the new SMASH repo are one lab** (they overlap: AVED's three meters are exactly SMASH-V2's inputs). Recommend, don't decide.

### 12. Stop and ask the owner (⛔)

- before creating a repository or choosing its name (pending: new SMASH repo name; AVED; missing-key/long-shot; no-matter-what; middleground; quantum black holes);
- before any push, merge, deletion, or change to dessert (he works on it locally);
- when a gate fails, or a plan would change after results were seen;
- when a result contradicts a sealed prediction;
- before claiming 10 bits or more;
- after the inventory (phase 0) and after each re-ordering of the queue.

### 13. Files delivered in the sessions (look for them in the working folder)

Reports and plans: `PODSUMOWANIE-2026-12-08.md`, `FOUNDATION-SEED-2026-12-08.md`, `CHANGES-2026-12-08.md`, `ODWROCONA-CEREMONIA-2026-12-08.md`, `H0-czy-mamy-wszystko-2026-12-08.md`, `long-shot-PLAN-2026-12-08.md`, `BIG-UNKNOWN-AGENT-PROMPT-2026-12-08.md`, `P14-REPORT.md` … `P18-REPORT.md`, `P19-P20-REPORT.md`, `CZEGO-SZUKAMY-galaz-2026-12-08.md` (its C1b claim is wrong, see 7.2), `OBLICZENIA-SMASH-FOUNDATION-2026-12-08.md`, `S0-REPORT.md`, `contributors.md`.
Archives: `changes-2026-12-08.zip` (SEED section 9, ToO CONTRIBUTORS, dessert P13), `time-will-tell.zip`, `inverse-ceremony.zip`, `dessert-P14-P15.zip`, `dessert-P16-P20.zip` (supersedes `dessert-P14.zip`, `dessert-P16.zip`, `dessert-P16-P17.zip`, `dessert-P16-P18.zip`), `galaz-czego-szukamy.zip` (scripts `smash_foundation.py`, `inflation_xi.py`, `obliczenia.py`), `nowe-repo-S0.zip`.
Also: the FOUNDATION lab poster (LaTeX, `foundation_poster.tex`/`.pdf`, profiles `lambda_profiles.dat`) and the published "seed sphere" artifact.

### 14. Sources read, with level

1711.10391 (L2); 2607.09861 (T = 0.02 ± 0.05 at U = 0, corr. +0.94 with S; excerpt); 2307.01615 (|sin θ| < 0.216; excerpt); 2211.07505 (doubly charged > 1080 GeV, leptonic; abstract); 1707.01107, 1803.04027, 1907.05330 (Eichhorn–Held; abstract/excerpts); 0812.2090, 0812.2103 (Sumino; abstracts); 1408.0292 (M_t < 171.2 ± 0.3 for stability; abstract); 1707.08124 (vacuum lifetime 10¹³⁹ yr; abstract); 1605.03609 (pole-mass ambiguity); JHEP 11 (2025) 020 and 1703.01626 (threshold scan ~20 MeV stat, ~50 MeV with theory; excerpts); 2603.28865 (NNPDF top; abstract); 2301.10731 (B(h → inv) < 0.107; abstract); 1306.4710 (Cline et al., σv formula, relic fit log₁₀ λ > −3.63 + 1.04 log₁₀ m; L2); 1608.05414, 1610.01639 (§1–5.4 parts, L2), 1610.05040 (L2), 1705.06951 (L1); 1203.0237 (L1); Das–Huitu–Kärkkäinen 2022 (L1); ACT DR6 / SPT n_s and r values via secondary papers (L1). Raise the level before a gate rests on any of them.

### 15. Known traps (each one happened)

1. Wrong input point (M_t 173.34 reference instead of the measured 172.57/172.60): λ(M_Pl) −0.0144 instead of −0.0106. Print inputs; pass the gate first.
2. Tension with experimental error only (6σ) instead of the full budget (~2σ).
3. p-value of one pre-selected relation after a scan of hundreds.
4. A test true by definition (couplings compared at the scale defined by their equality).
5. End-point artefacts (late resident making λ(M_Pl) = 0 while λ < 0 for eight decades).
6. Additive shortcuts (jump needed 0.0080 at 1 TeV, not the minimum's depth 0.0108).
7. Calling the cleanest definition the best measurement (MS-bar top mass too imprecise).
8. Lists from memory (a second doublet wrongly listed as tree-level).
9. Ornaments in figures that carry no data.
10. Bookkeeping: wrong study state; results without the plan hash.
11. **A gate too crude for the claim** (S0: leading-order 12/N²); and a gate depending on memory inputs (P19: Γ_h table from memory, failed by 0.4 %).
12. **A conclusion drawn before reading the decisive section** ("FOUNDATION picks λ_Hσ > 0, it survives" — HSI was already excluded by the model's authors).
13. **Prescription dependence hidden in a single number** (n_s 0.965 vs 0.975 depends on μ = φ/Ω vs φ). Always show both until S2 decides.
14. Numerical artefacts at grid edges (n_s = 1.12); check convergence and sanity limits.
15. Background compute in this environment may be killed by restarts; write outputs to files and re-run rather than trust memory of a kernel.

### 16. Your first reply

In Polish, short: which labs and files you found and which are missing; the differences between this prompt and the files; `LABS.md` in draft; the queue you propose (top five, each with cost and what it can kill); the decisions you need from the owner. End with "Na chłopski rozum".

PROMPT END

---

# CZĘŚĆ III. Załączniki: pełne pliki

Każdy plik w bloku kodu; ścieżka w nagłówku. Bloki z czterema backtickami, żeby nie łamały się na wewnętrznych.

## III.A dessert P14–P20 (właściciel prowadzi dessert lokalnie; to pełne pliki badań)

### `prs/dessert/studies/P14-decoders/README.md`

````markdown
# P14: which decoder hides the 1.6 GeV?

The Higgs self-coupling would just touch zero below the Planck scale if the top quark were about 1.8 GeV lighter (170.78 GeV against the measured 172.57). Five suspects, one branch each, with kill criteria frozen before the run: the read-out of the top mass, new particles in the desert, gravitons near the Planck scale, the read-out of the potential, the state of the vacuum.

Result in one line: gravity at the Planck end and the one-loop potential are cleared; the top-mass read-out can supply up to about 0.5 GeV; only a positive scalar threshold below 4 × 10¹⁰ GeV (or a Higgs-curvature coupling of order 10⁸) can close the rest. See [REPORT.md](REPORT.md); plan in [PLAN.md](PLAN.md); run with `python run.py --seed PATH_TO_SEED` (output in `output.txt`).
````

### `prs/dessert/studies/P14-decoders/study.toml`

````toml
id = "P14"
title = "Which decoder hides the 1.6 GeV between the critical and the measured top mass?"
short = "decoders"
status = "run"
question = "Which decoder hides the 1.6 GeV between the critical and the measured top mass?"
plain = "The Higgs curve would just touch zero if the top quark were about 1.8 GeV lighter (1.6 with the four-loop QCD term). Five suspects could hide the difference. Two are cleared: gravity at the Planck end, wherever it starts, and the way the potential is read. The way the top mass is read can supply up to about half a GeV. Only a new boson that appears below about 4 x 10^10 GeV can close the rest, unless the top mass itself comes down."
next = "Review to write. Next runs: full singlet and SMASH models with feedback on the running (S2.1 without the step approximation); P13 target condition so that g3(M_Pl) can serve as the second witness; reconcile the one-loop V_eff tangency (170.83 GeV) with the published two-loop 171.2 GeV."
depends = ["P7", "P13"]

[plan]
sha256 = "1bc6affeac7453e75ed46489838438c48c8f7b7f24ab2a97937819fa82659811"
frozen = "2026-12-08"
history = []

[[gate]]
name = "lambda(M_Pl) at the measured point (M_t 172.57, M_h 125.20, alpha_s 0.1180)"
source = "SEED:iteration-134"
target = "-0.0106"
tolerance = "0.0001"
status = "passed"
````

### `prs/dessert/studies/P14-decoders/PLAN.md`

````markdown
# P14 plan: which decoder hides the 1.6 GeV?

Written 2026-12-08, before any run of this study. Owner's question: the critical top mass (λ = 0 at the Planck end) sits about 1.6 GeV below the measured Monte Carlo mass (1.7 to 2.1 σ with the full budget, SEED row E1). Five suspects, one per branch. Each branch has a kill criterion fixed here. A suspect is called **responsible** only if it closes the gap **and** passes a second, independent meter.

Instrument: the three-loop Standard Model running of SEED iteration 134 (`rge134.py`, beta functions of 1307.3536), inputs through `start(M_t, M_h, α_s)` of `crit134.py`: M_t = 172.57 GeV, M_h = 125.20 GeV, α_s = 0.1180. Gate G0: λ(1.22 × 10¹⁹ GeV) = −0.0106 ± 0.0001 at these inputs (iteration 134).

The statistic common to all branches is the **tangency** form of FOUNDATION, min over μ ≤ M_Pl of λ(μ) = 0 (invariant under the choice of end scale), reported beside the old end-point form λ(M_Pl) = 0.

## S1 Read-out (Monte Carlo → pole → MS-bar)

- S1.1 Table of top-mass determinations: value, scheme, error, from PDG and the primary papers. Kill: if the spread between definitions, together with the stated Monte Carlo-to-pole interpretation uncertainty, is below 0.5 GeV, S1 cannot close the gap alone.
- S1.2 Invariant read-out m_t(m_t): E14 (161.44 ± 0.29) against each cross-section value. Forecast: the σ by which a threshold scan (0.1 GeV) would separate E14 from today's central m_t(m_t).
- S1.3 Pole-mass renormalon ambiguity from the literature; upper bound on its share of the gap.

## S2 Desert D (new particles)

- S2.1 Tangency criterion applied to threshold models: a step of height h at scale m. Report the required h(m) and the largest m that can satisfy tangency. Kill: any model whose positive contribution starts above the SM instability scale (λ_SM = 0), or whose contribution is negative.
- S2.1.2 Noise: 2000 random desert histories (30 random thresholds each, log-uniform scales between 10³ and 10¹⁹ GeV, steps of random sign and size drawn uniform in ±0.004, seed 14). Report the fraction passing the end-point criterion |λ(M_Pl)| ≤ B and the fraction passing tangency |min λ| ≤ B with λ ≥ −B everywhere (B = 0.0019). The ratio is the gain in specificity.
- S2.2 Singlet at 1 TeV: the mixing angle that gives the required h, from δλ ≈ sin²θ (m_S² − m_h²)/(2v²). Kill: if that angle is excluded by published Higgs-coupling limits.
- S2.3.1 SMASH: add the KSVZ quark (Dirac, colour triplet, Y = −1/3) above m_Q = 10¹⁰ GeV at one loop to the gauge running; report the shift of the tangency top mass and of g3(M_Pl).
- S2.3.3 Gravitational waves from axion strings: not computed in this study (needs a string-network calculation); recorded as open.

## S3 Gravitons in loops

- S3.1 With gravity making λ irrelevant above a transition scale k_tr, λ(k_tr) ≈ 0. Report the top mass needed for λ(k_tr) = 0 as a function of k_tr, and the k_tr at which the measured top mass satisfies it. Kill: if closing the gap needs k_tr below 10¹⁵ GeV (no gravitational mechanism without a large non-minimal coupling); report the coupling ξ ≈ M_Pl/k_tr that would be needed.
- S3.1.1.1 Compare with the published top-mass predictions of asymptotic safety (Eichhorn and Held), read at the source.
- S3.2 Higgs mass at the measured top mass from λ(k_tr) = 0 (Shaposhnikov and Wetterich 2009 logic). Kill: if it differs from 125.20 by more than the budget of E1.
- S3.4 Scalaron: r = 12/N² for N = 50 to 60 (no computation beyond the formula).

## S4 Read-out of the potential

- S4.1 One-loop effective quartic λ_eff(φ) = λ(φ) + (1/16π²)[(3/8)g₂⁴(ln(g₂²/4) − 5/6) + (3/16)(g₂²+g_Y²)²(ln((g₂²+g_Y²)/4) − 5/6) − 3y_t⁴(ln(y_t²/2) − 3/2)] at μ = φ (Landau gauge; the zero of λ_eff is gauge independent at this order). Tangency of λ_eff gives a top mass. Kill: if it differs from the tangency of λ by less than 0.3 GeV, S4 is a correction, not a cause. Compare with the published 171.2 ± 0.3 GeV (1408.0292), which uses two loops.

## S5 Vacuum state

- S5.1 Lifetime of the electroweak vacuum from the literature. S5.2, S5.3: recorded as open questions, no statistic.

## Outputs

`run.py` (this study), `output.txt`, `results.json`, `REPORT.md`. Every number in REPORT.md comes from output.txt or from a source read for it.
````

### `prs/dessert/studies/P14-decoders/run.py`

````python
"""P14: which decoder hides the 1.6 GeV? Runs the computed branches of PLAN.md (S2.1, S2.1.2, S2.2, S2.3.1, S3.1, S3.2, S4.1).

Instrument: SEED iteration-134 running (rge134.py) and its input map start() (crit134.py), copied below.
Usage: python run.py [--seed PATH_TO_SEED]   (default: $SEED_REPO or ../../../SEED)
"""
import argparse, json, math, os, sys
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("--seed", default=os.environ.get("SEED_REPO", os.path.join(os.path.dirname(__file__), "..", "..", "..", "SEED")))
args, _ = ap.parse_known_args()
sys.path.insert(0, os.path.join(args.seed, "experiments", "2026-12-07-iter134"))
import rge134 as r  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src"))
from dessert import study  # noqa: E402

STUDY_DIR, META = study.open_run(__file__)   # refuses to run unless PLAN.md is frozen and unchanged

MU0, MPL, MPLR, V = 173.34, 1.22e19, 2.435e18, 246.22
B = 0.0019
K = 1 / (16 * math.pi ** 2)
NSEG, SUB = 400, 10
LNMU = np.linspace(math.log(MU0), math.log(MPL), NSEG + 1)
out = {}


def start(Mt, Mh, a3=0.1180):
    """crit134.start: couplings at 173.34 GeV; y_t scales with M_t, lambda with M_h^2, alpha_s shifts y_t and g3."""
    Mt, Mh = np.broadcast_arrays(np.asarray(Mt, float), np.asarray(Mh, float))
    lam = 0.12604 * (Mh / 125.15) ** 2
    yt = 0.93690 * (Mt / 173.34) - 0.00042 * (a3 - 0.1184) / 0.0007
    g3 = 1.1666 + 0.00314 * (a3 - 0.1184) / 0.0007
    one = np.ones_like(Mt)
    return np.array([(math.sqrt(5 / 3) * 0.35830) ** 2 * one, 0.64779 ** 2 * one, g3 ** 2 * one, yt ** 2, lam])


def profiles(x0, extra=None):
    """Vectorised RK4 in t = ln mu^2 over the grid LNMU; returns states (NSEG+1, 5, N). extra(x, mu) adds to beta."""
    x = np.array(x0, float).reshape(5, -1); res = [x.copy()]
    for a, b in zip(LNMU[:-1], LNMU[1:]):
        h = 2 * (b - a) / SUB; mu = math.exp(a)
        f = (lambda y, m: r.beta(y) + (extra(y, m) if extra else 0))
        for k in range(SUB):
            m = math.exp(a + (k + 0.5) * (b - a) / SUB)
            k1 = f(x, m); k2 = f(x + h / 2 * k1, m); k3 = f(x + h / 2 * k2, m); k4 = f(x + h * k3, m)
            x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        res.append(x.copy())
    return np.array(res)


def root(xs, ys):
    """First zero crossing of ys(xs) by linear interpolation (xs increasing); nan if none."""
    s = np.sign(ys); i = np.where(np.diff(s) != 0)[0]
    if len(i) == 0: return float("nan")
    i = i[0]; return float(xs[i] - ys[i] * (xs[i + 1] - xs[i]) / (ys[i + 1] - ys[i]))


def lam_eff(P):
    """One-loop effective quartic at mu = phi (Landau gauge, top, W, Z; PLAN S4.1)."""
    g1s, g2s, g3s, ys, lam = P[:, 0], P[:, 1], P[:, 2], P[:, 3], P[:, 4]
    gys = 0.6 * g1s; gz = g2s + gys
    return lam + K * (3 / 8 * g2s ** 2 * (np.log(g2s / 4) - 5 / 6) + 3 / 16 * gz ** 2 * (np.log(gz / 4) - 5 / 6) - 3 * ys ** 2 * (np.log(ys / 2) - 1.5))


L10 = LNMU / math.log(10)
# ---- G0 and the measured profile
P0 = profiles(start(172.57, 125.20))[:, :, 0]
lam0 = P0[:, 4]
g0 = lam0[-1]; out["G0_lambda_MPL"] = g0
GATE = study.Gate("lambda(M_Pl) at the measured point (M_t 172.57, M_h 125.20, alpha_s 0.1180)", -0.0106, 0.0001)
GATE.check(float(g0))
print(f"G0 lambda(M_Pl) at measured point = {g0:+.5f} (target -0.0106 +- 0.0001): {'passed' if abs(g0 + 0.0106) <= 1e-4 else 'FAILED'}")
mu_cross = 10 ** root(L10, lam0); imin = lam0.argmin()
out.update(mu_instability=mu_cross, lam_min=float(lam0[imin]), mu_min=float(10 ** L10[imin]))
print(f"measured: lambda = 0 at {mu_cross:.3e} GeV; min lambda = {lam0[imin]:+.5f} at {10**L10[imin]:.2e} GeV")

# ---- top-mass grid (S3.1, tangency, endpoint, S4.1)
MT = np.arange(168.0, 176.0001, 0.02)
PG = profiles(start(MT, 125.20 * np.ones_like(MT)))          # (401, 5, n)
LAM = PG[:, 4, :]
mt_end = root(MT, LAM[-1]); mt_tan = root(MT, LAM.min(axis=0))
LE = np.stack([lam_eff(PG[:, :, j]) for j in range(len(MT))], axis=1)
mt_tan_eff = root(MT, LE.min(axis=0)); mt_end_eff = root(MT, LE[-1])
out.update(mt_endpoint=mt_end, mt_tangency=mt_tan, mt_tangency_eff=mt_tan_eff, mt_endpoint_eff=mt_end_eff)
print(f"FOUNDATION forms: end-point lambda(M_Pl)=0 -> M_t = {mt_end:.2f}; tangency min lambda=0 -> {mt_tan:.2f} GeV")
print(f"S4.1 lambda_eff (1 loop): tangency -> M_t = {mt_tan_eff:.2f} GeV (shift {mt_tan_eff - mt_tan:+.2f}); end-point -> {mt_end_eff:.2f}")

# S3.1: M_t needed for lambda(k_tr) = 0
print("S3.1 lambda(k_tr) = 0:")
s31 = []
for lk in (10.6, 11, 12, 13, 14, 15, 16, 17, 17.5, 18, 18.386, 18.5, 19.086):
    j = int(np.argmin(abs(L10 - lk))); m = root(MT, LAM[j]); s31.append((lk, m))
    print(f"   k_tr = 1e{lk:<6}: M_t = {m:7.2f} GeV")
out["S31"] = s31
k_meas = mu_cross; out["xi_needed_MPL"] = MPL / k_meas; out["xi_needed_MPLR"] = MPLR / k_meas
print(f"   measured M_t needs k_tr = {k_meas:.2e} GeV -> xi ~ M_Pl/k_tr = {MPL/k_meas:.1e} (reduced: {MPLR/k_meas:.1e})")

# S3.2: M_h at measured M_t from lambda(M_Pl) = 0 and from tangency
MH = np.arange(124.0, 132.0001, 0.02)
PH = profiles(start(172.57 * np.ones_like(MH), MH))
mh_end = root(MH, PH[-1, 4]); mh_tan = root(MH, PH[:, 4, :].min(axis=0))
out.update(mh_endpoint=mh_end, mh_tangency=mh_tan)
print(f"S3.2 M_h needed at M_t = 172.57: end-point {mh_end:.2f}, tangency {mh_tan:.2f} GeV (measured 125.20 +- 0.11)")

# ---- S2.1: a step of height h at scale m, tangency
print("S2.1 step model (additive, no feedback on running):")
s21 = []
for lm in (3, 5, 8, 10, 10.5, 10.6, 11, 13, 15):
    j = int(np.searchsorted(L10, lm)); pre = lam0[:j].min() if j > 0 else 1.0
    need = -lam0[j:].min()
    ok = pre >= -B
    s21.append((lm, float(need), bool(ok)))
    print(f"   step at 1e{lm:<5}: needs h = {need:.4f}; lambda before the step >= -B: {ok}")
out["S21"] = s21
print(f"   largest admissible step scale = instability scale {mu_cross:.2e} GeV (plus the B tolerance)")

# S2.1.2: noise
rng = np.random.default_rng(14)
N, NT = 2000, 30
ends = 0; tans = 0
for _ in range(N):
    ms = rng.uniform(3, 19, NT); hs = rng.uniform(-0.004, 0.004, NT)
    D = (hs[None, :] * (L10[:, None] >= ms[None, :])).sum(1)
    lt = lam0 + D
    ends += abs(lt[-1]) <= B; tans += abs(lt.min()) <= B
out.update(noise_endpoint=ends / N, noise_tangency=tans / N)
print(f"S2.1.2 noise ({N} histories x {NT} thresholds): pass end-point {ends/N:.3f}, pass tangency {tans/N:.3f}, gain x{(ends/N)/max(tans/N,1e-9):.1f}")

# S2.2: singlet mixing
h_need = -lam0.min()
for mS in (500, 1000, 3000):
    s2 = 2 * h_need * V ** 2 / (mS ** 2 - 125.2 ** 2)
    out[f"sin_theta_{mS}"] = math.sqrt(s2)
    print(f"S2.2 singlet m_S = {mS} GeV: sin^2 theta = {s2:.2e}, |sin theta| = {math.sqrt(s2):.3f}")

# S2.3.1: KSVZ quark (Dirac, colour triplet, Y = -1/3) above m_Q, one loop
db3, db1 = 2 / 3, 4 / 15
for mQ in (1e9, 1e10, 1e11):
    def extra(x, mu, mQ=mQ):
        e = np.zeros_like(x)
        if mu > mQ:
            e[0] = K * db1 * x[0] ** 2; e[2] = K * db3 * x[2] ** 2
        return e
    PQ = profiles(start(MT, 125.20 * np.ones_like(MT)), extra)
    m_tan_Q = root(MT, PQ[:, 4, :].min(axis=0)); m_end_Q = root(MT, PQ[-1, 4, :])
    j = int(np.argmin(abs(MT - 172.57)))
    g3pl = math.sqrt(PQ[-1, 2, j]); g3pl0 = math.sqrt(PG[-1, 2, j])
    lmin_Q = PQ[:, 4, j].min()
    out[f"KSVZ_{mQ:.0e}"] = dict(mt_tangency=m_tan_Q, mt_endpoint=m_end_Q, g3_MPL=g3pl, g3_MPL_SM=g3pl0, lam_min=float(lmin_Q))
    print(f"S2.3.1 KSVZ at {mQ:.0e}: tangency M_t {m_tan_Q:.2f} (SM {mt_tan:.2f}), end-point {m_end_Q:.2f}; g3(M_Pl) {g3pl:.4f} vs SM {g3pl0:.4f}; min lambda at measured M_t {lmin_Q:+.5f}")

# S3.4 scalaron
for Ne in (50, 55, 60):
    print(f"S3.4 scalaron r = 12/N^2, N = {Ne}: {12/Ne**2:.4f}")

study.record(STUDY_DIR, META, [GATE], json.loads(json.dumps(out, default=float)), "cpu", bool(GATE.passed))
````

### `prs/dessert/studies/P14-decoders/output.txt`

````text
G0 lambda(M_Pl) at measured point = -0.01060 (target -0.0106 +- 0.0001): passed
measured: lambda = 0 at 3.823e+10 GeV; min lambda = -0.01090 at 3.72e+17 GeV
FOUNDATION forms: end-point lambda(M_Pl)=0 -> M_t = 170.81; tangency min lambda=0 -> 170.78 GeV
S4.1 lambda_eff (1 loop): tangency -> M_t = 170.83 GeV (shift +0.05); end-point -> 170.84
S3.1 lambda(k_tr) = 0:
   k_tr = 1e10.6  : M_t =  172.54 GeV
   k_tr = 1e11    : M_t =  172.29 GeV
   k_tr = 1e12    : M_t =  171.76 GeV
   k_tr = 1e13    : M_t =  171.39 GeV
   k_tr = 1e14    : M_t =  171.13 GeV
   k_tr = 1e15    : M_t =  170.95 GeV
   k_tr = 1e16    : M_t =  170.84 GeV
   k_tr = 1e17    : M_t =  170.79 GeV
   k_tr = 1e17.5  : M_t =  170.78 GeV
   k_tr = 1e18    : M_t =  170.78 GeV
   k_tr = 1e18.386: M_t =  170.78 GeV
   k_tr = 1e18.5  : M_t =  170.79 GeV
   k_tr = 1e19.086: M_t =  170.81 GeV
   measured M_t needs k_tr = 3.82e+10 GeV -> xi ~ M_Pl/k_tr = 3.2e+08 (reduced: 6.4e+07)
S3.2 M_h needed at M_t = 172.57: end-point 128.67, tangency 128.69 GeV (measured 125.20 +- 0.11)
S2.1 step model (additive, no feedback on running):
   step at 1e3    : needs h = 0.0109; lambda before the step >= -B: True
   step at 1e5    : needs h = 0.0109; lambda before the step >= -B: True
   step at 1e8    : needs h = 0.0109; lambda before the step >= -B: True
   step at 1e10   : needs h = 0.0109; lambda before the step >= -B: True
   step at 1e10.5 : needs h = 0.0109; lambda before the step >= -B: True
   step at 1e10.6 : needs h = 0.0109; lambda before the step >= -B: True
   step at 1e11   : needs h = 0.0109; lambda before the step >= -B: True
   step at 1e13   : needs h = 0.0109; lambda before the step >= -B: False
   step at 1e15   : needs h = 0.0109; lambda before the step >= -B: False
   largest admissible step scale = instability scale 3.82e+10 GeV (plus the B tolerance)
S2.1.2 noise (2000 histories x 30 thresholds): pass end-point 0.088, pass tangency 0.056, gain x1.6
S2.2 singlet m_S = 500 GeV: sin^2 theta = 5.64e-03, |sin theta| = 0.075
S2.2 singlet m_S = 1000 GeV: sin^2 theta = 1.34e-03, |sin theta| = 0.037
S2.2 singlet m_S = 3000 GeV: sin^2 theta = 1.47e-04, |sin theta| = 0.012
S2.3.1 KSVZ at 1e+09: tangency M_t 170.85 (SM 170.78), end-point 170.91; g3(M_Pl) 0.4989 vs SM 0.4872; min lambda at measured M_t -0.01037
S2.3.1 KSVZ at 1e+10: tangency M_t 170.82 (SM 170.78), end-point 170.88; g3(M_Pl) 0.4977 vs SM 0.4872; min lambda at measured M_t -0.01054
S2.3.1 KSVZ at 1e+11: tangency M_t 170.80 (SM 170.78), end-point 170.86; g3(M_Pl) 0.4965 vs SM 0.4872; min lambda at measured M_t -0.01065
S3.4 scalaron r = 12/N^2, N = 50: 0.0048
S3.4 scalaron r = 12/N^2, N = 55: 0.0040
S3.4 scalaron r = 12/N^2, N = 60: 0.0033
````

### `prs/dessert/studies/P14-decoders/REPORT.md`

````markdown
# P14 report: which decoder hides the 1.6 GeV?

Run 2026-12-08 after the plan was frozen (`PLAN.md`, sha256 `1bc6affe…`, commit 25766fe). Every computed number is in `output.txt` (from `run.py`); every literature number names its source. Gate G0 passed: λ(M_Pl) = −0.01060 at the measured point.

## The gap

| Form of FOUNDATION | Top mass needed |
| --- | --- |
| end point, λ(1.22 × 10¹⁹ GeV) = 0 | 170.81 GeV |
| tangency, min λ = 0 (invariant under the end scale) | 170.78 GeV (the measured trajectory has its minimum at 3.7 × 10¹⁷ GeV; the touching point of the tangent trajectory is not printed by this run) |
| measured | 172.57 ± 0.29 GeV (PDG 2024, direct) |

The two forms agree to 0.03 GeV because the measured trajectory is flat near its minimum. Measured λ crosses zero at 3.8 × 10¹⁰ GeV.

## Verdict by branch

| Branch | Result | Kill criterion | Verdict |
| --- | --- | --- | --- |
| **S1 read-out** | definitions: direct 172.57 ± 0.29; pole from cross section 172.4 ± 0.7; MS-bar from cross section 162.5 +2.1 −1.5 (PDG 2024). Monte Carlo-to-pole interpretation "hard to quantify" (PDG); renormalon ≈ 110 MeV plus ≈ 300 MeV from five loops and beyond (1605.03609). E14 (161.44 ± 0.29) vs 162.5: 0.6σ. | spread + interpretation < 0.5 GeV → cannot close alone | **Partial.** Up to ≈ 0.5 GeV of the 1.8 GeV; cannot close it alone. Threshold-scan forecast: if m_t(m_t) stays at 162.5, E14 is excluded at ≈ 3.4σ (σ ≈ 0.31 GeV, my arithmetic). |
| **S2.1 desert, tangency** | a step must come below 3.8 × 10¹⁰ GeV and be h = 0.0109 high (additive model) | positive contribution above the instability scale, or negative | scalaron (above 3 × 10¹³) and heavy right-handed neutrinos **killed**; thresholds below 4 × 10¹⁰ GeV **alive** |
| S2.1.2 noise | random histories passing: end point 8.8 %, tangency 5.6 % | — | the invariant form sharpens the meter only **× 1.6** |
| **S2.2 singlet ~1 TeV** | needs \|sin θ\| = 0.037 (0.075 at 500 GeV, 0.012 at 3 TeV) | excluded by Higgs couplings | **alive**: global fits allow \|sin θ\| < 0.22 (2307.01615) |
| **S2.3.1 SMASH quark** | KSVZ quark at 10¹⁰ GeV moves the tangency top mass by +0.04 GeV; g3(M_Pl) 0.4977 vs 0.4872 | — | the quark does not fill the gap; in SMASH the scalar threshold must. Its trace is g3(M_Pl) (α₃⁻¹ lower by ≈ 2.2), visible only against a gauge condition at M_Pl (P13), not set yet |
| **S3.1 gravitons** | with λ(k_tr) = 0 the top mass is 170.78–170.95 GeV for any k_tr from 10¹⁵ to 10¹⁹ GeV; the measured mass needs k_tr = 3.8 × 10¹⁰ GeV, ξ ≈ M_Pl/k_tr ≈ 3 × 10⁸ (6 × 10⁷ with reduced M_Pl) | needs k_tr < 10¹⁵ GeV | **killed** as the cause. Published asymptotic safety predicts M_t,pole ≈ 171 GeV (Eichhorn and Held, 1707.01107): it sits on FOUNDATION, not on the measurement |
| S3.2 | M_h needed at the measured top: 128.67 (end point), 128.69 GeV (tangency), measured 125.20 | differs by more than the E1 budget | **killed** by the stated criterion; not independent of the top-mass gap (the same residual in M_h units) |
| S3.4 scalaron | r = 0.0033–0.0048 (N = 60–50) | — | witness only; the scalaron is already killed in S2.1 |
| **S4.1 potential** | one-loop λ_eff tangency: 170.83 GeV, shift +0.05 GeV | shift < 0.3 GeV | **killed** as the cause (a correction). The published two-loop gauge-independent bound is 171.2 ± 0.3 GeV (1408.0292); the 0.4 GeV between it and ours is not resolved here (different inputs and loop order) |
| **S5 state** | lifetime ≈ 10¹³⁹ years, > 10⁵⁸ years at 95 % (1707.08124) | — | not a cause of the gap; S5.2 and S5.3 open |

## What the negative results say

1. **The prediction does not depend on where gravity starts.** From 10¹⁵ to 10¹⁹ GeV the required top mass moves by 0.17 GeV. FOUNDATION's 170.8 GeV is therefore robust against the gravity decoder, and asymptotic safety (≈ 171 GeV) lands on the same value. Gravity is the mechanism that would *impose* FOUNDATION, not a correction that removes the gap.
2. **A sharp dichotomy if the top mass stays at 172.6 GeV:** either a positive scalar threshold below 4 × 10¹⁰ GeV, or a Higgs coupling to curvature ξ ~ 10⁸ (Higgs inflation uses ξ ~ 10⁴). Nothing in between closes the gap.
3. **The meter needs a second, independent witness.** Tangency removes the end-scale artefact but gains only × 1.6 in specificity against random deserts. S3.2 is not a second witness (same residual). The independent ones are m_t(m_t) from a threshold scan (S1) and the gauge running (P13); S2.2's mixing (0.037) is below today's Higgs-coupling reach.
4. **Of the full gap of 1.8 GeV**, up to ≈ 0.5 GeV can be read-out (S1), ≈ 0.05 GeV the potential (S4), nothing gravity at the Planck end (S3). The rest needs either a desert threshold below 4 × 10¹⁰ GeV or a top mass that moves down.

## Open

S2.3.3 gravitational waves from axion strings (needs a string-network calculation); S3.3 f_g and Δ₁₂₃; S4.2 scheme; S5.2 reheating against 3.8 × 10¹⁰ GeV; S5.3 multiple-point principle as a condition on the state. The step model of S2.1 ignores the feedback of new particles on the running; a full model of the singlet and of SMASH is the next run.
````

### `prs/dessert/studies/P15-residents/README.md`

````markdown
# P15: which scalars can fill the meter, and what would betray each?

## Question

Which scalar particles can supply the push the top mass points to (P7, P14), suddenly at tree level or gradually through loops, and which other measurement would show each of them?

## Why it matters

P14 cleared gravity at the Planck end and the read-out of the potential, and left one live suspect in the desert: a positive scalar threshold below the instability scale. The ledger (P1, P11) holds singlets only. The complete list of scalars that couple linearly to Standard Model fields is published (1711.10391); this study puts that list on the meter, so that the search for the resident runs over a short, justified list instead of over every imaginable particle.

Result in one line: three scalars can fill the gap at once (a singlet and two triplets), any other scalar can fill it gradually with a medium-strength tie to the Higgs, and nothing computed here kills any of them; each has its own witness. See [REPORT.md](REPORT.md); plan in [PLAN.md](PLAN.md), frozen before the run; run with `python run.py` (about seven minutes; output in `output.txt`).
````

### `prs/dessert/studies/P15-residents/study.toml`

````toml
id = "P15"
title = "Which scalar particles can supply the push the top mass points to, suddenly or gradually, and what would betray each of them?"
short = "residents"
status = "run"
question = "Which scalar particles can supply the push the top mass points to, suddenly or gradually, and what would betray each of them?"
plain = "P14 left one live suspect: a new boson that appears early enough. The published catalogue of scalars that can talk to known particles has 19 entries. Three of them push the Higgs self-interaction up at once when they appear: a singlet and two triplets, one of which is the particle of a known mechanism for neutrino masses. Each can fill the gap at any mass from about a TeV up to 4 x 10^10 GeV, and each would show differently: the singlet in the Higgs couplings, the triplets in the W mass with opposite signs. Any other scalar can fill the gap gradually if its tie to the Higgs is of medium strength, the stronger the later it appears. Nothing computed here rules any of them out; the list is short, but it does not pick one."
next = "Review to write. Raise 1711.10391 and the electroweak-fit note to L3 to remove the partial tag; read the direct-search limits for the three class T scalars; put the rows of section 5 into a third version of the ledger (a new study); give P13 its target so that the triplets and coloured scalars get a second meter."
depends = ["P2", "P3", "P4", "P14"]

[plan]
sha256 = "4220d15ab4cf90cf9a3540d4953476c9663a2a974c289f715b6b7804a4954829"
frozen = "2026-12-08"
history = []

[[gate]]
name = "lambda(M_Pl) at the reference point of 1307.3536 through this integrator, residents off"
source = "1307.3536"
target = "-0.0143"
tolerance = "0.0001"
status = "passed"

[[gate]]
name = "KR-b point through this integrator with N = 1"
source = "1407.6015"
target = "-0.0029"
tolerance = "0.0005"
status = "passed"

[[gate]]
name = "this integrator minus dessert.extended, Z2 singlet point (lambda at M_Pl)"
source = "SEED: definition"
target = "0"
tolerance = "1e-6"
status = "passed"

[[gate]]
name = "this integrator minus dessert.extended, jump of 0.01 at 1e8 GeV (lambda at M_Pl)"
source = "SEED: definition"
target = "0"
tolerance = "1e-6"
status = "passed"
````

### `prs/dessert/studies/P15-residents/PLAN.md`

````markdown
# P15 plan: which scalars can fill the meter, and what would betray each?

Written 2026-12-08, before any run of this study. The owner's question: narrow the candidates for the unknown resident of the desert to those that are not illogical, and say how each could be caught. It follows P14 (only a positive scalar threshold below the instability scale closes the gap) and two limits of the ledger: P3 and P9 counted one kind of resident (singlets), and P4 killed only the stable singlet that is all of dark matter.

## 1. Instrument and inputs

- `dessert.sm.beta` (three loops) plus one-loop resident terms written in this study's `run.py`: a generalisation of `dessert.extended` to N real components, to the one-loop gauge coefficients of a charged multiplet, and to a jump. RK4 in t = ln μ², 2000 steps with a grid point at the threshold. Convergence: 4000 steps must change every printed jump or coupling by less than 1 %; otherwise the point is not read.
- Inputs: P7 row A (M_t 172.60, M_h 125.20, α_s 0.1180, M_W 80.3692) through `matching.start`; μ from M_t to `engine.MPL`.
- Statistic: **tangency** (P14). The smallest jump, or portal coupling, for which the minimum of λ(μ) over [M_t, M_Pl] is not negative.
- Constants fixed here: v = 246.22 GeV, α(M_Z) = 1/127.95, m_h = 125.20 GeV, m_ν = 0.05 eV, perturbativity bound 4π (the mask of P3).

## 2. Gates

Each passes when |value − target| ≤ tolerance.

| # | gate | source | target | tolerance |
|---|---|---|---|---|
| 1 | λ(M_Pl) at the reference point of 1307.3536 through this integrator, residents off | 1307.3536 | −0.0143 | 0.0001 |
| 2 | KR-b point through this integrator with N = 1 (M_S 620 GeV, λ_hS 0.185, λ_s 1/6): λ(1.2 × 10¹⁹ GeV) | 1407.6015 | −0.0029 | 0.0005 |
| 3 | this integrator minus `dessert.extended` (validated in P2) at the Z₂ singlet point M_S = 1 TeV, λ_hS = 0.2, λ_s = 0.1: λ(M_Pl) | SEED: definition | 0 | 10⁻⁶ |
| 4 | the same difference for a jump of 0.01 at 10⁸ GeV | SEED: definition | 0 | 10⁻⁶ |

If a gate fails, nothing below is read.

## 3. Part A: the catalogue (by citation, no run)

The scalars that have a renormalisable linear coupling to Standard Model fields are the 19 of 1711.10391, table 1. A tree-level term in the quartic (their C_φ4, eq. D.6) comes from three of them: the singlet 𝒮 (1,1)₀ and the triplets Ξ (1,3)₀ and Ξ₁ (1,3)₁, with

δλ = κ²/(2M²) for 𝒮 and Ξ, δλ = 2|κ|²/M² for Ξ₁,

and λ above the threshold larger than below (eq. D.8). The second doublet φ and the quadruplets Θ₁, Θ₃ reach only |H|⁶ at tree level (eq. D.42). So there are two classes: **class T** (𝒮, Ξ, Ξ₁: a sudden push) and **class L** (any scalar with a portal |H|²|X|²: a gradual push through loops). The note `literature/1711.10391.md` is at L2, so every statement that rests on it is marked partial.

## 4. Part B: class T, the sudden push

Masses M = 10³, 10⁴, 10⁶, 10⁸, 10¹⁰ and 3 × 10¹⁰ GeV. Above M: the jump δλ, and the one-loop gauge coefficients of the multiplet, Δb₂ = 1/3 for Ξ; Δb₂ = 2/3 and Δb₁ = 3/5 (SU(5) normalisation) for Ξ₁; none for 𝒮. Portal quartics are zero in the main run. Reported: the δλ(M) of tangency, g₂ at M_Pl, and the witnesses, in closed form from δλ:

- 𝒮: |sin θ| = [2 δλ v²/(M² − m_h²)]^½ (the formula of P14);
- Ξ: T = +2 δλ v²/(α M²), from C_φD = −2κ²/M⁴ (eq. D.44) and αT = −v² C_φD/2;
- Ξ₁: T = −δλ v²/(α M²), from C_φD = +4|κ|²/M⁴; the triplet's vacuum value v_Δ = (δλ/2)^½ v²/M; the neutrino Yukawa scale y = m_ν/v_Δ.

Variant for Ξ: the portal (λ_p/2)|H|²Ξ² and the self-coupling (λ_Ξ/4)(Ξ²)² start at zero at M and run at one loop (per d ln μ, in units of 1/16π²; N = 3):

β_λ ⊃ (3/2)λ_p², β_λp = λ_p[12λ + 10λ_Ξ + 4λ_p + 6y_t² − (33/2)g₂² − (3/2)g′²] + 6g₂⁴, β_λΞ = 2λ_p² + 22λ_Ξ² − 24g₂²λ_Ξ + 12g₂⁴.

The g⁴ and g² terms were derived for this plan from the one-loop effective potential (the same derivation gives the Standard Model's (3/8)[2g₂⁴ + (g₂² + g′²)²] and the N = 1 limit equals `extended`); they are not taken from a source and are checked by no gate. The variant is therefore reported as an estimate of the size of the neglected term, not as a result.

**Kill.** A candidate of class T is killed if no mass below the instability scale meets its witness bound. Bounds, fixed here:

- 𝒮: |sin θ| < 0.216 (2307.01615, as in P14).
- Ξ, Ξ₁: T inside the 2σ interval at S = 0 and U = 0 of the fit of 2607.09861 (S = 0.01 ± 0.07, T = 0.02 ± 0.05, correlation +0.94), that is T ∈ [−0.021, +0.047] (my arithmetic: mean 0.02 − 0.94 × (0.05/0.07) × 0.01, width 0.05 × (1 − 0.94²)^½). Reported beside it: the marginal 2σ interval [−0.08, +0.12]. The conditional interval is the primary one because these triplets shift T and not S at tree level.

The lower end of each mass window is where the bound is met; the upper end is the instability scale. Both notes behind the bounds are at L2 or below: the windows are partial.

## 5. Part C: class L, the gradual push

A gauge-neutral proxy: N real scalars X_i with V ⊃ (λ_p/2)|H|² X² + (λ_X/4)(X²)², no vacuum value, switched on at M. One loop, same units:

β_λ ⊃ (N/2)λ_p², β_λp = λ_p[12λ + 2(N + 2)λ_X + 4λ_p + 6y_t² − (9/2)g₂² − (3/2)g′²], β_λX = 2λ_p² + 2(N + 8)λ_X².

N = 1, 2, 4, 12 (a real singlet, a complex singlet, a doublet's four components, a coloured doublet's twelve); M = 10³, 10⁴, 10⁶, 10⁸, 10¹⁰ GeV; λ_X(M) = 0 (variant: 0.1 for N = 1, the choice of P3). Reported: the smallest λ_p(M) of tangency, and λ_p, λ_X at M_Pl.

**Kill at a mass:** a coupling above 4π before M_Pl at the tangency point, or no solution below λ_p = 4. The proxy leaves out the multiplet's own gauge terms and its other portal invariants; it is exact only for gauge singlets, and the report says so. The stable Z₂ singlet that is all of dark matter stays killed (P4) and is not rerun.

## 6. Part D: the Landau-pole filter (closed form)

A complex scalar SU(2) n-plet at M adds Δb₂ = n(n² − 1)/36. At one loop g₂ has a pole at μ_L = M exp[2π/(b₂′ α₂(M))] when b₂′ = −19/6 + Δb₂ is positive. n = 3, 5, 7, 9; M = 10³, 10⁶, 10¹⁰ GeV; α₂(M) from the Standard Model run. **Kill:** μ_L < M_Pl. This is the gauge coupling only; the quartic couplings of large multiplets can fail earlier and are not computed here.

## 7. Outputs

`run.py`, `output.txt`, `results.json`, `REPORT.md` with: the gates; the table of class T (jump, witnesses, mass windows); the table of class L (portal by N and M, with the masked points); the Landau table; and the rows proposed for a third version of the ledger. Every number in the report comes from `output.txt` or from a source named beside it.
````

### `prs/dessert/studies/P15-residents/run.py`

````python
"""Study P15: which scalars can fill the meter (class T, a sudden push; class L, a gradual push), on the tangency
statistic, with the witness of each (PLAN.md, frozen)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, extended, matching, sm, study  # noqa: E402

D, META = study.open_run(__file__)
IN = (172.60, 125.20, 0.1180, 80.3692)          # P7 row A
X0 = matching.start(*IN)
MPL, K = engine.MPL, sm.K
V, ALPHA, MH, MNU = 246.22, 1 / 127.95, 125.20, 0.05e-9   # GeV
FOURPI = 4 * math.pi
STEPS = 2000
MASSES_T = (1e3, 1e4, 1e6, 1e8, 1e10, 3e10)
MASSES_L = (1e3, 1e4, 1e6, 1e8, 1e10)
SIN_MAX, T_COND, T_MARG = 0.216, (-0.021, 0.047), (-0.08, 0.12)
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def beta(y, on, N, db, trip):
    """dy/dt with t = ln mu^2. y = (g1^2, g2^2, g3^2, yt^2, lambda, lam_p, lam_X), shape (7, n).
    on: resident switched on; N: its real components; db: one-loop gauge coefficients it adds (b1 SU(5), b2, b3);
    trip: add the real triplet's own gauge terms in the portal and self-coupling (PLAN section 4, variant)."""
    G1, G2, G3, Y, L, lp, lx = y
    out = np.zeros_like(y)
    out[:5] = sm.beta(y[:5], 3)
    if not on:
        return out
    gp2 = 0.6 * G1
    out[0] += K * db[0] * G1 ** 2
    out[1] += K * db[1] * G2 ** 2
    out[2] += K * db[2] * G3 ** 2
    out[4] += K / 2 * (N / 2) * lp ** 2
    bp = lp * (12 * L + 2 * (N + 2) * lx + 4 * lp + 6 * Y - 4.5 * G2 - 1.5 * gp2)
    bx = 2 * lp ** 2 + 2 * (N + 8) * lx ** 2
    if trip:
        bp = bp - 12 * G2 * lp + 6 * G2 ** 2
        bx = bx - 24 * G2 * lx + 12 * G2 ** 2
    out[5] = K / 2 * bp
    out[6] = K / 2 * bx
    return out


def integrate(y, mu_a, mu_b, steps, on, N=0, db=(0.0, 0.0, 0.0), trip=False):
    """RK4 from mu_a to mu_b. Returns the state at mu_b, the smallest lambda on the grid (both ends included) and the
    largest |lambda|, |lam_p|, |lam_X| on the grid."""
    y = np.array(y, dtype=float)
    ta, tb = 2 * math.log(mu_a), 2 * math.log(mu_b)
    h = (tb - ta) / steps
    lmin = y[4].copy()
    cmax = np.max(np.abs(y[4:7]), axis=0)
    with np.errstate(all="ignore"):
        for _ in range(steps):
            k1 = beta(y, on, N, db, trip)
            k2 = beta(y + h / 2 * k1, on, N, db, trip)
            k3 = beta(y + h / 2 * k2, on, N, db, trip)
            k4 = beta(y + h * k3, on, N, db, trip)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            lmin = np.where(np.isfinite(y[4]) & np.isfinite(lmin), np.minimum(lmin, y[4]), np.nan)
            cmax = np.fmax(cmax, np.max(np.abs(np.nan_to_num(y[4:7], nan=np.inf)), axis=0))
    return y, lmin, cmax


def below(x0, mu0, mu1, M, steps):
    """The Standard Model segment from mu0 to the threshold M; the grid has a point at M, as in dessert.extended."""
    frac = (math.log(M) - math.log(mu0)) / (math.log(mu1) - math.log(mu0))
    s1 = int(min(max(round(steps * frac), 1), steps - 1))
    y0 = np.zeros((7, 1))
    y0[:5, 0] = np.asarray(x0, dtype=float).reshape(5)
    yM, lmin1, _ = integrate(y0, mu0, M, s1, False)
    return yM, float(lmin1[0]), steps - s1


def above(yM, M, mu1, s2, param, kind, N=0, db=(0.0, 0.0, 0.0), trip=False, lx0=0.0):
    """n copies from M to mu1 with the resident on. kind 'jump': lambda += param at M. kind 'portal': lam_p(M) = param."""
    param = np.atleast_1d(np.asarray(param, dtype=float))
    y = np.repeat(yM, len(param), axis=1)
    if kind == "jump":
        y[4] = y[4] + param
    else:
        y[5] = param
    y[6] = lx0
    return integrate(y, M, mu1, s2, True, N, db, trip)


def solve(M, kind, lo, hi, steps=STEPS, rounds=3, **kw):
    """The smallest jump or portal for which lambda is never negative on [M_t, M_Pl] (tangency), by `rounds` nested
    grids of 65 points; the state returned is the grid column of the solution. None if there is none in [lo, hi]."""
    yM, lmin1, s2 = below(X0[0], IN[0], MPL, M, steps)
    if lmin1 < 0:
        return None
    for _ in range(rounds):
        grid = np.linspace(lo, hi, 65)
        y, lmin2, cmax = above(yM, M, MPL, s2, grid, kind, **kw)
        ok = np.isfinite(lmin2) & (lmin2 >= 0)
        if not ok.any():
            return None
        i = int(np.argmax(ok))
        if i == 0:
            break
        lo, hi = grid[i - 1], grid[i]
    return {"p": float(grid[i]), "y": y[:, i].copy(), "lmin": float(lmin2[i]), "cmax": float(cmax[i])}


def change(M, kind, s, **kw):
    """Relative change of the solution when the steps are doubled: one grid of 65 points within 2 % of it. A solution
    that leaves that bracket counts as a change of 2 % or more (not converged)."""
    s4 = solve(M, kind, 0.98 * s["p"], 1.02 * s["p"], steps=2 * STEPS, rounds=1, **kw)
    return 1.0 if s4 is None else abs(s4["p"] - s["p"]) / s["p"]


# ---------------------------------------------------------------- gates
say(f"P15: residents on the tangency meter; CPU float64, {STEPS} steps (convergence against {2 * STEPS})")
g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
XREF = matching.start(173.34, 125.15, 0.1184, 80.384)
yr = np.zeros((7, 1)); yr[:5, 0] = XREF[0]
g[0].check(float(integrate(yr, 173.34, MPL, STEPS, False)[0][4, 0]))
KR = np.array([5 / 3 * 0.358725 ** 2, 0.648184 ** 2, 1.16449 ** 2, 0.935644 ** 2, 0.126971])
yM, _, s2 = below(KR, 173.1, 1.2e19, 620.0, STEPS)
g[1].check(float(above(yM, 620.0, 1.2e19, s2, [0.185], "portal", N=1, lx0=1 / 6)[0][4, 0]))
yM, _, s2 = below(X0[0], IN[0], MPL, 1e3, STEPS)
mine = float(above(yM, 1e3, MPL, s2, [0.2], "portal", N=1, lx0=0.1)[0][4, 0])
ref = float(extended.run(X0, IN[0], MPL, steps=STEPS, M_S=1e3, lam_hS=0.2, lam_s=0.1)["x"][0, 4])
g[2].check(mine - ref)
yM, _, s2 = below(X0[0], IN[0], MPL, 1e8, STEPS)
mine = float(above(yM, 1e8, MPL, s2, [0.01], "jump")[0][4, 0])
ref = float(extended.run(X0, IN[0], MPL, steps=STEPS, M_J=1e8, dlam=0.01)["x"][0, 4])
g[3].check(mine - ref)
for x in g:
    say(x.line())
passed = all(x.passed for x in g)

# ---------------------------------------------------------------- the Standard Model line
y0 = np.zeros((7, 1)); y0[:5, 0] = X0[0]
grid_mu = np.logspace(math.log10(IN[0]), math.log10(MPL), 801)
prof = [y0[:, 0].copy()]
yy = y0
for a, b in zip(grid_mu[:-1], grid_mu[1:]):
    yy, _, _ = integrate(yy, a, b, 4, False)
    prof.append(yy[:, 0].copy())
prof = np.array(prof)
lam_sm = prof[:, 4]
ic = int(np.argmax(lam_sm < 0))
L10 = np.log10(grid_mu)
MU_INST = 10 ** (L10[ic - 1] - lam_sm[ic - 1] * (L10[ic] - L10[ic - 1]) / (lam_sm[ic] - lam_sm[ic - 1]))
im = int(lam_sm.argmin())
say()
say(f"Standard Model, row A: lambda(M_Pl) = {lam_sm[-1]:+.5f}; lambda = 0 at {MU_INST:.3e} GeV (the instability scale); "
    f"smallest lambda {lam_sm[im]:+.5f} at {grid_mu[im]:.2e} GeV")
numbers = {"lam_sm_MPL": float(lam_sm[-1]), "mu_instability": float(MU_INST), "lam_sm_min": float(lam_sm[im]),
           "mu_min": float(grid_mu[im])}
worst = 0.0

# ---------------------------------------------------------------- part B: class T
say()
say("Part B, class T (sudden push): the jump of tangency and the witnesses")
FIELDS = (("S   (1,1)_0", (0.0, 0.0, 0.0), {}), ("Xi  (1,3)_0", (0.0, 1 / 3, 0.0), {}),
          ("Xi1 (1,3)_1", (3 / 5, 2 / 3, 0.0), {}),
          ("Xi  variant: portal and self-coupling from zero", (0.0, 1 / 3, 0.0), {"N": 3, "trip": True}))
tabT = {}
for name, db, kw in FIELDS:
    key = name.split()[0] + ("_variant" if "variant" in name else "")
    tabT[key] = []
    say(f"  {name}")
    for M in MASSES_T:
        s = solve(M, "jump", 0.0, 0.03, db=db, **kw)
        if s is None:
            say(f"    M = {M:8.1e} GeV: no solution")
            tabT[key].append({"M": M, "dlam": None})
            continue
        d = s["p"]
        worst = max(worst, change(M, "jump", s, db=db, **kw))
        row = {"M": M, "dlam": d, "g2_MPL": math.sqrt(s["y"][1]), "g1_MPL": math.sqrt(s["y"][0]),
               "lam_p_MPL": float(s["y"][5]), "lam_X_MPL": float(s["y"][6]), "cmax": s["cmax"]}
        txt = f"    M = {M:8.1e} GeV: jump {d:.5f}; g2(M_Pl) {row['g2_MPL']:.4f}"
        if key == "S":
            row["sin_theta"] = math.sqrt(2 * d * V ** 2 / (M ** 2 - MH ** 2))
            txt += f"; |sin theta| {row['sin_theta']:.2e}"
        if key.startswith("Xi") and not key.startswith("Xi1"):
            row["T"] = 2 * d * V ** 2 / (ALPHA * M ** 2)
            txt += f"; T {row['T']:+.2e}"
            if kw:
                txt += f"; lam_p(M_Pl) {row['lam_p_MPL']:.3f}, lam_Xi(M_Pl) {row['lam_X_MPL']:.3f}"
        if key == "Xi1":
            row["T"] = -d * V ** 2 / (ALPHA * M ** 2)
            row["v_Delta_GeV"] = math.sqrt(d / 2) * V ** 2 / M
            row["y_nu"] = MNU / row["v_Delta_GeV"]
            txt += (f"; T {row['T']:+.2e}; v_Delta {row['v_Delta_GeV']:.3e} GeV; y = m_nu/v_Delta {row['y_nu']:.2e}; "
                    f"g1(M_Pl) {row['g1_MPL']:.4f}")
        say(txt)
        tabT[key].append(row)
numbers["class_T"] = tabT


def dlam_at(key, M):
    """The jump of tangency at mass M: linear in log M between the planned masses, flat outside."""
    rows = [r for r in tabT[key] if r["dlam"] is not None]
    return float(np.interp(math.log10(M), [math.log10(r["M"]) for r in rows], [r["dlam"] for r in rows]))


def lower_edge(f, bound):
    """Smallest mass at which the witness f(M) is within the bound (f falls with M); bisection in log M."""
    lo, hi = math.log10(130.0), math.log10(MU_INST)
    if f(10 ** hi) > bound:
        return None
    if f(10 ** lo) <= bound:
        return 10 ** lo
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if f(10 ** mid) <= bound else (mid, hi)
    return 10 ** hi


win = {}
win["S"] = lower_edge(lambda M: math.sqrt(2 * dlam_at("S", M) * V ** 2 / (M ** 2 - MH ** 2)), SIN_MAX)
win["Xi_cond"] = lower_edge(lambda M: 2 * dlam_at("Xi", M) * V ** 2 / (ALPHA * M ** 2), T_COND[1])
win["Xi_marg"] = lower_edge(lambda M: 2 * dlam_at("Xi", M) * V ** 2 / (ALPHA * M ** 2), T_MARG[1])
win["Xi1_cond"] = lower_edge(lambda M: dlam_at("Xi1", M) * V ** 2 / (ALPHA * M ** 2), -T_COND[0])
win["Xi1_marg"] = lower_edge(lambda M: dlam_at("Xi1", M) * V ** 2 / (ALPHA * M ** 2), -T_MARG[0])
say()
say(f"  mass windows (upper end: the instability scale {MU_INST:.2e} GeV):")
say(f"    S  : from {win['S']:.0f} GeV (|sin theta| < {SIN_MAX})")
say(f"    Xi : from {win['Xi_cond']:.0f} GeV (T < {T_COND[1]}, conditional at S = 0); from {win['Xi_marg']:.0f} GeV (T < {T_MARG[1]}, marginal)")
say(f"    Xi1: from {win['Xi1_cond']:.0f} GeV (T > {T_COND[0]}, conditional); from {win['Xi1_marg']:.0f} GeV (T > {T_MARG[0]}, marginal)")
d1 = dlam_at("Xi1", win["Xi1_cond"]); d2 = dlam_at("Xi1", MU_INST)
y_lo = MNU / (math.sqrt(d1 / 2) * V ** 2 / win["Xi1_cond"]); y_hi = MNU / (math.sqrt(d2 / 2) * V ** 2 / MU_INST)
say(f"    Xi1: neutrino Yukawa scale y = m_nu/v_Delta runs from {y_lo:.1e} (lower edge) to {y_hi:.1e} (instability scale)")
numbers["windows"] = {k: (None if v is None else float(v)) for k, v in win.items()}
numbers["Xi1_y_range"] = [y_lo, y_hi]
killed_T = [k for k in ("S", "Xi_cond", "Xi1_cond") if win[k] is None]
say(f"  killed in class T: {killed_T if killed_T else 'none'}")

# ---------------------------------------------------------------- part C: class L
say()
say("Part C, class L (gradual push): the smallest portal lam_p(M) of tangency, gauge-neutral proxy, lam_X(M) = 0")
tabL = {}
for N, lx0 in ((1, 0.0), (2, 0.0), (4, 0.0), (12, 0.0), (1, 0.1)):
    key = f"N{N}" + ("_lx0.1" if lx0 else "")
    tabL[key] = []
    say(f"  N = {N}" + (" (variant lam_X(M) = 0.1, the choice of P3)" if lx0 else ""))
    for M in MASSES_L:
        s = solve(M, "portal", 0.0, 4.0, N=N, lx0=lx0)
        if s is None:
            say(f"    M = {M:8.1e} GeV: no perturbative solution below lam_p = 4")
            tabL[key].append({"M": M, "lam_p": None})
            continue
        worst = max(worst, change(M, "portal", s, N=N, lx0=lx0))
        masked = s["cmax"] > FOURPI
        row = {"M": M, "lam_p": s["p"], "lam_p_MPL": float(s["y"][5]), "lam_X_MPL": float(s["y"][6]),
               "cmax": s["cmax"], "masked": bool(masked), "N_lam_p2": N * s["p"] ** 2}
        say(f"    M = {M:8.1e} GeV: lam_p {s['p']:.4f} (N lam_p^2 = {row['N_lam_p2']:.3f}); at M_Pl: lam_p {row['lam_p_MPL']:.3f}, "
            f"lam_X {row['lam_X_MPL']:.3f}; largest coupling on the way {s['cmax']:.2f}" + ("  MASKED (> 4 pi)" if masked else ""))
        tabL[key].append(row)
numbers["class_L"] = tabL

# ---------------------------------------------------------------- part D: Landau poles of g2
say()
say("Part D, one-loop pole of g2 for a complex scalar SU(2) n-plet at M (kill: below M_Pl)")
tabD = []
for M in (1e3, 1e6, 1e10):
    a2 = float(np.interp(math.log10(M), L10, prof[:, 1])) / FOURPI
    for n in (3, 5, 7, 9):
        b = -19 / 6 + n * (n * n - 1) / 36
        if b <= 0:
            say(f"    M = {M:.0e} GeV, n = {n}: b2' = {b:+.3f}, no pole")
            tabD.append({"M": M, "n": n, "b2": b, "log10_pole": None, "killed": False})
            continue
        lp = math.log10(M) + 2 * math.pi / (b * a2) / math.log(10)
        kill = lp < math.log10(MPL)
        say(f"    M = {M:.0e} GeV, n = {n}: b2' = {b:+.3f}, pole at 10^{lp:.1f} GeV" + ("  KILLED" if kill else ""))
        tabD.append({"M": M, "n": n, "b2": b, "log10_pole": lp, "killed": bool(kill)})
numbers["landau"] = tabD

converged = worst < 0.01
say()
say(f"convergence (largest relative change of a jump or portal, {STEPS} against {2 * STEPS} steps): {worst:.1e}; "
    f"all gates passed: {passed}; may be read: {passed and converged}")
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, numbers, "cpu float64 (numpy)", passed and converged)
````

### `prs/dessert/studies/P15-residents/output.txt`

````text
P15: residents on the tangency meter; CPU float64, 2000 steps (convergence against 4000)
   PASS  lambda(M_Pl) at the reference point of 1307.3536 through this integrator, residents off: -0.0143614 (target -0.0143 +- 0.0001)
   PASS  KR-b point through this integrator with N = 1: -0.00296278 (target -0.0029 +- 0.0005)
   PASS  this integrator minus dessert.extended, Z2 singlet point (lambda at M_Pl): 4.11997e-16 (target 0 +- 1e-06)
   PASS  this integrator minus dessert.extended, jump of 0.01 at 1e8 GeV (lambda at M_Pl): 1.16096e-15 (target 0 +- 1e-06)

Standard Model, row A: lambda(M_Pl) = -0.01047; lambda = 0 at 4.044e+10 GeV (the instability scale); smallest lambda -0.01078 at 3.54e+17 GeV

Part B, class T (sudden push): the jump of tangency and the witnesses
  S   (1,1)_0
    M =  1.0e+03 GeV: jump 0.00799; g2(M_Pl) 0.5054; |sin theta| 3.14e-02
    M =  1.0e+04 GeV: jump 0.00902; g2(M_Pl) 0.5054; |sin theta| 3.31e-03
    M =  1.0e+06 GeV: jump 0.01048; g2(M_Pl) 0.5054; |sin theta| 3.57e-05
    M =  1.0e+08 GeV: jump 0.01130; g2(M_Pl) 0.5054; |sin theta| 3.70e-07
    M =  1.0e+10 GeV: jump 0.01166; g2(M_Pl) 0.5054; |sin theta| 3.76e-09
    M =  3.0e+10 GeV: jump 0.01169; g2(M_Pl) 0.5054; |sin theta| 1.25e-09
  Xi  (1,3)_0
    M =  1.0e+03 GeV: jump 0.00695; g2(M_Pl) 0.5158; T +1.08e-01
    M =  1.0e+04 GeV: jump 0.00805; g2(M_Pl) 0.5151; T +1.25e-03
    M =  1.0e+06 GeV: jump 0.00972; g2(M_Pl) 0.5138; T +1.51e-07
    M =  1.0e+08 GeV: jump 0.01077; g2(M_Pl) 0.5125; T +1.67e-11
    M =  1.0e+10 GeV: jump 0.01132; g2(M_Pl) 0.5112; T +1.76e-15
    M =  3.0e+10 GeV: jump 0.01139; g2(M_Pl) 0.5109; T +1.96e-16
  Xi1 (1,3)_1
    M =  1.0e+03 GeV: jump 0.00546; g2(M_Pl) 0.5269; T -4.24e-02; v_Delta 3.169e+00 GeV; y = m_nu/v_Delta 1.58e-11; g1(M_Pl) 0.6516
    M =  1.0e+04 GeV: jump 0.00665; g2(M_Pl) 0.5255; T -5.16e-04; v_Delta 3.495e-01 GeV; y = m_nu/v_Delta 1.43e-10; g1(M_Pl) 0.6492
    M =  1.0e+06 GeV: jump 0.00860; g2(M_Pl) 0.5227; T -6.67e-08; v_Delta 3.974e-03 GeV; y = m_nu/v_Delta 1.26e-08; g1(M_Pl) 0.6444
    M =  1.0e+08 GeV: jump 0.00996; g2(M_Pl) 0.5199; T -7.73e-12; v_Delta 4.279e-05 GeV; y = m_nu/v_Delta 1.17e-06; g1(M_Pl) 0.6398
    M =  1.0e+10 GeV: jump 0.01080; g2(M_Pl) 0.5172; T -8.38e-16; v_Delta 4.455e-07 GeV; y = m_nu/v_Delta 1.12e-04; g1(M_Pl) 0.6352
    M =  3.0e+10 GeV: jump 0.01093; g2(M_Pl) 0.5165; T -9.42e-17; v_Delta 1.494e-07 GeV; y = m_nu/v_Delta 3.35e-04; g1(M_Pl) 0.6342
  Xi  variant: portal and self-coupling from zero
    M =  1.0e+03 GeV: jump 0.00575; g2(M_Pl) 0.5158; T +8.92e-02; lam_p(M_Pl) 0.118, lam_Xi(M_Pl) 0.188
    M =  1.0e+04 GeV: jump 0.00704; g2(M_Pl) 0.5151; T +1.09e-03; lam_p(M_Pl) 0.106, lam_Xi(M_Pl) 0.171
    M =  1.0e+06 GeV: jump 0.00907; g2(M_Pl) 0.5138; T +1.41e-07; lam_p(M_Pl) 0.086, lam_Xi(M_Pl) 0.143
    M =  1.0e+08 GeV: jump 0.01040; g2(M_Pl) 0.5125; T +1.61e-11; lam_p(M_Pl) 0.069, lam_Xi(M_Pl) 0.118
    M =  1.0e+10 GeV: jump 0.01114; g2(M_Pl) 0.5112; T +1.73e-15; lam_p(M_Pl) 0.055, lam_Xi(M_Pl) 0.096
    M =  3.0e+10 GeV: jump 0.01124; g2(M_Pl) 0.5109; T +1.94e-16; lam_p(M_Pl) 0.052, lam_Xi(M_Pl) 0.091

  mass windows (upper end: the instability scale 4.04e+10 GeV):
    S  : from 191 GeV (|sin theta| < 0.216)
    Xi : from 1537 GeV (T < 0.047, conditional at S = 0); from 948 GeV (T < 0.12, marginal)
    Xi1: from 1445 GeV (T > -0.021, conditional); from 728 GeV (T > -0.08, marginal)
    Xi1: neutrino Yukawa scale y = m_nu/v_Delta runs from 2.2e-11 (lower edge) to 4.5e-04 (instability scale)
  killed in class T: none

Part C, class L (gradual push): the smallest portal lam_p(M) of tangency, gauge-neutral proxy, lam_X(M) = 0
  N = 1
    M =  1.0e+03 GeV: lam_p 0.2627 (N lam_p^2 = 0.069); at M_Pl: lam_p 0.408, lam_X 0.060; largest coupling on the way 0.41
    M =  1.0e+04 GeV: lam_p 0.2884 (N lam_p^2 = 0.083); at M_Pl: lam_p 0.427, lam_X 0.063; largest coupling on the way 0.43
    M =  1.0e+06 GeV: lam_p 0.3418 (N lam_p^2 = 0.117); at M_Pl: lam_p 0.477, lam_X 0.069; largest coupling on the way 0.48
    M =  1.0e+08 GeV: lam_p 0.4103 (N lam_p^2 = 0.168); at M_Pl: lam_p 0.557, lam_X 0.080; largest coupling on the way 0.56
    M =  1.0e+10 GeV: lam_p 0.5456 (N lam_p^2 = 0.298); at M_Pl: lam_p 0.766, lam_X 0.119; largest coupling on the way 0.77
  N = 2
    M =  1.0e+03 GeV: lam_p 0.1924 (N lam_p^2 = 0.074); at M_Pl: lam_p 0.268, lam_X 0.028; largest coupling on the way 0.27
    M =  1.0e+04 GeV: lam_p 0.2108 (N lam_p^2 = 0.089); at M_Pl: lam_p 0.280, lam_X 0.029; largest coupling on the way 0.28
    M =  1.0e+06 GeV: lam_p 0.2488 (N lam_p^2 = 0.124); at M_Pl: lam_p 0.312, lam_X 0.032; largest coupling on the way 0.31
    M =  1.0e+08 GeV: lam_p 0.2968 (N lam_p^2 = 0.176); at M_Pl: lam_p 0.361, lam_X 0.037; largest coupling on the way 0.36
    M =  1.0e+10 GeV: lam_p 0.3902 (N lam_p^2 = 0.305); at M_Pl: lam_p 0.482, lam_X 0.052; largest coupling on the way 0.48
  N = 4
    M =  1.0e+03 GeV: lam_p 0.1394 (N lam_p^2 = 0.078); at M_Pl: lam_p 0.180, lam_X 0.014; largest coupling on the way 0.18
    M =  1.0e+04 GeV: lam_p 0.1526 (N lam_p^2 = 0.093); at M_Pl: lam_p 0.189, lam_X 0.014; largest coupling on the way 0.19
    M =  1.0e+06 GeV: lam_p 0.1796 (N lam_p^2 = 0.129); at M_Pl: lam_p 0.209, lam_X 0.015; largest coupling on the way 0.21
    M =  1.0e+08 GeV: lam_p 0.2132 (N lam_p^2 = 0.182); at M_Pl: lam_p 0.242, lam_X 0.017; largest coupling on the way 0.24
    M =  1.0e+10 GeV: lam_p 0.2782 (N lam_p^2 = 0.310); at M_Pl: lam_p 0.318, lam_X 0.024; largest coupling on the way 0.32
  N = 12
    M =  1.0e+03 GeV: lam_p 0.0825 (N lam_p^2 = 0.082); at M_Pl: lam_p 0.099, lam_X 0.004; largest coupling on the way 0.10
    M =  1.0e+04 GeV: lam_p 0.0903 (N lam_p^2 = 0.098); at M_Pl: lam_p 0.104, lam_X 0.005; largest coupling on the way 0.10
    M =  1.0e+06 GeV: lam_p 0.1059 (N lam_p^2 = 0.135); at M_Pl: lam_p 0.115, lam_X 0.005; largest coupling on the way 0.12
    M =  1.0e+08 GeV: lam_p 0.1252 (N lam_p^2 = 0.188); at M_Pl: lam_p 0.133, lam_X 0.006; largest coupling on the way 0.13
    M =  1.0e+10 GeV: lam_p 0.1620 (N lam_p^2 = 0.315); at M_Pl: lam_p 0.172, lam_X 0.008; largest coupling on the way 0.17
  N = 1 (variant lam_X(M) = 0.1, the choice of P3)
    M =  1.0e+03 GeV: lam_p 0.2469 (N lam_p^2 = 0.061); at M_Pl: lam_p 0.473, lam_X 0.291; largest coupling on the way 0.47
    M =  1.0e+04 GeV: lam_p 0.2729 (N lam_p^2 = 0.075); at M_Pl: lam_p 0.491, lam_X 0.282; largest coupling on the way 0.49
    M =  1.0e+06 GeV: lam_p 0.3281 (N lam_p^2 = 0.108); at M_Pl: lam_p 0.539, lam_X 0.269; largest coupling on the way 0.54
    M =  1.0e+08 GeV: lam_p 0.3995 (N lam_p^2 = 0.160); at M_Pl: lam_p 0.622, lam_X 0.265; largest coupling on the way 0.62
    M =  1.0e+10 GeV: lam_p 0.5400 (N lam_p^2 = 0.292); at M_Pl: lam_p 0.852, lam_X 0.305; largest coupling on the way 0.85

Part D, one-loop pole of g2 for a complex scalar SU(2) n-plet at M (kill: below M_Pl)
    M = 1e+03 GeV, n = 3: b2' = -2.500, no pole
    M = 1e+03 GeV, n = 5: b2' = +0.167, pole at 10^507.5 GeV
    M = 1e+03 GeV, n = 7: b2' = +6.167, pole at 10^16.6 GeV  KILLED
    M = 1e+03 GeV, n = 9: b2' = +16.833, pole at 10^8.0 GeV  KILLED
    M = 1e+06 GeV, n = 3: b2' = -2.500, no pole
    M = 1e+06 GeV, n = 5: b2' = +0.167, pole at 10^566.1 GeV
    M = 1e+06 GeV, n = 7: b2' = +6.167, pole at 10^21.1 GeV
    M = 1e+06 GeV, n = 9: b2' = +16.833, pole at 10^11.5 GeV  KILLED
    M = 1e+10 GeV, n = 3: b2' = -2.500, no pole
    M = 1e+10 GeV, n = 5: b2' = +0.167, pole at 10^644.8 GeV
    M = 1e+10 GeV, n = 7: b2' = +6.167, pole at 10^27.2 GeV
    M = 1e+10 GeV, n = 9: b2' = +16.833, pole at 10^16.3 GeV  KILLED

convergence (largest relative change of a jump or portal, 2000 against 4000 steps): 0.0e+00; all gates passed: True; may be read: True
````

### `prs/dessert/studies/P15-residents/REPORT.md`

````markdown
# P15 report: which scalars can fill the meter, and what would betray each

Plan frozen at `4220d15ab4cf` and committed (b367461) before the run; CPU float64, 2000 steps. All four gates pass (reference point −0.0143614; KR-b −0.00296; this integrator against `dessert.extended` to 10⁻¹⁵ for the singlet and for a jump). Convergence: with 4000 steps no solution moved by more than the 0.06 % spacing of the check grid. Inputs: P7 row A (M_t 172.60). Numbers are [computed] from `output.txt` unless a source is named. **The result is partial** (FRAMEWORK section 4): the catalogue and the witness bounds rest on notes read at L2.

The Standard Model line at row A: λ(M_Pl) = −0.01047; λ = 0 at 4.04 × 10¹⁰ GeV (the instability scale); smallest λ = −0.01078 at 3.5 × 10¹⁷ GeV.

## 1. The catalogue (by citation)

The scalars with a renormalisable linear coupling to Standard Model fields are the 19 of 1711.10391, table 1 [cited, L2]. Three of them change the quartic at tree level (eq. D.6): the singlet 𝒮 (1,1)₀ and the triplets Ξ (1,3)₀ and Ξ₁ (1,3)₁. The second doublet φ and the quadruplets Θ₁, Θ₃ reach only |H|⁶ (eq. D.42). So:

- **class T** (sudden push): 𝒮, Ξ, Ξ₁;
- **class L** (gradual push): any scalar through its portal |H|²|X|², which includes the other 16 of the catalogue and stable multiplets.

## 2. Class T: the jump of tangency and the witnesses

| M (GeV) | 𝒮: jump | 𝒮: \|sin θ\| | Ξ: jump | Ξ: T | Ξ₁: jump | Ξ₁: T | Ξ₁: v_Δ (GeV) |
|---|---|---|---|---|---|---|---|
| 10³ | 0.00799 | 0.031 | 0.00695 | +0.108 | 0.00546 | −0.042 | 3.2 |
| 10⁴ | 0.00902 | 0.0033 | 0.00805 | +0.0013 | 0.00665 | −0.0005 | 0.35 |
| 10⁶ | 0.01048 | 3.6 × 10⁻⁵ | 0.00972 | 1.5 × 10⁻⁷ | 0.00860 | −6.7 × 10⁻⁸ | 4.0 × 10⁻³ |
| 10⁸ | 0.01130 | 3.7 × 10⁻⁷ | 0.01077 | 1.7 × 10⁻¹¹ | 0.00996 | −7.7 × 10⁻¹² | 4.3 × 10⁻⁵ |
| 10¹⁰ | 0.01166 | 3.8 × 10⁻⁹ | 0.01132 | 1.8 × 10⁻¹⁵ | 0.01080 | −8.4 × 10⁻¹⁶ | 4.5 × 10⁻⁷ |
| 3 × 10¹⁰ | 0.01169 | 1.3 × 10⁻⁹ | 0.01139 | 2.0 × 10⁻¹⁶ | 0.01093 | −9.4 × 10⁻¹⁷ | 1.5 × 10⁻⁷ |

Mass windows (lower end from the witness bound fixed in the plan; upper end the instability scale, 4.04 × 10¹⁰ GeV):

| resident | lower end, primary bound | lower end, weaker bound | killed? |
|---|---|---|---|
| 𝒮 | 191 GeV (\|sin θ\| < 0.216) | — | no |
| Ξ | 1.54 TeV (T < +0.047, conditional at S = 0) | 0.95 TeV (T < +0.12, marginal) | no |
| Ξ₁ | 1.45 TeV (T > −0.021, conditional) | 0.73 TeV (T > −0.08, marginal) | no |

Reading:

- **The jump is not one number.** An early jump is amplified by the running: the singlet needs 0.0080 at 1 TeV and 0.0117 at 3 × 10¹⁰ GeV. The additive step used in P14 (the depth of the minimum, here 0.0108) is 35 % too large at 1 TeV and 8 % too small at the top of the window.
- **Triplets need less than the singlet**, because their charge slows the fall of g₂ (g₂(M_Pl) = 0.516 to 0.527 against 0.505) and the gauge terms push λ up: at 1 TeV, 0.0070 for Ξ and 0.0055 for Ξ₁.
- **Each has a different witness, and all three fade with mass.** The singlet shows as a universal reduction of the Higgs couplings (|sin θ| = 0.031 at 1 TeV, falling as 1/M). The triplets show in the W mass with opposite signs: Ξ raises it (T > 0), Ξ₁ lowers it (T < 0), both as 1/M². Above about 10 TeV none of the three is visible to these witnesses.
- **Ξ₁ is the scalar of the type II seesaw.** If the triplet that fills the meter also gives the neutrinos their mass (m_ν = 0.05 eV), the scale of its Yukawa coupling y = m_ν/v_Δ runs from 2 × 10⁻¹¹ at the lower edge to 4.5 × 10⁻⁴ at the instability scale: **below 5 × 10⁻⁴ everywhere in the window**. A seesaw triplet with couplings of order one (v_Δ of order 0.05 eV, M near 10¹⁴ GeV) would sit above the instability scale and cannot fill the meter. The published 1080 GeV limit on doubly charged scalars (2211.07505, L1) assumes decays to charged leptons; with v_Δ of order GeV the decays go to W pairs (from memory, not read), so that limit is not applied here.
- **The size of what the main run neglects** (variant, an estimate: its gauge terms are derived, not sourced): with the portal and self-coupling of Ξ generated from zero by its gauge interaction, the jump falls from 0.00695 to 0.00575 at 1 TeV (17 %) and by 2 % at 10¹⁰ GeV. The lower edge of Ξ would move down by about a tenth.

## 3. Class L: the portal of tangency (gauge-neutral proxy, λ_X(M) = 0)

| M (GeV) | N = 1 | N = 2 | N = 4 | N = 12 | N λ_p² |
|---|---|---|---|---|---|
| 10³ | 0.263 | 0.192 | 0.139 | 0.083 | 0.07 to 0.08 |
| 10⁴ | 0.288 | 0.211 | 0.153 | 0.090 | 0.08 to 0.10 |
| 10⁶ | 0.342 | 0.249 | 0.180 | 0.106 | 0.12 to 0.14 |
| 10⁸ | 0.410 | 0.297 | 0.213 | 0.125 | 0.17 to 0.19 |
| 10¹⁰ | 0.546 | 0.390 | 0.278 | 0.162 | 0.30 to 0.32 |

No point is masked: the largest coupling met before M_Pl is 0.85. With λ_X(M) = 0.1 (the choice of P3) the N = 1 column reads 0.247, 0.273, 0.328, 0.400, 0.540.

Reading:

- **The meter fixes N λ_p² as a function of the mass**, almost whatever N is: about 0.08 at 1 TeV, 0.3 at 10¹⁰ GeV. The later the resident appears, the stronger its tie to the Higgs must be, by a factor two in λ_p over seven decades.
- **Nothing in this study kills class L.** It stays perturbative to the Planck scale at every mass and N tried. What is killed is one member only: the stable singlet that is all of dark matter (P4). A singlet that decays is class T; the other members (a second doublet, charged or coloured scalars) are not in the ledger and were not confronted with any search here.
- Tangency asks for more than the end-point condition of P3 (0.247 against its band of 0.20 to 0.23 at 1 TeV with λ_s = 0.1), because λ may not dip below zero on the way.

## 4. The Landau-pole filter (one loop, gauge coupling only)

| n-plet (complex scalar) | M = 10³ GeV | 10⁶ GeV | 10¹⁰ GeV |
|---|---|---|---|
| 3 | no pole | no pole | no pole |
| 5 | pole far above M_Pl | far above | far above |
| 7 | 10^16.6 GeV, **killed** | 10^21.1 | 10^27.2 |
| 9 | 10^8.0, **killed** | 10^11.5, **killed** | 10^16.3, **killed** |

A septuplet is excluded near the TeV scale only; a nonet everywhere below 10¹⁰ GeV. Quintuplets pass this filter. The quartic couplings of large multiplets can fail earlier and were not computed.

## 5. Rows proposed for a third version of the ledger

| fact | resident | mass | transfer | tag | who sees it |
|---|---|---|---|---|---|
| (fills the meter) | singlet with a linear coupling or a vacuum value, 𝒮 | 0.2 TeV to 4 × 10¹⁰ GeV | jump +0.0080 (1 TeV) to +0.0117 (3 × 10¹⁰ GeV) | [computed]; window [partial, L2] | Higgs couplings, \|sin θ\| ≈ 31 GeV/M near 1 TeV |
| (fills the meter) | triplet Ξ (1,3)₀ | 1.5 TeV to 4 × 10¹⁰ GeV | jump +0.0070 to +0.0114 | [computed]; window [partial, L2] | W mass up, T ≈ +0.11 (TeV/M)² near 1 TeV; g₂ running |
| neutrino masses | triplet Ξ₁ (1,3)₁, type II seesaw | 1.4 TeV to 4 × 10¹⁰ GeV | jump +0.0055 to +0.0109; needs y below 5 × 10⁻⁴ | [computed]; window [partial, L2] | W mass down, T ≈ −0.04 (TeV/M)² near 1 TeV; doubly charged scalar to W pairs; g₁, g₂ running |
| (fills the meter) | any other scalar, N real components, through its portal | up to at least 10¹⁰ GeV | gradual; N λ_p² = 0.08 (1 TeV) to 0.3 (10¹⁰ GeV) | [computed, proxy] | direct searches; for charged ones the gauge meter (P13) |

## 6. What this does not show

- One resident at a time; no combination (SMASH is a combination and stays as in P10).
- The triplets' portal quartics are zero in the main run; the variant shows the size of that choice for Ξ only.
- Class L is a proxy without the multiplet's own gauge terms and other portal invariants.
- The bounds on sin θ and T are single numbers from notes at L2; direct searches for the new scalars were not read. The conditional T interval is this study's arithmetic.
- P14 used SEED's iteration-134 input map at M_t = 172.57 (depth of the minimum 0.0109, instability scale 3.8 × 10¹⁰ GeV); this study uses the repository's instrument at row A (0.0108, 4.0 × 10¹⁰ GeV). The two are not to be mixed.
````

### `prs/dessert/studies/P16-seed-map/README.md`

````markdown
# P16: the map of seeds

## Question

Where on the map of mass and jump do the seeds allowed by FOUNDATION lie, and which measurement shrinks that region most?

## Why it matters

P15 gave a short list of residents but no way to choose among them. Here each becomes a region, weighed in bits against an empty desert.

Result: FOUNDATION plus one resident leaves a line, not a point; the three residents look the same to the top mass; most of each line lies above 10 TeV, out of reach of collider witnesses; a threshold scan would decide the empty desert but not the resident. See [REPORT.md](REPORT.md); plan in [PLAN.md](PLAN.md).
````

### `prs/dessert/studies/P16-seed-map/study.toml`

````toml
id = "P16"
title = "Where on the map of mass and jump do the seeds allowed by FOUNDATION lie, and which measurement shrinks that region most?"
short = "seed map"
status = "run"
question = "Where on the map of mass and jump do the seeds allowed by FOUNDATION lie, and which measurement shrinks that region most?"
plain = "Each candidate resident of the desert has two settings: where it appears and how hard it pushes. FOUNDATION allows only a narrow band of them. This study draws that band, weighs it against today's measurements, and asks which future measurement would narrow it most."
next = "Review to write. A second point condition on the resident's own couplings (the only route to a mass); the SMASH axion and r as high-mass witnesses; the prior dependence of the share above 10 TeV."
depends = ["P7", "P15"]

[plan]
sha256 = "f275c30596f74ec7d84d413a2df18b3a3f569fa9269a364aecb60a4de59c6cf9"
frozen = "2026-12-08"
history = []

[[gate]]
name = "lambda(M_Pl) at the reference point of 1307.3536 through the P15 integrator"
source = "1307.3536"
target = "-0.0143"
tolerance = "0.0001"
status = "passed"
````

### `prs/dessert/studies/P16-seed-map/PLAN.md`

````markdown
# P16 plan: the map of seeds, and which measurement shrinks it most

Written 2026-12-08, before any run of this study. The owner asked to keep computing FOUNDATION. P15 listed three residents of class T (𝒮, Ξ, Ξ₁), each with one mass M and one jump δλ. This study puts the two numbers on axes, so that the seeds allowed by FOUNDATION become a region, and asks how today's and future measurements shrink it.

## 1. Instrument

The integrator of P15 (`studies/P15-residents/run.py`, gates 1 to 4 passed), copied into this study's `run.py` without change to its physics: three-loop Standard Model, a jump δλ at M, and the one-loop gauge coefficients of the triplets above M. Inputs: P7 row A (172.60, 125.20, 0.1180, 80.3692). Gate 1 of P15 is repeated here (reference point −0.0143 ± 0.0001, source 1307.3536).

## 2. The map

- Axes: log₁₀(M/GeV) from 2.5 to 10.5 in steps of 0.25; δλ from 0 to 0.020 in steps of 0.0005.
- At every point: the smallest λ on [M_t, M_Pl] (min λ) and λ(M_Pl).
- The top mass enters through one slope: s = ∂(min λ)/∂M_t, computed by this run at four points (𝒮 at 10⁴ GeV with δλ = 0 and 0.010; Ξ₁ at 10⁸ GeV with the same) from M_t = 172.10 and 173.10. If the four slopes differ by more than 10 %, the linearisation is not used and the study stops.
- FOUNDATION (tangency) at a point holds for the top mass M_t* = 172.60 + (min λ)/|s|.

## 3. Likelihoods

Top mass (prediction error 0.48 GeV, the budget of SEED E1, added in quadrature):

| scenario | measured | σ_total |
|---|---|---|
| A, Monte Carlo mass, PDG 2026 with 0.5 GeV for the scheme | 172.60 ± 0.27 | (0.27² + 0.5² + 0.48²)^½ |
| C, pole mass from a global fit (arXiv 2603.28865, abstract only) | 172.80 ± 0.26 | (0.26² + 0.48²)^½ |
| F, future threshold scan, centre as in A | 172.60 | 0.10 (α_s known to 0.0001) |

Witnesses (formulas of P15):

| resident | prediction | today | future (assumption, not read) |
|---|---|---|---|
| 𝒮 | sin²θ = 2δλ v²/(M² − m_h²) | 0 ± 0.0239 (from \|sin θ\| < 0.216 at 95 %) | 0 ± 0.004 |
| Ξ | T = +2δλ v²/(α M²) | 0.013 ± 0.017 (2607.09861, conditional at S = 0) | 0 ± 0.003 |
| Ξ₁ | T = −δλ v²/(α M²) | same | same |

The future errors are round numbers of the order quoted for an e⁺e⁻ Higgs and electroweak factory, written here before the run and not taken from a source; they are labelled as assumptions in every table.

Priors: log₁₀ M uniform on [2.5, 10.5]; δλ uniform on [0, 0.020]; the three residents and H0 (δλ = 0) equally likely.

## 4. Outputs

For every scenario (A, C; then A + future witnesses; then F + future witnesses):

1. Bayes factor of each resident against H0, in bits.
2. Posterior share of each resident among the four hypotheses.
3. For each resident, the posterior share with M above 10 TeV (the part no witness of this study can see).
4. The expected information gain about the hypothesis label from each future measurement alone (threshold scan; future witnesses), by Monte Carlo: 2000 data sets drawn from the posterior predictive of today's scenario A.

Figure: the three maps of min λ with the FOUNDATION line and the today's and future witness bounds.

## 5. Kill and reading rules

- A resident with a Bayes factor below −3.3 bits (one tenth) against H0 in scenario A is disfavoured; none is killed by this study.
- Bits above 10 are not claimed as a discovery here (the inputs rest on notes below L3).
````

### `prs/dessert/studies/P16-seed-map/run.py`

````python
"""Study P16: the map of seeds (mass, jump) for the three class T residents, weighed in bits against an empty desert,
and the expected information gain of future measurements (PLAN.md, frozen). Integrator copied from P15 unchanged."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, matching, sm, study  # noqa: E402

D, META = study.open_run(__file__)
IN = (172.60, 125.20, 0.1180, 80.3692)
MPL, K = engine.MPL, sm.K
V, ALPHA, MH = 246.22, 1 / 127.95, 125.20
STEPS = 2000
LGM = np.arange(2.5, 10.5001, 0.25)
DL = np.arange(0.0, 0.02001, 0.0005)
RES = {"S": (0.0, 0.0, 0.0), "Xi": (0.0, 1 / 3, 0.0), "Xi1": (3 / 5, 2 / 3, 0.0)}
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def beta(y, on, N, db, trip):
    """dy/dt with t = ln mu^2. y = (g1^2, g2^2, g3^2, yt^2, lambda, lam_p, lam_X), shape (7, n).
    on: resident switched on; N: its real components; db: one-loop gauge coefficients it adds (b1 SU(5), b2, b3);
    trip: add the real triplet's own gauge terms in the portal and self-coupling (PLAN section 4, variant)."""
    G1, G2, G3, Y, L, lp, lx = y
    out = np.zeros_like(y)
    out[:5] = sm.beta(y[:5], 3)
    if not on:
        return out
    gp2 = 0.6 * G1
    out[0] += K * db[0] * G1 ** 2
    out[1] += K * db[1] * G2 ** 2
    out[2] += K * db[2] * G3 ** 2
    out[4] += K / 2 * (N / 2) * lp ** 2
    bp = lp * (12 * L + 2 * (N + 2) * lx + 4 * lp + 6 * Y - 4.5 * G2 - 1.5 * gp2)
    bx = 2 * lp ** 2 + 2 * (N + 8) * lx ** 2
    if trip:
        bp = bp - 12 * G2 * lp + 6 * G2 ** 2
        bx = bx - 24 * G2 * lx + 12 * G2 ** 2
    out[5] = K / 2 * bp
    out[6] = K / 2 * bx
    return out


def integrate(y, mu_a, mu_b, steps, on, N=0, db=(0.0, 0.0, 0.0), trip=False):
    """RK4 from mu_a to mu_b. Returns the state at mu_b, the smallest lambda on the grid (both ends included) and the
    largest |lambda|, |lam_p|, |lam_X| on the grid."""
    y = np.array(y, dtype=float)
    ta, tb = 2 * math.log(mu_a), 2 * math.log(mu_b)
    h = (tb - ta) / steps
    lmin = y[4].copy()
    cmax = np.max(np.abs(y[4:7]), axis=0)
    with np.errstate(all="ignore"):
        for _ in range(steps):
            k1 = beta(y, on, N, db, trip)
            k2 = beta(y + h / 2 * k1, on, N, db, trip)
            k3 = beta(y + h / 2 * k2, on, N, db, trip)
            k4 = beta(y + h * k3, on, N, db, trip)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            lmin = np.where(np.isfinite(y[4]) & np.isfinite(lmin), np.minimum(lmin, y[4]), np.nan)
            cmax = np.fmax(cmax, np.max(np.abs(np.nan_to_num(y[4:7], nan=np.inf)), axis=0))
    return y, lmin, cmax


def below(x0, mu0, mu1, M, steps):
    """The Standard Model segment from mu0 to the threshold M; the grid has a point at M, as in dessert.extended."""
    frac = (math.log(M) - math.log(mu0)) / (math.log(mu1) - math.log(mu0))
    s1 = int(min(max(round(steps * frac), 1), steps - 1))
    y0 = np.zeros((7, 1))
    y0[:5, 0] = np.asarray(x0, dtype=float).reshape(5)
    yM, lmin1, _ = integrate(y0, mu0, M, s1, False)
    return yM, float(lmin1[0]), steps - s1


def above(yM, M, mu1, s2, param, kind, N=0, db=(0.0, 0.0, 0.0), trip=False, lx0=0.0):
    """n copies from M to mu1 with the resident on. kind 'jump': lambda += param at M. kind 'portal': lam_p(M) = param."""
    param = np.atleast_1d(np.asarray(param, dtype=float))
    y = np.repeat(yM, len(param), axis=1)
    if kind == "jump":
        y[4] = y[4] + param
    else:
        y[5] = param
    y[6] = lx0
    return integrate(y, M, mu1, s2, True, N, db, trip)




def minlam(x0, M, dl, db):
    """Smallest lambda on [M_t, M_Pl] and lambda(M_Pl), for a jump dl (array) at M, with the gauge coefficients db."""
    yM, lmin1, s2 = below(x0, IN[0], MPL, M, STEPS)
    y, lmin2, _ = above(yM, M, MPL, s2, dl, "jump", db=db)
    return np.minimum(lmin1, lmin2), y[4]


say(f"P16: the map of seeds; CPU float64, {STEPS} steps")
g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
XREF = matching.start(173.34, 125.15, 0.1184, 80.384)
yr = np.zeros((7, 1)); yr[:5, 0] = XREF[0]
g[0].check(float(integrate(yr, 173.34, MPL, STEPS, False)[0][4, 0]))
say(g[0].line())
X0 = matching.start(*IN)[0]

# slope of min lambda in M_t at four points
slopes = []
for key, lg in (("S", 4.0), ("Xi1", 8.0)):
    for dl in (0.0, 0.010):
        lo = minlam(matching.start(172.10, *IN[1:])[0], 10 ** lg, [dl], RES[key])[0][0]
        hi = minlam(matching.start(173.10, *IN[1:])[0], 10 ** lg, [dl], RES[key])[0][0]
        slopes.append(hi - lo)
        say(f"   slope {key} at 1e{lg:g} GeV, jump {dl}: d(min lambda)/dM_t = {hi - lo:+.5f} per GeV")
s = float(np.mean(slopes)); spread = (max(slopes) - min(slopes)) / abs(s)
say(f"   mean slope {s:+.5f}; spread {spread:.1%} (limit 10 %): {'ok' if spread <= 0.10 else 'NOT OK, stop'}")
if spread > 0.10:
    raise SystemExit("linearisation not valid")

# the maps
MAP = {}
for key, db in RES.items():
    ml = np.zeros((len(LGM), len(DL))); le = np.zeros_like(ml)
    for i, lg in enumerate(LGM):
        a, b = minlam(X0, 10 ** lg, DL, db)
        ml[i], le[i] = a, b
    MAP[key] = (ml, le)
    say(f"   map {key} done")
mt_star = {k: 172.60 + v[0] / abs(s) for k, v in MAP.items()}
mt0 = float(mt_star["S"][0, 0])
say(f"H0 (no jump): tangency top mass {mt0:.2f} GeV")

M = 10 ** LGM[:, None]; H = DL[None, :]
WIT = {"S": 2 * H * V ** 2 / (M ** 2 - MH ** 2), "Xi": 2 * H * V ** 2 / (ALPHA * M ** 2), "Xi1": -H * V ** 2 / (ALPHA * M ** 2)}
KIND = {"S": "s2", "Xi": "T", "Xi1": "T"}
TOP = {"A": (172.60, math.hypot(0.27, 0.5, 0.48)), "C": (172.80, math.hypot(0.26, 0.48)), "F": (172.60, 0.10)}
WNOW = {"s2": (0.0, 0.0239), "T": (0.013, 0.017)}
WFUT = {"s2": (0.0, 0.004), "T": (0.0, 0.003)}
gauss = lambda x, m, sg: np.exp(-0.5 * ((x - m) / sg) ** 2) / sg


def evid(top, wit):
    """Evidence (prior mean of the likelihood) of each hypothesis. Every hypothesis is scored on the same data: the top
    mass, sin^2 theta and T; a resident predicts zero for the witness that is not its own. H0 has no free parameter."""
    Z = {}
    for k in RES:
        ps2 = WIT[k] if KIND[k] == "s2" else 0.0
        pT = WIT[k] if KIND[k] == "T" else 0.0
        L = (gauss(top[0], mt_star[k], top[1]) * gauss(wit["s2"][0], ps2, wit["s2"][1])
             * gauss(wit["T"][0], pT, wit["T"][1]) * np.ones_like(mt_star[k]))
        Z[k] = float(L.mean()); Z[k + "_hi"] = float(L[LGM > 4.0].sum() / L.sum())
    Z["H0"] = float(gauss(top[0], mt0, top[1]) * gauss(wit["s2"][0], 0.0, wit["s2"][1]) * gauss(wit["T"][0], 0.0, wit["T"][1]))
    return Z


def report(name, top, wit):
    Z = evid(top, wit)
    tot = sum(Z[k] for k in ("H0", "S", "Xi", "Xi1"))
    say(f"  {name}")
    for k in ("S", "Xi", "Xi1"):
        say(f"    {k:4s}: {math.log2(Z[k] / Z['H0']):+6.2f} bits against H0; posterior share {Z[k] / tot:6.1%}; "
            f"share of its posterior above 10 TeV {Z[k + '_hi']:6.1%}")
    say(f"    H0  : posterior share {Z['H0'] / tot:6.1%}")
    return {k: Z[k] for k in Z} | {"total": tot}


say()
say("Bayes factors and posterior shares (equal prior odds for H0, S, Xi, Xi1)")
OUT = {"slope": s, "mt_star_H0": mt0}
OUT["A_today"] = report("A today (Monte Carlo mass + 0.5 GeV scheme; witnesses of today)", TOP["A"], WNOW)
OUT["C_today"] = report("C today (pole mass from a global fit, abstract only)", TOP["C"], WNOW)
OUT["A_futwit"] = report("A + future witnesses that see nothing (assumed errors)", TOP["A"], WFUT)
OUT["F_futwit"] = report("F threshold scan at 172.60 +- 0.10 + future witnesses that see nothing (assumed)", TOP["F"], WFUT)

# expected information about the label from one future measurement, data drawn from the posterior of A today
rng = np.random.default_rng(16)
labels = ["H0", "S", "Xi", "Xi1"]
post = {}
for k in RES:
    w = gauss(TOP["A"][0], mt_star[k], TOP["A"][1]) * gauss(WNOW[KIND[k]][0], WIT[k], WNOW[KIND[k]][1]) * np.ones_like(mt_star[k])
    post[k] = w / w.sum()
ZA = evid(TOP["A"], WNOW); pl = np.array([ZA[k] for k in labels]); pl /= pl.sum()
Hprior = float(-(pl * np.log2(pl)).sum())
MEAS = {"threshold scan (top 0.10 GeV)": ("top", 0.10), "Higgs couplings (sin^2 theta 0.004)": ("s2", 0.004),
        "W mass / T (0.003)": ("T", 0.003)}


def pred(k, meas, i, j):
    if meas == "top":
        return mt0 if k == "H0" else mt_star[k][i, j]
    if k == "H0":
        return 0.0
    return WIT[k][i, j] if KIND[k] == meas else 0.0


EIG = {}
NS = 2000
for name, (meas, sg) in MEAS.items():
    Hs = []
    for _ in range(NS):
        k = labels[rng.choice(4, p=pl)]
        if k == "H0":
            i = j = 0
        else:
            f = rng.choice(post[k].size, p=post[k].ravel()); i, j = divmod(f, len(DL))
        x = pred(k, meas, i, j) + rng.normal(0, sg)
        like = []
        for kk in labels:
            if kk == "H0":
                like.append(gauss(x, pred("H0", meas, 0, 0), sg))
            else:
                pv = mt_star[kk] if meas == "top" else (WIT[kk] if KIND[kk] == meas else np.zeros_like(WIT[kk]))
                like.append(float((post[kk] * gauss(x, pv, sg)).sum()))
        q = pl * np.array(like); q = q / q.sum() if q.sum() > 0 else pl
        Hs.append(float(-(q[q > 0] * np.log2(q[q > 0])).sum()))
    EIG[name] = Hprior - float(np.mean(Hs))
say()
say(f"Expected information about which hypothesis holds (entropy today {Hprior:.2f} bits, {NS} simulated data sets each)")
for name, v in EIG.items():
    say(f"   {name:38s}: {v:.2f} bits")
OUT["EIG"] = EIG; OUT["entropy_today"] = Hprior

# the FOUNDATION band: for each mass, the jump that makes M_t* equal to 172.60
band = {}
for k in RES:
    band[k] = [float(np.interp(172.60, mt_star[k][i], DL)) if mt_star[k][i].max() >= 172.60 else None for i in range(len(LGM))]
say()
say("FOUNDATION band (jump for M_t* = 172.60): " + "; ".join(f"{k}: " + ", ".join(f"1e{lg:g}:{b:.4f}" for lg, b in zip(LGM[::8], band[k][::8])) for k in RES))
OUT["band"] = band
np.savez(D / "maps.npz", LGM=LGM, DL=DL, **{f"mt_{k}": v for k, v in mt_star.items()}, **{f"wit_{k}": v for k, v in WIT.items()})
passed = g[0].passed and spread <= 0.10
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, json.loads(json.dumps(OUT, default=float)), "cpu float64 (numpy)", passed)
````

### `prs/dessert/studies/P16-seed-map/output.txt`

````text
P16: the map of seeds; CPU float64, 2000 steps
   PASS  lambda(M_Pl) at the reference point of 1307.3536 through the P15 integrator: -0.0143614 (target -0.0143 +- 0.0001)
   slope S at 1e4 GeV, jump 0.0: d(min lambda)/dM_t = -0.00655 per GeV
   slope S at 1e4 GeV, jump 0.01: d(min lambda)/dM_t = -0.00701 per GeV
   slope Xi1 at 1e8 GeV, jump 0.0: d(min lambda)/dM_t = -0.00650 per GeV
   slope Xi1 at 1e8 GeV, jump 0.01: d(min lambda)/dM_t = -0.00679 per GeV
   mean slope -0.00671; spread 7.5% (limit 10 %): ok
   map S done
   map Xi done
   map Xi1 done
H0 (no jump): tangency top mass 170.99 GeV

Bayes factors and posterior shares (equal prior odds for H0, S, Xi, Xi1)
  A today (Monte Carlo mass + 0.5 GeV scheme; witnesses of today)
    S   :  +2.51 bits against H0; posterior share  32.8%; share of its posterior above 10 TeV  83.5%
    Xi  :  +2.43 bits against H0; posterior share  31.1%; share of its posterior above 10 TeV  88.7%
    Xi1 :  +2.39 bits against H0; posterior share  30.3%; share of its posterior above 10 TeV  91.3%
    H0  : posterior share   5.8%
  C today (pole mass from a global fit, abstract only)
    S   :  +6.63 bits against H0; posterior share  34.5%; share of its posterior above 10 TeV  83.9%
    Xi  :  +6.56 bits against H0; posterior share  32.8%; share of its posterior above 10 TeV  89.4%
    Xi1 :  +6.54 bits against H0; posterior share  32.4%; share of its posterior above 10 TeV  91.8%
    H0  : posterior share   0.3%
  A + future witnesses that see nothing (assumed errors)
    S   :  +2.48 bits against H0; posterior share  33.3%; share of its posterior above 10 TeV  85.4%
    Xi  :  +2.32 bits against H0; posterior share  30.0%; share of its posterior above 10 TeV  95.5%
    Xi1 :  +2.36 bits against H0; posterior share  30.7%; share of its posterior above 10 TeV  93.5%
    H0  : posterior share   6.0%
  F threshold scan at 172.60 +- 0.10 + future witnesses that see nothing (assumed)
    S   : +182.35 bits against H0; posterior share  35.0%; share of its posterior above 10 TeV  87.3%
    Xi  : +182.22 bits against H0; posterior share  32.0%; share of its posterior above 10 TeV  96.4%
    Xi1 : +182.26 bits against H0; posterior share  33.0%; share of its posterior above 10 TeV  94.5%
    H0  : posterior share   0.0%

Expected information about which hypothesis holds (entropy today 1.81 bits, 2000 simulated data sets each)
   threshold scan (top 0.10 GeV)         : 0.27 bits
   Higgs couplings (sin^2 theta 0.004)   : 0.00 bits
   W mass / T (0.003)                    : 0.02 bits

FOUNDATION band (jump for M_t* = 172.60): S: 1e2.5:0.0074, 1e4.5:0.0095, 1e6.5:0.0107, 1e8.5:0.0114, 1e10.5:0.0117; Xi: 1e2.5:0.0063, 1e4.5:0.0085, 1e6.5:0.0100, 1e8.5:0.0109, 1e10.5:0.0114; Xi1: 1e2.5:0.0048, 1e4.5:0.0072, 1e6.5:0.0090, 1e8.5:0.0102, 1e10.5:0.0109
````

### `prs/dessert/studies/P16-seed-map/REPORT.md`

````markdown
# P16 report: the map of seeds

Plan frozen at `f275c30596f7` and committed (e4b0055) before the run; the run script was committed after the plan and before the run. Gate passed (reference point −0.0143614). The slope ∂(min λ)/∂M_t is −0.00655 to −0.00701 per GeV at the four test points (spread 7.5 %, limit 10 %); the mean, −0.00671, is used. Numbers are [computed] from `output.txt`; the future witness errors are **assumptions** written into the plan before the run, not read from a source. Figure: `fig-seed-map.png`.

## 1. The band

FOUNDATION (tangency) at the measured top mass allows one line per resident on the plane (mass, jump), with a width of ±0.75 GeV in top mass (scenario A):

| log₁₀ M | 2.5 | 4.5 | 6.5 | 8.5 | 10.5 |
|---|---|---|---|---|---|
| 𝒮 | 0.0074 | 0.0095 | 0.0107 | 0.0114 | 0.0117 |
| Ξ | 0.0063 | 0.0085 | 0.0100 | 0.0109 | 0.0114 |
| Ξ₁ | 0.0048 | 0.0072 | 0.0090 | 0.0102 | 0.0109 |

With no resident the tangency top mass is 170.99 GeV (SEED E1: 170.97).

The upper edge of the band turns vertical near 3 × 10⁹ GeV: above it a heavier top makes λ negative before the resident appears, and no jump repairs that.

## 2. Bits against the empty desert (equal prior odds; log-uniform mass on 10^2.5 to 10^10.5 GeV; jump uniform on [0, 0.02])

| scenario | 𝒮 | Ξ | Ξ₁ | posterior share of H0 |
|---|---|---|---|---|
| A: Monte Carlo mass, +0.5 GeV scheme, today's witnesses | +2.5 | +2.4 | +2.4 | 5.8 % |
| C: pole mass from a global fit (abstract only) | +6.6 | +6.6 | +6.5 | 0.3 % |
| A + future witnesses that see nothing (assumed) | +2.5 | +2.3 | +2.4 | 6.0 % |
| F: threshold scan at 172.60 ± 0.10 + future witnesses (assumed) | +182 | +182 | +182 | 0 |

Share of each resident's posterior above 10 TeV: 84 % to 96 % in every scenario.

## 3. Expected information about which hypothesis holds (from scenario A; entropy today 1.81 bits)

| future measurement | bits |
|---|---|
| threshold scan, top mass to 0.10 GeV | 0.27 |
| Higgs couplings, sin²θ to 0.004 (assumed) | 0.00 |
| W mass, T to 0.003 (assumed) | 0.02 |

## 4. Reading

1. **FOUNDATION plus one resident is a one-parameter family.** One condition on two settings leaves a line. The top mass fixes where on the plane the line lies, not where on the line the resident sits.
2. **The three residents are indistinguishable to the meter.** Their bands differ by 10 to 30 % in the jump, which nothing measures, and their bits agree to 0.1.
3. **Most of each band is invisible.** 84 to 96 % of the posterior sits above 10 TeV, where the witnesses of today and of an assumed e⁺e⁻ factory see nothing; so the witnesses carry almost no information about the label (0.00 and 0.02 bits). This is the negative result. It says: under a log-uniform prior a resident that FOUNDATION needs is most likely out of reach of collider witnesses.
4. **The threshold scan decides H0, not the resident.** If it confirms 172.6 GeV with 0.10 GeV, the empty desert loses by about 180 bits (about 10 σ with the 0.15 GeV of P7's forecast); it does not say which resident. That is all of its 0.27 bits.
5. **What would be needed to name the resident**: a second condition on the same two settings (a point condition on the resident's own couplings, in the spirit of FOUNDATION), or a witness that reaches high masses (cosmology: the SMASH axion and r; gravitational waves), or a prior that is not log-uniform (naturalness pulls to low mass, where the witnesses work).

## 5. What this does not show

The linear top-mass slope (good to 7.5 %); one resident at a time; no portal running for the triplets; the prior is a choice and drives point 3; the future errors are assumptions; the 182 bits assume the scan's central value stays at 172.60 and a total error of 0.10 GeV.
````

### `prs/dessert/studies/P17-one-scale/README.md`

````markdown
# P17: one scale

## Question

If the resident brings no scale of its own, does FOUNDATION predict its mass?

## Why it matters

P16: one condition, two settings, a line. A second condition turns the line into a point.

Result: one scale plus FOUNDATION predicts a stable scalar of 48 to 86 GeV; class T and SMASH need a scale of their own. See [REPORT.md](REPORT.md).
````

### `prs/dessert/studies/P17-one-scale/study.toml`

````toml
id = "P17"
title = "If the resident brings no scale of its own (one scale), does FOUNDATION predict its mass?"
short = "one scale"
status = "run"
question = "If the resident brings no scale of its own (one scale), does FOUNDATION predict its mass?"
plain = "FOUNDATION alone leaves a line of possible residents. If we also demand that the new particle brings no energy scale of its own, so that its mass comes only from the Higgs field, the line shrinks to a point and the mass is predicted."
next = "Review to write. P18: the predicted points against direct detection (P4 code) and a read limit on invisible Higgs decays."
depends = ["P15", "P16"]

[plan]
sha256 = "019f83f41d0b7abecf4fca8ba53961e007dd073a1e363b02cad58b400fc53899"
frozen = "2026-12-08"
history = []

[[gate]]
name = "lambda(M_Pl) at the reference point of 1307.3536 through the P15 integrator"
source = "1307.3536"
target = "-0.0143"
tolerance = "0.0001"
status = "passed"
````

### `prs/dessert/studies/P17-one-scale/PLAN.md`

````markdown
# P17 plan: a second condition, one scale

Written 2026-12-08, before any run of this study. P16 showed that FOUNDATION plus one resident leaves a line (mass, push): one condition for two settings. The owner asked for a second condition in the spirit of FOUNDATION.

## 1. The condition

FOUNDATION says that at the top of the desert the Higgs potential is flat (the quartic touches zero). Its natural companion is that no new dimensionful parameter is put in there: **the resident has no mass term and no trilinear coupling of its own; every mass comes from the one scale v of the Higgs field.** ("one scale" below.) This is an assumption, stated before the run, in the family of classically scale-invariant models; it is not taken from a source read for this study.

Consequences, derived here before the run:

1. Class T (P15): the sudden push needs a trilinear coupling κ (𝒮, Ξ, Ξ₁) or a vacuum value of the resident's own (the singlet of SMASH). Both are new scales. Under "one scale", class T has no push.
2. Class L, N real scalars with portal (λ_p/2)|H|²X² and no mass term: m_X² = λ_p(m_X) v²/2. Together with tangency (P15, part C) this is two conditions for two settings: the mass is predicted.
3. SMASH: v_σ is a new scale; under "one scale" it would have to arise from radiative symmetry breaking, which needs the σ quartic to fall going down. Its one-loop β at λ_σ = 0 is 2λ_Hσ² − 6y_Q⁴ − Tr(Y_N⁴) (derived here for this plan from the one-loop effective potential; not from the paper's appendix), negative for any Yukawa of the size SMASH uses, so the quartic grows going down: no radiative breaking. Stated as a derivation; no number of this study rests on it.

## 2. Computation

The integrator of P15 and P16 (unchanged), inputs P7 row A, tangency statistic. For N = 1, 2, 4, 12: solve m = v (λ_p(m)/2)^½ by iteration, where λ_p(M) is the tangency portal of P15 part C at threshold M. Where m < M_t the resident is switched on at M_t (the integrator starts there); this is an approximation, reported as such. Stop after 20 iterations or a change below 0.1 GeV.

Reported: m_X, λ_p(m_X), whether m_X < m_h/2, and the invisible width of the Higgs Γ(h → XX) = N λ_p² v²/(32π m_h) (1 − 4m_X²/m_h²)^½ (tree level, derived here) when it is open.

## 3. Reading rule

The masses are a prediction of "one scale" plus FOUNDATION. Their confrontation with data (Higgs invisible width, direct detection for a stable X) is by citation in the report; numbers from sources not read are marked "from memory".
````

### `prs/dessert/studies/P17-one-scale/run.py`

````python
"""Study P17: one scale. Class L residents with no mass term: m^2 = lam_p(m) v^2 / 2 together with tangency
(PLAN.md, frozen). Integrator of P15 unchanged."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

from dessert import engine, matching, sm, study  # noqa: E402

D, META = study.open_run(__file__)
IN = (172.60, 125.20, 0.1180, 80.3692)
X0 = matching.start(*IN)
MPL, K = engine.MPL, sm.K
V, MH, GSM = 246.22, 125.20, 4.1e-3
STEPS = 2000
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def beta(y, on, N, db, trip):
    """dy/dt with t = ln mu^2. y = (g1^2, g2^2, g3^2, yt^2, lambda, lam_p, lam_X), shape (7, n).
    on: resident switched on; N: its real components; db: one-loop gauge coefficients it adds (b1 SU(5), b2, b3);
    trip: add the real triplet's own gauge terms in the portal and self-coupling (PLAN section 4, variant)."""
    G1, G2, G3, Y, L, lp, lx = y
    out = np.zeros_like(y)
    out[:5] = sm.beta(y[:5], 3)
    if not on:
        return out
    gp2 = 0.6 * G1
    out[0] += K * db[0] * G1 ** 2
    out[1] += K * db[1] * G2 ** 2
    out[2] += K * db[2] * G3 ** 2
    out[4] += K / 2 * (N / 2) * lp ** 2
    bp = lp * (12 * L + 2 * (N + 2) * lx + 4 * lp + 6 * Y - 4.5 * G2 - 1.5 * gp2)
    bx = 2 * lp ** 2 + 2 * (N + 8) * lx ** 2
    if trip:
        bp = bp - 12 * G2 * lp + 6 * G2 ** 2
        bx = bx - 24 * G2 * lx + 12 * G2 ** 2
    out[5] = K / 2 * bp
    out[6] = K / 2 * bx
    return out


def integrate(y, mu_a, mu_b, steps, on, N=0, db=(0.0, 0.0, 0.0), trip=False):
    """RK4 from mu_a to mu_b. Returns the state at mu_b, the smallest lambda on the grid (both ends included) and the
    largest |lambda|, |lam_p|, |lam_X| on the grid."""
    y = np.array(y, dtype=float)
    ta, tb = 2 * math.log(mu_a), 2 * math.log(mu_b)
    h = (tb - ta) / steps
    lmin = y[4].copy()
    cmax = np.max(np.abs(y[4:7]), axis=0)
    with np.errstate(all="ignore"):
        for _ in range(steps):
            k1 = beta(y, on, N, db, trip)
            k2 = beta(y + h / 2 * k1, on, N, db, trip)
            k3 = beta(y + h / 2 * k2, on, N, db, trip)
            k4 = beta(y + h * k3, on, N, db, trip)
            y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            lmin = np.where(np.isfinite(y[4]) & np.isfinite(lmin), np.minimum(lmin, y[4]), np.nan)
            cmax = np.fmax(cmax, np.max(np.abs(np.nan_to_num(y[4:7], nan=np.inf)), axis=0))
    return y, lmin, cmax


def below(x0, mu0, mu1, M, steps):
    """The Standard Model segment from mu0 to the threshold M; the grid has a point at M, as in dessert.extended."""
    frac = (math.log(M) - math.log(mu0)) / (math.log(mu1) - math.log(mu0))
    s1 = int(min(max(round(steps * frac), 1), steps - 1))
    y0 = np.zeros((7, 1))
    y0[:5, 0] = np.asarray(x0, dtype=float).reshape(5)
    yM, lmin1, _ = integrate(y0, mu0, M, s1, False)
    return yM, float(lmin1[0]), steps - s1


def above(yM, M, mu1, s2, param, kind, N=0, db=(0.0, 0.0, 0.0), trip=False, lx0=0.0):
    """n copies from M to mu1 with the resident on. kind 'jump': lambda += param at M. kind 'portal': lam_p(M) = param."""
    param = np.atleast_1d(np.asarray(param, dtype=float))
    y = np.repeat(yM, len(param), axis=1)
    if kind == "jump":
        y[4] = y[4] + param
    else:
        y[5] = param
    y[6] = lx0
    return integrate(y, M, mu1, s2, True, N, db, trip)


def solve(M, kind, lo, hi, steps=STEPS, rounds=3, **kw):
    """The smallest jump or portal for which lambda is never negative on [M_t, M_Pl] (tangency), by `rounds` nested
    grids of 65 points; the state returned is the grid column of the solution. None if there is none in [lo, hi]."""
    yM, lmin1, s2 = below(X0[0], IN[0], MPL, M, steps)
    if lmin1 < 0:
        return None
    for _ in range(rounds):
        grid = np.linspace(lo, hi, 65)
        y, lmin2, cmax = above(yM, M, MPL, s2, grid, kind, **kw)
        ok = np.isfinite(lmin2) & (lmin2 >= 0)
        if not ok.any():
            return None
        i = int(np.argmax(ok))
        if i == 0:
            break
        lo, hi = grid[i - 1], grid[i]
    return {"p": float(grid[i]), "y": y[:, i].copy(), "lmin": float(lmin2[i]), "cmax": float(cmax[i])}




say(f"P17: one scale; CPU float64, {STEPS} steps")
g = [study.Gate(x["name"], x["target"], x["tolerance"]) for x in META["gate"]]
XREF = matching.start(173.34, 125.15, 0.1184, 80.384)
yr = np.zeros((7, 1)); yr[:5, 0] = XREF[0]
g[0].check(float(integrate(yr, 173.34, MPL, STEPS, False)[0][4, 0]))
say(g[0].line())
OUT = {}
for N in (1, 2, 4, 12):
    m, hist = 300.0, []
    for it in range(20):
        Meff = max(m, IN[0] * 1.001)
        s = solve(Meff, "portal", 0.0, 4.0, N=N)
        if s is None:
            say(f"  N = {N}: no tangency solution at M = {Meff:.1f} GeV"); break
        lp = s["p"]; mn = V * math.sqrt(lp / 2); hist.append((round(Meff, 2), round(lp, 4), round(mn, 2)))
        if abs(mn - m) < 0.1:
            m = mn; break
        m = mn
    inv = None
    if m < MH / 2:
        inv = N * lp ** 2 * V ** 2 / (32 * math.pi * MH) * math.sqrt(1 - 4 * m ** 2 / MH ** 2)
    say(f"  N = {N:2d}: m_X = {m:6.1f} GeV, lam_p = {lp:.4f} (switched on at {max(m, IN[0]):.1f} GeV)"
        + (f"; h -> XX open: Gamma = {inv * 1e3:.1f} MeV = {inv / GSM:.1f} x Gamma_SM(4.1 MeV)" if inv else "; h -> XX closed")
        + f"; iterations {len(hist)}")
    OUT[f"N{N}"] = {"m_X": m, "lam_p": lp, "Gamma_inv_GeV": inv, "history": hist}
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, g, OUT, "cpu float64 (numpy)", bool(g[0].passed))
````

### `prs/dessert/studies/P17-one-scale/output.txt`

````text
P17: one scale; CPU float64, 2000 steps
   PASS  lambda(M_Pl) at the reference point of 1307.3536 through the P15 integrator: -0.0143614 (target -0.0143 +- 0.0001)
  N =  1: m_X =   85.7 GeV, lam_p = 0.2423 (switched on at 172.6 GeV); h -> XX closed; iterations 3
  N =  2: m_X =   73.4 GeV, lam_p = 0.1776 (switched on at 172.6 GeV); h -> XX closed; iterations 3
  N =  4: m_X =   62.5 GeV, lam_p = 0.1288 (switched on at 172.6 GeV); h -> XX open: Gamma = 19.2 MeV = 4.7 x Gamma_SM(4.1 MeV); iterations 3
  N = 12: m_X =   48.1 GeV, lam_p = 0.0763 (switched on at 172.6 GeV); h -> XX open: Gamma = 215.4 MeV = 52.5 x Gamma_SM(4.1 MeV); iterations 3
````

### `prs/dessert/studies/P17-one-scale/REPORT.md`

````markdown
# P17 report: one scale

Plan frozen at the commit 73fdaf9; run script committed before the run. Gate passed (−0.0143614). Numbers are [computed] from `output.txt` unless marked.

## Result

Under "one scale" (the resident has no mass term and no trilinear coupling; every mass comes from v) plus FOUNDATION (tangency), the line of P16 becomes a point for class L:

| N real scalars | predicted mass m_X | portal λ_p | h → XX |
|---|---|---|---|
| 1 | 85.7 GeV | 0.242 | closed |
| 2 | 73.4 GeV | 0.178 | closed |
| 4 | 62.5 GeV | 0.129 | at the edge; Γ = 19 MeV (4.7 × Γ_SM) |
| 12 | 48.1 GeV | 0.076 | open; Γ = 215 MeV (53 × Γ_SM) |

Γ_SM = 4.1 MeV is from memory. Approximation: every resident is switched on at M_t (172.6 GeV), above its predicted mass; the running between m_X and M_t is left out.

## Reading

1. **A second condition turns the line into a point.** FOUNDATION plus "one scale" predicts a mass, 48 to 86 GeV depending on the number of components.
2. **Class T disappears.** Its push needs a trilinear coupling or a vacuum value of its own, both new scales (plan, section 1). Under "one scale" only gradual residents remain.
3. **The predicted resident is automatically stable.** With no trilinear term, nothing lets X decay to Standard Model particles alone: an accidental Z₂. It is then a dark-matter particle (or part of it) with a strong tie to the Higgs.
4. **Confrontation (by citation, not computed here):** for N ≥ 4 the Higgs would decay invisibly with a width several times the whole Standard Model width; measured invisible decays allow about a tenth (from memory, to be read). For N = 1 and 2 the particle is a Higgs-portal scalar at 74 to 86 GeV with λ_p ≈ 0.2; such scalars are usually excluded by direct detection even when they are a small part of dark matter, because the rate scales roughly as (abundance × cross-section), independent of the coupling (from memory; P4's code can compute it).
5. **If every case dies, the negative result is the answer:** the resident of the desert cannot be scale-free. FOUNDATION then cannot be the whole seed: at least one more dimensionful number (a second scale, like the axion's f_A) must be an input. Counted in SEED's terms, FOUNDATION removes one input and a resident adds at least one.

## Next

P18: put the four points through P4's relic and direct-detection code and through a read limit on invisible Higgs decays; that decides point 5.
````

### `prs/dessert/studies/P18-one-scale-confronted/README.md`

````markdown
# P18: one scale against data

## Question

Do the scale-free residents predicted by P17 survive invisible Higgs decays and direct detection?

## Why it matters

If they all die, the resident of the desert needs a scale of its own, and FOUNDATION cannot be the whole seed.

Result: every predicted point dies (direct detection for N = 1, 2; invisible Higgs decays for N = 4, 12); the only loophole is a mass tuned to half the Higgs mass. See [REPORT.md](REPORT.md).
````

### `prs/dessert/studies/P18-one-scale-confronted/study.toml`

````toml
id = "P18"
title = "Do the scale-free residents predicted by P17 survive invisible Higgs decays and direct detection?"
short = "one scale vs data"
status = "run"
question = "Do the scale-free residents predicted by P17 survive invisible Higgs decays and direct detection?"
plain = "P17 predicted a stable scalar of 48 to 86 GeV if the new particle brings no scale of its own. This study checks it against the measured invisible decays of the Higgs and against dark-matter detectors."
next = "Review to write. A resonance-aware relic for a scale-free scalar at 62.6 to 65 GeV (the only loophole); raise 2301.10731 to L3."
depends = ["P4", "P17"]

[plan]
sha256 = "e139465bab0655e8393dbdb26b4d9ec9bf28cbe520c0ce181a9db09488b73229"
frozen = "2026-12-08"
history = []
````

### `prs/dessert/studies/P18-one-scale-confronted/PLAN.md`

````markdown
# P18 plan: the one-scale residents against data

Written 2026-12-08, before any run. P17 predicted, under "one scale" plus FOUNDATION, a stable scalar with N real components: N = 1, 2, 4, 12 at 85.7, 73.4, 62.5, 48.1 GeV with portals 0.242, 0.178, 0.129, 0.076 (P17 `results.json`).

## Tests

1. **Invisible Higgs decays.** Γ(h → XX) as in P17; Γ_SM = 4.1 MeV (from memory). Bound: B(h → inv) < 0.107 at 95 % CL (arXiv 2301.10731, abstract read; note added at L1). Killed if Γ_inv/(Γ_inv + Γ_SM) > 0.107.
2. **Direct detection**, with P4's formulas unchanged (`lam_rel`, `sigma_si`, `sigma_lim`; f_N = 0.30; LZ bound 2.2 × 10⁻⁴⁸ cm² × m/40 GeV, which P4 notes is weaker than the real curve). Each of the N components is a separate thermal relic with the same portal; its abundance is (λ_rel/λ_p)² of all dark matter if λ_p > λ_rel. The rate of each component is then σ_SI(λ_rel); the N components add: R = N σ_SI(λ_rel)/σ_lim. Killed if R > 1. P4's relic fit was made from 70 GeV up; at 62.5 and 48.1 GeV it is outside its range and is reported but not used to kill (the Higgs resonance near 62.6 GeV changes the relic).
3. **Sensitivity of the N = 4 point**, which sits at m_h/2: the mass is recomputed with the tangency portal ±5 % (the size of P17's switch-on approximation is not known; 5 % is a choice made here), and test 1 is repeated.

## Reading rule

If every point is killed, the result of P17 point 5 holds: the resident cannot be scale-free.
````

### `prs/dessert/studies/P18-one-scale-confronted/run.py`

````python
"""Study P18: the one-scale residents of P17 against invisible Higgs decays and direct detection (PLAN.md, frozen).
Direct-detection formulas copied from P4 unchanged."""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from scipy import constants as c

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from dessert import study  # noqa: E402

D, META = study.open_run(__file__)
V, MH, GSM, BR_INV = 246.22, 125.20, 4.1e-3, 0.107
FN, MN = 0.30, 0.93895
GEV2_TO_CM2 = (c.hbar * c.c / c.e * 1e-9 * 1e2) ** 2
LZ_MIN, LZ_M = 2.2e-48, 40.0
lam_rel = lambda m: 10 ** (-3.63 + 1.04 * math.log10(m))                       # P4
sigma_lim = lambda m: LZ_MIN * m / LZ_M                                          # P4


def sigma_si(lam, m):                                                            # P4
    mu = MN * m / (MN + m)
    return lam ** 2 * FN ** 2 / (4 * math.pi) * mu ** 2 * MN ** 2 / (MH ** 4 * m ** 2) * GEV2_TO_CM2


def gamma_inv(N, lp, m):
    return 0.0 if m >= MH / 2 else N * lp ** 2 * V ** 2 / (32 * math.pi * MH) * math.sqrt(1 - 4 * m ** 2 / MH ** 2)


P17 = json.loads((D.parent / "P17-one-scale" / "results.json").read_text())["numbers"]
lines, OUT = [], {}
for key in ("N1", "N2", "N4", "N12"):
    N, m, lp = int(key[1:]), P17[key]["m_X"], P17[key]["lam_p"]
    gi = gamma_inv(N, lp, m); br = gi / (gi + GSM)
    lr = lam_rel(m); under = lp > lr
    R = N * sigma_si(lr, m) / sigma_lim(m)
    in_range = m >= 70.0
    k1 = br > BR_INV; k2 = in_range and under and R > 1
    lines.append(f"N = {N:2d}: m = {m:5.1f} GeV, lam_p = {lp:.3f}; B(h->inv) = {br:.3f} ({'KILLED' if k1 else 'allowed'}); "
                 f"lam_rel = {lr:.4f} ({'underabundant' if under else 'OVERABUNDANT'}); R = N sigma_SI(lam_rel)/LZ = {R:.0f}"
                 + ("" if in_range else " (relic fit outside its range: not used)") + f" ({'KILLED' if k2 else 'not killed'})")
    OUT[key] = {"m": m, "lam_p": lp, "BR_inv": br, "R_DD": R, "killed_inv": k1, "killed_DD": k2}
lines.append("N = 4 sensitivity (portal +-5 %):")
for f in (0.95, 1.05):
    lp = P17["N4"]["lam_p"] * f; m = V * math.sqrt(lp / 2); gi = gamma_inv(4, lp, m); br = gi / (gi + GSM)
    R = 4 * sigma_si(lam_rel(m), m) / sigma_lim(m)
    lines.append(f"   portal x{f}: m = {m:.1f} GeV, B(h->inv) = {br:.3f}, R = {R:.0f} (relic fit outside its range below 70 GeV)")
    OUT[f"N4_x{f}"] = {"m": m, "BR_inv": br, "R_DD": R}
alive = [k for k, v in OUT.items() if k.startswith("N") and "_x" not in k and not (v["killed_inv"] or v["killed_DD"])]
lines.append(f"alive: {alive if alive else 'none'}")
OUT["alive"] = alive
print("\n".join(lines))
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, [], OUT, "cpu", True)
````

### `prs/dessert/studies/P18-one-scale-confronted/output.txt`

````text
N =  1: m =  85.7 GeV, lam_p = 0.242; B(h->inv) = 0.000 (allowed); lam_rel = 0.0240 (underabundant); R = N sigma_SI(lam_rel)/LZ = 144 (KILLED)
N =  2: m =  73.4 GeV, lam_p = 0.178; B(h->inv) = 0.000 (allowed); lam_rel = 0.0204 (underabundant); R = N sigma_SI(lam_rel)/LZ = 330 (KILLED)
N =  4: m =  62.5 GeV, lam_p = 0.129; B(h->inv) = 0.824 (KILLED); lam_rel = 0.0173 (underabundant); R = N sigma_SI(lam_rel)/LZ = 762 (relic fit outside its range: not used) (not killed)
N = 12: m =  48.1 GeV, lam_p = 0.076; B(h->inv) = 0.981 (KILLED); lam_rel = 0.0132 (underabundant); R = N sigma_SI(lam_rel)/LZ = 2884 (relic fit outside its range: not used) (not killed)
N = 4 sensitivity (portal +-5 %):
   portal x0.95: m = 60.9 GeV, B(h->inv) = 0.942, R = 780 (relic fit outside its range below 70 GeV)
   portal x1.05: m = 64.0 GeV, B(h->inv) = 0.000, R = 746 (relic fit outside its range below 70 GeV)
alive: none
````

### `prs/dessert/studies/P18-one-scale-confronted/REPORT.md`

````markdown
# P18 report: the one-scale residents against data

Plan frozen (commit eff6f78) and run script committed before the run. Inputs: P17 `results.json`. Direct-detection formulas are P4's, unchanged. Invisible-decay bound: arXiv 2301.10731 (abstract, L1), so every kill by test 1 is **partial**.

## Result

| N | mass | B(h → inv) | killed by invisible decays | R (direct detection) | killed by direct detection |
|---|---|---|---|---|---|
| 1 | 85.7 GeV | 0 (closed) | — | 144 | **yes** |
| 2 | 73.4 GeV | 0 (closed) | — | 330 | **yes** |
| 4 | 62.5 GeV | 0.82 | **yes** | (762; relic fit out of range) | not used |
| 12 | 48.1 GeV | 0.98 | **yes** | (2884; out of range) | not used |

Sensitivity of N = 4 (portal ±5 %): 60.9 GeV, B = 0.94 (killed); **64.0 GeV, the channel closes** (B = 0), and the direct-detection test is outside the range of P4's relic fit.

## Reading

1. **Under the plan's rules every predicted point dies**: N = 1 and 2 by direct detection (factors 144 and 330, with a bound that P4 notes is weaker than the real one), N = 4 and 12 by invisible Higgs decays.
2. **The one loophole is the Higgs resonance.** The N = 4 point sits at m_h/2 = 62.6 GeV. A few per cent more portal puts it just above, where the invisible decay is closed and the relic is set by resonant annihilation, which P4's fit does not cover; there the abundance can be far smaller and the direct-detection rate with it. A scale-free resident can survive only if its mass is tuned to half the Higgs mass. That is a coincidence, not a prediction, and it is the place to compute next (a resonance-aware relic).
3. **Conclusion, conditional on point 2 closing:** the resident cannot be scale-free. FOUNDATION plus a resident needs at least one more dimensionful input than the Standard Model has, unless the gap is measurement (H0).

## Not shown

The relic density near the resonance; the real LZ curve; N between the planned values; the running between m_X and M_t (P17's approximation).
````

### `prs/dessert/studies/P19-resonance-loophole/README.md`

````markdown
# P19: the resonance loophole

## Question

Does a scale-free resident just above half the Higgs mass survive once its relic is computed with the Higgs resonance?

## Why it matters

It is the only way out P18 left for a resident without a scale of its own. If it closes, FOUNDATION needs a second dimensionful input or the desert is empty (H0).

Result: the gate failed (+30.4 % against 30 %), the run stopped. Exploratory numbers outside the plan: direct detection still kills every point (R = 14 to 10⁴); only a mass within a few MeV of m_h/2 could survive. See [REPORT.md](REPORT.md).
````

### `prs/dessert/studies/P19-resonance-loophole/study.toml`

````toml
id = "P19"
title = "Does a scale-free resident just above half the Higgs mass survive once its relic is computed with the Higgs resonance?"
short = "resonance loophole"
status = "run"
question = "Does a scale-free resident just above half the Higgs mass survive once its relic is computed with the Higgs resonance?"
plain = "P18 left one way out for a new particle without a scale of its own: a mass of almost exactly half the Higgs mass. This study computes how much of it the early universe would leave and whether detectors would see it."
next = "P19b: gate tied to a published relic curve (1306.4710 at L2+), grid down to m_h/2 in 1 MeV steps."
depends = ["P4", "P17", "P18"]

[plan]
sha256 = "145bb3fa5971681fcf80f7f0edd8273248666f1e4c5299534acf31ffa33947d0"
frozen = "2026-12-08"
history = []
````

### `prs/dessert/studies/P19-resonance-loophole/PLAN.md`

````markdown
# P19 plan: the resonance loophole

Written 2026-12-08, before any run. P18 killed every scale-free resident of P17 except one possibility: the N = 4 point (62.5 GeV, portal 0.1288) moved a few per cent up in portal, to a mass just above m_h/2 = 62.60 GeV, where invisible Higgs decays are closed and P4's relic fit does not apply. This study computes the relic there with the Higgs resonance.

## Model (P17 conventions)

N = 4 real scalars X_i, V ⊃ (λ_p/2) X² |H|², no mass term: m² = λ_p v²/2, v = 246.22 GeV. Each component annihilates only through h (hh is closed below m_h), so each freezes out like a single real singlet with the same portal; Ω_total = 4 Ω_1.

Cross section, derived here from the off-shell Higgs width: σ(s) = λ_p² v² |D(s)|² Γ_h(√s) / √(s − 4m²), D(s) = 1/(s − m_h² + i m_h Γ_h(m_h)), with Γ_h(√s) the Standard Model width of a Higgs of mass √s. This is the formula of arXiv 1306.4710 (from memory, not read).

Γ_h(m) in MeV, **from memory (L0)**, interpolated in log: 125: 4.07, 126: 4.21, 128: 4.53, 130: 4.88, 135: 6.0, 140: 8.1, 150: 17, 160: 83, 170: 380, 180: 630, 190: 1040, 200: 1430, 220: 2310, 250: 4040. Sensitivity: the whole table × 0.9 and × 1.1. m_h = 125.20 GeV.

Thermal average after Gondolo–Gelmini; Boltzmann equation for Y with g = 1; g*(T) = g*s(T) interpolated from (T in GeV: g*) 0.01: 10.75, 0.1: 14.3, 0.2: 21, 0.3: 61.8, 1: 72, 3: 80, 10: 86.3, 100: 106.75 (approximate, from memory). Ω_1 h² = 2.742 × 10⁸ (m/GeV) Y_∞. Ω_DM h² = 0.12.

## Gate

Away from the resonance the code must reproduce P4's relic fit: at m = 100 GeV, the portal that gives Ω_1 h² = 0.12 must be within 30 % of P4's λ_rel(100) = 0.0282. If it is not, the run stops.

## Tests on the grid m = 62.62 to 66.00 GeV, step 0.02 (portal λ_p = 2m²/v²)

1. **Abundance:** not overabundant, Ω_total h² ≤ 0.12.
2. **Direct detection** with P4's σ_SI and σ_lim unchanged: each component is a fraction ξ = Ω_1/Ω_DM of the local density; R = 4 ξ σ_SI(λ_p, m)/σ_lim(m); killed if R > 1.
3. **Indirect detection (partial):** today's rate 4 ξ² σv(s = 4m²) against 2 × 10⁻²⁶ cm³/s, the dwarf-galaxy bound for b b̄ near 60 GeV **from memory (L0)**; killed if above.
4. Invisible Higgs decays are closed on the whole grid (m > m_h/2); checked, not assumed.

## Reading rule

The window is the set of masses that pass 1 to 4 with the central width. It is reported as a mass range and as the factor by which the portal must exceed P17's 0.1288. If the window is empty, the resonance does not save the scale-free resident and P17 point 5 holds. If it is not empty, the loophole is open, but only for that tuning, and whether P17's input errors cover it is a later study.

## Not decided here

Early kinetic decoupling, which near the resonance can change the relic by up to an order of magnitude (from memory); the band of λ_p from P17's input errors; the exact LZ curve.
````

### `prs/dessert/studies/P19-resonance-loophole/run.py`

````python
"""Study P19: the relic of a scale-free N = 4 resident just above m_h/2, with the Higgs resonance (PLAN.md, frozen).
P4's sigma_SI and sigma_lim copied unchanged."""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy import constants as c
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import kn, kve

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from dessert import study  # noqa: E402

D, META = study.open_run(__file__)
V, MH, N, LP17 = 246.22, 125.20, 4, 0.1288
FN, MN = 0.30, 0.93895
GEV2_TO_CM2 = (c.hbar * c.c / c.e * 1e-9 * 1e2) ** 2
GEV2_TO_CM3S = GEV2_TO_CM2 * c.c * 1e2
LZ_MIN, LZ_M = 2.2e-48, 40.0
MPL, OMEGA_DM, ID_LIM = 1.221e19, 0.12, 2e-26
lam_rel = lambda m: 10 ** (-3.63 + 1.04 * math.log10(m))                       # P4
sigma_lim = lambda m: LZ_MIN * m / LZ_M                                          # P4


def sigma_si(lam, m):                                                            # P4
    mu = MN * m / (MN + m)
    return lam ** 2 * FN ** 2 / (4 * math.pi) * mu ** 2 * MN ** 2 / (MH ** 4 * m ** 2) * GEV2_TO_CM2


GM = np.array([125, 126, 128, 130, 135, 140, 150, 160, 170, 180, 190, 200, 220, 250.0])
GW = np.array([4.07, 4.21, 4.53, 4.88, 6.0, 8.1, 17, 83, 380, 630, 1040, 1430, 2310, 4040]) * 1e-3
GT = np.array([0.01, 0.1, 0.2, 0.3, 1, 3, 10, 100.0]); GS = np.array([10.75, 14.3, 21, 61.8, 72, 80, 86.3, 106.75])
gstar = lambda T: float(np.interp(math.log(T), np.log(GT), GS))


def gamma_h(m, k):
    return k * math.exp(np.interp(m, GM, np.log(GW)))


def sigma(s, lam, m, k):
    d2 = 1 / ((s - MH ** 2) ** 2 + (MH * gamma_h(MH, k)) ** 2)
    return lam ** 2 * V ** 2 * d2 * gamma_h(math.sqrt(s), k) / math.sqrt(s - 4 * m * m)


def sv_thermal(T, lam, m, k):
    """Gondolo-Gelmini <sigma v> in GeV^-2: (1/(8 m^4 T K2(x)^2)) int ds sigma (s - 4m^2) sqrt(s) K1(sqrt(s)/T).
    Variable p (CM momentum), s = 4(m^2 + p^2), ds = 8 p dp; Bessel functions scaled to avoid underflow."""
    x = m / T
    def f(p):
        s = 4 * (m * m + p * p); rs = math.sqrt(s)
        return sigma(s, lam, m, k) * (s - 4 * m * m) * rs * kve(1, rs / T) * math.exp(-(rs - 2 * m) / T) * 8 * p
    pt = math.sqrt(m * T)
    I = quad(f, 0, 15 * pt, limit=400, points=[0.5 * pt, pt, 3 * pt])[0]
    return I / (8 * m ** 4 * T * kve(2, x) ** 2)


def sv_today(lam, m, k):
    """sigma v_rel at threshold: 2 lam^2 v^2 |D|^2 Gamma_h(2m) / (2m), in GeV^-2."""
    s = 4 * m * m
    return 2 * lam ** 2 * V ** 2 * gamma_h(2 * m, k) / ((s - MH ** 2) ** 2 + (MH * gamma_h(MH, k)) ** 2) / (2 * m)


def omega1(lam, m, k=1.0):
    xs = np.geomspace(5, 400, 140)
    lsv = np.log([sv_thermal(m / x, lam, m, k) for x in xs])
    def rhs(x, y):
        T = m / x; g = gstar(T); Y = math.exp(y[0])
        Yeq = 45 / (4 * math.pi ** 4) / g * x * x * kve(2, x) * math.exp(-x)
        sv = math.exp(np.interp(math.log(x), np.log(xs), lsv))
        s_ent = 2 * math.pi ** 2 / 45 * g * T ** 3
        H = 1.66 * math.sqrt(g) * T * T / MPL
        return [-(s_ent * sv / (H * x)) * (Y * Y - Yeq * Yeq) / Y]
    x0 = 5.0; Y0 = 45 / (4 * math.pi ** 4) / gstar(m / x0) * x0 * x0 * kn(2, x0)
    sol = solve_ivp(rhs, (x0, 400.0), [math.log(Y0)], method="Radau", rtol=1e-7, atol=1e-10)
    return 2.742e8 * m * math.exp(sol.y[0, -1])


lines, OUT = [], {}
# gate
lam_g = brentq(lambda l: math.log(omega1(l, 100.0) / OMEGA_DM), 0.005, 0.2, xtol=1e-5)
dev = lam_g / lam_rel(100.0) - 1
lines.append(f"gate: portal for Omega h^2 = 0.12 at 100 GeV = {lam_g:.4f}; P4 fit {lam_rel(100.0):.4f}; deviation {dev:+.1%}")
gate = study.Gate("relative deviation of the 100 GeV relic portal from P4's fit", 0.0, 0.30); gate.check(dev)
if not gate.passed:
    print("\n".join(lines)); study.record(D, META, [gate], {"gate_lam": lam_g}, "cpu", False); sys.exit(1)

rows = []
for m in np.round(np.arange(62.62, 66.0001, 0.02), 2):
    lam = 2 * m * m / V ** 2
    row = {"m": float(m), "lam": lam, "mult": lam / LP17}
    for k in (0.9, 1.0, 1.1):
        o1 = omega1(lam, m, k); xi = o1 / OMEGA_DM
        R = N * xi * sigma_si(lam, m) / sigma_lim(m)
        ID = N * xi ** 2 * sv_today(lam, m, k) * GEV2_TO_CM3S
        row[k] = {"Omega_tot": N * o1, "R_DD": R, "ID": ID, "ok": N * o1 <= OMEGA_DM and R <= 1 and ID <= ID_LIM}
    rows.append(row)

for k in (1.0, 0.9, 1.1):
    alive = [r for r in rows if r[k]["ok"]]
    tag = {1.0: "central", 0.9: "width x0.9", 1.1: "width x1.1"}[k]
    if alive:
        lines.append(f"{tag}: window m = {alive[0]['m']:.2f} to {alive[-1]['m']:.2f} GeV ({len(alive)} of {len(rows)} grid points); "
                     f"portal factor over P17 {alive[0]['mult']:.4f} to {alive[-1]['mult']:.4f}")
    else:
        lines.append(f"{tag}: window empty")
    OUT[f"window_{k}"] = [alive[0]["m"], alive[-1]["m"], alive[0]["mult"], alive[-1]["mult"]] if alive else None
lines.append("sample (central width):   m     factor   Omega_tot h2      R_DD        ID [cm3/s]")
for r in rows[:: 17] + [rows[-1]]:
    q = r[1.0]
    lines.append(f"                     {r['m']:6.2f}  {r['mult']:.4f}  {q['Omega_tot']:.3e}  {q['R_DD']:.3e}  {q['ID']:.2e}")
OUT["grid"] = [{"m": r["m"], "mult": r["mult"], **{str(k): r[k] for k in (0.9, 1.0, 1.1)}} for r in rows]
OUT["gate_lam"] = lam_g
OUT["invisible_closed"] = all(r["m"] > MH / 2 for r in rows)
lines.append(f"invisible decays closed on the whole grid: {OUT['invisible_closed']}")
print("\n".join(lines))
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, [gate], OUT, "cpu", True)
````

### `prs/dessert/studies/P19-resonance-loophole/output.txt`

````text
gate: portal for Omega h^2 = 0.12 at 100 GeV = 0.0368; P4 fit 0.0282; deviation +30.4%
FAIL: the run stopped at the gate, as the plan requires.
````

### `prs/dessert/studies/P19-resonance-loophole/exploratory.txt`

````text
EXPLORATORY, NOT A RESULT OF THE FROZEN PLAN. The gate failed (+30.4 % against a 30 % limit), so these numbers
were computed outside the plan, with the functions of run.py (commit 081bbd6), central width, after the run stopped.
     m [GeV]  portal factor over P17  Omega_tot h^2   R_DD (P4 bound)  ID [cm3/s]
     62.62    1.0044                  1.603e-04       1.418e+01        3.44e-27
     62.66    1.0057                  4.012e-04       3.550e+01        2.41e-27
     62.70    1.0069                  6.506e-04       5.760e+01        2.29e-27
     62.80    1.0102                  1.337e-03       1.186e+02        2.44e-27
     63.00    1.0166                  2.966e-03       2.639e+02        3.07e-27
     63.60    1.0361                  9.427e-03       8.470e+02        5.28e-27
     64.00    1.0491                  1.471e-02       1.330e+03        6.83e-27
     65.00    1.0822                  2.999e-02       2.756e+03        1.07e-26
     66.00    1.1157                  4.663e-02       4.352e+03        1.45e-26
     70.00    1.2551                  9.517e-02       9.437e+03        2.18e-26
````

### `prs/dessert/studies/P19-resonance-loophole/REPORT.md`

````markdown
# P19 report: the resonance loophole

Plan frozen (145bb3fa) and run script committed (081bbd6) before the run.

## The gate failed

The relic code had to reproduce P4's fit at 100 GeV within 30 %. It gave a portal of 0.0368 against P4's 0.0282: **+30.4 %**. The run stopped there, as the plan requires; `results.json` records the failure. Which side is wrong is not known: P4's fit, the Higgs width table (from memory) or the g* table could each account for 30 %.

## Exploratory numbers (outside the plan)

Computed afterwards with the same functions (`exploratory.txt`). **Not a result of this study.**

- On the whole grid the abundance is below the dark-matter density (Ω h² from 1.6 × 10⁻⁴ at 62.62 GeV to 0.095 at 70 GeV): the resonance does what was expected, it makes the resident rare.
- **Direct detection still kills every point**: R = 14 at the grid's first point (62.62 GeV, portal factor 1.0044) and rising to 10⁴. A scale-free resident cannot lower its portal, which is fixed by its mass, so its signal per unit of abundance is fixed; rarity alone must do all the work.
- Indirect detection is below the bound everywhere (at most 2 × 10⁻²⁶).
- A 30 % error in the relic changes R by 30 %, not by a factor 14. The gate failure does not touch this reading.

## Reading (conditional on a passed gate)

To bring R below 1 the mass must sit within a few MeV of m_h/2, closer than the error on the Higgs mass itself (±0.11 GeV, so ±0.055 GeV on m_h/2): a tuning of the portal at the level of 10⁻⁴. Early kinetic decoupling, not included, increases the relic near the resonance and makes this worse. **The loophole is closed for practical purposes: the scale-free resident is ruled out**, and P17 point 5 stands.

## Next

P19b: the same plan with the gate tied to a published relic curve read at L2 or higher (1306.4710), not to P4's fit; and the grid extended down to m_h/2 in 1 MeV steps.
````

### `prs/dessert/studies/P20-desert-as-clock/README.md`

````markdown
# P20: the desert as a clock

## Question

Read the desert's scale axis as cosmic time: what does the instability scale say about inflation?

## Why it matters

If the missing dimensionful input is a moment rather than a particle, the Hubble rate of inflation is the candidate, and primordial gravitational waves test it.

Result: with an empty desert, inflation needs r < 2.7 × 10⁻⁸; a tensor signal at the next experiments' 10⁻³ would mean H is 194 times the instability scale, so the desert cannot have been empty. See [REPORT.md](REPORT.md).
````

### `prs/dessert/studies/P20-desert-as-clock/study.toml`

````toml
id = "P20"
title = "Read the desert's scale axis as cosmic time: what does the instability scale say about inflation?"
short = "desert as clock"
status = "run"
question = "Read the desert's scale axis as cosmic time: what does the instability scale say about inflation?"
plain = "The energy axis of the desert is also a clock: the young universe passed through each energy at a definite moment. Inflation shakes the Higgs field, and the instability scale limits how hard; this turns into a prediction for primordial gravitational waves."
next = "Review to write. Read 0710.2484 and 1404.5953 (L2+) for the exact criterion; add ξ."
depends = ["P15", "P7"]

[plan]
sha256 = "a0d5da6555e3ca440e99f6dd4f9db44f702d685b3a2e2ce52b7b02564f54184d"
frozen = "2026-12-08"
history = []
````

### `prs/dessert/studies/P20-desert-as-clock/PLAN.md`

````markdown
# P20 plan: the desert as a clock

Written 2026-12-08, before any run. Owner's idea: in both relativity and objectivity time sits "somewhere else", so perhaps the desert is a carrier and time could be made its responsibility.

What is fixed before the run: the desert's axis is the renormalisation scale μ, and the flow variable t = ln μ is called "RG time", but it is not time. It becomes physical time only through the thermal history of the universe, where the scale probed is the temperature, T ≈ μ, and a temperature is a moment. This study takes that map seriously and asks what it adds.

## Instrument

1. **The map.** In the radiation era, t = 0.301 g*^(−1/2) M_Pl/T², M_Pl = 1.221 × 10¹⁹ GeV, g* = 106.75. Evaluated at the desert's marks: M_Pl; the minimum of λ, 3.5 × 10¹⁷ GeV (P15); the instability scale Λ_I = 4.04 × 10¹⁰ GeV (P15); v = 246 GeV; m_h/2. Valid only for a universe that was ever that hot (reheating temperature ≥ μ).
2. **The clock that needs no heat: inflation.** During inflation the Higgs field gets fluctuations of about H/2π per e-fold. If H is above Λ_I, the field can be pushed past the barrier. Criterion, **from memory (L0)** (arXiv 0710.2484, 1404.5953): without a coupling to curvature, stability needs H ≲ Λ_I. H from the tensor-to-scalar ratio r: H = π M̄_Pl (A_s r/2)^(1/2), M̄_Pl = 2.435 × 10¹⁸ GeV, A_s = 2.1 × 10⁻⁹ (from memory). Output: r_max = 2 (Λ_I/(π M̄_Pl))²/A_s, compared with the present bound r < 0.036 and the next experiments' reach of about 10⁻³ (both from memory, L0).
3. **The same with the meter filled.** If something fills the meter (D = 0.0105, P7), λ stays positive: then there is no barrier and no bound on H. Reported as a statement, not computed.

## Reading rule

If r_max is far below 10⁻³, the clock gives a test of H0 that needs no collider: primordial gravitational waves seen at r ≳ 10⁻³ would mean H ≫ Λ_I, and then the desert cannot have been empty during inflation (a resident, a curvature coupling ξ, or luck in a huge number of Hubble patches). That is the dimensionful input P18 asked for, carried by time: the Hubble rate of inflation.

## Not decided here

The exact criterion (factor of a few in H), the curvature coupling ξ, which shifts the bound, the reheating history.
````

### `prs/dessert/studies/P20-desert-as-clock/run.py`

````python
"""Study P20: the desert's scale axis read as cosmic time; the instability scale against the Hubble rate of inflation (PLAN.md, frozen)."""
from __future__ import annotations

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from dessert import study  # noqa: E402

D, META = study.open_run(__file__)
MPL, MPL_RED, GSTAR, A_S = 1.221e19, 2.435e18, 106.75, 2.1e-9
LAMBDA_I, MU_MIN, V, MH = 4.04e10, 3.5e17, 246.22, 125.20
GEV_TO_S = 6.582119569e-25           # hbar in GeV s
R_NOW, R_NEXT = 0.036, 1e-3

t_of_T = lambda T: 0.301 / math.sqrt(GSTAR) * MPL / T ** 2 * GEV_TO_S
H_of_r = lambda r: math.pi * MPL_RED * math.sqrt(A_S * r / 2)
lines, OUT = ["The map T = mu -> cosmic time (radiation era, g* = 106.75):"], {"marks": {}}
for name, mu in (("Planck mass", MPL), ("minimum of lambda", MU_MIN), ("instability scale", LAMBDA_I), ("v", V), ("m_h/2", MH / 2)):
    t = t_of_T(mu)
    lines.append(f"   {name:18s} mu = {mu:9.3e} GeV  ->  t = {t:9.3e} s   (ln mu = {math.log(mu):6.2f})")
    OUT["marks"][name] = {"mu": mu, "t_s": t}
span_rg = math.log(MPL / V); span_t = math.log(t_of_T(V) / t_of_T(MPL))
lines.append(f"   the desert spans {span_rg:.1f} units of RG time (ln mu) and {span_t:.1f} units of ln t: one step of ln mu is two of ln t")
r_max = 2 * (LAMBDA_I / (math.pi * MPL_RED)) ** 2 / A_S
lines += ["Inflation (criterion H < Lambda_I, from memory):",
          f"   H(r = {R_NOW}) = {H_of_r(R_NOW):.2e} GeV;  H(r = {R_NEXT:g}) = {H_of_r(R_NEXT):.2e} GeV;  Lambda_I = {LAMBDA_I:.2e} GeV",
          f"   r_max = {r_max:.2e}  (below the next experiments' reach by a factor {R_NEXT / r_max:.1e})",
          f"   H/Lambda_I at r = 1e-3: {H_of_r(R_NEXT) / LAMBDA_I:.0f}; at r = 0.036: {H_of_r(R_NOW) / LAMBDA_I:.0f}"]
OUT.update({"r_max": r_max, "H_r_now": H_of_r(R_NOW), "H_r_next": H_of_r(R_NEXT), "span_ln_mu": span_rg, "span_ln_t": span_t})
print("\n".join(lines))
(D / "output.txt").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
study.record(D, META, [], OUT, "cpu", True)
````

### `prs/dessert/studies/P20-desert-as-clock/output.txt`

````text
The map T = mu -> cosmic time (radiation era, g* = 106.75):
   Planck mass        mu = 1.221e+19 GeV  ->  t = 1.570e-45 s   (ln mu =  43.95)
   minimum of lambda  mu = 3.500e+17 GeV  ->  t = 1.911e-42 s   (ln mu =  40.40)
   instability scale  mu = 4.040e+10 GeV  ->  t = 1.435e-28 s   (ln mu =  24.42)
   v                  mu = 2.462e+02 GeV  ->  t = 3.862e-12 s   (ln mu =   5.51)
   m_h/2              mu = 6.260e+01 GeV  ->  t = 5.975e-11 s   (ln mu =   4.14)
   the desert spans 38.4 units of RG time (ln mu) and 76.9 units of ln t: one step of ln mu is two of ln t
Inflation (criterion H < Lambda_I, from memory):
   H(r = 0.036) = 4.70e+13 GeV;  H(r = 0.001) = 7.84e+12 GeV;  Lambda_I = 4.04e+10 GeV
   r_max = 2.66e-08  (below the next experiments' reach by a factor 3.8e+04)
   H/Lambda_I at r = 1e-3: 194; at r = 0.036: 1164
````

### `prs/dessert/studies/P20-desert-as-clock/REPORT.md`

````markdown
# P20 report: the desert as a clock

Plan frozen (a0d5da65) and run script committed (081bbd6) before the run. No gate (a conversion, not a fit). Inputs marked "from memory" in the plan are L0.

## The map

| mark | μ (GeV) | cosmic time (s) |
|---|---|---|
| Planck mass | 1.2 × 10¹⁹ | 1.6 × 10⁻⁴⁵ |
| minimum of λ | 3.5 × 10¹⁷ | 1.9 × 10⁻⁴² |
| instability scale | 4.0 × 10¹⁰ | 1.4 × 10⁻²⁸ |
| v | 246 | 3.9 × 10⁻¹² |
| m_h/2 | 62.6 | 6.0 × 10⁻¹¹ |

The desert spans 38.4 units of ln μ and 76.9 of ln t: one step of the scale is two steps of time. Read this way, the whole desert is the first four picoseconds of the universe, and that holds only if the universe was ever that hot.

## The clock that needs no heat

With the stability criterion H ≲ Λ_I (from memory), inflation with an empty desert needs r < **2.7 × 10⁻⁸**. The next CMB experiments reach about 10⁻³: a detection there means H ≈ 8 × 10¹² GeV, **194 times** the instability scale (1164 times at today's bound r = 0.036).

## Reading

The desert gets a test that needs no collider. If primordial gravitational waves are seen at r ≳ 10⁻³, the Higgs could not have stayed in our vacuum during inflation with an empty desert: something must fill the meter (a resident, which also removes the barrier) or the Higgs must couple to curvature (ξ, the old H3), or our patch was very lucky. That is the second dimensionful input P18 asked for, and it is a **moment**, not a particle: the Hubble rate of inflation. If no tensor signal is ever seen, the clock says nothing, and H0 stays alive.

## Not shown

The exact criterion (a factor of a few in H, a factor ten or more in r); the effect of ξ; the reheating history.
````

## III.B nowe repo (nazwa robocza nowe-repo)

### `nowe-repo/README.md`

````markdown
# (name to be chosen): SMASH with a critical valley

Question: if the flattest direction of the scalar potential is critical (FOUNDATION, version V2: min of λ_H − λ_Hσ²/λ_σ = 0), is SMASH left with one free parameter, and do its predictions for n_s, r, m_A and ΔN_eff hold?

SMASH is the model of Ballesteros, Redondo, Ringwald and Tamarit (arXiv 1608.05414, 1610.01639). What is ours: the V2 condition, the closure of the system, and its predictions.

Studies: S0 reproduce · S1 novelty · S2 two-field effective potential (prescription I or II) · S3 one-loop threshold · S4 reheating and PQ restoration · S5 axion mass window · S6 robustness · S7 predictions map · S8 paper draft.
````

### `nowe-repo/src/valley/flow.py`

````python
"""Running of the SMASH couplings above the threshold m_rho, on top of dessert's Standard Model integrator.
lambda_H: dessert.extended with a tree-level jump delta0 at m_rho (three-loop SM running above).
lambda_Hsigma: one loop, 16 pi^2 dln lambda_Hsigma/dln mu = 12 lambda_H + 6 yt^2 - 9/2 g2^2 - 3/2 g'^2 (g'^2 = 3/5 g1^2).
lambda_sigma: one loop, portal part only, 16 pi^2 dlambda_sigma/dln mu = 8 lambda_Hsigma^2. Right-handed neutrinos left out."""
import math
import numpy as np
from scipy.optimize import brentq

MBAR = 2.435e18
P16 = 16 * math.pi ** 2
IN = (172.60, 125.20, 0.1180, 80.3692)          # dessert P7 row A


class Flow:
    def __init__(self, extended, matching, steps=2000, npts=361, mu_top=30 * MBAR, inputs=IN):
        self.ext, self.steps, self.IN = extended, steps, inputs
        self.X0 = matching.start(*inputs)
        self.MUS = np.logspace(math.log10(300), math.log10(mu_top), npts)
        self.x0 = np.repeat(np.atleast_2d(self.X0[0]), len(self.MUS), axis=0)

    def profile(self, mrho, d0, lam_s0=1e-10):
        x = self.ext.run(self.x0, self.IN[0], self.MUS, steps=self.steps, M_J=mrho, dlam=d0)["x"]
        g1, g2, yt, lH = x[:, 0], x[:, 1], x[:, 3], x[:, 4]
        on = self.MUS > mrho; lnmu = np.log(self.MUS)
        gam = (12 * lH + 6 * yt - 4.5 * g2 - 0.9 * g1) / P16
        I = np.concatenate([[0], np.cumsum(0.5 * (gam[1:] + gam[:-1]) * np.diff(lnmu))]); i0 = np.argmax(on); I -= I[i0]
        lHs = math.sqrt(d0 * lam_s0) * np.exp(I)
        dls = 8 * lHs ** 2 / P16
        ls = np.concatenate([[0], np.cumsum(0.5 * (dls[1:] + dls[:-1]) * np.diff(lnmu))]); ls = ls - ls[i0] + lam_s0
        return {"lH": lH, "delta": lHs ** 2 / ls, "ls_rel": ls / lam_s0, "on": on}

    def valley_min(self, mrho, d0):
        p = self.profile(mrho, d0)
        v = np.where(p["on"], p["lH"] - p["delta"], np.nan)
        k = int(np.nanargmin(v))
        return float(v[k]), float(self.MUS[k])

    def higgs_min(self, mrho, d0):
        p = self.profile(mrho, d0)
        return float(np.nanmin(np.where(p["on"], p["lH"], np.nan)))

    def delta_V2(self, mrho):
        return brentq(lambda d: self.valley_min(mrho, d)[0], 0.011, 0.25, xtol=1e-6)

    def f_inflaton(self, mrho, d0):
        """lambda_tilde_sigma / lambda_sigma0 = (1 - delta/lambda_H) * lambda_sigma/lambda_sigma0, as a function of mu."""
        p = self.profile(mrho, d0)
        f = np.where(p["on"], (1 - p["delta"] / p["lH"]) * p["ls_rel"], np.nan)
        MUS = self.MUS
        return lambda mu: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), np.log(MUS), np.nan_to_num(f, nan=1.0))
````

### `nowe-repo/src/valley/inflation.py`

````python
"""Non-minimally coupled quartic inflation (metric formulation), single field: U = lam phi^4 / (4 Omega^4), Omega^2 = 1 + xi phi^2/M^2.
Optional running quartic lam(mu) with mu = phi/Omega (prescription II) or mu = phi (prescription I).
Returns, for each xi: lam fixed by A_s, n_s, r, H at the pivot, field value. Units: reduced Planck mass M = 2.435e18 GeV."""
import math
import numpy as np
from scipy.optimize import brentq

M = 2.435e18
A_S = 2.1e-9            # from memory (Planck), L0
NPHI = 20000


def model(xi, lamfun=None, presc="II", npts=NPHI):
    """lamfun(mu) -> relative quartic factor f(mu) (lam = lam0 * f); None means constant."""
    phi = np.geomspace(1e-3 * M, 200 * M, npts)
    Om2 = 1 + xi * phi ** 2 / M ** 2
    if lamfun is None:
        f = np.ones_like(phi)
    else:
        mu = phi / np.sqrt(Om2) if presc == "II" else phi
        f = lamfun(mu)
    U = f * phi ** 4 / (4 * Om2 ** 2)                      # per unit lam0
    dchi = np.sqrt(Om2 + 6 * xi ** 2 * phi ** 2 / M ** 2) / Om2  # dchi/dphi
    lnU = np.log(np.maximum(U, 1e-300))
    dlnU = np.gradient(lnU, phi)
    eps = 0.5 * M ** 2 * (dlnU / dchi) ** 2
    # eta = M^2 U_chichi / U
    Uc = np.gradient(U, phi) / dchi
    Ucc = np.gradient(Uc, phi) / dchi
    eta = M ** 2 * Ucc / U
    ok = np.isfinite(eps) & (U > 0)
    # end of inflation: largest phi with eps >= 1 below the plateau region, scanning from small phi
    small = ok & (eps < 1)
    iend = int(np.argmax(small))            # first field value (from small phi) where slow roll holds
    # e-folds N(phi) = int_{phi_end}^{phi} U dchi^2 / (M^2 U_phi) dphi = int dchi * dchi /(M^2 dlnU) dphi
    integrand = np.where(ok, dchi ** 2 / (M ** 2 * dlnU), 0.0)
    N = np.concatenate([[0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(phi))])
    N = N - N[iend]
    out = {}
    for Nst in (50, 55, 60):
        k = int(np.argmax(N >= Nst))
        if k == 0:
            out[Nst] = None
            continue
        e, et = eps[k], eta[k]
        lam0 = A_S * 24 * math.pi ** 2 * M ** 4 * e / U[k]
        H = math.sqrt(lam0 * U[k] / 3) / M
        out[Nst] = {"n_s": 1 - 6 * e + 2 * et, "r": 16 * e, "lam0": lam0, "H": H, "phi": phi[k], "mu": phi[k] / math.sqrt(Om2[k])}
    return out
````

### `nowe-repo/studies/S0-reproduce/study.toml`

````toml
id = "S0"
title = "Reproduce the branch results (V1, V2, inflation, fixed point) inside the repository, with gates"
status = "run"
result = "gate 2 failed (leading-order 12/N^2 too crude, 11-13 %); continued in S0b"
depends = []

[plan]
sha256 = "62f06766f1ce0409ffa423213c3699d6eecbf7433179b4c198302564d509f0fc"
frozen = "2026-12-08"
````

### `nowe-repo/studies/S0-reproduce/PLAN.md`

````markdown
# S0 plan: reproduce the branch results inside the repository

Written 2026-12-08, before this run. **Disclosure:** the numbers being reproduced were computed earlier the same day in an exploratory branch (`OBLICZENIA-SMASH-FOUNDATION-2026-12-08.md`); this study re-runs them from the repository's own code (`src/valley`) with gates fixed here. It cannot be blind to those numbers; its job is to show that the code does what the text says and that the results are numerically converged.

## Code

`src/valley/flow.py` (running above m_ρ on top of dessert's integrator, row A of dessert P7), `src/valley/inflation.py` (single-field non-minimally coupled quartic, metric formulation, slow roll). dessert is used from a checkout given on the command line (later: submodule).

## Gates (a run stops at the first failed gate)

1. **φ⁴ limit.** At ξ = 10⁻⁵ with constant quartic: n_s = 1 − 3/(N+1) and r = 16/(N+1) for N = 50, 55, 60, within 1 % (relative, on 1 − n_s and on r).
2. **Plateau limit.** At ξ = 10⁴: r = 12/N² within 10 % and n_s = 1 − 2/N within 0.002, for N = 50, 55, 60.
3. **SMASH r range** (1610.01639, L1: r ≈ 0.0038–0.07): r(ξ = 10, N = 55) within 15 % of 0.0038; and the r of ξ = 6 × 10⁻³, N = 50–60, brackets 0.07.
4. **Tangency jump.** With δ₀ = 0.01048 at m_ρ = 10⁶ GeV (dessert P15), min λ_H above m_ρ is within ±2 × 10⁻⁴ of 0.
5. **Convergence.** δ₀**(10⁶ GeV) changes by less than 0.5 % when the steps are doubled (4000) and the μ grid is doubled (721 points); n_s and r of the inflation model change by less than 10⁻⁴ (absolute) and 1 % (relative) when the φ grid is doubled.

## Outputs (recorded, no pass/fail)

V1 interval where the valley quartic is negative (δ₀ = 0.01048, m_ρ = 10⁶); δ₀** for m_ρ = 10⁵, 10⁶, 10⁷ GeV and the critical scale; inflation with the V2 running for both prescriptions (I: μ = φ, II: μ = φ/Ω), ξ = 0.02 to 10⁴, N = 55; the fixed point m_ρ = √(2 λ_σ(m_ρ)) f_A for f_A = 3 × 10¹⁰, 5.7 × 10¹⁰, 1.2 × 10¹¹ GeV.

## Reading rule

All gates pass: the branch results become the repository's starting numbers. A failed gate: the failing piece is fixed in a new plan before S2 starts.
````

### `nowe-repo/studies/S0-reproduce/run.py`

````python
"""S0: reproduce the branch results with gates (PLAN.md, frozen). Usage: python run.py /path/to/dessert"""
import hashlib, json, math, sys, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
DESSERT = sys.argv[1] if len(sys.argv) > 1 else "../dessert"
sys.path.insert(0, DESSERT + "/src")
from dessert import extended, matching          # noqa: E402
from valley import flow, inflation as inf       # noqa: E402

plan_hash = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
assert plan_hash in (HERE / "study.toml").read_text(), "PLAN.md changed after freezing"
lines, gates, out = [], [], {}
def say(s): print(s, flush=True); lines.append(s)
def gate(name, ok, value):
    gates.append({"name": name, "passed": bool(ok), "value": value}); say(f"  {'PASS' if ok else 'FAIL'}  {name}: {value}")
    return ok
def finish():
    (HERE / "output.txt").write_text("\n".join(lines) + "\n")
    (HERE / "results.json").write_text(json.dumps({"study": "S0", "plan_sha256": plan_hash, "gates": gates,
        "all_gates_passed": all(g["passed"] for g in gates), "numbers": out}, indent=1, default=float))

say("S0 gates")
ok = True
for N in (50, 55, 60):
    q = inf.model(1e-5)[N]
    e1 = abs((1 - q["n_s"]) / (3 / (N + 1)) - 1); e2 = abs(q["r"] / (16 / (N + 1)) - 1)
    ok &= gate(f"1 phi^4 limit N={N}", e1 < 0.01 and e2 < 0.01, f"1-n_s rel {e1:.4f}, r rel {e2:.4f}")
for N in (50, 55, 60):
    q = inf.model(1e4)[N]
    e1 = abs(q["r"] / (12 / N ** 2) - 1); e2 = abs(q["n_s"] - (1 - 2 / N))
    ok &= gate(f"2 plateau limit N={N}", e1 < 0.10 and e2 < 0.002, f"r rel {e1:.4f}, n_s abs {e2:.4f}")
r10 = inf.model(10)[55]["r"]; rs = [inf.model(6e-3)[N]["r"] for N in (50, 55, 60)]
ok &= gate("3 SMASH r range", abs(r10 / 0.0038 - 1) < 0.15 and min(rs) <= 0.07 <= max(rs), f"r(xi=10)={r10:.4f}; r(xi=6e-3)={min(rs):.4f}..{max(rs):.4f}")
F = flow.Flow(extended, matching)
hm = F.higgs_min(1e6, 0.01048)
ok &= gate("4 tangency jump", abs(hm) < 2e-4, f"min lambda_H = {hm:+.2e}")
d1 = F.delta_V2(1e6)
F2 = flow.Flow(extended, matching, steps=4000, npts=721); d2 = F2.delta_V2(1e6)
q1 = inf.model(1.0, F.f_inflaton(1e6, d1), "I")[55]; q2 = inf.model(1.0, F.f_inflaton(1e6, d1), "I", npts=40000)[55]
ok &= gate("5 convergence", abs(d2 / d1 - 1) < 0.005 and abs(q2["n_s"] - q1["n_s"]) < 1e-4 and abs(q2["r"] / q1["r"] - 1) < 0.01,
           f"delta0** {d1:.5f} vs {d2:.5f}; n_s {q1['n_s']:.5f} vs {q2['n_s']:.5f}; r {q1['r']:.5f} vs {q2['r']:.5f}")
if not ok:
    say("a gate failed: stop"); finish(); sys.exit(1)

say("\nOutputs")
p = F.profile(1e6, 0.01048); v = F.MUS[p["on"] & (p["lH"] - p["delta"] < 0)]
say(f"V1: valley quartic negative from {v.min():.2e} to {v.max():.2e} GeV"); out["V1_negative"] = [v.min(), v.max()]
D2 = {}
for m in (1e5, 1e6, 1e7):
    D2[m] = F.delta_V2(m); vm, mu = F.valley_min(m, D2[m])
    say(f"V2: m_rho {m:.0e}: delta0** {D2[m]:.5f}, critical at {mu:.2e} GeV"); out[f"V2_{m:.0e}"] = {"delta0": D2[m], "mu_crit": mu}
LAM = {}
for m, d in D2.items():
    fl = F.f_inflaton(m, d)
    for presc in ("II", "I"):
        for xi in (0.02, 0.05, 0.1, 0.3, 1, 3, 10, 100, 1000, 1e4):
            q = inf.model(xi, fl, presc)[55]
            LAM[(presc, xi, m)] = q["lam0"]
            say(f"  infl m_rho {m:.0e} {presc:2s} xi {xi:7g}: n_s {q['n_s']:.4f} r {q['r']:.4f} lam_sigma0 {q['lam0']:.2e}")
            out[f"infl_{m:.0e}_{presc}_{xi:g}"] = q
say("Fixed point m_rho = sqrt(2 lam_sigma(m_rho)) f_A:")
LM = np.log10(list(D2)); DD = list(D2.values())
for presc in ("II", "I"):
    for xi in (0.05, 0.1, 0.3, 1):
        lam = [LAM[(presc, xi, m)] for m in D2]
        for fA in (3e10, 5.7e10, 1.2e11):
            m = 1e6
            for _ in range(60):
                ls = 10 ** np.interp(min(max(math.log10(m), 5), 7), LM, np.log10(lam)); m = math.sqrt(2 * ls) * fA
            d = float(np.interp(min(max(math.log10(m), 5), 7), LM, DD))
            tag = "" if 1e5 <= m <= 1e7 else " (outside the grid)"
            say(f"  {presc:2s} xi {xi:4g} f_A {fA:.1e}: m_rho {m:.2e}{tag}, delta0** {d:.4f}, lam_sigma0 {ls:.2e}, lam_Hsigma -{math.sqrt(d * ls):.1e}")
            out[f"fp_{presc}_{xi:g}_{fA:.1e}"] = {"m_rho": m, "delta0": d, "lam_sigma0": ls}
finish()
````

### `nowe-repo/studies/S0-reproduce/output.txt`

````text
S0 gates
  PASS  1 phi^4 limit N=50: 1-n_s rel 0.0019, r rel 0.0046
  PASS  1 phi^4 limit N=55: 1-n_s rel 0.0025, r rel 0.0055
  PASS  1 phi^4 limit N=60: 1-n_s rel 0.0025, r rel 0.0058
  FAIL  2 plateau limit N=50: r rel 0.1275, n_s abs 0.0016
  FAIL  2 plateau limit N=55: r rel 0.1187, n_s abs 0.0014
  FAIL  2 plateau limit N=60: r rel 0.1116, n_s abs 0.0012
  PASS  3 SMASH r range: r(xi=10)=0.0035; r(xi=6e-3)=0.0672..0.0915
  PASS  4 tangency jump: min lambda_H = -2.54e-06
  PASS  5 convergence: delta0** 0.07029 vs 0.07029; n_s 0.98131 vs 0.98131; r 0.03935 vs 0.03936
a gate failed: stop
````

### `nowe-repo/studies/S0b-reproduce/study.toml`

````toml
id = "S0b"
title = "Reproduce the branch results, with the exact large-xi gate"
status = "run"
result = "all gates passed; branch numbers reproduced"
depends = ["S0"]

[plan]
sha256 = "1db220c7f3a0e7879bb70466fa3c8f76832365bdbcdc25aa06cb479dd9c578cd"
frozen = "2026-12-08"
````

### `nowe-repo/studies/S0b-reproduce/PLAN.md`

````markdown
# S0b plan: reproduce the branch results, with a correct plateau gate

Written 2026-12-08, after S0 stopped at gate 2 and before this run. S0's gate 2 compared r with the leading-order 12/N²; the code gave r 11–13 % lower, which is the size of the next-order terms (the end of inflation and the logarithm in N). The gate was too crude, not the code. Here gate 2 compares with the exact large-ξ slow-roll solution instead; everything else is S0 unchanged. **Disclosure:** the numbers being reproduced were computed earlier the same day in an exploratory branch (`OBLICZENIA-SMASH-FOUNDATION-2026-12-08.md`); this study re-runs them from the repository's own code (`src/valley`) with gates fixed here. It cannot be blind to those numbers; its job is to show that the code does what the text says and that the results are numerically converged.

## Code

`src/valley/flow.py` (running above m_ρ on top of dessert's integrator, row A of dessert P7), `src/valley/inflation.py` (single-field non-minimally coupled quartic, metric formulation, slow roll). dessert is used from a checkout given on the command line (later: submodule).

## Gates (a run stops at the first failed gate)

1. **φ⁴ limit.** At ξ = 10⁻⁵ with constant quartic: n_s = 1 − 3/(N+1) and r = 16/(N+1) for N = 50, 55, 60, within 1 % (relative, on 1 − n_s and on r).
2. **Plateau limit.** At ξ = 10⁴, against the exact ξ → ∞ slow-roll solution (x = ξφ²/M²): ε = 4/(3x²), η = 4(1 − x)/(3x²), N = (3/4)[x − ln(1 + x)] − (3/4)[x_e − ln(1 + x_e)], x_e = 2/√3 (ε = 1). For N = 50, 55, 60: r within 2 % and n_s within 3 × 10⁻⁴.
3. **SMASH r range** (1610.01639, L1: r ≈ 0.0038–0.07): r(ξ = 10, N = 55) within 15 % of 0.0038; and the r of ξ = 6 × 10⁻³, N = 50–60, brackets 0.07.
4. **Tangency jump.** With δ₀ = 0.01048 at m_ρ = 10⁶ GeV (dessert P15), min λ_H above m_ρ is within ±2 × 10⁻⁴ of 0.
5. **Convergence.** δ₀**(10⁶ GeV) changes by less than 0.5 % when the steps are doubled (4000) and the μ grid is doubled (721 points); n_s and r of the inflation model change by less than 10⁻⁴ (absolute) and 1 % (relative) when the φ grid is doubled.

## Outputs (recorded, no pass/fail)

V1 interval where the valley quartic is negative (δ₀ = 0.01048, m_ρ = 10⁶); δ₀** for m_ρ = 10⁵, 10⁶, 10⁷ GeV and the critical scale; inflation with the V2 running for both prescriptions (I: μ = φ, II: μ = φ/Ω), ξ = 0.02 to 10⁴, N = 55; the fixed point m_ρ = √(2 λ_σ(m_ρ)) f_A for f_A = 3 × 10¹⁰, 5.7 × 10¹⁰, 1.2 × 10¹¹ GeV.

## Reading rule

All gates pass: the branch results become the repository's starting numbers. A failed gate: the failing piece is fixed in a new plan before S2 starts.
````

### `nowe-repo/studies/S0b-reproduce/run.py`

````python
"""S0: reproduce the branch results with gates (PLAN.md, frozen). Usage: python run.py /path/to/dessert"""
import hashlib, json, math, sys, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
DESSERT = sys.argv[1] if len(sys.argv) > 1 else "../dessert"
sys.path.insert(0, DESSERT + "/src")
from dessert import extended, matching          # noqa: E402
from valley import flow, inflation as inf       # noqa: E402

plan_hash = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
assert plan_hash in (HERE / "study.toml").read_text(), "PLAN.md changed after freezing"
lines, gates, out = [], [], {}
def say(s): print(s, flush=True); lines.append(s)
def gate(name, ok, value):
    gates.append({"name": name, "passed": bool(ok), "value": value}); say(f"  {'PASS' if ok else 'FAIL'}  {name}: {value}")
    return ok
def finish():
    (HERE / "output.txt").write_text("\n".join(lines) + "\n")
    (HERE / "results.json").write_text(json.dumps({"study": "S0b", "plan_sha256": plan_hash, "gates": gates,
        "all_gates_passed": all(g["passed"] for g in gates), "numbers": out}, indent=1, default=float))

say("S0b gates")
ok = True
for N in (50, 55, 60):
    q = inf.model(1e-5)[N]
    e1 = abs((1 - q["n_s"]) / (3 / (N + 1)) - 1); e2 = abs(q["r"] / (16 / (N + 1)) - 1)
    ok &= gate(f"1 phi^4 limit N={N}", e1 < 0.01 and e2 < 0.01, f"1-n_s rel {e1:.4f}, r rel {e2:.4f}")
from scipy.optimize import brentq as _bq
xe = 2 / math.sqrt(3); Nf = lambda x: 0.75 * (x - math.log1p(x)) - 0.75 * (xe - math.log1p(xe))
for N in (50, 55, 60):
    q = inf.model(1e4)[N]
    x = _bq(lambda x: Nf(x) - N, xe, 1e4)
    ra = 64 / (3 * x * x); na = 1 - 8 / x ** 2 + 8 * (1 - x) / (3 * x * x)
    e1 = abs(q["r"] / ra - 1); e2 = abs(q["n_s"] - na)
    ok &= gate(f"2 plateau limit (exact) N={N}", e1 < 0.02 and e2 < 3e-4, f"r {q['r']:.5f} vs {ra:.5f} (rel {e1:.4f}); n_s {q['n_s']:.5f} vs {na:.5f}")
r10 = inf.model(10)[55]["r"]; rs = [inf.model(6e-3)[N]["r"] for N in (50, 55, 60)]
ok &= gate("3 SMASH r range", abs(r10 / 0.0038 - 1) < 0.15 and min(rs) <= 0.07 <= max(rs), f"r(xi=10)={r10:.4f}; r(xi=6e-3)={min(rs):.4f}..{max(rs):.4f}")
F = flow.Flow(extended, matching)
hm = F.higgs_min(1e6, 0.01048)
ok &= gate("4 tangency jump", abs(hm) < 2e-4, f"min lambda_H = {hm:+.2e}")
d1 = F.delta_V2(1e6)
F2 = flow.Flow(extended, matching, steps=4000, npts=721); d2 = F2.delta_V2(1e6)
q1 = inf.model(1.0, F.f_inflaton(1e6, d1), "I")[55]; q2 = inf.model(1.0, F.f_inflaton(1e6, d1), "I", npts=40000)[55]
ok &= gate("5 convergence", abs(d2 / d1 - 1) < 0.005 and abs(q2["n_s"] - q1["n_s"]) < 1e-4 and abs(q2["r"] / q1["r"] - 1) < 0.01,
           f"delta0** {d1:.5f} vs {d2:.5f}; n_s {q1['n_s']:.5f} vs {q2['n_s']:.5f}; r {q1['r']:.5f} vs {q2['r']:.5f}")
if not ok:
    say("a gate failed: stop"); finish(); sys.exit(1)

say("\nOutputs")
p = F.profile(1e6, 0.01048); v = F.MUS[p["on"] & (p["lH"] - p["delta"] < 0)]
say(f"V1: valley quartic negative from {v.min():.2e} to {v.max():.2e} GeV"); out["V1_negative"] = [v.min(), v.max()]
D2 = {}
for m in (1e5, 1e6, 1e7):
    D2[m] = F.delta_V2(m); vm, mu = F.valley_min(m, D2[m])
    say(f"V2: m_rho {m:.0e}: delta0** {D2[m]:.5f}, critical at {mu:.2e} GeV"); out[f"V2_{m:.0e}"] = {"delta0": D2[m], "mu_crit": mu}
LAM = {}
for m, d in D2.items():
    fl = F.f_inflaton(m, d)
    for presc in ("II", "I"):
        for xi in (0.02, 0.05, 0.1, 0.3, 1, 3, 10, 100, 1000, 1e4):
            q = inf.model(xi, fl, presc)[55]
            LAM[(presc, xi, m)] = q["lam0"]
            say(f"  infl m_rho {m:.0e} {presc:2s} xi {xi:7g}: n_s {q['n_s']:.4f} r {q['r']:.4f} lam_sigma0 {q['lam0']:.2e}")
            out[f"infl_{m:.0e}_{presc}_{xi:g}"] = q
say("Fixed point m_rho = sqrt(2 lam_sigma(m_rho)) f_A:")
LM = np.log10(list(D2)); DD = list(D2.values())
for presc in ("II", "I"):
    for xi in (0.05, 0.1, 0.3, 1):
        lam = [LAM[(presc, xi, m)] for m in D2]
        for fA in (3e10, 5.7e10, 1.2e11):
            m = 1e6
            for _ in range(60):
                ls = 10 ** np.interp(min(max(math.log10(m), 5), 7), LM, np.log10(lam)); m = math.sqrt(2 * ls) * fA
            d = float(np.interp(min(max(math.log10(m), 5), 7), LM, DD))
            tag = "" if 1e5 <= m <= 1e7 else " (outside the grid)"
            say(f"  {presc:2s} xi {xi:4g} f_A {fA:.1e}: m_rho {m:.2e}{tag}, delta0** {d:.4f}, lam_sigma0 {ls:.2e}, lam_Hsigma -{math.sqrt(d * ls):.1e}")
            out[f"fp_{presc}_{xi:g}_{fA:.1e}"] = {"m_rho": m, "delta0": d, "lam_sigma0": ls}
finish()
````

### `nowe-repo/studies/S0b-reproduce/output.txt`

````text
S0b gates
  PASS  1 phi^4 limit N=50: 1-n_s rel 0.0019, r rel 0.0046
  PASS  1 phi^4 limit N=55: 1-n_s rel 0.0025, r rel 0.0055
  PASS  1 phi^4 limit N=60: 1-n_s rel 0.0025, r rel 0.0058
  PASS  2 plateau limit (exact) N=50: r 0.00419 vs 0.00419 (rel 0.0010); n_s 0.96159 vs 0.96157
  PASS  2 plateau limit (exact) N=55: r 0.00350 vs 0.00350 (rel 0.0007); n_s 0.96499 vs 0.96498
  PASS  2 plateau limit (exact) N=60: r 0.00296 vs 0.00296 (rel 0.0009); n_s 0.96784 vs 0.96783
  PASS  3 SMASH r range: r(xi=10)=0.0035; r(xi=6e-3)=0.0672..0.0915
  PASS  4 tangency jump: min lambda_H = -2.54e-06
  PASS  5 convergence: delta0** 0.07029 vs 0.07029; n_s 0.98131 vs 0.98131; r 0.03935 vs 0.03936

Outputs
V1: valley quartic negative from 5.44e+10 to 7.31e+19 GeV
V2: m_rho 1e+05: delta0** 0.05904, critical at 8.01e+15 GeV
V2: m_rho 1e+06: delta0** 0.07029, critical at 2.11e+15 GeV
V2: m_rho 1e+07: delta0** 0.08146, critical at 6.20e+14 GeV
  infl m_rho 1e+05 II xi    0.02: n_s 0.9627 r 0.0306 lam_sigma0 8.06e-11
  infl m_rho 1e+05 II xi    0.05: n_s 0.9639 r 0.0149 lam_sigma0 2.43e-10
  infl m_rho 1e+05 II xi     0.1: n_s 0.9644 r 0.0093 lam_sigma0 6.38e-10
  infl m_rho 1e+05 II xi     0.3: n_s 0.9647 r 0.0054 lam_sigma0 3.83e-09
  infl m_rho 1e+05 II xi       1: n_s 0.9649 r 0.0041 lam_sigma0 3.83e-08
  infl m_rho 1e+05 II xi       3: n_s 0.9649 r 0.0037 lam_sigma0 3.77e-07
  infl m_rho 1e+05 II xi      10: n_s 0.9648 r 0.0036 lam_sigma0 5.13e-06
  infl m_rho 1e+05 II xi     100: n_s 0.9647 r 0.0036 lam_sigma0 8.93e-04
  infl m_rho 1e+05 II xi    1000: n_s 0.9646 r 0.0036 lam_sigma0 2.00e-01
  infl m_rho 1e+05 II xi   10000: n_s 0.9646 r 0.0036 lam_sigma0 8.27e+01
  infl m_rho 1e+05 I  xi    0.02: n_s 0.9663 r 0.0463 lam_sigma0 8.84e-11
  infl m_rho 1e+05 I  xi    0.05: n_s 0.9722 r 0.0345 lam_sigma0 3.63e-10
  infl m_rho 1e+05 I  xi     0.1: n_s 0.9763 r 0.0338 lam_sigma0 1.35e-09
  infl m_rho 1e+05 I  xi     0.3: n_s 0.9798 r 0.0396 lam_sigma0 1.37e-08
  infl m_rho 1e+05 I  xi       1: n_s 0.9788 r 0.0496 lam_sigma0 1.93e-07
  infl m_rho 1e+05 I  xi       3: n_s 0.9772 r 0.0564 lam_sigma0 2.08e-06
  infl m_rho 1e+05 I  xi      10: n_s 0.9747 r 0.0645 lam_sigma0 2.87e-05
  infl m_rho 1e+05 I  xi     100: n_s 0.9693 r 0.0806 lam_sigma0 4.31e-03
  infl m_rho 1e+05 I  xi    1000: n_s 0.9626 r 0.0992 lam_sigma0 6.33e-01
  infl m_rho 1e+05 I  xi   10000: n_s 0.9561 r 0.1169 lam_sigma0 8.67e+01
  infl m_rho 1e+06 II xi    0.02: n_s 0.9627 r 0.0306 lam_sigma0 6.16e-11
  infl m_rho 1e+06 II xi    0.05: n_s 0.9639 r 0.0149 lam_sigma0 1.82e-10
  infl m_rho 1e+06 II xi     0.1: n_s 0.9644 r 0.0093 lam_sigma0 4.70e-10
  infl m_rho 1e+06 II xi     0.3: n_s 0.9647 r 0.0054 lam_sigma0 2.75e-09
  infl m_rho 1e+06 II xi       1: n_s 0.9649 r 0.0041 lam_sigma0 2.64e-08
  infl m_rho 1e+06 II xi       3: n_s 0.9649 r 0.0037 lam_sigma0 2.50e-07
  infl m_rho 1e+06 II xi      10: n_s 0.9649 r 0.0036 lam_sigma0 3.21e-06
  infl m_rho 1e+06 II xi     100: n_s 0.9649 r 0.0035 lam_sigma0 4.77e-04
  infl m_rho 1e+06 II xi    1000: n_s 0.9649 r 0.0035 lam_sigma0 8.13e-02
  infl m_rho 1e+06 II xi   10000: n_s 0.9649 r 0.0035 lam_sigma0 1.73e+01
  infl m_rho 1e+06 I  xi    0.02: n_s 0.9661 r 0.0438 lam_sigma0 6.74e-11
  infl m_rho 1e+06 I  xi    0.05: n_s 0.9718 r 0.0308 lam_sigma0 2.62e-10
  infl m_rho 1e+06 I  xi     0.1: n_s 0.9762 r 0.0288 lam_sigma0 9.36e-10
  infl m_rho 1e+06 I  xi     0.3: n_s 0.9806 r 0.0324 lam_sigma0 9.21e-09
  infl m_rho 1e+06 I  xi       1: n_s 0.9813 r 0.0394 lam_sigma0 1.27e-07
  infl m_rho 1e+06 I  xi       3: n_s 0.9805 r 0.0448 lam_sigma0 1.37e-06
  infl m_rho 1e+06 I  xi      10: n_s 0.9792 r 0.0503 lam_sigma0 1.86e-05
  infl m_rho 1e+06 I  xi     100: n_s 0.9757 r 0.0619 lam_sigma0 2.73e-03
  infl m_rho 1e+06 I  xi    1000: n_s 0.9706 r 0.0769 lam_sigma0 4.08e-01
  infl m_rho 1e+06 I  xi   10000: n_s 0.9641 r 0.0952 lam_sigma0 6.04e+01
  infl m_rho 1e+07 II xi    0.02: n_s 0.9627 r 0.0306 lam_sigma0 4.87e-11
  infl m_rho 1e+07 II xi    0.05: n_s 0.9639 r 0.0149 lam_sigma0 1.42e-10
  infl m_rho 1e+07 II xi     0.1: n_s 0.9644 r 0.0093 lam_sigma0 3.63e-10
  infl m_rho 1e+07 II xi     0.3: n_s 0.9647 r 0.0054 lam_sigma0 2.08e-09
  infl m_rho 1e+07 II xi       1: n_s 0.9649 r 0.0041 lam_sigma0 1.96e-08
  infl m_rho 1e+07 II xi       3: n_s 0.9649 r 0.0037 lam_sigma0 1.80e-07
  infl m_rho 1e+07 II xi      10: n_s 0.9649 r 0.0036 lam_sigma0 2.24e-06
  infl m_rho 1e+07 II xi     100: n_s 0.9649 r 0.0035 lam_sigma0 3.05e-04
  infl m_rho 1e+07 II xi    1000: n_s 0.9649 r 0.0035 lam_sigma0 4.57e-02
  infl m_rho 1e+07 II xi   10000: n_s 0.9649 r 0.0035 lam_sigma0 7.67e+00
  infl m_rho 1e+07 I  xi    0.02: n_s 0.9658 r 0.0420 lam_sigma0 5.31e-11
  infl m_rho 1e+07 I  xi    0.05: n_s 0.9713 r 0.0285 lam_sigma0 1.99e-10
  infl m_rho 1e+07 I  xi     0.1: n_s 0.9757 r 0.0254 lam_sigma0 6.83e-10
  infl m_rho 1e+07 I  xi     0.3: n_s 0.9808 r 0.0274 lam_sigma0 6.47e-09
  infl m_rho 1e+07 I  xi       1: n_s 0.9825 r 0.0326 lam_sigma0 8.77e-08
  infl m_rho 1e+07 I  xi       3: n_s 0.9825 r 0.0363 lam_sigma0 9.29e-07
  infl m_rho 1e+07 I  xi      10: n_s 0.9817 r 0.0406 lam_sigma0 1.25e-05
  infl m_rho 1e+07 I  xi     100: n_s 0.9793 r 0.0497 lam_sigma0 1.80e-03
  infl m_rho 1e+07 I  xi    1000: n_s 0.9759 r 0.0612 lam_sigma0 2.66e-01
  infl m_rho 1e+07 I  xi   10000: n_s 0.9714 r 0.0747 lam_sigma0 3.90e+01
Fixed point m_rho = sqrt(2 lam_sigma(m_rho)) f_A:
  II xi 0.05 f_A 3.0e+10: m_rho 5.92e+05, delta0** 0.0677, lam_sigma0 1.95e-10, lam_Hsigma -3.6e-06
  II xi 0.05 f_A 5.7e+10: m_rho 1.08e+06, delta0** 0.0707, lam_sigma0 1.81e-10, lam_Hsigma -3.6e-06
  II xi 0.05 f_A 1.2e+11: m_rho 2.20e+06, delta0** 0.0741, lam_sigma0 1.68e-10, lam_Hsigma -3.5e-06
  II xi  0.1 f_A 3.0e+10: m_rho 9.25e+05, delta0** 0.0699, lam_sigma0 4.75e-10, lam_Hsigma -5.8e-06
  II xi  0.1 f_A 5.7e+10: m_rho 1.70e+06, delta0** 0.0729, lam_sigma0 4.43e-10, lam_Hsigma -5.7e-06
  II xi  0.1 f_A 1.2e+11: m_rho 3.43e+06, delta0** 0.0763, lam_sigma0 4.09e-10, lam_Hsigma -5.6e-06
  II xi  0.3 f_A 3.0e+10: m_rho 2.13e+06, delta0** 0.0739, lam_sigma0 2.51e-09, lam_Hsigma -1.4e-05
  II xi  0.3 f_A 5.7e+10: m_rho 3.89e+06, delta0** 0.0769, lam_sigma0 2.33e-09, lam_Hsigma -1.3e-05
  II xi  0.3 f_A 1.2e+11: m_rho 7.86e+06, delta0** 0.0803, lam_sigma0 2.14e-09, lam_Hsigma -1.3e-05
  II xi    1 f_A 3.0e+10: m_rho 6.13e+06, delta0** 0.0791, lam_sigma0 2.08e-08, lam_Hsigma -4.1e-05
  II xi    1 f_A 5.7e+10: m_rho 1.13e+07 (outside the grid), delta0** 0.0815, lam_sigma0 1.96e-08, lam_Hsigma -4.0e-05
  II xi    1 f_A 1.2e+11: m_rho 2.37e+07 (outside the grid), delta0** 0.0815, lam_sigma0 1.96e-08, lam_Hsigma -4.0e-05
  I  xi 0.05 f_A 3.0e+10: m_rho 7.04e+05, delta0** 0.0686, lam_sigma0 2.75e-10, lam_Hsigma -4.3e-06
  I  xi 0.05 f_A 5.7e+10: m_rho 1.29e+06, delta0** 0.0715, lam_sigma0 2.54e-10, lam_Hsigma -4.3e-06
  I  xi 0.05 f_A 1.2e+11: m_rho 2.60e+06, delta0** 0.0749, lam_sigma0 2.34e-10, lam_Hsigma -4.2e-06
  I  xi  0.1 f_A 3.0e+10: m_rho 1.28e+06, delta0** 0.0715, lam_sigma0 9.05e-10, lam_Hsigma -8.0e-06
  I  xi  0.1 f_A 5.7e+10: m_rho 2.33e+06, delta0** 0.0744, lam_sigma0 8.34e-10, lam_Hsigma -7.9e-06
  I  xi  0.1 f_A 1.2e+11: m_rho 4.67e+06, delta0** 0.0778, lam_sigma0 7.58e-10, lam_Hsigma -7.7e-06
  I  xi  0.3 f_A 3.0e+10: m_rho 3.68e+06, delta0** 0.0766, lam_sigma0 7.54e-09, lam_Hsigma -2.4e-05
  I  xi  0.3 f_A 5.7e+10: m_rho 6.69e+06, delta0** 0.0795, lam_sigma0 6.89e-09, lam_Hsigma -2.3e-05
  I  xi  0.3 f_A 1.2e+11: m_rho 1.37e+07 (outside the grid), delta0** 0.0815, lam_sigma0 6.47e-09, lam_Hsigma -2.3e-05
  I  xi    1 f_A 3.0e+10: m_rho 1.26e+07 (outside the grid), delta0** 0.0815, lam_sigma0 8.77e-08, lam_Hsigma -8.5e-05
  I  xi    1 f_A 5.7e+10: m_rho 2.39e+07 (outside the grid), delta0** 0.0815, lam_sigma0 8.77e-08, lam_Hsigma -8.5e-05
  I  xi    1 f_A 1.2e+11: m_rho 5.03e+07 (outside the grid), delta0** 0.0815, lam_sigma0 8.77e-08, lam_Hsigma -8.5e-05
````

### `nowe-repo/studies/S0b-reproduce/REPORT.md`

````markdown
# S0 / S0b report: the branch results reproduced inside the repository

## Course of the study

- **S0** (plan cee6d59, script 15c8136) stopped at gate 2. The large-ξ r came out 11–13 % below 12/N². That is the size of the next-order terms (end of inflation, the logarithm in N). The gate was too crude, the code was not wrong.
- **S0b** (plan 7336b38, script 65eaa13) replaced gate 2 with the exact ξ → ∞ slow-roll solution and left everything else unchanged. **All gates pass.**

| gate | result |
|---|---|
| 1 φ⁴ limit (ξ = 10⁻⁵) | 1 − n_s and r within 0.2–0.6 % of 3/(N+1), 16/(N+1) |
| 2 plateau, exact | r within 0.1 %, n_s within 2 × 10⁻⁵ |
| 3 SMASH r range | r(ξ = 10) = 0.0035 (SMASH: 0.0038, −8 %); r(ξ = 6 × 10⁻³) = 0.067–0.092 contains 0.07 |
| 4 tangency jump | min λ_H = −2.5 × 10⁻⁶ |
| 5 convergence | δ₀** unchanged at 4 digits when steps and grid are doubled; n_s, r unchanged when the φ grid is doubled |

## Numbers now standing in the repository (output.txt)

- **V1** (min λ_H = 0): valley quartic negative from 5.44 × 10¹⁰ to 7.31 × 10¹⁹ GeV, so HHSI is unstable. HSI is excluded by SMASH's own ΔN_eff argument (1610.05040, L2). V1 kills SMASH.
- **V2** (min of the valley quartic = 0): δ₀** = 0.0590, 0.0703, 0.0815 for m_ρ = 10⁵, 10⁶, 10⁷ GeV; critical scale 8.0 × 10¹⁵, 2.1 × 10¹⁵, 6.2 × 10¹⁴ GeV.
- **Inflation with the V2 running (N* = 55):**
  - prescription II: n_s = 0.963–0.965 for every ξ;
  - prescription I: n_s = 0.971–0.976 with r = 0.025–0.035 for ξ = 0.05–0.1, and n_s up to 0.98 at larger ξ with r above the present bound.
- **Fixed point:** m_ρ = 0.6–5 × 10⁶ GeV and λ_Hσ = −(0.35–2.4) × 10⁻⁵ for ξ = 0.05–0.3; at ξ = 1 the fixed point leaves the m_ρ grid (above 10⁷ GeV).

## Not settled here (next studies)

Which prescription is right (S2); one-loop matching (S3); reheating for these λ_Hσ (S4); the m_ρ grid above 10⁷ GeV.

A glitch in the exploratory branch (n_s = 1.12 at m_ρ = 10⁶, prescription I, ξ = 10⁴) does not reproduce here (0.964). It was a numerical artefact of the branch run and is not used anywhere.
````

### `nowe-repo/studies/S1-batch-0912/study.toml`

````toml
id = "S1-batch-0912"
title = "Test tree nodes 0.3, B1, A1, A4, B3, C1"
status = "run"

[plan]
sha256 = "559cff7f368a92f3bc3c4ef9bbf10ce9d5900d51acb613b3c42c4b64437f4f0d"
frozen = "2026-12-09"
````

### `nowe-repo/studies/S1-batch-0912/PLAN.md`

````markdown
# S1 batch (2026-12-09): nodes 0.3, B1, A1, A4, B3, C1 of the test tree

Written before the computations below. The literature nodes (0.3, B1) were read first, the same night; their findings are recorded in REPORT.md with levels. Nodes A2 (one-loop threshold), A3 (two-loop portal) and B2 (two-field effective potential) are **not** in this batch: they need their own plans and sources at L3.

## A1: check of record C-0013

Tree-level mass matrix in the (h, ρ) basis, SMASH normalisation: M² = [[2λ_H v², 2λ_Hσ v f_A], [2λ_Hσ v f_A, 2λ_σ f_A²]], with λ_σ = m_ρ²/(2 f_A²), λ_Hσ = −√(δ λ_σ), λ_H = m_h²/(2v²) + δ. Numerical diagonalisation versus |θ| = √(2δ) v/m_ρ for m_ρ ∈ {10⁵, 10⁶, 10⁷} GeV, f_A ∈ {3 × 10¹⁰, 1.2 × 10¹¹} GeV, δ from S0b.
**Gate:** agreement within 1 %, and the light eigenvalue reproduces m_h within 0.1 %.

## A4: robustness of C-0014

Repeat V2 (δ₀**, critical scale μ*) at m_ρ = 10⁶ GeV for M_t = 172.10, 172.60, 173.10 GeV; α_s = 0.1170, 0.1180, 0.1190; m_h = 125.00, 125.20, 125.40 GeV (one at a time, others at dessert row A).
**Outputs:** ∂δ₀**/∂M_t, ∂δ₀**/∂α_s, ∂δ₀**/∂m_h, and the same for log₁₀ μ*. **Reading:** μ* stable if every shift stays within ±0.3 dex over these ranges; the working term 0.03·ΔM_t in the owner's δ formula is checked against ∂δ₀**/∂M_t.

## B3: second meter, gauge couplings (one loop)

One-loop running of α₁⁻¹ (SU(5) normalisation), α₂⁻¹, α₃⁻¹ from the dessert matching point at M_t to M_Pl. Measure of non-unification: Δ = α₃⁻¹ − α₁₂⁻¹ at the scale M₁₂ where α₁ = α₂ (our own definition; not the Δ₁₂₃ of the inverse ceremony, whose definition is not in this repository).
**Gate:** SM one-loop M₁₂ between 10¹² and 10¹⁴ GeV and Δ between −10 and −3 (textbook range, from memory).
Then add one Dirac KSVZ quark (3, 1, Y) with Y ∈ {0, −1/3, 2/3} at M_Q ∈ {10⁴, 10⁶, 10⁸, 10¹⁰, 10¹¹} GeV: Δb₃ = 2/3, Δb₁ = (12/5) Y².
**Reading:** if no (Y, M_Q) brings |Δ| below 0.5, SMASH alone does not unify the gauge couplings (tree node B3 → D2).

## C1: predictions map

From S0b outputs only (no new running): for each (prescription, ξ_σ, f_A) fixed point, report n_s, r, m_ρ, δ₀**, λ_Hσ, θ (C-0013), μ* (C-0014), m_A = 5.69 μeV × 10¹² GeV/f_A (from memory, L0).
````

### `nowe-repo/studies/S1-batch-0912/run.py`

````python
"""S1 batch: nodes A1, A4, B3, C1 (PLAN.md, frozen). Usage: python run.py /path/to/dessert"""
import hashlib, json, math, sys, warnings
from pathlib import Path
import numpy as np
warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, (sys.argv[1] if len(sys.argv) > 1 else "../dessert") + "/src")
from dessert import extended, matching          # noqa: E402
from valley import flow                         # noqa: E402

plan_hash = hashlib.sha256((HERE / "PLAN.md").read_bytes()).hexdigest()
assert plan_hash in (HERE / "study.toml").read_text(), "PLAN.md changed after freezing"
lines, gates, out = [], [], {}
def say(s=""): print(s, flush=True); lines.append(s)
def gate(name, ok, val): gates.append({"name": name, "passed": bool(ok), "value": val}); say(f"  {'PASS' if ok else 'FAIL'}  {name}: {val}")
V, MH = 246.22, 125.20
S0B = json.loads((HERE.parent / "S0b-reproduce" / "results.json").read_text())["numbers"]
D2 = {1e5: S0B["V2_1e+05"]["delta0"], 1e6: S0B["V2_1e+06"]["delta0"], 1e7: S0B["V2_1e+07"]["delta0"]}

# ---------------- A1
say("A1: C-0013 against numerical diagonalisation")
okA1 = True
for m in (1e5, 1e6, 1e7):
    for fA in (3e10, 1.2e11):
        d = D2[m]; ls = m * m / (2 * fA * fA); lhs = -math.sqrt(d * ls); lh = MH ** 2 / (2 * V ** 2) + d
        M = np.array([[2 * lh * V * V, 2 * lhs * V * fA], [2 * lhs * V * fA, 2 * ls * fA * fA]], dtype=np.longdouble)
        a, b, c = M[0, 0], M[0, 1], M[1, 1]
        th = 0.5 * math.atan2(float(2 * b), float(c - a))            # angle of the heavy state into h
        disc = np.sqrt(((a - c) / 2) ** 2 + b * b)
        light = float((a + c) / 2 - disc)
        pred = math.sqrt(2 * d) * V / m
        e1 = abs(abs(th) / pred - 1); e2 = abs(math.sqrt(light) / MH - 1)
        okA1 &= e1 < 0.01 and e2 < 0.001
        say(f"   m_rho {m:.0e} f_A {fA:.1e}: |theta| num {abs(th):.4e}, C-0013 {pred:.4e} (rel {e1:.2e}); m_light {math.sqrt(light):.3f} GeV")
        out[f"A1_{m:.0e}_{fA:.1e}"] = {"theta_num": abs(th), "theta_formula": pred, "m_light": math.sqrt(light)}
gate("A1 C-0013 within 1 %, m_h within 0.1 %", okA1, "all points" if okA1 else "see above")
say("   note: the light state is m_h only because lambda_H = m_h^2/(2v^2) + delta was set so; the check is on theta")

# ---------------- A4
say("\nA4: robustness of V2 at m_rho = 1e6 GeV")
base = (172.60, 125.20, 0.1180, 80.3692)
def v2(inp):
    F = flow.Flow(extended, matching, inputs=inp); d = F.delta_V2(1e6); return d, F.valley_min(1e6, d)[1]
d0, mu0 = v2(base); say(f"   row A: delta0** {d0:.5f}, mu* {mu0:.2e}")
A4 = {}
for name, idx, vals in (("M_t", 0, (172.10, 173.10)), ("m_h", 1, (125.00, 125.40)), ("alpha_s", 2, (0.1170, 0.1190))):
    res = []
    for v in vals:
        inp = list(base); inp[idx] = v; d, mu = v2(tuple(inp)); res.append((v, d, mu))
        say(f"   {name} = {v}: delta0** {d:.5f} ({d - d0:+.5f}), log10 mu* {math.log10(mu):.2f} ({math.log10(mu / mu0):+.2f})")
    (va, da, ma), (vb, db, mb) = res
    A4[name] = {"d_delta": (db - da) / (vb - va), "d_logmu": math.log10(mb / ma) / (vb - va), "max_dlogmu": max(abs(math.log10(ma / mu0)), abs(math.log10(mb / mu0)))}
    say(f"   -> d delta0**/d {name} = {A4[name]['d_delta']:+.4f} per unit; d log10 mu*/d {name} = {A4[name]['d_logmu']:+.3f} per unit")
stable = all(v["max_dlogmu"] <= 0.3 for v in A4.values())
say(f"   mu* stable within +-0.3 dex over the ranges: {stable}")
say(f"   owner's working term 0.03 per GeV vs computed {A4['M_t']['d_delta']:+.4f} per GeV")
out["A4"] = A4; out["A4_base"] = {"delta0": d0, "mu_star": mu0, "stable": stable}

# ---------------- B3
say("\nB3: gauge couplings, one loop")
X0 = matching.start(*base)[0]; MT = base[0]; MPL = 1.221e19
a0 = np.array([4 * math.pi / X0[0], 4 * math.pi / X0[1], 4 * math.pi / X0[2]])
bSM = np.array([41 / 10, -19 / 6, -7.0])
def ainv(mu, extra=None):
    t = math.log(mu / MT); a = a0 - bSM / (2 * math.pi) * t
    if extra and mu > extra[0]:
        a = a - extra[1] / (2 * math.pi) * math.log(mu / extra[0])
    return a
def delta(extra=None):
    from scipy.optimize import brentq
    f = lambda lm: ainv(10 ** lm, extra)[0] - ainv(10 ** lm, extra)[1]
    lm = brentq(f, 3, 19.5); a = ainv(10 ** lm, extra)
    return 10 ** lm, a[2] - a[0]
M12, Dsm = delta()
say(f"   alpha_i^-1 at M_t: {a0[0]:.2f}, {a0[1]:.2f}, {a0[2]:.2f}")
gate("B3 SM one-loop", 1e12 <= M12 <= 1e14 and -10 <= Dsm <= -3, f"M12 {M12:.2e} GeV, Delta {Dsm:+.2f}")
B3 = {"SM": {"M12": M12, "Delta": Dsm}}
best = None
for Y in (0.0, -1 / 3, 2 / 3):
    db = np.array([12 / 5 * Y * Y, 0.0, 2 / 3])
    for MQ in (1e4, 1e6, 1e8, 1e10, 1e11):
        m12, dd = delta((MQ, db)); B3[f"Y{Y:+.2f}_M{MQ:.0e}"] = {"M12": m12, "Delta": dd}
        say(f"   KSVZ Y={Y:+.2f} M_Q={MQ:.0e}: M12 {m12:.2e}, Delta {dd:+.2f}")
        if best is None or abs(dd) < abs(best[2]): best = (Y, MQ, dd)
say(f"   smallest |Delta| with one KSVZ quark: Y={best[0]:+.2f}, M_Q={best[1]:.0e}: {best[2]:+.2f} (SM {Dsm:+.2f})")
say(f"   unifies (|Delta| < 0.5): {abs(best[2]) < 0.5}")
out["B3"] = B3

# ---------------- C1
say("\nC1: predictions map (from S0b; n_s, r interpolated in log m_rho between the 1e5, 1e6, 1e7 runs)")
LM = [5, 6, 7]
rows = []
for key, fp in S0B.items():
    if not key.startswith("fp_"): continue
    _, presc, xi, fA = key.split("_"); xi = float(xi); fA = float(fA)
    m = fp["m_rho"]; d = fp["delta0"]; x = min(max(math.log10(m), 5), 7)
    ns = np.interp(x, LM, [S0B[f"infl_{mm:.0e}_{presc}_{xi:g}"]["n_s"] for mm in (1e5, 1e6, 1e7)])
    r = np.interp(x, LM, [S0B[f"infl_{mm:.0e}_{presc}_{xi:g}"]["r"] for mm in (1e5, 1e6, 1e7)])
    th = math.sqrt(2 * d) * V / m; lhs = -math.sqrt(d / 2) * m / fA
    logmu = 15.38 - 0.54 * math.log10(m / 1e6); mA = 5.69 * 1e12 / fA
    tag = "" if 1e5 <= m <= 1e7 else " *"
    say(f"   {presc:2s} xi {xi:4g} f_A {fA:.1e} (m_A {mA:5.0f} ueV): n_s {ns:.4f} r {r:.4f} m_rho {m:.2e}{tag} delta {d:.4f} lam_Hs {lhs:.1e} theta {th:.1e} log mu* {logmu:.2f}")
    rows.append({"presc": presc, "xi": xi, "f_A": fA, "m_A_ueV": mA, "n_s": ns, "r": r, "m_rho": m, "delta0": d, "lam_Hsigma": lhs, "theta": th, "log10_mu_star": logmu})
out["C1"] = rows
say("   * outside the m_rho grid of S0b (extrapolated)")
(HERE / "output.txt").write_text("\n".join(lines) + "\n")
(HERE / "results.json").write_text(json.dumps({"study": "S1-batch-0912", "plan_sha256": plan_hash, "gates": gates, "numbers": out}, indent=1, default=float))
````

### `nowe-repo/studies/S1-batch-0912/output.txt`

````text
A1: C-0013 against numerical diagonalisation
   m_rho 1e+05 f_A 3.0e+10: |theta| num 8.4612e-04, C-0013 8.4612e-04 (rel 1.33e-06); m_light 125.200 GeV
   m_rho 1e+05 f_A 1.2e+11: |theta| num 8.4612e-04, C-0013 8.4612e-04 (rel 1.33e-06); m_light 125.200 GeV
   m_rho 1e+06 f_A 3.0e+10: |theta| num 9.2316e-05, C-0013 9.2316e-05 (rel 1.28e-08); m_light 125.200 GeV
   m_rho 1e+06 f_A 1.2e+11: |theta| num 9.2316e-05, C-0013 9.2316e-05 (rel 1.28e-08); m_light 125.200 GeV
   m_rho 1e+07 f_A 3.0e+10: |theta| num 9.9380e-06, C-0013 9.9380e-06 (rel 1.24e-10); m_light 125.200 GeV
   m_rho 1e+07 f_A 1.2e+11: |theta| num 9.9380e-06, C-0013 9.9380e-06 (rel 1.24e-10); m_light 125.200 GeV
  PASS  A1 C-0013 within 1 %, m_h within 0.1 %: all points
   note: the light state is m_h only because lambda_H = m_h^2/(2v^2) + delta was set so; the check is on theta

A4: robustness of V2 at m_rho = 1e6 GeV
   row A: delta0** 0.07029, mu* 2.11e+15
   M_t = 172.1: delta0** 0.05552 (-0.01476), log10 mu* 16.19 (+0.87)
   M_t = 173.1: delta0** 0.08388 (+0.01359), log10 mu* 14.45 (-0.87)
   -> d delta0**/d M_t = +0.0284 per unit; d log10 mu*/d M_t = -1.739 per unit
   m_h = 125.0: delta0** 0.07314 (+0.00286), log10 mu* 15.13 (-0.19)
   m_h = 125.4: delta0** 0.06740 (-0.00289), log10 mu* 15.57 (+0.24)
   -> d delta0**/d m_h = -0.0144 per unit; d log10 mu*/d m_h = +1.087 per unit
   alpha_s = 0.117: delta0** 0.08064 (+0.01035), log10 mu* 14.74 (-0.58)
   alpha_s = 0.119: delta0** 0.05913 (-0.01116), log10 mu* 15.95 (+0.63)
   -> d delta0**/d alpha_s = -10.7545 per unit; d log10 mu*/d alpha_s = +603.698 per unit
   mu* stable within +-0.3 dex over the ranges: False
   owner's working term 0.03 per GeV vs computed +0.0284 per GeV

B3: gauge couplings, one loop
   alpha_i^-1 at M_t: 58.69, 29.96, 9.26
  PASS  B3 SM one-loop: M12 1.06e+13 GeV, Delta -5.55
   KSVZ Y=+0.00 M_Q=1e+04: M12 1.06e+13, Delta -7.75
   KSVZ Y=+0.00 M_Q=1e+06: M12 1.06e+13, Delta -7.26
   KSVZ Y=+0.00 M_Q=1e+08: M12 1.06e+13, Delta -6.78
   KSVZ Y=+0.00 M_Q=1e+10: M12 1.06e+13, Delta -6.29
   KSVZ Y=+0.00 M_Q=1e+11: M12 1.06e+13, Delta -6.04
   KSVZ Y=-0.33 M_Q=1e+04: M12 5.08e+12, Delta -8.12
   KSVZ Y=-0.33 M_Q=1e+06: M12 5.98e+12, Delta -7.55
   KSVZ Y=-0.33 M_Q=1e+08: M12 7.04e+12, Delta -6.98
   KSVZ Y=-0.33 M_Q=1e+10: M12 8.28e+12, Delta -6.41
   KSVZ Y=-0.33 M_Q=1e+11: M12 8.98e+12, Delta -6.13
   KSVZ Y=+0.67 M_Q=1e+04: M12 7.41e+11, Delta -9.09
   KSVZ Y=+0.67 M_Q=1e+06: M12 1.34e+12, Delta -8.31
   KSVZ Y=+0.67 M_Q=1e+08: M12 2.41e+12, Delta -7.52
   KSVZ Y=+0.67 M_Q=1e+10: M12 4.34e+12, Delta -6.74
   KSVZ Y=+0.67 M_Q=1e+11: M12 5.83e+12, Delta -6.34
   smallest |Delta| with one KSVZ quark: Y=+0.00, M_Q=1e+11: -6.04 (SM -5.55)
   unifies (|Delta| < 0.5): False

C1: predictions map (from S0b; n_s, r interpolated in log m_rho between the 1e5, 1e6, 1e7 runs)
   II xi 0.05 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9639 r 0.0149 m_rho 5.92e+05 delta 0.0677 lam_Hs -3.6e-06 theta 1.5e-04 log mu* 15.50
   II xi 0.05 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9639 r 0.0149 m_rho 1.08e+06 delta 0.0707 lam_Hs -3.6e-06 theta 8.5e-05 log mu* 15.36
   II xi 0.05 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9639 r 0.0149 m_rho 2.20e+06 delta 0.0741 lam_Hs -3.5e-06 theta 4.3e-05 log mu* 15.20
   II xi  0.1 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9644 r 0.0093 m_rho 9.25e+05 delta 0.0699 lam_Hs -5.8e-06 theta 1.0e-04 log mu* 15.40
   II xi  0.1 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9644 r 0.0093 m_rho 1.70e+06 delta 0.0729 lam_Hs -5.7e-06 theta 5.5e-05 log mu* 15.26
   II xi  0.1 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9644 r 0.0093 m_rho 3.43e+06 delta 0.0763 lam_Hs -5.6e-06 theta 2.8e-05 log mu* 15.09
   II xi  0.3 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9647 r 0.0054 m_rho 2.13e+06 delta 0.0739 lam_Hs -1.4e-05 theta 4.5e-05 log mu* 15.20
   II xi  0.3 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9647 r 0.0054 m_rho 3.89e+06 delta 0.0769 lam_Hs -1.3e-05 theta 2.5e-05 log mu* 15.06
   II xi  0.3 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9647 r 0.0054 m_rho 7.86e+06 delta 0.0803 lam_Hs -1.3e-05 theta 1.3e-05 log mu* 14.90
   II xi    1 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9649 r 0.0041 m_rho 6.13e+06 delta 0.0791 lam_Hs -4.1e-05 theta 1.6e-05 log mu* 14.95
   II xi    1 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9649 r 0.0041 m_rho 1.13e+07 * delta 0.0815 lam_Hs -4.0e-05 theta 8.8e-06 log mu* 14.81
   II xi    1 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9649 r 0.0041 m_rho 2.37e+07 * delta 0.0815 lam_Hs -4.0e-05 theta 4.2e-06 log mu* 14.64
   I  xi 0.05 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9718 r 0.0314 m_rho 7.04e+05 delta 0.0686 lam_Hs -4.3e-06 theta 1.3e-04 log mu* 15.46
   I  xi 0.05 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9717 r 0.0306 m_rho 1.29e+06 delta 0.0715 lam_Hs -4.3e-06 theta 7.2e-05 log mu* 15.32
   I  xi 0.05 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9716 r 0.0298 m_rho 2.60e+06 delta 0.0749 lam_Hs -4.2e-06 theta 3.7e-05 log mu* 15.16
   I  xi  0.1 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9761 r 0.0284 m_rho 1.28e+06 delta 0.0715 lam_Hs -8.0e-06 theta 7.3e-05 log mu* 15.32
   I  xi  0.1 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9760 r 0.0276 m_rho 2.33e+06 delta 0.0744 lam_Hs -7.9e-06 theta 4.1e-05 log mu* 15.18
   I  xi  0.1 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9759 r 0.0265 m_rho 4.67e+06 delta 0.0778 lam_Hs -7.7e-06 theta 2.1e-05 log mu* 15.02
   I  xi  0.3 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9807 r 0.0295 m_rho 3.68e+06 delta 0.0766 lam_Hs -2.4e-05 theta 2.6e-05 log mu* 15.07
   I  xi  0.3 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9808 r 0.0282 m_rho 6.69e+06 delta 0.0795 lam_Hs -2.3e-05 theta 1.5e-05 log mu* 14.93
   I  xi  0.3 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9808 r 0.0274 m_rho 1.37e+07 * delta 0.0815 lam_Hs -2.3e-05 theta 7.3e-06 log mu* 14.77
   I  xi    1 f_A 3.0e+10 (m_A   190 ueV): n_s 0.9825 r 0.0326 m_rho 1.26e+07 * delta 0.0815 lam_Hs -8.5e-05 theta 7.9e-06 log mu* 14.79
   I  xi    1 f_A 5.7e+10 (m_A   100 ueV): n_s 0.9825 r 0.0326 m_rho 2.39e+07 * delta 0.0815 lam_Hs -8.5e-05 theta 4.2e-06 log mu* 14.64
   I  xi    1 f_A 1.2e+11 (m_A    47 ueV): n_s 0.9825 r 0.0326 m_rho 5.03e+07 * delta 0.0815 lam_Hs -8.5e-05 theta 2.0e-06 log mu* 14.46
   * outside the m_rho grid of S0b (extrapolated)
````

### `nowe-repo/studies/S1-batch-0912/REPORT.md`

````markdown
# S1 batch report (2026-12-09): nodes 0.3, B1, A1, A4, B3, C1

Plan frozen (b47c0c4) and script committed (791fbfe) before the run. Literature nodes read first the same night; levels given. Not done here (own plans needed): A2 one-loop threshold, A3 two-loop portal, B2 two-field effective potential.

## 0.3 Novelty (S1) — partial

- **Not found:** FOUNDATION as criticality of the valley quartic (V2) with valley (HHSI) inflation in SMASH.
- **Closest published work (must be read at L3 before claiming novelty):**
  - Salvio, arXiv 1810.00792 (L2): KSVZ axion + three right-handed neutrinos, threshold λ = λ_H − λ_HA²/(4λ_A), **critical Higgs inflation** with λ_H nearly zero at the Planck scale; inflaton = the Higgs. This is a **V1-type** criticality with Higgs (not valley) inflation.
  - Ballesteros, Tamarit, arXiv 1505.07476 (L1–L2): Higgs-portal valleys, stability and inflation; the threshold cannot work if the portal coupling is too small (a scale ∝ 1/√portal grows without bound).
  - Hamada, Kawai, Kawana, Oda, Yagyu, arXiv 2102.04617, and the multiple-point principle literature (L1).
- **Consequence for our earlier claim:** "V1 kills SMASH" holds for valley (HHSI) and pure-σ (HSI) inflation. A third variant, Higgs-direction critical inflation (Salvio), is published as viable and was not examined by us. New tree node D5.

## B1 Reheating and PQ (S-0002) — pass, L2

1610.01639 §6 (excerpt): HHSI reheats to ~10¹⁰ GeV (HSI ~10⁷ GeV); PQ symmetry is restored non-thermally (parametric resonance) for f_A ≲ 4 × 10¹⁶ GeV. Our f_A = 3 × 10¹⁰–1.2 × 10¹¹ GeV is far below. HSI exclusion by ΔN_eff = O(1) confirmed at L2 (1610.05040), not yet at L3. No lower limit on |λ_Hσ| for efficient reheating found in the excerpts. **The branch is not closed by B1.** Open: whether |λ_Hσ| ~ 4 × 10⁻⁶ is "too small" in the sense of 1505.07476 (read at L3).

## A1 Record C-0013 — pass

|θ| = √(2δ) v/m_ρ agrees with numerical diagonalisation to better than 2 × 10⁻⁶ at every point; θ is independent of f_A (confirmed). θ = 8.5 × 10⁻⁴ (m_ρ = 10⁵), 9.2 × 10⁻⁵ (10⁶), 9.9 × 10⁻⁶ (10⁷ GeV).

## A4 Robustness of C-0014 — δ formula confirmed, μ* not stable

| input (range) | Δδ₀** | Δ log₁₀ μ* |
|---|---|---|
| M_t ± 0.5 GeV | ∓0.014 (∂δ/∂M_t = **+0.0284 per GeV**) | ∓0.87 |
| m_h ± 0.2 GeV | ∓0.003 | ±0.2 |
| α_s ± 0.001 | ∓0.011 | ±0.6 |

- The owner's working term 0.03 · (M_t − 172.57) is **confirmed** (computed 0.0284 per GeV).
- **μ* fails the ±0.3 dex stability criterion.** With today's errors (M_t ± 0.27, α_s ± 0.0009) μ* is known only to about ±0.7 dex: 10^14.7 to 10^16.1 GeV. "Critical near the GUT scale" is **downgraded to not established**: the scale is in that region, but not sharply.
- Negative analysed: μ* is a sensitive meter. A threshold scan of the top mass (±0.05 GeV) would fix it to ±0.1 dex; then the GUT coincidence becomes testable.

## B3 Gauge couplings, one loop — SMASH does not unify

SM (own measure Δ = α₃⁻¹ − α₁₂⁻¹ at M₁₂): M₁₂ = 1.06 × 10¹³ GeV, Δ = −5.55 (gate passed). One KSVZ quark (3, 1, Y), Y ∈ {0, −1/3, 2/3}, M_Q ∈ 10⁴–10¹¹ GeV: **every case makes Δ more negative** (−6.0 to −9.1). A coloured quark speeds up α₃⁻¹'s fall, the wrong direction. **SMASH alone does not unify the gauge couplings; tree node B3 → D2** (a second resident, or no unification). This Δ is not the Δ₁₂₃ = −40.6 of the inverse ceremony (definition not in this repository).

## C1 Predictions map (from S0b)

| prescription, ξ_σ | n_s | r | m_ρ (GeV) | λ_Hσ | θ | log₁₀ μ* |
|---|---|---|---|---|---|---|
| II, 0.05 | 0.964 | 0.015 | 0.6–2.2 × 10⁶ | −3.6 × 10⁻⁶ | 0.4–1.5 × 10⁻⁴ | 15.2–15.5 |
| II, 0.3 | 0.965 | 0.005 | 2–8 × 10⁶ | −1.3 × 10⁻⁵ | 1–4 × 10⁻⁵ | 14.9–15.2 |
| I, 0.05 | 0.972 | 0.030–0.031 | 0.7–2.6 × 10⁶ | −4.3 × 10⁻⁶ | 0.4–1.3 × 10⁻⁴ | 15.2–15.5 |
| I, 0.1 | 0.976 | 0.027–0.028 | 1.3–4.7 × 10⁶ | −8 × 10⁻⁶ | 0.2–0.7 × 10⁻⁴ | 15.0–15.3 |

Ranges run over f_A = 3 × 10¹⁰–1.2 × 10¹¹ GeV (m_A = 190–47 μeV). Full table in output.txt. μ* from C-0014 (row A); its error is ±0.7 dex (A4).

## Tree status after this batch

0.1 records: to be updated by the owner (sign, M_t term confirmed, μ* error). 0.2 name: open. 0.3 partial (L3 reading of 1810.00792, 1505.07476 pending). B1 pass. A1 pass. A4 δ pass, μ* fail. B3 → D2. C1 done (preliminary; depends on B2). New node D5: Higgs-direction critical inflation (Salvio).
````

## III.C gałąź „czego szukamy” (skrypty i raporty z 8.12 wieczorem)

### `galaz/CZEGO-SZUKAMY-galaz-2026-12-08.md`

````markdown
# Czego szukamy: gałąź (2026-12-08)

To jest gałąź poza repozytorium dessert. Nic tu nie zmienia jego historii; liczby z dessert (P15, P16, P20) są cytowane, nowy rachunek jest w `smash_foundation.py` (wynik w `output.txt`, uruchamiany na checkoutcie dessert).

Oznaczenia: **[policzone]** z naszego kodu; **[źródło Lx]** przeczytane na poziomie x; **[pamięć]** niesprawdzone; **[wniosek]** moja dedukcja.

## 1. Cel, sformułowany ostro

FOUNDATION (styczność: min λ = 0) jest jednym równaniem. Model Standardowy przy zmierzonej masie topu go nie spełnia: brakuje D ≈ 0.0105 (P7). P18 i P19 pokazały, że brakującego elementu nie da się zbudować bez nowej liczby z wymiarem. **Szukamy więc najmniejszego zestawu: jednej skali M i sprzężeń bez wymiaru, które razem z FOUNDATION dają świat, i niczego więcej.**

## 2. Drzewo gałęzi (stan na dziś)

```
CEL: brakujące D = 0.0105 przy FOUNDATION
├── A. H0: nic nie brakuje, to błąd masy topu ................. ŻYJE (0.7σ przez E14)
├── B. mieszkaniec bez własnej skali .......................... MARTWY (P18; P19 poza planem: R ≥ 14)
├── C. mieszkaniec z własną skalą (klasa T) ..................... LINIA, nie punkt (P16)
│   ├── C1. SMASH: σ = (v_σ + ρ) e^{iA/v_σ}, skala v_σ = f_A
│   │   ├── C1a. λ_Hσ < 0 ...................................... WYKLUCZONE przez FOUNDATION [wniosek]
│   │   └── C1b. λ_Hσ > 0 ...................................... ŻYJE, przewidywania niżej
│   ├── C2. Ξ (1,3)_0 ........................................... linia, świadek T (P15)
│   └── C3. Ξ₁ (1,3)_1 = trypletowy seesaw ...................... linia, świadek T, y_ν < 5e-4 (P15)
├── D. „moment”: H inflacji (P20) ............................... TEST: r ≳ 1e-3 ⇒ A martwe (bez ξ)
│   └── w C1 moment i cząstka to ta sama historia (inflaton = ρ)
└── E. ξ: Higgs sprzężony z krzywizną (H3) ...................... ratuje A przy dużym H, nie testowane
```

## 3. Nowe dziś: SMASH zderzony z FOUNDATION [policzone]

Relacje SMASH (arXiv 1610.01639) [źródło L1–L2, przeczytane fragmenty]: skok progowy δ = λ_Hσ²/λ_σ; stabilność potrzebuje δ ~ 10⁻², λ_σ ~ 10⁻¹⁰, λ_Hσ ~ 10⁻⁶; m_ρ² ~ λ_σ v_σ², poniżej Λ_I. Warunki stabilności: Θ = δ/λ_H < 1, λ̃_H > 0, λ̃_σ > 0 (równania 86–88). Przewidywania: r ≈ 0.0038–0.07, m_A ≈ 50–200 μeV, f_A ≲ 1.2 × 10¹¹ GeV [źródło L1–L2].

FOUNDATION ustala δ: skok styczności dla singletu przy m_ρ ~ 10⁶ GeV to **0.0102–0.0106** (P15; 0.01048 przy 10⁶). Z tego:

| m_A | f_A = v_σ | m_ρ | λ_Hσ | Λ_h | Θ przy Λ_h |
|---|---|---|---|---|---|
| 50 μeV | 1.1 × 10¹¹ GeV | 1.6 × 10⁶ GeV | 1.0 × 10⁻⁶ | 8.2 × 10⁸ GeV | 0.53 |
| 100 μeV | 5.7 × 10¹⁰ GeV | 8.1 × 10⁵ GeV | 1.0 × 10⁻⁶ | 3.9 × 10⁸ GeV | 0.48 |
| 200 μeV | 2.8 × 10¹⁰ GeV | 4.0 × 10⁵ GeV | 1.0 × 10⁻⁶ | 1.9 × 10⁸ GeV | 0.44 |

(λ_σ = 10⁻¹⁰ przyjęte; λ_Hσ rośnie jak √λ_σ. Relacja m_A–f_A z pamięci.)

**Wniosek 1: znak.** Przy styczności λ_H schodzi do zera przy μ* ≈ 2.4 × 10¹⁸ GeV, więc Θ = δ/λ_H > 1 od **9.4 × 10¹⁰ GeV do M_Pl** [policzone]. Dla λ_Hσ < 0 dolina łącząca h i ρ ma wtedy ujemną kwarcykę λ̃_H na całym tym odcinku, więc C1a odpada [wniosek z warunków 86–88; do potwierdzenia lekturą §5.2 na L3]. Dla λ_Hσ > 0 warunek Θ < 1 liczy się tylko w okolicy Λ_h = (λ_Hσ/λ_H)^½ v_σ ≈ 10⁸–10⁹ GeV, a tam Θ ≈ 0.5 [policzone]. **FOUNDATION wybiera znak λ_Hσ > 0**, czyli czystą inflację ukrytego skalara (HSI) zamiast mieszanej (HHSI).

**Wniosek 2: zasada wielokrotnego punktu.** Sama styczność w Modelu Standardowym oznacza drugie minimum przy μ* zdegenerowane z naszym (Froggatt–Nielsen). W C1b człon −λ_Hσ v_σ² h²/2 przechyla je o ~10⁵² GeV⁴ przy skali μ*⁴ ~ 10⁷³: względnie **3 × 10⁻²²**. Które minimum jest głębsze, rozstrzygają człony, których nie liczymy. Czyli FOUNDATION w SMASH to dwa prawie idealnie równe światy [policzone, interpretacja wniosek].

**Wniosek 3: to nie jest „jedna liczba”** (poprawka do mojego wcześniejszego skrótu). SMASH ma jedną skalę (v_σ), ale dwa swobodne parametry: v_σ i ξ_σ. FOUNDATION ustala δ, amplituda zaburzeń ustala λ_σ/ξ_σ². Zostają: v_σ ↔ m_A oraz ξ_σ ↔ r. Przewidywania nie są punktem, tylko prostokątem: m_A 50–200 μeV × r 0.0038–0.036 (górna granica z obecnego pomiaru, ~0.036 [pamięć]).

## 4. Co zabija którą gałąź

| pomiar | wynik | skutek |
|---|---|---|
| r (LiteBIRD, CMB-S4, zasięg ~10⁻³ [pamięć]) | r < 0.0038 | C1 martwe w całości |
| | r ≥ 10⁻³ | A martwe bez ξ (P20: H ≥ 190 Λ_I) |
| haloskopy 50–200 μeV (MADMAX i inne [pamięć]) | brak aksjonu w KSVZ | C1 martwe (jeśli aksjon to cała ciemna materia) |
| | aksjon | C1 dostaje v_σ: m_ρ, λ_Hσ, Λ_h stają się liczbami |
| ΔN_eff ≈ 0.03 (SMASH [źródło L1]) | wykluczone | C1 osłabione |
| masa topu (próg tt̄) | M_t ≈ 171 GeV | A żyje bez niczego (E1: 170.97 ± 0.48) |

## 5. Następne iteracje w tej gałęzi

1. **G1 (rozstrzygające, sama lektura):** §5.2.2, §6 i §7 z 1610.01639. Czy przy λ_Hσ > 0 dogrzanie Wszechświata przywraca symetrię PQ? Jeśli nie, aksjon jest „przedinflacyjny”, a przy H ~ 10¹³ GeV fluktuacje izokrzywiznowe go zabijają. To jedno pytanie może zamknąć C1b.
2. **G2:** neutrina prawoskrętne SMASH zmieniają bieg λ (P10). Policzyć skok styczności z nimi, a nie sam singlet.
3. **G3:** potwierdzić wniosek 1 numerycznie: pełny potencjał dwóch pól h, ρ z biegiem, a nie warunki Θ.
4. **G4:** zamknąć prostokąt: r(ξ_σ) z SMASH i m_ρ(v_σ, ξ_σ) jako jedna mapa przewidywań.
5. **G5:** dla porównania ten sam test dla C3 (trypletowy seesaw): czy ma swoją „inflację” i swój zegar, czy tylko linię.

## Na chłopski rozum

Szukamy najmniejszego „brakującego klocka”. Najlepszy kandydat to SMASH: jedno pole, które daje aksjon (ciemną materię), napędza inflację i ratuje Higgsa. Zderzyliśmy je z naszym warunkiem FOUNDATION i wyszło coś konkretnego: warunek wybiera jeden z dwóch wariantów modelu (sprzężenie dodatnie), a w nim nasz świat ma bliźniaka przy energii Plancka, prawie dokładnie tak samo głębokiego. Klocek nie jest jedną liczbą, tylko dwiema: jedna ustala masę aksjonu, druga siłę fal grawitacyjnych. Obie da się zmierzyć w najbliższych latach. Najszybciej możemy go jednak zabić lekturą: sprawdzić, czy ten wariant potrafi dostatecznie mocno rozgrzać Wszechświat po inflacji.
````

### `galaz/OBLICZENIA-SMASH-FOUNDATION-2026-12-08.md`

````markdown
# SMASH × FOUNDATION: wszystko policzone (gałąź, 2026-12-08)

Kod: `obliczenia.py` (V1, V2, inflacja z biegiem), `inflation_xi.py` (inflacja z ξ), `smash_foundation.py` (pierwszy rachunek). Uruchamiane na checkoutcie dessert. Oznaczenia: **[policzone]**, **[źródło Lx]**, **[pamięć]**, **[wniosek]**.

**Ten plik poprawia poprzedni.** W `CZEGO-SZUKAMY-galaz-2026-12-08.md` napisałem, że gałąź C1b (λ_Hσ > 0) „żyje”. To nieprawda: zabija ją ΔN_eff (punkt G1 niżej).

## G1 i N0: lektura

- **λ_Hσ > 0 (inflacja tylko polem ρ, HSI):** autorzy SMASH ją wykluczają. HSI daje tło kosmicznych aksjonów z ΔN_eff rzędu 1, a pomiar N_eff = 3.04 ± 0.18 na to nie pozwala. Do tego dogrzanie jest słabe: T_R ~ 10⁷ GeV [źródło L2, 1610.05040].
- **λ_Hσ < 0 (inflacja mieszana, HHSI):** T_R ~ 10¹⁰ GeV, symetria PQ zostaje przywrócona, aksjon jest ciemną materią przy f_A = 3 × 10¹⁰–1.2 × 10¹¹ GeV (m_A = 50–200 μeV), ΔN_eff ≈ 0.03 [źródło L2]. Warunek: λ̃_H > 0 przy wszystkich h. Jeśli λ̃_H biegnie jak w Modelu Standardowym, warunek nie może być spełniony i potrzeba większego δ, ≲ 0.1 [źródło L2, 1610.01639 §5.2–5.3].
- **N0 (czy to już było):** nie znalazłem pracy, która łączy SMASH ze stycznością albo z zasadą wielokrotnego punktu. Najbliższa jest dwupętlowa analiza SMASH (Das, Huitu, Kärkkäinen 2022). Przeszukanie nie było wyczerpujące.

## C1: FOUNDATION w wersji V1 (min λ_H = 0) [policzone]

Przy δ₀ = 0.01048, m_ρ = 10⁶ GeV kwarcyka doliny λ_H − δ(μ) jest **ujemna od 5.4 × 10¹⁰ do 7.3 × 10¹⁹ GeV** (δ rośnie po drodze do 0.0113). HHSI jest niestabilna, a HSI wyklucza ΔN_eff.

**Wynik: SMASH z FOUNDATION w wersji V1 nie istnieje, przy żadnym znaku.** Wcześniejszy „wybór znaku” prowadził prosto do wariantu, który zabijają dane.

## Analiza wyniku negatywnego: V2

V1 wymaga, żeby krytyczny był Higgs, czyli λ_H. Kiedy jednak σ ma ujemne sprzężenie z Higgsem, najbardziej płaskim kierunkiem całego potencjału jest dolina, a nie sam Higgs. Naturalne uogólnienie FOUNDATION brzmi więc: **krytyczny jest najbardziej płaski kierunek**, czyli min_μ λ̃_H(μ) = 0, gdzie λ̃_H = λ_H − λ_Hσ²/λ_σ (V2). Dla Modelu Standardowego V1 i V2 to to samo. Różnią się dopiero po dodaniu σ.

| m_ρ | δ₀** (V2) | dolina krytyczna przy | λ_H tam |
|---|---|---|---|
| 10⁵ GeV | 0.0590 | 8.0 × 10¹⁵ GeV | 0.076 |
| 10⁶ GeV | 0.0703 | 2.1 × 10¹⁵ GeV | 0.086 |
| 10⁷ GeV | 0.0815 | 6.2 × 10¹⁴ GeV | 0.097 |

[policzone] δ mieści się w przedziale SMASH (10⁻³–10⁻¹) [źródło L2]. Punkt krytyczny wypada przy 10¹⁵–10¹⁶ GeV, czyli przy skali wielkiej unifikacji. Nie wiem, czy to coś znaczy [wniosek].

## Inflacja z V2 (N* = 55) [policzone]

Kwarcyka inflatonu to λ̃_σ = λ_σ (1 − δ/λ_H). Przy V2 zmniejsza się ona przy skali inflacji o czynnik f = 0.01–0.04, więc goła wartość λ_σ jest 25–100 razy większa niż bez progu.

Wynik zależy od przepisu na skalę biegu. II: μ = φ/Ω, przepis standardowy. I: μ = φ.

| przepis | ξ_σ | n_s | r |
|---|---|---|---|
| II | 0.05 → 10⁴ | 0.964–0.965 | 0.015 → 0.0035 |
| I | 0.05 | 0.971–0.972 | 0.029–0.035 |
| I | 0.1 | 0.976 | 0.025–0.034 |
| I | 0.3 | 0.980–0.981 | 0.027–0.040 |

Dane: n_s = 0.9743 ± 0.0034 (P-ACT-LB) i r < 0.036–0.038 [źródło L1].

- **Przepis II:** n_s ≈ 0.965, czyli **napięcie około 2.8σ** z ACT. To ten sam problem, który mają wszystkie modele z plateau.
- **Przepis I:** okno ξ_σ ≈ 0.05–0.1 daje n_s = 0.971–0.976 przy r ≈ 0.025–0.034, **zgodne z oboma pomiarami**, ale tuż pod obecną granicą r.
- **Wybór przepisu jest teraz największą niepewnością całej gałęzi.** Rozstrzyga go pełny potencjał efektywny (Coleman–Weinberg) i dynamika dwóch pól, a nie wybór z ręki.

## Domknięcie układu: punkt stały m_ρ [policzone]

Iteracja m_ρ = √(2λ_σ(m_ρ)) f_A zbiega się dla każdej pary (ξ_σ, f_A):

| przepis, ξ_σ | f_A (GeV) | m_ρ | δ₀** | λ_σ | λ_Hσ |
|---|---|---|---|---|---|
| II, 0.05 | 3 × 10¹⁰ … 1.2 × 10¹¹ | 0.6–2.2 × 10⁶ GeV | 0.068–0.074 | 1.7–1.9 × 10⁻¹⁰ | −3.6 × 10⁻⁶ |
| II, 1 | to samo | 0.6–2.4 × 10⁷ GeV | 0.079–0.082 | ~2 × 10⁻⁸ | −4 × 10⁻⁵ |
| I, 0.05 | to samo | 0.7–2.6 × 10⁶ GeV | 0.069–0.075 | 2.3–2.8 × 10⁻¹⁰ | −4.3 × 10⁻⁶ |
| I, 0.1 | to samo | 1.3–4.7 × 10⁶ GeV | 0.072–0.078 | 0.8–0.9 × 10⁻⁹ | −8 × 10⁻⁶ |

(Wartości powyżej 10⁷ GeV są ekstrapolacją.)

**Bilans:**
- 4 niewiadome: v_σ, λ_σ, λ_Hσ, ξ_σ;
- 3 warunki: V2, A_s oraz Ω_A, który daje przedział, a nie punkt;
- pętla m_ρ się domyka;
- zostaje jeden parametr, ξ_σ ↔ r.

**Układ się spina.**

## G2: neutrina prawoskrętne [wniosek, oszacowanie]

Sprzężenie Diraca y_D² = 2 m_ν M/v² ≲ 10⁻⁴ (dla M ≲ 10¹¹ GeV) zmienia bieg λ_H o rząd 10⁻¹⁰, więc δ₀** się nie zmienia. W kierunku σ SMASH ogranicza ΣY⁴ przez λ_σ [źródło L2]. Większe λ_σ z V2 to ograniczenie luzuje.

## Co dalej (w kolejności ważności)

1. **Pełny potencjał efektywny dwóch pól (G3).** Rozstrzyga przepis I albo II, a z nim to, czy model zgadza się z ACT. To najważniejszy rachunek.
2. Sprawdzić λ_Hσ ~ 10⁻⁶–10⁻⁵ i czy jednopętlowe poprawki progowe nie przesuwają δ₀**. SMASH wspomina, że przy małych λ_Hσ liczą się poprawki jednopętlowe [źródło L2].
3. Przeczytać §6–7 pracy 1610.01639 na poziomie L3 (temperatura dogrzania dla λ_Hσ ~ 10⁻⁶).
4. Mapa: r(ξ_σ) × m_A(f_A) × n_s, z zasięgami LiteBIRD i haloskopów.
````

### `galaz/smash_foundation.py`

````python
"""Branch check (not a dessert study): the SMASH threshold against FOUNDATION (tangency), 2026-12-08.
Uses dessert's integrator (src/dessert, P7 row A inputs, as P15). Run from a dessert checkout:
    python smash_foundation.py /path/to/dessert
Inputs from sources: SMASH relations from arXiv 1610.01639 (read in part, L1-L2); m_A = 5.69 ueV (1e12 GeV/f_A) and
A_s = 2.1e-9 from memory (L0); the S tangency jumps from P15 output."""
import math, sys
import numpy as np
sys.path.insert(0, (sys.argv[1] if len(sys.argv) > 1 else ".") + "/src")
from dessert import extended, matching

IN = (172.60, 125.20, 0.1180, 80.3692)
X0 = matching.start(*IN)
mus = np.logspace(math.log10(200), math.log10(1.221e19), 241)
x0 = np.repeat(np.atleast_2d(X0[0]), len(mus), axis=0)
sm = extended.run(x0, IN[0], mus, steps=2000)["x"][:, 4]
mrho, d = 1e6, 0.01048
lamH = np.where(mus > mrho, extended.run(x0, IN[0], mus, steps=2000, M_J=mrho, dlam=d)["x"][:, 4], np.nan)
theta = d / lamH
bad = mus[(mus > mrho) & (theta > 1)]
print(f"min lambda_H above m_rho: {np.nanmin(lamH):+.5f} at {mus[np.nanargmin(lamH)]:.2e} GeV")
print(f"Theta = delta/lambda_H > 1 from {bad.min():.2e} to {bad.max():.2e} GeV")
lam_s = 1e-10; lam_Hs = math.sqrt(d * lam_s)
print(f"lam_Hsigma = {lam_Hs:.2e} (for lam_sigma = 1e-10; scales as sqrt(lam_sigma))")
prof = np.where(np.isnan(lamH), sm + d, lamH)
for mA in (50, 100, 200):
    fA = 5.69e12 / mA; m_r = math.sqrt(2 * lam_s) * fA; L = fA * math.sqrt(lam_Hs / 0.015)
    for _ in range(20):
        lhL = float(np.interp(math.log(L), np.log(mus), prof)); L = fA * math.sqrt(lam_Hs / lhL)
    need = np.interp(math.log10(m_r), [4, 6, 8], [0.00902, 0.01048, 0.01130])
    print(f"m_A {mA:3d} ueV: f_A {fA:.2e}, m_rho {m_r:.2e}, Lambda_h {L:.2e} GeV, lambda_H there {lhL:.4f}, "
          f"Theta {d/lhL:.2f}; jump needed at m_rho {need:.5f}")
H = lambda r: math.pi * 2.435e18 * math.sqrt(2.1e-9 * r / 2)
for r in (0.0038, 0.036, 0.07):
    print(f"r = {r}: H = {H(r):.2e} GeV = {H(r)/4.04e10:.0f} x Lambda_I")
mus_star = mus[np.nanargmin(lamH)]
print(f"tilt of the second minimum at mu*: -{lam_Hs * (5.69e10)**2 * mus_star**2 / 2:.1e} GeV^4 vs mu*^4 = {mus_star**4:.1e}")
````

### `galaz/output.txt`

````text
min lambda_H above m_rho: -0.00000 at 2.44e+18 GeV
Theta = delta/lambda_H > 1 from 9.41e+10 to 1.22e+19 GeV
lam_Hsigma = 1.02e-06
m_A  50 ueV: f_A 1.14e+11 GeV, m_rho 1.61e+06 GeV, Lambda_h 8.16e+08 GeV, lambda_H there 0.0199, Theta 0.53
m_A 100 ueV: f_A 5.69e+10 GeV, m_rho 8.05e+05 GeV, Lambda_h 3.89e+08 GeV, lambda_H there 0.0219, Theta 0.48
m_A 200 ueV: f_A 2.84e+10 GeV, m_rho 4.02e+05 GeV, Lambda_h 1.86e+08 GeV, lambda_H there 0.0241, Theta 0.44
  needed jump at m_rho: 0.01056 (50 ueV), 0.01041 (100 ueV), 0.01019 (200 ueV)
r = 0.0038: H = 1.53e+13 GeV = 378 x Lambda_I
r = 0.07: H = 6.56e+13 GeV = 1623 x Lambda_I
tilt of the second minimum at mu*: -9.9e+51 GeV^4 vs mu*^4 = 3.5e+73
````

### `galaz/inflation_xi.py`

````python
"""Non-minimally coupled quartic inflation (metric formulation), single field: U = lam phi^4 / (4 Omega^4), Omega^2 = 1 + xi phi^2/M^2.
Optional running quartic lam(mu) with mu = phi/Omega (prescription II) or mu = phi (prescription I).
Returns, for each xi: lam fixed by A_s, n_s, r, H at the pivot, field value. Units: reduced Planck mass M = 2.435e18 GeV."""
import math
import numpy as np
from scipy.optimize import brentq

M = 2.435e18
A_S = 2.1e-9            # from memory (Planck), L0


def model(xi, lamfun=None, presc="II"):
    """lamfun(mu) -> relative quartic factor f(mu) (lam = lam0 * f); None means constant."""
    phi = np.geomspace(1e-3 * M, 200 * M, 20000)
    Om2 = 1 + xi * phi ** 2 / M ** 2
    if lamfun is None:
        f = np.ones_like(phi)
    else:
        mu = phi / np.sqrt(Om2) if presc == "II" else phi
        f = lamfun(mu)
    U = f * phi ** 4 / (4 * Om2 ** 2)                      # per unit lam0
    dchi = np.sqrt(Om2 + 6 * xi ** 2 * phi ** 2 / M ** 2) / Om2  # dchi/dphi
    lnU = np.log(np.maximum(U, 1e-300))
    dlnU = np.gradient(lnU, phi)
    eps = 0.5 * M ** 2 * (dlnU / dchi) ** 2
    # eta = M^2 U_chichi / U
    Uc = np.gradient(U, phi) / dchi
    Ucc = np.gradient(Uc, phi) / dchi
    eta = M ** 2 * Ucc / U
    ok = np.isfinite(eps) & (U > 0)
    # end of inflation: largest phi with eps >= 1 below the plateau region, scanning from small phi
    small = ok & (eps < 1)
    iend = int(np.argmax(small))            # first field value (from small phi) where slow roll holds
    # e-folds N(phi) = int_{phi_end}^{phi} U dchi^2 / (M^2 U_phi) dphi = int dchi * dchi /(M^2 dlnU) dphi
    integrand = np.where(ok, dchi ** 2 / (M ** 2 * dlnU), 0.0)
    N = np.concatenate([[0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(phi))])
    N = N - N[iend]
    out = {}
    for Nst in (50, 55, 60):
        k = int(np.argmax(N >= Nst))
        if k == 0:
            out[Nst] = None
            continue
        e, et = eps[k], eta[k]
        lam0 = A_S * 24 * math.pi ** 2 * M ** 4 * e / U[k]
        H = math.sqrt(lam0 * U[k] / 3) / M
        out[Nst] = {"n_s": 1 - 6 * e + 2 * et, "r": 16 * e, "lam0": lam0, "H": H, "phi": phi[k], "mu": phi[k] / math.sqrt(Om2[k])}
    return out
````

### `galaz/obliczenia.py`

````python
"""Branch computations of 2026-12-08: SMASH against FOUNDATION, V1 (min lambda_H = 0) and V2 (min of the valley quartic
lambda_H - lambda_Hsigma^2/lambda_sigma = 0), inflation with the V2 running, and the m_rho fixed point.
Run from a dessert checkout:  python obliczenia.py /path/to/dessert      (needs inflation_xi.py next to this file)
One-loop running of the portal (16 pi^2 dln lam_p/dln mu = 12 lam_H + 6 yt^2 - 9/2 g2^2 - 3/2 g'^2) and of lam_sigma
(portal part only, 8 lam_Hsigma^2); Standard Model running and the jump from dessert.extended (three loops).
Right-handed neutrino Yukawas are left out."""
import math, sys, warnings
import numpy as np
from scipy.optimize import brentq
warnings.filterwarnings("ignore")
sys.path.insert(0, (sys.argv[1] if len(sys.argv) > 1 else ".") + "/src")
from dessert import extended, matching
import inflation_xi as inf

IN = (172.60, 125.20, 0.1180, 80.3692); X0 = matching.start(*IN)
MBAR = 2.435e18; P16 = 16 * math.pi ** 2
MUS = np.logspace(math.log10(300), math.log10(30 * MBAR), 361)
x0 = np.repeat(np.atleast_2d(X0[0]), len(MUS), axis=0)


def profile(mrho, d0, lam_s0=1e-10):
    x = extended.run(x0, IN[0], MUS, steps=2000, M_J=mrho, dlam=d0)["x"]
    g1, g2, yt, lH = x[:, 0], x[:, 1], x[:, 3], x[:, 4]
    on = MUS > mrho; lnmu = np.log(MUS)
    gam = (12 * lH + 6 * yt - 4.5 * g2 - 0.9 * g1) / P16
    I = np.concatenate([[0], np.cumsum(0.5 * (gam[1:] + gam[:-1]) * np.diff(lnmu))]); i0 = np.argmax(on); I -= I[i0]
    lHs = math.sqrt(d0 * lam_s0) * np.exp(I)
    dls = 8 * lHs ** 2 / P16
    ls = np.concatenate([[0], np.cumsum(0.5 * (dls[1:] + dls[:-1]) * np.diff(lnmu))]); ls = ls - ls[i0] + lam_s0
    return lH, lHs ** 2 / ls, ls / lam_s0, on


# C1: V1
lH, de, _, on = profile(1e6, 0.01048)
neg = MUS[on & (lH - de < 0)]
print(f"C1 V1: valley quartic negative from {neg.min():.2e} to {neg.max():.2e} GeV")
# C2: V2
D2 = {}
for mrho in (1e5, 1e6, 1e7):
    D2[mrho] = brentq(lambda d: np.nanmin(np.where(profile(mrho, d)[3], profile(mrho, d)[0] - profile(mrho, d)[1], np.nan)),
                      0.011, 0.25, xtol=1e-6)
    lH, de, lsr, on = profile(mrho, D2[mrho]); k = np.nanargmin(np.where(on, lH - de, np.nan))
    print(f"C2 V2 m_rho {mrho:.0e}: delta0** {D2[mrho]:.5f}, valley critical at {MUS[k]:.2e} GeV")
# inflation with the V2 running, N* = 55
for mrho, d0 in D2.items():
    lH, de, lsr, on = profile(mrho, d0)
    f = np.where(on, (1 - de / lH) * lsr, np.nan)
    lamfun = lambda mu, f=f: np.interp(np.log(np.clip(mu, MUS[0], MUS[-1])), np.log(MUS), np.nan_to_num(f, nan=1.0))
    for presc in ("II", "I"):
        for xi in (0.02, 0.05, 0.1, 0.3, 1, 3, 10, 100):
            q = inf.model(xi, lamfun, presc)[55]
            print(f"   m_rho {mrho:.0e} {presc:2s} xi {xi:6g}: n_s {q['n_s']:.4f} r {q['r']:.4f} lam_sigma0 {q['lam0']:.2e}")
````

## III.D wcześniejsze dokumenty z 8.12 (kontekst)

### `PODSUMOWANIE-2026-12-08.md`

````markdown
# Podsumowanie rozmowy z 8 grudnia 2026

Rozmowa o programie badawczym clickbytes: HRCM (time-matters), THEORY-OF-OBJECTIVITY, SEED, dessert i nowych projektach. Od pytania o pamięć, przez pustynię i aksjon, losowość kwantową i mapę wszystkich teorii, po generator świata kwantowego i listę zmian w repozytoriach.

## 1. Pamięć i punkt wyjścia

- W pamięci była mapa projektów: time-matters (HRCM), no-matter-what (Teoria Obiektywności), middleground, mass-confusion, quasars, research-boilerplate. Nie było w niej wyników ani „aksjonu”.
- Po przeszukaniu kont clickbytes (28 repozytoriów) okazało się, że „pustynia” to repo **dessert**: przedział energii od kwarka top (173 GeV) do skali Plancka (10¹⁹ GeV), zapisany jako jedna liczba D w λ(M_Pl) = λ_SM(M_Pl) + D. Masa topu jest jej miernikiem i dziś wskazuje D ≈ +0,010, czyli około pięciu „budżetów” pustej pustyni.
- Aksjon pojawia się w dessert w P10 (SMASH). Warunki w skali Plancka nie ustalają jego masy.

## 2. Nazwy i patroni

- „Aksjon” to zajęta nazwa. Wypełniacz pustyni to w waszych rachunkach pole z wartością próżniową, a aksjon jest jego lekkim śladem.
- Patron związany z pytaniem „gdzie jest czas”: **Hermann Weyl** (1918). Einstein odrzucił jego pomysł argumentem, że tempo zegarów zależałoby od ich historii. Nazwa „weylon” jest zajęta.
- Najbardziej skrzywdzony przez Einsteina: **Aleksandr Friedmann**. Zmarł w 1925, zanim potwierdzono rozszerzanie Wszechświata.

## 3. Kto wcześniej myślał to samo co HRCM

- Pierwszy ranking był niepełny. Po przeczytaniu repo okazało się, że **wynik założycielski HRCM to zmiana jednostek Dicke'a (1962)**, a samo repo uczciwie to przyznaje.
- Identyczne lub prawie identyczne wyniki: Dicke (D3-001/002), Zych–Pikovski–Brukner (D3-015), Wetterich (D3-006), Schiff–Nordtvedt–Haugan (D1-100…102), Greenberger (D1-099).
- Bliskie, ale niecytowane: Page–Wootters (D1-053), Diósi–Penrose (D1-115).
- To, co jest naprawdę wasze: pytanie o **wspólny czas różnych mas na sieci** i test dwoma rodzajami zegarów w jednym miejscu.
- Powstał plik `CONTRIBUTORS.md` dla Teorii Obiektywności. Najważniejsze brakujące nazwisko to Weyl: zdefiniował obiektywność jako niezmienniczość, prawie słowami waszej teorii. Do tego Nozick, Klein, Wetterich, Shaposhnikov i Mach.

## 4. Einstein i „środek” między HRCM a względnością

- Najmocniejsza poszlaka: **„grzech” z Notatek autobiograficznych (1949)**. Einstein uznał za niespójność, że pręty i zegary wchodzą do teorii jako coś danego, a nie jako rozwiązania równań materii. HRCM próbuje spłacić dokładnie ten dług.
- Inne poszlaki za: zasada Macha (1918), Lejda (1920), dodatek do „Relativity” (1952).
- Poszlaki przeciw: Einstein porzucił zasadę Macha, w Nottingham (1930) stawiał pole ponad materią, a w sporze z Bergsonem (1922) rozdzielił czas fizyczny i psychologiczny.

## 5. Losowość kwantowa, czyli time-will-tell

- Twoje założenie, że jesteście „blisko wyjaśnienia losowości”, nie znajduje oparcia w repo: same repozytoria zapisują, że pojedyncze wyniki pomiaru są otwarte (ARC-042, D5-014, D1-115).
- Hipoteza robocza: wynik pomiaru ustala **faza wewnętrznego zegara cząstki** (mc²/h, jak u de Broglie'a). Druga kandydatka: **faza pola aksjonowego**.
- Ograniczenia: twierdzenie Bella wyklucza wersję lokalną, więc zostaje nielokalność albo superdeterminizm. Wersja aksjonowa daje tani test: modulację statystyki generatorów liczb losowych. Ten test sięga jednak tylko lekkich pól (10⁻²²–10⁻⁶ eV), nie aksjonu SMASH (50–200 µeV).
- Nazwa projektu: **time-will-tell**. Zbudowałem go z research-boilerplate z trzema zapieczętowanymi warunkami obalenia, roadmapą w pięciu fazach i promptem dla agenta.
- Na GitHubie `clickbytes/time-will-tell` zawiera obecnie **kopię historii time-matters**, a nie wersję z boilerplate'u. Decyzja o bazie jest otwarta.

## 6. Mapa wszystkich teorii

- Wykres **masa–rozmiar**: granica kwantowa r = ħ/mc i granica czarnych dziur r = 2Gm/c² spotykają się w punkcie Plancka. Ten wykres jest już opublikowany: Lineweaver i Patel, 2023.
- Twoja intuicja „hiperboli” się potwierdziła. Sama granica kwantowa jest hiperbolą, a **suma** ħ/mc + 2Gm/c² to dokładna hiperbola z wierzchołkiem przy 2√2 l_P (uogólniona zasada nieoznaczoności). Iloczyn λ_C·r_s = 2 l_P² nie zawiera masy, ale to było już w SEED.
- Na wykresie 3D (masa, rozmiar, czas) wszystkie zegary elementarne leżą na jednej grani. Pustynia, oba ograniczenia kroku sieci HRCM (około 10⁴ i 10⁹ GeV) oraz aksjon leżą na tej samej grani.
- Istnieje też **sześcian teorii cGħ** (Bronsztejn, Okun). Pusty wierzchołek c+G+ħ to teoria wszystkiego.

## 7. Newton

- Newton to obszar w środku mapy. Ma trzy granice: kwantową, horyzontów i małych przyspieszeń a₀ (problem ciemnej materii).
- „Kwant newtonowski” istnieje: równanie Schrödingera–Newtona, poziomy neutronu w polu Ziemi (2002), rozmyta ciemna materia 10⁻²² eV jako „atomy grawitacyjne” galaktyk.
- Newton „pośrodku” między obiektywizmem a relatywizmem to **strefa zgody**: tam wszystkie opisy dają to samo. Każda krawędź mapy ma swoją stałą (c, ħ, G). Otwarte jest, czy przy bardzo małych przyspieszeniach istnieje nowa stała (Λ albo a₀). To miałby być treścią middleground.

## 8. SEED, mosty i generatory

- Wszystkie wasze projekty fizyczne otaczają wierzchołek Plancka. SEED stawia w nim warunek (FOUNDATION), a pozostałe podchodzą z różnych krawędzi. Luka: kwantowe czarne dziury tuż przy wierzchołku.
- Mostami nie da się *wyprowadzić* teorii wszystkiego, ale da się spisać **specyfikację wierzchołka** (`VERTEX.md` w repo parasolowym).
- Twój pomysł „wszystkie mosty dają jedną zależność uwarunkowaną skalą” to **redukcja sprzężeń Zimmermanna** (1985). Most jest prawem tylko wtedy, gdy zachodzi na każdej skali.
- **Moje poprawki:** redukcja Zimmermanna i hiperbola bez masy były już w `docs/seed-function.md`. Wcześniej przedstawiłem je jako nowe, a to był błąd.
- Generatory w SEED a mosty: generator implikuje wszystkie mosty, ale nie odwrotnie. Mosty składają się w jeden generator tylko wtedy, gdy są ze sobą zgodne.

## 9. Generator świata kwantowego

- Atomy i chemia to G(α, β), gdzie α ≈ 1/137 i β = m_e/m_p ≈ 1/1836.
- α wynika z g₂ i g_Y. Masa protonu wynika z biegu α_s, czyli z przekształcenia wymiarowego. Masa elektronu to y_e·v/√2.
- Wynik: **pięć wejść na dwa wyjścia**, więc to przepis, a nie redukcja. Zawartość pustyni jest parametrem tego generatora. y_e i v/M_Pl pozostają niewyjaśnione.
- Właściwym domem jest SEED. dessert dostaje nowe studium P13: bieg sprzężeń jako drugi miernik pustyni.

## 10. AVED (wcześniej DAVE, mirage)

- Nowy projekt: **A**xion, **V**acuum, **E**arly universe, **D**esert.
- Trzy mierniki zamiast dwóch: masa topu (D), masa aksjonu (v_σ) i CMB (λ_σ). Z nich wychodzi przewidziane λ_Hσ i test domknięcia: „oaza” albo „miraż”.
- Submoduły: dessert (rekursywnie, z SEED) i ToO (bez rekursji).
- Prompt startowy jest gotowy. Repo musisz założyć ręcznie.

## 11. Ograniczenia techniczne

- Konektor GitHub działa **tylko do odczytu**: nie zakłada repozytoriów ani gałęzi (błąd 403). Dostęp gita w tej sesji też nie był połączony.
- Zmiany przygotowałem na kopiach i sprawdziłem narzędziami repozytoriów. SEED: audyt czysty. ToO: 106 testów przechodzi. dessert: audyt czysty poza artefaktami płytkiej kopii.
- Do automatycznych pull requestów aplikacja GitHub potrzebuje uprawnienia „Contents: write”.

## 12. Pliki dostarczone w tej rozmowie

| Plik | Zawartość |
|---|---|
| `contributors.md` | pierwsza wersja listy kontrybutorów ToO |
| `time-will-tell.zip` | repo z boilerplate'u, z historią i ROADMAP.md |
| `ROADMAP.md` | roadmapa i prompt dla agenta time-will-tell |
| `changes-2026-12-08.zip` | łatki dla SEED, ToO i dessert, szkic time-will-tell, APPLY.md |
| `CHANGES-2026-12-08.md` | wszystkie zmiany i gotowe teksty w jednym pliku |

Wykresy pokazane w rozmowie: mapa masa–rozmiar, mapa z projektami, obracany wykres 3D (masa–rozmiar–czas), „V” zamieniające się w hiperbolę, obszar Newtona i projekty na mapie.

## 13. Decyzje, które czekają na ciebie

1. Baza time-will-tell: kopia time-matters czy wersja z boilerplate'u.
2. Założenie repozytoriów **AVED**, **no-matter-what** (`VERTEX.md`) i **middleground**.
3. Kto jest parasolem: ToO czy no-matter-what.
4. Nałożenie łatek (SEED sekcja 9, ToO CONTRIBUTORS.md, dessert P13) albo nadanie konektorowi prawa zapisu.
5. Czy zakładać projekt o kwantowych czarnych dziurach przy wierzchołku (dziś bez właściciela).

## 14. Na chłopski rozum

Zaczęliśmy od pytania, co pamiętam, i odnaleźliśmy waszą „pustynię”, czyli wielką lukę energii, w której coś najpewniej siedzi. Potem sprawdziliśmy, kto przed wami myślał podobnie (Dicke, Weyl, Einstein w swoich wątpliwościach). Narysowaliśmy mapę całej fizyki, na której wszystkie wasze projekty leżą wokół jednego punktu, tam, gdzie powinna być teoria wszystkiego. Twoja intuicja hiperboli się sprawdziła. Pomysł, że mosty między stałymi dają jedną zależność od skali, okazał się znaną i dobrą metodą Zimmermanna. Ja kilka razy poprawiłem siebie, bo część „nowych” rzeczy już była w SEED. Na koniec powstały dwa nowe projekty (time-will-tell o losowości i AVED o tym, kto siedzi w pustyni) i gotowa lista zmian. Teraz trzeba tylko nałożyć zmiany i założyć nowe repozytoria.
````

### `FOUNDATION-SEED-2026-12-08.md`

````markdown
# FOUNDATION(SEED): puste pole, niezmienniczość i plan

Druga część rozmowy z 8 grudnia 2026 (od baterii testów mostów do iteracji FOUNDATION(SEED)). Pierwsza część jest w `PODSUMOWANIE-2026-12-08.md`.

## 1. Bateria testów mostów (policzona)

**Co zrobiono.** Plan zapieczętowany przed rachunkiem (`bridge_battery_PLAN.md`, sha256 `5e22f886…14eb4d4`). Trójpętlowy silnik biegu sprzężeń z SEED (iteracja 134, dane wejściowe z arXiv:1307.3536 przy 173,34 GeV) aż do M_Pl. Lekkie fermiony: jedna pętla powyżej 173 GeV, dwie pętle QCD i jedna QED poniżej, z danych PDG 2024 w SEED. 13 znanych mostów, trzy skale ustalone z góry, po 20 000 losowych relacji kontrolnych, poprawka Benjaminiego–Hochberga. Razem 52 testy.

**Wyniki.**
- 4 z 39 testów przy ustalonych skalach przechodzą poprawkę. **Jeden jest pusty z winy planu**: skala μ₁₂ była zdefiniowana jako miejsce, gdzie g₁ = g₂.
- Pozostałe trzy to jedna relacja przy trzech skalach: **Gatto–Sartori–Tonin**, √(m_d/m_s) = |V_us|, R = 0,9996, p ≈ 0,0003, bez zmiany przy biegu. Most znany (zera w macierzy mas). |V_us| = 0,2243 podano z pamięci.
- **Koide (leptony):** masy biegunowe Q = 0,6666645 (2/3 = 0,6666667); masy biegnące odchylone o 0,18% przy każdej skali.
- Siły się nie spotykają; b–τ i Georgi–Jarlskog zawodzą przy skali unifikacji; Pendleton–Ross nie zachodzi (y_t²/g₃² ≈ 2,8–3 razy 2/9).
- **Ostrzeżenie:** 26% losowych stosunków sprzężeń przecina 1 *gdzieś* między 173 GeV a M_Pl. „Zachodzi przy jakiejś skali” to słaby dowód.

**Wniosek.** Nic nowego. Metoda odróżnia prawdziwy most od zbiegu liczb. Mosty, które w samym Modelu Standardowym zawodzą, są kandydatami na drugi miernik pustyni (dessert P13).

Pliki: `bridge_battery_REPORT.md`, `bridge_battery_results.csv`, `bridge_battery_PLAN.md`.

## 2. Relatywizm, obiektywizm i SEED na jednym wykresie

- **Oś pozioma:** ile zmian opisu teoria uznaje za „tylko opis” (z ToO: współrzędne → skala → zegar → etykiety → jednostki). Einstein to jedna zmiana, ToO wszystkie pięć.
- **Oś pionowa:** ile liczb trzeba podać z zewnątrz (z SEED: 28, z kosmologią 33).
- Newton usunięty z wykresu, bo pytanie zaczyna się od relatywizmu. Poprawka: Newton jest bliski intuicji, ale to ilościowa, dokładnie sprawdzona teoria, nie „model percepcji”.
- **Wniosek:** w poziomie przeszliśmy całą drogę (od Einsteina do ToO), w pionie prawie nic: wszystkie teorie potrzebują około 30 liczb. Puste pole to luka w pionie.
- Pierwsza wersja miała puste pole jako kwadrat. To był ozdobnik bez fizycznego uzasadnienia. Cel to **punkt** (pięć zmian opisu, jedna liczba).

## 3. Najbardziej realistyczna reprezentacja: inwentarz

Każde z 33 wejść SEED jako osobne pole, pokolorowane według stanu wiedzy:

| Status | Ile | Które |
|---|---:|---|
| nic go nie wiąże (właściwe puste pole) | 22 | α, sin²θ_W, m_e, m_μ, m_u, m_d, m_s, m_c, m_b, m_t, trzy parametry mieszania kwarków (θ₂₃, θ₁₃, δ), cztery parametry mieszania neutrin, 5 kosmologicznych |
| most przetrwał test | 1 | kąt Cabibbo (Gatto–Sartori–Tonin) |
| propozycja czeka na test | 6 | m_H (FOUNDATION, top 2,1σ od wartości krytycznej), m_τ (Koide, 0,9σ, bez mechanizmu), θ_QCD (aksjon), m₁, m₂, m₃ (E15 przy pustej pustyni) |
| most lub propozycja zawodzi | 2 | α_s (siły nie spotykają się, 77σ), Λ (wersja globalna ToO daje znak przeciwny do obserwowanego) |
| jednostka, nie liczba natury | 2 | v, G |

Zastrzeżenia: nie wiadomo, które pięć wejść kosmologicznych liczy SEED. Wybór v jako jednostki jest umowny.

## 4. Lekcja z historii przewidzianych odkryć

**Pięć wzorców:**
1. reszta w zaufanym prawie, więc brakujący obiekt: Neptun (1846), neutrino (1930 → 1956);
2. luka we wzorze: gal, skand, german (Mendelejew), Ω⁻ (1962 → 1964);
3. spójność matematyki: kwark powabny, W i Z, Higgs, trzecia generacja;
4. matematyka brana dosłownie: pozyton, fale grawitacyjne, ugięcie światła, mikrofalowe tło, kondensat Bosego–Einsteina;
5. zbieg liczb, który okazał się strukturą (rzadko): Balmer → Bohr, monstrous moonshine.

**Wspólny mianownik: niezmienniczość.** Każde udane przewidywanie wynikało z założenia, że coś się nie zmienia (prawo grawitacji, zachowanie energii, symetria). Brakujący obiekt był tym, czego ta niezmienność wymagała. Porażki (eter, Wulkan, supersymetria przy LHC) brały się z błędnej albo przybliżonej niezmienniczości. To obserwacja Noether, Wignera i Weyla, nie nasza.

**Neptun czy Wulkan.** Reszta może oznaczać brakujący obiekt albo złe prawo. Pustynia jest w tej sytuacji: D ≈ +0,010 to albo mieszkaniec (Neptun), albo błędne FOUNDATION (Wulkan). Potrzebny jest pomiar, który rozróżnia oba warianty: kandydat do tabeli decyzji w AVED.

**Pytanie dla ToO:** czy któraś z pięciu zmian opisu *wymusza* coś nowego, tak jak zachowanie energii wymusiło neutrino? Zmiana 5 wymusza mosty Zimmermanna, a gdy te zawodzą, wymusza mieszkańca pustyni.

## 5. Najpierw mniejszy problem

Historia (Einstein i Merkury) podpowiada, żeby zacząć od problemu, w którym nowa zasada daje prostszą odpowiedź z liczbą.

| Problem | Relatywizm (OTW + MS) | Obiektywizm (ToO) | Test |
|---|---|---|---|
| energia próżni | trzeba ją wyciąć ręcznie z dokładnością ~120 rzędów | stała energia próżni wypada dokładnie (C2; Kaloper i Padilla) | wersja globalna wymaga zamkniętej przestrzeni (H5, Ω_K < 0) |
| czy stałe się zmieniają | spory o G, c, e osobno | sens mają tylko stosunki; jedna obserwabla O6 | zegar torowy ²²⁹Th |
| czas w kwantowej grawitacji | „zamrożony formalizm” | czas jako relacja zegarów (zmiany 3 i 4, HRCM) | brak liczby (O2 tylko dla pyłu) |
| czas życia czarnej dziury | G²M³/(ħc⁴) | 3840π (M/m_P)⁴ tyknięć Comptona (E5) | prostszy zapis, ta sama fizyka |

**Rekomendacja: energia próżni** (czerwone pole Λ). Uczciwie: wyjaśnia, dlaczego energia próżni nie jest gigantyczna, a nie, dlaczego Λ ma obserwowaną wartość.

**Tabela Pauliego dla pustego pola** (jaka niezmienniczość ustaliłaby pole i czego by wymagała):

| Pole | Niezmienniczość | Czego wymaga | Status |
|---|---|---|---|
| θ_QCD | Peccei–Quinn | aksjon | nie znaleziony |
| masy neutrin | łamanie liczby leptonowej | ciężkie neutrina | niepotwierdzone |
| masy i kąty zapachowe | symetria zapachów (SEED E6–E8) | kąty, uporządkowanie neutrin | czeka na JUNO, DUNE |
| α_s | unifikacja | mieszkańcy pustyni | zawodzi w MS |
| m_H | niezmienniczość skali przy M_Pl | m_t = 170,97 GeV | 2,1σ |
| Λ | przesunięcie energii próżni | zamknięta przestrzeń | do zmierzenia |

## 6. FOUNDATION(SEED)

**Pomysł.** FOUNDATION przestaje być warunkiem, a staje się funkcją: bierze ziarno, ustawia sprzężenia w wierzchołku zgodnie z warunkami i puszcza bieg w dół.

$$
O(\mu) = \Phi_{M_{Pl}\to\mu}\big[\,\mathrm{FOUNDATION}(\mathrm{SEED})\,;\ D\,\big]
$$

- **SEED:** liczby, których warunki w wierzchołku nie ustalają (prawdziwe wolne wejścia);
- **FOUNDATION:** zamienia ziarno w pełny zestaw sprzężeń przy M_Pl;
- **Φ:** bieg ze skalą (silnik SEED);
- **D:** zawartość pustyni, przez którą bieg przechodzi.

To jest „Universe = Execute(K, λ)” z `docs/seed-function.md`.

**Kluczowe spostrzeżenie.** β = 0 oznacza „nic się nie zmienia ze skalą”. FOUNDATION jest więc niezmienniczością skali w wierzchołku, czyli zmianą 5 z ToO w punkcie Plancka. To idea asymptotycznego bezpieczeństwa (punkt stały = niezmienniczość skali), z którego pochodzi sprawdzony wiersz E5 w SEED.

## 7. Pięć iteracji FOUNDATION(SEED)

| Iteracja | Co | Bilans wejść |
|---|---|---|
| 1 | dzisiejsze FOUNDATION: λ = 0 (F1); β_λ = 0 (F2) nic nie dodaje (dessert P10) | 28 → 27 |
| 2 | pełny punkt stały z grawitacją (Eichhorn i Held, arXiv:1707.01107, 1803.04027): odtwarzają masy topu i bottomu oraz sprzężenie hiperładunku, przy wybranych parametrach grawitacji; pierwsza wersja dawała top ≈ 181 GeV | ~4 przewidziane, 2 nowe (f_g, f_y): zysk ~+2 |
| 3 | przeformułowanie: sprzężenia **istotne** (trzeba je podać) i **nieistotne** (przewidziane); puste pole = dim(SEED) = liczba kierunków istotnych | obiekt matematyczny, który da się policzyć |
| 4 | pustynia: bieg z wierzchołka przechodzi przez D, więc masa topu testuje jednocześnie punkt stały i pustynię; AVED i punkt stały trzeba liczyć razem | łączy SEED, dessert i AVED |
| 5 | granica: punkt stały nie ustala małych Yukaw; ~13 liczb zapachowych zostaje dla symetrii zapachów (SEED E6–E8) | realnie 33 → ~26–28 |

**Uczciwy bilans:** to nie rozwiąże wszystkiego. To największy uczciwy krok w pionie na wykresie z sekcji 2.

## 8. Plan: następna iteracja SEED

1. Przeczytać w całości Eichhorn i Held (arXiv:1707.01107, arXiv:1803.04027), z zapisanym poziomem czytania.
2. **Bramka:** silnik SEED z ich wyrazami grawitacyjnymi powyżej M_Pl odtwarza ich opublikowany punkt stały, zanim cokolwiek nowego zostanie odczytane.
3. Policzyć liczbę kierunków istotnych: Model Standardowy z grawitacją, potem z kolejnymi mieszkańcami z rejestru dessert.
4. Zapieczętować przewidywanie masy topu i Higgsa jako nowy wiersz w SEED, przed porównaniem z pomiarem.
5. Osobno: energia próżni w ToO (wymóg zamkniętej przestrzeni) jako pierwszy „mały problem”, i tabela Pauliego jako lista zakładów dla pustego pola.

## 9. Źródła

- Eichhorn A., Held A., *Top mass from asymptotic safety*, arXiv:1707.01107 (abstrakt i fragmenty przeczytane 8.12.2026).
- Eichhorn A., Held A., *Mass difference for charged quarks from asymptotically safe quantum gravity*, arXiv:1803.04027 (abstrakt).
- Eichhorn A., Held A., ALPS 2019, arXiv:1907.05330 (fragment: asymptotyczne bezpieczeństwo jako realizacja niezmienniczości skali).
- SEED: `docs/seed-function.md`, `docs/classification.md`, `src/seed/ledger.py`, `experiments/2026-12-07-iter134/rge134.py`, `data/pdg-2024/values.md`.
- THEORY-OF-OBJECTIVITY: `README.md`, `docs/bridges.md`, `docs/translation.md`.
- dessert: `README.md`, `OWNER.md` (P3–P12).

## 10. Na chłopski rozum

Policzyliśmy 13 znanych związków między stałymi natury i porównaliśmy je z tysiącami przypadkowych wzorów: dobrze trzyma się tylko jeden, i ten znano już wcześniej. Narysowaliśmy, gdzie stoi fizyka: w stronę „bez uprzywilejowanego punktu widzenia” doszliśmy daleko, w stronę „wszystko z jednej liczby” prawie wcale. Z 33 liczb, które trzeba wpisać ręcznie, 22 nie mają żadnego wyjaśnienia. Historia odkryć mówi, że nowe rzeczy przewidywano zawsze z założenia, że coś się nie zmienia. FOUNDATION z SEED jest właśnie takim założeniem: w punkcie Plancka nic się nie zmienia ze skalą. Jeśli je dokończyć, wyliczy kilka liczb (top, Higgs), ale nie małe masy i kąty. Następny krok to policzyć, ile liczb naprawdę zostaje, i zacząć od mniejszej zagadki: energii próżni.
````

### `ODWROCONA-CEREMONIA-2026-12-08.md`

````markdown
# Odwrócona ceremonia: dekoder SEED czytany od dołu

*2026-12-08. Kontynuacja FOUNDATION-SEED-2026-12-08.md. Liczby z sekcji 4 policzone na przebiegu RG z iteracji 134 (`rge134.py`, trzy pętle, $g_1,g_2,g_3,y_t,\lambda_H$, od 173.34 GeV do $M_{Pl}=1.22\times10^{19}$ GeV).*

## 0. Co odwracamy

Dotąd zależność szła z góry na dół:

$$\text{SEED} \xrightarrow{\ \text{FOUNDATION}\ } s_{UV} \xrightarrow{\ \Phi_{M_{Pl}\to\mu}\ } g(\mu) \xrightarrow{\ R\ } O .$$

Ziarno i warunek w punkcie Plancka są wejściem. Pomiary $O$ są wyjściem. Odwrócenie oznacza, że **pomiary stają się wejściem, a FOUNDATION staje się testem**, nie założeniem. Odwracamy też drugą zależność: „generator implikuje mosty” zamieniamy na pytanie, kiedy mosty implikują generator.

## 1. Ceremonia w przód, zapisana formalnie

| Element | Symbol | Znaczenie |
| --- | --- | --- |
| przestrzeń ziaren | $\mathcal S \subset \mathbb R^n$ | wartości sprzężeń przy $M_{Pl}$ ($n=5$ w sektorze $g_1,g_2,g_3,y_t,\lambda_H$; 33 w pełnym inwentarzu) |
| klucz | $F:\mathcal S\to\mathbb R^k$ | warunki FOUNDATION, np. $F_1=\lambda_H$, $F_2=\beta_{\lambda_H}$ |
| rozmaitość klucza | $\mathcal M_F=\{s:F(s)=0\}$ | wymiar $n-k$, jeśli warunki są niezależne ($\operatorname{rank}\,\partial F = k$) |
| kanał | $\Phi^{D}_{M_{Pl}\to\mu}$ | przepływ RG przez pustynię; $D$ = nieznane progi i nowa fizyka |
| odczyt | $R$ | przejście od sprzężeń do mas biegunowych i stosunków |
| koder (generator) | $G = R\circ\Phi^D\circ\iota_F$ | $\iota_F$ = zanurzenie $\mathcal M_F\hookrightarrow\mathcal S$ |

Generator działa na rozmaitości wymiaru $n-k$, a pomiarów jest $n$. Jego obraz $G(\mathcal M_F)$ ma więc kowymiar $k$ w przestrzeni obserwabli. **Liczba przewidywań to $k$.** Każde przewidywanie jest mostem $B_j(O)=0$, czyli równaniem obrazu.

## 2. Ceremonia odwrócona

Przepływ RG w przestrzeni sprzężeń to rozwiązanie równania różniczkowego zwyczajnego $\mu\,dg/d\mu=\beta(g)$. Takie rozwiązanie jest dyfeomorfizmem, więc odwrotność istnieje dokładnie:

$$\Phi_{\mu\to M_{Pl}} = \Phi_{M_{Pl}\to\mu}^{-1}.$$

Numerycznie: $J_{\downarrow}J_{\uparrow}=I$ z dokładnością $1.5\times10^{-8}$.

Dekoder:

$$E = \Phi^{D}_{\mu\to M_{Pl}}\circ R^{-1}:\ O\ \mapsto\ \hat s_{UV}.$$

Klucz przestaje być wejściem i staje się **resztą**:

$$\rho(O;D) = F\bigl(E(O)\bigr) \in \mathbb R^k .$$

FOUNDATION jest prawdziwe, gdy $\rho = 0$ w granicach błędu. Dla $F_1=\lambda_H$ ta reszta to dokładnie miernik z projektu dessert: $\rho_1=\lambda_H(M_{Pl})=\lambda_{SM}(M_{Pl})+D$. **Odwrócona ceremonia już istnieje: to jest pustynia.** SEED to koder, dessert to dekoder.

### Co dekoder widzi z $D$

Gdy $D$ jest małe, $\rho \approx \rho_{SM} + \partial_s F\cdot\delta s_D$. Z $k$ reszt da się odczytać tylko rzut $D$ na $k$ kierunków, które widzi klucz. Przy jednym warunku $F_1$ to jedna liczba. Dlatego w dessert $D$ jest skalarem, a studia P1–P12 mogą rozróżniać modele tylko przez ten jeden rzut. Do rozróżnienia więcej trzeba więcej warunków, i P13 (bieg sprzężeń cechowania jako drugi miernik) jest właśnie drugim kierunkiem.

## 3. Gdzie odwrócenie kosztuje: trzy kanały

Blisko punktu stałego przepływ się linearyzuje:

$$\delta g(\mu)=\sum_a c_a\,v_a\Bigl(\frac{\mu}{M_{Pl}}\Bigr)^{-\theta_a}.$$

Tutaj $\theta_a$ to wykładniki krytyczne; dla operatora wymiaru $d$ klasycznie $\theta = 4-d$. W dół (od $M_{Pl}$ do $\mu$) kierunek mnoży się przez $(M_{Pl}/\mu)^{\theta}$. W górę mnoży się przez odwrotność. Ta sama macierz Jacobiego daje więc dwa przeciwne problemy:

| Kanał | $\theta$ | W dół (koder) | W górę (dekoder) | Przykład |
| --- | --- | --- | --- | --- |
| istotny | $>0$ | wzmocnienie $(M_{Pl}/\mu)^{\theta}$: **dostrajanie** | ściśnięcie: wartość UV ustalona absurdalnie precyzyjnie | $m_H^2$: $\theta=2$, $(M_{Pl}/m_H)^2\approx10^{34}$; $\Lambda$: $\theta=4$, $(M_{Pl}/2.3\,\text{meV})^4\approx10^{123}$ |
| marginalny | $\approx0$ | logarytmy, czynniki rzędu 1–40 | dobrze postawiony | $g_i$, $y_t$, $\lambda_H$ (liczby niżej) |
| nieistotny | $<0$ | tłumienie $(\mu/M_{Pl})^{d-4}$: **odsprzężenie** | wzmocnienie błędu $10^{34}$ dla $d=6$: **nie do odczytania** | operatory wymiaru 6 i wyżej |

Z tego wynika symetria, którą da się wypowiedzieć jako twierdzenie o linearyzacji:

> **Przewidywalność w przód ⇔ niewykonalność odczytu w tył.** Kierunek nieistotny daje przewidywanie przy niskiej energii właśnie dlatego, że niska energia nic o nim nie mówi. Kierunek istotny jest wolnym parametrem w dół, ale w górę wyznacza się go z ogromną precyzją. Problem hierarchii i niemożność odtworzenia fizyki Plancka to ta sama macierz Jacobiego, czytana w dwie strony.

To samo z innej strony: liczba wolnych parametrów teorii (puste pole) to liczba kierunków istotnych, a liczba przewidywań to liczba kierunków nieistotnych, które FOUNDATION zamraża. Odwrócenie zamienia te dwie liczby rolami, ale ich suma się nie zmienia.

## 4. Liczby: sektor marginalny jest odwracalny

Macierz Jacobiego przepływu w dół, $J_\downarrow=\partial x_{IR}/\partial x_{UV}$, ze zmiennymi $x=(g_1^2,g_2^2,g_3^2,y_t^2,\lambda_H)$, wiersze IR, kolumny UV:

$$J_\downarrow=\begin{pmatrix}0.319&-0.001&-0.007&0.000&0\\-0.000&2.692&-0.039&0.001&0\\-0.003&-0.041&33.74&0.020&0\\0.118&1.024&17.52&2.840&0.007\\0.020&0.077&3.055&1.248&0.736\end{pmatrix}$$

- Wartości osobliwe: 38.2, 3.21, 2.35, 0.66, 0.32. Wskaźnik uwarunkowania 120, wyznacznik 60.
- Wniosek: **pustynia nie kasuje informacji o pięciu sprzężeniach marginalnych.** Dekoder jest dobrze postawiony. Najgorszy kierunek traci czynnik około 120, a nie $10^{34}$.
- Quasi-punkt stały Pendletona–Rossa widać jako ściśnięcie: $y_t(M_{Pl})$ od 0.38 do 1.0 (×2.6) daje $y_t(m_t)$ od 0.934 do 1.219 (×1.3); od 1.0 do 2.0 daje już tylko od 1.219 do 1.281. Duże $y_t$ w UV jest nieczytelne z IR. Przy obecnej wartości (0.38) ściśnięcie jest jeszcze łagodne.

Czułość miernika z dessert:

$$\frac{\partial\lambda_H(M_{Pl})}{\partial y_t(m_t)}=-1.13,\qquad \frac{\partial\lambda_H(M_{Pl})}{\partial\lambda_H(m_t)}=1.36 .$$

Przybliżenie $y_t\propto M_t$ daje około $-0.0061$ na GeV masy topu. Błąd $\sigma(M_t)=0.29$ GeV przenosi się więc na około 0.0018 w $\lambda_H(M_{Pl})$. To praktycznie budżet $B=0.0019$ z dessert. Różnica $172.57-170.8=1.8$ GeV daje około 0.011, czyli tyle, ile wynosiło $\lambda_H(M_{Pl})$ w iteracji 134. **Budżet pustyni to błąd masy topu przeniesiony dekoderem w górę.** Wartość $\lambda_H(M_{Pl})=-0.0144$ w tym przebiegu różni się od $-0.0106$ z iteracji 134, bo tutaj skala końcowa to $1.22\times10^{19}$ GeV. Zależy ona od tego, którą masę Plancka przyjąć.

## 5. Odwrócenie drugiej zależności: kiedy mosty dają generator

W przód: generator $G$ ⇒ wszystkie mosty $B_j(O)=0$, $j=1..k$.

W tył: zestaw mostów $\{B_j\}$ wyznacza generator tylko wtedy, gdy spełnione są trzy warunki:

1. **Niezmienniczość względem RG.** Zbiór $\{B=0\}$ musi być rozmaitością niezmienniczą przepływu: $\mathcal L_\beta B_j = \sum_i \beta_i\,\partial_i B_j = 0$ na $\{B=0\}$. Dla mostu postaci $g_i=f_i(\lambda)$ to dokładnie równanie redukcji Zimmermanna $\beta_i=\beta_\lambda f_i'$. Most, który zachodzi przy jednej skali, a nie spełnia tego warunku, to zbieg okoliczności przy skali $\mu^*$, a nie generator.
2. **Zgodność.** Różniczki $dB_j$ muszą być liniowo niezależne na całym zbiorze, a jego przecięcia z $\mathcal S$ nie mogą być puste. Wtedy jest to rozmaitość wymiaru $n-k$, którą można sparametryzować ziarnem.
3. **Liczenie.** Wymiar ziarna wynosi $n-k$. Każdy most wnosi co najwyżej jedno przewidywanie.

Bateria mostów z 2026-12-08 czytana tą miarą:
- Gatto–Sartori–Tonin ($\sqrt{m_d/m_s}=|V_{us}|$) jest w przybliżeniu niezmiennicza (stosunki mas lekkich kwarków biegną razem, $V_{us}$ prawie nie biegnie). Spełnia warunek 1, więc to jedyny kandydat na fragment generatora.
- b–τ i Georgi–Jarlskog przecinają 1 przy jednej skali, ale $\mathcal L_\beta B\neq0$. Nie podnoszą się do generatora.
- 26% losowych stosunków przecina 1 gdzieś po drodze. To liczbowa miara warunku 1: zbiegi przy jednej skali są tanie, a niezmienniczość nie.

## 6. Cała ceremonia w obu kierunkach

| Rola | W przód (SEED) | W tył (dessert) |
| --- | --- | --- |
| wejście | ziarno $s\in\mathcal M_F$ | pomiary $O\pm\Sigma_O$ |
| klucz | $F(s)=0$ narzucone | $\rho=F(E(O))$ zmierzone |
| kanał | $\Phi^D$ w dół | $(\Phi^D)^{-1}$ w górę |
| szum kanału | nieznane $D$ | ten sam, widoczny tylko jako rzut na $\partial F$ |
| suma kontrolna | mosty $B_j(O)=0$ | $\mathcal L_\beta B=0$ (czy most w ogóle może być kluczem) |
| niepewność | $\Sigma_O=J\Sigma_sJ^{T}$ | $\Sigma_s=J^{-1}\Sigma_OJ^{-T}$ |
| podpis (test uczciwości) | przewidywanie spoza dopasowania | reszta $\rho$ zapieczętowana przed nowym pomiarem $M_t$ |
| informacja tracona | nic w sektorze marginalnym | kierunki nieistotne, wzmocnienie $\sim10^{34}$ |

Rozkład a posteriori dekodera z FOUNDATION jako miękkim priorem:

$$p(s\mid O)\ \propto\ \exp\Bigl[-\tfrac12\bigl(O-G_D(s)\bigr)^{T}\Sigma_O^{-1}\bigl(O-G_D(s)\bigr)\Bigr]\ \exp\Bigl[-\tfrac{\|F(s)\|^2}{2\tau^2}\Bigr]\,p(D).$$

Przy $\tau\to0$ to ceremonia w przód (klucz twardy). Przy $\tau\to\infty$ to czysty dekoder (klucz tylko mierzony). Czynnik Bayesa między tymi granicami to ilościowa odpowiedź na pytanie, czy FOUNDATION jest prawdą.

## 7. Poprawki i co jest znane

- **Popraw mnie, jeśli tak myślisz:** odwrócenie samego biegu sprzężeń niczego nie zmienia fizycznie, bo równanie przepływu jest odwracalne. Nieodwracalne jest wilsonowskie całkowanie modów (twierdzenia c i a: Zamolodchikov 1986, Komargodski–Schwimmer 2011). To dlatego kierunki nieistotne giną. Sektor pięciu sprzężeń odwraca się bez straty.
- Utrata informacji w kierunkach nieistotnych to twierdzenie o odsprzężeniu (Appelquist–Carazzone 1975), nie nowy wynik.
- Dostrajanie jako czułość $\partial\ln O/\partial\ln s$ to miara Barbieriego–Giudice (1988). Tabela z sekcji 3 przepisuje ją w języku kodera i dekodera.
- Bieg „w górę” od pomiarów to standardowa analiza stabilności próżni (Buttazzo i in. 2013). Nowe jest tylko ujęcie: FOUNDATION jako klucz, dessert jako jego dekoder, mosty jako sumy kontrolne z warunkiem $\mathcal L_\beta B=0$.

## 8. Co da się policzyć dalej

1. Dołożyć do $J$ jeden operator wymiaru 6 (np. $|H|^6/M^2$) i pokazać liczbowo wartość osobliwą rzędu $10^{-34}$. To domyka tabelę z sekcji 3 rachunkiem, a nie tylko szacunkiem.
2. Policzyć $\mathcal L_\beta B$ dla każdego mostu z baterii przy trzech pętlach i ułożyć je według niezmienniczości, a nie według trafienia przy jednej skali.
3. Dla P13 policzyć drugi wiersz $\partial F$ (warunek cechowania) i sprawdzić, czy razem z $F_1$ daje rząd 2. Wtedy $D$ przestaje być skalarem.
4. Policzyć czynnik Bayesa z sekcji 6 dla $F_1$ i $F_2$ na obecnych danych $M_t$, $\alpha_s$, $M_H$.

## Na chłopski rozum

Dotąd było tak: wkładasz ziarno na górze, puszczasz w dół przez pustynię i patrzysz, co wychodzi. Odwrotnie: bierzesz to, co zmierzyliśmy na dole, i puszczasz w górę, a FOUNDATION przestaje być założeniem i staje się sprawdzianem. Okazuje się, że to już robisz: projekt pustyni jest właśnie tym odwróconym dekoderem. Rachunek mówi trzy rzeczy. Pięć głównych sprzężeń da się bez problemu odczytać w górę; pustynia ich nie zamazuje. Drobne, wysokoenergetyczne szczegóły fizyki Plancka są zamazane mniej więcej $10^{34}$ razy i nikt ich z dołu nie odczyta; to dlatego teoria może cokolwiek przewidzieć. A twój budżet 0.0019 to po prostu błąd masy topu przeniesiony w górę. Most między liczbami staje się prawdziwą regułą tylko wtedy, gdy trzyma się przy każdej energii, a nie przy jednej przypadkowej.

---

## Iteracja 2 (20:34)

**Operator wymiaru 6.** $c_6|H|^6/M_{Pl}^2$ zmienia $\lambda_H$ przy niskiej energii o $\delta\lambda\sim c_6\,v^2/M_{Pl}^2\approx4\times10^{-34}\,c_6$. Szósta wartość osobliwa macierzy Jacobiego to około $10^{-34}$, a uwarunkowanie rośnie ze 120 do około $10^{35}$. Szacunek z sekcji 3 się potwierdza.

**Niezmienniczość mostów** (jedna pętla, $t=\ln\mu$, jednostki $1/16\pi^2$):

| Most | $\mathcal L_\beta B$ | Przy $m_t$ | Przy $M_{Pl}$ | Niezmienniczy? | $B=0$? |
| --- | --- | --- | --- | --- | --- |
| GST $\sqrt{m_d/m_s}=\lvert V_{us}\rvert$ | $O(y_b^2,y_c^2)$ | $\sim10^{-6}$ | $\sim10^{-6}$ | tak | tak |
| Koide (leptony) | $O(y_\tau^2)$ | $\sim10^{-6}$ | $\sim10^{-6}$ | tak | nie (0.18%) |
| b–τ | $-\tfrac32y_t^2-8g_3^2+2g_1^2$ | −0.075 | −0.009 | nie | — |
| Georgi–Jarlskog $m_s/m_\mu$ | $-8g_3^2+2g_1^2$ | −0.066 | −0.007 | nie | — |
| $g_1=g_2$ | $\propto b_1g_1^4-b_2g_2^4$ | ≠0 | ≠0 | nie | — |

**Wynik strukturalny.** Na poziomie jednej pętli przepływ działa na masy jako mnożenie przez czynnik zależny tylko od ładunków cechowania. Most jest więc niezmienniczy wtedy i tylko wtedy, gdy zależy od stosunków mas o tych samych ładunkach (u/c/t, d/s/b, e/μ/τ) oraz od kątów mieszania, z dokładnością do poprawek Yukawy. To dokładnie około 13 liczb zapachu. **Generator złożony z mostów może istnieć tylko w sektorze zapachu.** Sprzężenia cechowania, $\lambda_H$, $y_t$ i stosunki między różnymi ładunkami mogą być ustalone tylko przez warunek w punkcie (FOUNDATION), a nie przez most.

**Bilans po dwóch iteracjach.**
- Sektor marginalny: dekodowalny, uwarunkowanie około 120. FOUNDATION daje tu co najwyżej $k$ przewidywań w punkcie ($F_1$, $F_2$).
- Sektor zapachu: jedyne miejsce na niezmiennicze mosty. Jeden działa (GST), jeden jest niezmienniczy, ale chybia (Koide).
- Sektor istotny ($m_H^2$, $\Lambda$): wolne parametry w dół, dostrajanie $10^{34}$ i $10^{123}$.
- Sektor nieistotny: niedekodowalny, $10^{-34}$.

**Następny krok:** grupy symetrii zapachu, których niezmienniki dają GST (np. tekstury Fritzscha, $U(2)$). Policzyć, ile z 13 liczb zapachu każda z nich zamienia w mosty, i porównać to z kontrolami losowymi.

---

## Iteracja 3 (20:35): przeszukanie sektora zapachu

**Przestrzeń.** 9 stosunków mas w obrębie sektora ładunku (u/c, c/t, u/t, d/s, s/b, d/b, e/μ, μ/τ, e/τ) × 10 wielkości mieszania (moduły CKM, $|V_{ub}/V_{cb}|$, $|V_{td}/V_{ts}|$, $\sin\theta_{12,13,23}$ PMNS) × 7 potęg ($\tfrac14,\tfrac13,\tfrac12,\tfrac23,1,\tfrac32,2$) = **630 kandydatów** na niezmienniczy most. Dane: FLAG ($m_s/m_{ud}=27.23$, $m_u/m_d=0.465$, $m_c/m_s=11.768$, $m_b/m_c=4.577$), PDG 2024 (CKM, masy leptonów), NuFIT 6.0 (NO), $m_c/m_t$ przy $m_t$ przybliżone jako 0.62/162.5.

**Wynik.**

| Próg $\lvert R-1\rvert$ | Trafienia | Oczekiwane przypadkiem |
| --- | --- | --- |
| 0.5% | 2 | 0.66 |
| 5% | 5 | ~6.6 |

- Trafienia poniżej 0.5%: $\sqrt{m_d/m_s}=\lvert V_{us}\rvert$ (R = 0.998, GST) oraz $m_c/m_t=\lvert V_{ub}\rvert$ (R = 0.999).
- Prawdopodobieństwo co najmniej dwóch trafień przypadkiem: $P(\ge2\mid0.66)\approx0.14$.
- Drugie trafienie jest pozorne, bo błędy wejść są rzędu 3–5% ($m_c(m_t)$, rozbieżność inkluzywne/ekskluzywne w $V_{ub}$). Także GST przy realnym błędzie $m_s/m_d$ (~1.3%) jest mniej ostre, niż wygląda.

**Poprawka do iteracji wcześniejszych:** p ≈ 0.0003 dla GST z baterii mostów to p dla jednej relacji wskazanej z góry. Po uwzględnieniu przeszukania całej przestrzeni zapachu same liczby nie wyróżniają GST. Broni się ona tylko teoretycznym powodem: zerem w elemencie (1,1) macierzy mas kwarków dolnych (Weinberg 1977, Fritzsch 1977).

**Znane symetrie zapachu na tych samych danych:**

| Model | Most | R | Status |
| --- | --- | --- | --- |
| Fritzsch, 6 zer | $\lvert V_{cb}\rvert=\lvert\sqrt{m_s/m_b}-\sqrt{m_c/m_t}\rvert$ | ≥ 1.8 | wykluczony (znane) |
| minimalne $U(2)$ | $\lvert V_{ub}/V_{cb}\rvert=\sqrt{m_u/m_c}$ | 0.48 | wykluczony (znane) |
| minimalne $U(2)$ | $\lvert V_{td}/V_{ts}\rvert=\sqrt{m_d/m_s}$ | 1.09 | odchylenie ~9% |
| zero (1,1) w sektorze d | GST | 0.998 | przeżywa |

**Bilans.** W sektorze zapachu jest jedno uzasadnione zero tekstury i dokładnie jeden most. Proste symetrie, które dawałyby więcej mostów, są wykluczone. Tekstury z czterema zerami przeżywają, ale mają tyle parametrów, ile obserwabli, więc niczego nie przewidują.

**Następny krok:** policzyć dokładnie liczbę przewidywań tekstur z 4 zerami (Xing–Zhang) i modeli z modularną symetrią zapachu (Feruglio 2017), w których same stosunki mas wynikają z jednego modułu τ. To jest ten sam schemat co FOUNDATION: jeden „punkt” w przestrzeni modułów ustala wiele liczb.

---

## Iteracja 4 (20:57): FOUNDATION = World / dekodery

$\text{World}=\mathcal D\bigl(\text{SEED}(\text{FOUNDATION})\bigr)$, gdzie $\mathcal D$ to wszystkie dekodery: jednostki, zegar, etykiety, współrzędne, skala RG (pięć zmian opisu z ToO) oraz odczyt $R$. Tworzą one grupę (półgrupę) $\mathcal G$. Odwrócenie:

$$\boxed{\ \text{FOUNDATION}=\text{World}/\mathcal G=\{\,I:\ I(g\cdot w)=I(w)\ \ \forall g\in\mathcal G\,\}\big|_{w=\text{World}}\ }$$

FOUNDATION to niezmienniki świata względem wszystkich dekoderów. SEED to cięcie $\sigma:\text{World}/\mathcal G\to\text{World}$, czyli wybór reprezentanta (skala $M_{Pl}$, jednostki). Nie jest to zwykła funkcja odwrotna, bo kierunki nieistotne giną w ilorazie i FOUNDATION ich nie zawiera.

**Rachunek wymiarów.** 33 wejścia − 2 jednostki ($v$, $G$) − 1 (pozycja na trajektorii RG, transmutacja wymiaru) = 30 współrzędnych niezmienniczych. Warunki FOUNDATION to równania na te współrzędne, a każde niezależne równanie daje jedno przewidywanie.

**Niezmiennicze współrzędne policzone na danych:**

| Niezmiennik | Wartość | FOUNDATION chce | Stan |
| --- | --- | --- | --- |
| $\Delta_{123}=(b_2-b_3)\alpha_1^{-1}+(b_3-b_1)\alpha_2^{-1}+(b_1-b_2)\alpha_3^{-1}$ (jedna pętla) | −40.5 ± 0.5 | 0 (unifikacja) | ~80σ od zera; to niezmiennicza postać „77σ” |
| trajektoria $\lambda_H$ styczna do zera ($\min_\mu\lambda_H=0$) | $\min\lambda_H=-0.0147$ przy $\mu^*=2.8\times10^{17}$ GeV | 0 | spełnione dla $M_t\approx170.2$ GeV, $\mu^*=4.3\times10^{17}$ GeV |
| GST $\sqrt{m_d/m_s}/\lvert V_{us}\rvert$ | 0.998 | 1 | spełnione |
| faza $\varphi$ trójkąta lekkich kwarków | 85 ± 2° | — | zgodna z $\alpha=84.1^{+4.5}_{-3.8}$° (HFLAV) |
| Koide, masy biegunowe / biegnące | $1-9\times10^{-6}$ / $1+1.7\times10^{-3}$ | 1 | trzyma tylko na biegunowych |

**Co ukrywały wyniki negatywne:**
1. $F_2$ ($\beta_\lambda=0$) jest automatyczne w minimum, więc nie jest warunkiem. Niezmiennicza treść FOUNDATION to jeden warunek: trajektoria dotyka zera. Skala dotknięcia $\mu^*$ staje się wtedy wyjściem: wychodzi $4.3\times10^{17}$ GeV, czyli około $0.18\,M_{Pl}^{\text{red}}$. Odniesienie do $M_{Pl}$ znika z założenia i staje się sprawdzianem.
2. Koide trzyma na biegunowych z dokładnością $10^{-5}$, a łamią go poprawki QED. Sumino (arXiv 0812.2090, 0812.2103) skasował je bozonami cechowania rodzin przy 10²–10³ TeV. Porażka Koide na masach biegnących wskazuje więc konkretnego mieszkańca pustyni (kandydat dla dessert i AVED).
3. Kąty CKM 3. rodziny biegną przez $y_t$ (czynnik 1.13 do $M_{Pl}$); $m_c/m_t$ biegnie w drugą stronę (0.885). Niezmiennicze są $V_{us}$, $V_{ub}/V_{cb}$, $V_{td}/V_{ts}$ i faza $\varphi$ (Fritzsch–Xing, hep-ph/9802444). Iteracja 2 to upraszczała.
4. Tekstura sektora d działa (GST, $\varphi\approx\alpha$), tekstura sektora u zawodzi o czynnik około 2 ($V_{ub}/V_{cb}$; $\beta$ wychodzi 11° zamiast 22.6°). Asymetria górny/dolny sektor może być tym samym, co wyróżnia top ($y_t\sim1$, krytyczność). Na razie to hipoteza.

---

## Iteracja 5 (20:58): definicja bez uproszczeń

**Przestrzeń teorii.** $\mathcal T$ = funkcjonały efektywnego działania $\Gamma_k[\Phi]$ wszystkich pól $\Phi=(g_{\mu\nu},A^a_\mu,\psi,H,\dots)$, wszystkich operatorów zgodnych z symetriami, w skali obcięcia $k$.

**Prawo (K) – przepływ dokładny (Wetterich 1993):**
$$\partial_t\Gamma_k=\tfrac12\,\mathrm{STr}\Bigl[\bigl(\Gamma_k^{(2)}+\mathcal R_k\bigr)^{-1}\partial_t\mathcal R_k\Bigr],\qquad t=\ln k .$$

**Trajektorie zupełne** (z punktu stałego w UV):
$$\mathcal F=\Bigl\{\Gamma_\bullet:\ \partial_t\Gamma_k=W[\Gamma_k],\ \lim_{k\to\infty}\tilde\Gamma_k=\tilde\Gamma^*\Bigr\}\ \cong\ W^u(\tilde\Gamma^*),\qquad \dim W^u=n_{\text{rel}},$$
($\tilde\Gamma$: zmienne bezwymiarowe, $W^u$: rozmaitość niestabilna = kierunki istotne).

**Dekodery = grupa zmian opisu:**
$$\mathcal G=\underbrace{\mathrm{Diff}(\text{pola})}_{\text{redefinicje, op. redundantne}}\ \ltimes\ \underbrace{(\mathcal G_{\text{cech}}\rtimes\mathrm{Diff}(M))}_{\text{BRST, współrzędne, zegar}}\ \times\ \underbrace{\mathrm{Sch}}_{\mathcal R_k,\ \overline{MS},\dots}\ \times\ \underbrace{\mathbb R_+}_{\text{jednostki}}\ \times\ \underbrace{U(3)^5}_{\text{baza zapachu}}\ \times\ \underbrace{S_n}_{\text{etykiety}}$$

**Świat** (uwaga: świat to także stan, nie tylko prawa):
$$\text{World}=\Bigl(\ \lim_{k\to0}\Gamma_k,\ \ \rho\ \Bigr),\qquad \rho = \text{stan/warunki początkowe kosmologii}.$$

**FOUNDATION (definicja dokładna):**
$$\boxed{\ \text{FOUNDATION}=\bigl[(\tilde\Gamma^*,\,c,\,\rho)\bigr]\in\bigl(W^u(\tilde\Gamma^*)\times\mathcal S_{\text{stan}}\bigr)\big/\mathcal G\ }$$

$c\in W^u$ to współrzędne kierunków istotnych.

Projekcja $\pi:\ \text{World}\mapsto\text{FOUNDATION}$ jest wiązką główną z grupą $\mathcal G$ (tam, gdzie $\mathcal G$ działa swobodnie). **SEED to cięcie lokalne** $\sigma$ tej wiązki. Globalne cięcie nie musi istnieć (przeszkoda typu Gribova), więc „jedno ziarno” może nie istnieć, nawet gdy FOUNDATION istnieje.

**Obserwable = funkcjonały $\mathcal G$-niezmiennicze:**
$$O\bigl(\pi(\text{World})\bigr):\ \ \text{macierz }S\text{ na powłoce, masy biegunowe, stosunki bezwymiarowe},\ \ \mathrm{Tr}(H_u^aH_d^b),\ \ J=\tfrac{\mathrm{Im}\det[H_u,H_d]}{2\,\Delta_u\Delta_d},\ \ H_q=Y_qY_q^\dagger$$
(pierścień niezmienników zapachu: Jenkins–Manohar 2009).

**Liczenie (dokładne):**
$$\#\text{przewidywań}=\dim\{O\}-n_{\text{rel}}-\dim\mathcal S_{\text{stan}}.$$

**Granice:** wzór jest ścisły jako definicja. Nie da się go policzyć bez przybliżeń (obcięcie $\Gamma_k$, wybór $\mathcal R_k$), a istnienie $\tilde\Gamma^*$ z grawitacją (bezpieczeństwo asymptotyczne) nie jest udowodnione. Wszystkie dotychczasowe rachunki (iteracje 1–4) to rzuty tej definicji: sektor marginalny, jedna do trzech pętli, $\mathcal G$ ograniczone do skali RG i bazy zapachu.

---

## Erratum (21:10)

Iteracje 1–4 liczyłem z punktem odniesienia Buttazzo i in. ($M_t=173.34$, $M_H=125.15$, $\alpha_s=0.1184$), a nie z punktem zmierzonym z iteracji 134 ($M_t=172.57$, $M_H=125.20$, $\alpha_s=0.1180$, funkcja `start()` w `crit134.py`). Stąd $\lambda_H(M_{Pl})=-0.0144$ zamiast $-0.0106$. Moje wyjaśnienie z iteracji 1 („różnica przez wybór $M_{Pl}$”) było błędne. Poprawione liczby (plakat FOUNDATION):
- styczność trajektorii do zera: $M_t=170.78$ GeV (było 170.2), $\mu^*=4.7\times10^{17}$ GeV $=0.19\,M_{Pl}^{\rm red}$ (było $4.3\times10^{17}$); dla $\alpha_s=0.1171$–$0.1189$: 170.40–171.15 GeV;
- minimum zmierzonej trajektorii: $\lambda_{\min}=-0.0109$ przy $3.5\times10^{17}$ GeV;
- czułość $\partial\lambda_H(M_{Pl})/\partial M_t=-0.0061$/GeV i budżet 0.0018 bez zmian;
- $\Delta_{123}=-40.6\pm0.5$.
Wnioski jakościowe (uwarunkowanie, mosty, zapach) nie zależą od tej zmiany.
````

### `H0-czy-mamy-wszystko-2026-12-08.md`

````markdown
# Czy mamy już wszystko? H0 przeciw mieszkańcowi pustyni

*2026-12-08, iteracja po P14. Liczby z przewidywań SEED (E1, E14), z P14 i ze źródeł podanych w tabelach. Rachunek współczynników Bayesa: komórka w notatniku Claude Science („H0 (empty desert) vs H1…”).*

## 1. Hipotezy

| | Treść | Co przewiduje |
| --- | --- | --- |
| **H0** | Model Standardowy aż do skali Plancka + jeden warunek FOUNDATION; luka 1.8 GeV to niepewność pomiaru | M_t,pole = 170.97 ± 0.48 GeV (E1; 171.15 z czteropętlowym QCD); m_t(m_t) = 161.44 ± 0.29 GeV (E14); \|D\| < B |
| **H1** | w pustyni żyje bozon, który podnosi λ o D ≈ +0.011 przed 3.8 × 10¹⁰ GeV (singlet ~TeV albo SMASH ~10¹⁰ GeV) | M_t zgodne z pomiarem; dla SMASH aksjon 50–200 µeV i r ≥ 0.004 |
| H2 | luka to wyłącznie definicja masy topu (Monte Carlo → biegun) | znika w pomiarze progowym |
| H3 | grawitacja ze sprzężeniem Higgsa z krzywizną ξ ~ 10⁸ | P14: jedyny wariant grawitacyjny, który zamyka lukę; bez innych śladów w tej analizie |

## 2. Zebrana wiedza (stan na grudzień 2026)

### Masa topu, każdą drogą

| Wyznaczenie | Wartość | Źródło |
| --- | --- | --- |
| bezpośrednie (masa Monte Carlo), PDG | 172.57 ± 0.29 GeV | PDG 2024 |
| bezpośrednie, kombinacja ATLAS+CMS Run 1 | 172.52 ± 0.33 GeV | PRL 132 (2024) 261902 |
| ATLAS, top o dużym pędzie poprzecznym | 172.95 ± 0.53 GeV | PLB 867 (2025) 139608 |
| biegunowa z przekrojów czynnych, PDG | 172.4 ± 0.7 GeV | PDG 2024 |
| biegunowa, globalny fit NNPDF (przybliżone N3LO, z poprawkami QED, EW i toponium) | **172.80 ± 0.26 GeV** | arXiv:2603.28865 (2026; czytane z abstraktu) |
| MS-bar z przekrojów czynnych, PDG | 162.5 +2.1 −1.5 GeV | PDG 2024 |
| niejednoznaczność bieguna (renormalon) | ≈ 110 MeV, plus ≈ 300 MeV od pięciu pętli wzwyż | Beneke i in., arXiv:1605.03609 |

### Stabilność i krytyczność

| Wynik | Wartość | Źródło |
| --- | --- | --- |
| warunek stabilności, metoda niezależna od cechowania | M_t < 171.2 ± 0.3 GeV | arXiv:1408.0292 |
| przy połączonych błędach M_t^σ i α_s stabilność wymaga przesunięcia < 2σ; masa MS-bar (~1 % błędu) wymaga 0.7σ | — | arXiv:2401.08811 |
| przewidywanie bezpieczeństwa asymptotycznego | M_t,pole ≈ 171 GeV | arXiv:1707.01107 |
| czas życia próżni | ≈ 10¹³⁹ lat; > 10⁵⁸ lat na 95 % | arXiv:1707.08124 |

### SMASH i aksjon

| Wynik | Wartość | Źródło |
| --- | --- | --- |
| masa aksjonu | 50–200 µeV | Tamarit, arXiv:1705.06951 |
| r i biegnięcie indeksu | r ≥ ≈ 0.004, α ≈ −7 × 10⁻⁴ | arXiv:1608.05414 |
| pokrycie haloskopami | ADMX i CAPP na czułości DFSZ tylko poniżej ~30 µeV; QUAX przy ~42 µeV (2025); ORGAN 63–67 i 107–112 µeV (wykluczona kogeneza ALP); powyżej ~40 µeV brak szerokich przeszukań na czułości aksjonu QCD | PRL 135 (2025) 211002; arXiv:2203.12152, 2310.00904 |

### Przyszły pomiar rozstrzygający

| Pomiar | Dokładność | Źródło |
| --- | --- | --- |
| skan progu tt̄ w e⁺e⁻ (FCC-ee) | statystycznie ~20 MeV; masa MS-bar ~50 MeV z teorią | JHEP 11 (2025) 020; arXiv:1703.01626 |

## 3. Iteracja: napięcie i współczynnik Bayesa przy każdym odczycie

H1 ma jeden wolny parametr, D, z rozkładem a priori płaskim w [0, 0.03] (bozony podnoszą λ). Kara Ockhama ≈ √(2π)·σ_D / 0.03, gdzie σ_D = σ_łączne × 0.0061 na GeV.

| Odczyt masy topu | z od H0 (E1) | z od H0 (E1, 4 pętle) | BF H1/H0 | bity |
| --- | --- | --- | --- | --- |
| Monte Carlo, PDG (+0.5 GeV na schemat) | 2.13 | 1.89 | 3.7 | 1.9 |
| Monte Carlo, ATLAS+CMS (+0.5) | 2.02 | 1.78 | 3.0 | 1.6 |
| biegunowa z przekrojów, PDG | 1.68 | 1.47 | 1.8 | 0.8 |
| **biegunowa, NNPDF 2026** | **3.35** | **3.02** | **77** | **6.3** |
| MS-bar z przekrojów (E14) | 0.69 | — | 1.0 | 0.0 |

Jeśli do wyniku NNPDF doliczyć jeszcze 0.3 GeV z szeregu biegun–MS-bar (Beneke i in.), napięcie spada do około 2.7–3.0σ.

## 4. Co z tego wynika

1. **Poprawka do mojej poprzedniej odpowiedzi.** Napisałem, że „przy najczystszym odczycie luka prawie znika”. To był odczyt najczystszy co do definicji (MS-bar), ale najmniej dokładny (±1.5–2.1 GeV). Najnowszy dokładny odczyt w dobrze zdefiniowanym schemacie (biegun z globalnego fitu, ±0.26 GeV) **zwiększa** napięcie do około 3σ. Sprzeczności między drogami nie ma: droga MS-bar jest po prostu za słaba, żeby cokolwiek rozstrzygnąć.
2. **Odpowiedź na „czy mamy wszystko” zależy dziś od jednego dekodera: odczytu masy topu.** Wszystkie dokładne odczyty (Monte Carlo, biegun z przekrojów) dają napięcie 2–3σ w tę samą stronę. Najmocniejszy daje około 6 bitów na korzyść mieszkańca pustyni, poniżej progu 10 bitów, którego używa SEED.
3. **H2 (sama definicja masy) słabnie.** Wynik biegunowy z przekrojów nie zależy od interpretacji masy Monte Carlo, a i tak leży wysoko. Zostaje niejednoznaczność bieguna, ~0.1–0.4 GeV, za mało na 1.8 GeV.
4. **H0 nie jest wykluczona.** 3σ z jednego, świeżego, jeszcze nieskonfrontowanego wyznaczenia (czytanego z abstraktu) to sygnał do śledzenia, a nie werdykt.
5. **Negatyw, który coś mówi.** Literatura stabilności (arXiv:2401.08811) liczy, ile trzeba przesunąć dane, żeby próżnia była stabilna; FOUNDATION żąda tego samego progu. Że te dwa pytania dają tę samą liczbę, to nie przypadek: krytyczność to granica stabilności. Każdy nowy pomiar M_t jest więc jednocześnie testem FOUNDATION i testem stabilności.

## 5. Co rozstrzygnie i w jakiej kolejności

| Kiedy | Pomiar | H0 | H1 (SMASH) |
| --- | --- | --- | --- |
| teraz–lata 30. | haloskopy w paśmie 50–200 µeV (MADMAX, ALPHA, ORGAN, QUAX) | brak sygnału nie przeszkadza | aksjon w paśmie |
| lata 30. | CMB: LiteBIRD, CMB-S4 | brak sygnału nie przeszkadza | r ≥ ~0.004 |
| przed nowym akceleratorem | kolejne wyznaczenia bieguna z przekrojów (Run 3) | powinny zejść w stronę 171 | zostają przy ~172.6–172.8 |
| po uruchomieniu FCC-ee lub podobnego | skan progu: m_t(m_t) do ~50 MeV | 161.44 ± 0.29 | wyżej |

## 6. Zalecenia dla repo

- **dessert P7:** dopisać wiersz wejściowy C (biegun z NNPDF 2026) jako poprawkę planu z datą, zamrożoną ponownie, i przeliczyć D. Spodziewany wynik: D ≈ +0.011 przy z ≈ 3. Przedtem przeczytać pracę w pełnym tekście (dziś tylko abstrakt).
- **SEED:** wpisać H0 jawnie jako hipotezę zerową; każdy scenariusz podaje bity względem niej. Dodać do E1 linię wyniku dla nowego wyznaczenia.
- **AVED:** priorytet dla SMASH (pasmo 50–200 µeV jest prawie nieprzeszukane na czułości QCD) oraz dla singletu przy ~TeV (|sin θ| = 0.037, poniżej obecnych limitów).
- **long-shot / missing-key:** bez zmian; jego najbardziej prawdopodobny wynik (tylko λ = 0) jest neutralny między H0 a H1.

## Na chłopski rozum

Zebrałem wszystkie dostępne pomiary masy topu. Te, które mierzą dokładnie, mówią zgodnie: top jest cięższy, niż wymaga warunek FOUNDATION, o 2–3 sigmy. Najnowszy, najdokładniejszy pomiar daje około 3 sigmy i lekko przechyla szalę w stronę nieznanej cząstki w pustyni. Poprawiam się więc: wcześniej napisałem, że przy najczystszym pomiarze luka znika, ale tamten pomiar jest po prostu za mało dokładny, żeby cokolwiek powiedzieć. Na razie nic nie jest rozstrzygnięte, bo próg odkrycia to 10 bitów, a mamy 6. Najszybciej rozstrzygnąć mogą eksperymenty szukające aksjonu w paśmie, które przewiduje SMASH, bo tam prawie nikt jeszcze nie szukał.
````

### `long-shot-PLAN-2026-12-08.md`

````markdown
# long-shot: zawężone przeszukiwanie brute force relacji FOUNDATION

*Plan projektu, 2026-12-08. Nazwa robocza `clickbytes/long-shot` („strzał z daleka”, bo zakładamy uczciwie, że najpewniej nic nie wygra z tłem). Alternatywy: `trial-and-error`, `sieve`. Nazwa to Twój wybór.*

---

## 0. Po co, w jednym akapicie

Wiemy już (P14), że do pełnego obrazu brakuje jednego elementu: reguły, która ustala stałe, a nie tylko je opisuje. Szukamy jej maszynowo, ale w dwóch małych, zamkniętych pudełkach, z klocków niezależnych od opisu. Każdy kandydat musi: (a) najpierw sam odkryć to, co znamy; (b) przegrać na fałszywych wszechświatach; (c) przewidzieć liczbę, której nie widział. To jest pytanie SEED z `docs/seed-function.md` §1 (argmin χ² + a·C(F) + b·R(F)), zrobione wreszcie wprost, ze wszystkimi bezpiecznikami.

## 1. Pytanie i hipoteza

**Pytanie.** Czy poza λ_H(μ\*) = 0 istnieje druga (trzecia…) krótka relacja między stałymi, zapisana w klockach z teorii grup, która przechodzi kontrole?

**Hipoteza H.** Istnieje co najmniej jedna relacja F ≠ λ, która:
1. trzyma się dla zmierzonych danych w granicach błędów;
2. jest niezmiennicza (nie dryfuje w oknie 10¹⁷–10¹⁹ GeV, ℒ_β F ≈ 0);
3. daje wynik w bitach powyżej 95. percentyla tła z fałszywych wszechświatów;
4. przewiduje ukrytą wielkość (M_t albo kąty CKM) bez ponownego dopasowania.

**Obalenie H.** Jeśli przy zamrożonym budżecie żaden kandydat nie spełnia 1–4, H jest odrzucona dla tej gramatyki. To też wynik: brakujący element nie jest krótkim wzorem z tych klocków, więc trzeba mechanizmu (cząstki z P14 lub AVED), a nie wzoru.

## 2. Na czym stoimy: wejścia z naszych repo

| Co | Skąd | Do czego |
| --- | --- | --- |
| silnik RG 3 pętle, `beta`, `run` | SEED `experiments/2026-12-07-iter134/rge134.py` | profil sprzężeń m_t → M_Pl |
| mapa wejść `start(M_t, M_h, α_s)` | SEED `experiments/2026-12-07-iter134/crit134.py` | Monte Carlo po błędach |
| FOUNDATION, E1 (170.97 ± 0.48), E14 (161.44 ± 0.29) | SEED `docs/foundation.md`, `docs/predictions.md` | kontrola pozytywna i cel poza próbą |
| zasada „każda liczba jest ziarnem” | SEED `docs/seed-function.md` §1 | dlaczego kara za długość i tło |
| miernik D, budżet B = 0.0019, rozkłady z P7 | dessert `CHARTER.md` §3, `studies/P7-meter/` | rozkład sprzężeń w μ\* |
| werdykt P14: grawitacja i V_eff oczyszczone, próg < 4×10¹⁰ GeV | dessert `studies/P14-decoders/REPORT.md` | okno μ\* i scenariusze D |
| drugi miernik (bieg cechowania) | dessert `studies/P13-gauge-meter/` | relacje z g_i to cel P13 |
| zmiany opisu, grupa 𝒢 | THEORY-OF-OBJECTIVITY `docs/theory.md`, `docs/theory-space.md` | gramatyka = niezmienniki 𝒢 |
| mosty i warunek ℒ_β B = 0 | THEORY-OF-OBJECTIVITY `docs/bridges.md`; bateria mostów (2026-12-08) | filtr niezmienniczości |
| odwrócona ceremonia, iteracje 1–5 | `inverse-ceremony/notes/ODWROCONA-CEREMONIA-2026-12-08.md` | uwarunkowanie, sektory |
| szkielet projektu | `clickbytes/research-boilerplate` | claims, decisions, questions, CI |

## 3. Co dokładnie szukamy: dwie zamknięte przestrzenie

### Przestrzeń A: relacje między pięcioma sprzężeniami (rdzeń FOUNDATION)

- **Zmienne:** x(μ) = (g₁², g₂², g₃², y_t², λ), g₁ w normalizacji SU(5).
- **Okno:** μ ∈ [10¹⁷, 1.22×10¹⁹] GeV. P14 pokazał, że przewidywanie jest tam stabilne (170.78–170.95 GeV).
- **Postać relacji:** F(x) = Σ_m c_m · m(x), gdzie m(x) to jednomiany stopnia ≤ 2 (21 sztuk, bez stałej). To ta sama struktura co jednopętlowe funkcje beta.
- **Współczynniki:** tylko ze zbioru 𝒞 = {±1, ±2, ±3, ±4, ±½, ±⅓, ±¾, ±4/3 (C_F), ±3 (C_A), ±41/10, ±19/6, ±7 (b_i), ±3/8, ±3/16, ±6 (z β_λ)}. Około 30 wartości, zamrożone w PLAN.md.
- **Złożoność:** C(F) = liczba niezerowych wyrazów + koszt współczynników (bity z długości zapisu). Najpierw ≤ 2 wyrazy, potem ≤ 3.
- **Liczebność:** ≤ 2 wyrazy: około 2×10⁵ kandydatów. ≤ 3 wyrazy: około 4×10⁷. Pełne wyliczenie, bez ewolucji.
- **Warunek trafienia:** reszta |F(x(μ))| < 2σ_F w całym oknie, gdzie σ_F to rozrzut F z Monte Carlo po błędach M_t, M_h, α_s (rozkłady z P7), przeniesiony do μ.
- **Filtr niezmienniczości:** max_okno |F| − min_okno |F| < σ_F. Relacja, która trafia tylko w jednym punkcie okna, odpada (lekcja z b–τ).
- **Górna granica:** najwyżej 4 niezależne relacje. Każda daje jedno przewidywanie.

### Przestrzeń B: tekstury mas (sektor zapachu)

- **B1, zera tekstur:** hermitowskie macierze 3×3 w sektorach u i d z ustalonymi zerami. Liczymy, które wzory zer dają więcej obserwabli niż parametrów; każdy taki daje relacje typu GST. Lista skończona (rzędu tysięcy par wzorów u×d).
- **B2, ładunki Froggatta–Nielsena:** (M_q)_ij ~ c_ij ε^(q_i+q_j), ładunki q ∈ {0,…,4}, c_ij = O(1) losowane (Monte Carlo). Trafienie to dopasowanie 6 mas i 4 parametrów CKM. Tu przewidywania są statystyczne, więc B2 dopiero po B1.
- **Klocki niezmiennicze:** tylko stosunki mas w obrębie sektora, |V_us|, |V_ub/V_cb|, |V_td/V_ts|, faza (iteracja 4 odwróconej ceremonii).

## 4. Bezpieczniki (bez nich wynik nic nie znaczy)

1. **Kontrola pozytywna:** A musi znaleźć λ(μ\*) = 0 jako najlepszą relację jednowyrazową. B1 musi znaleźć GST i fazę φ ≈ α. Jeśli nie znajdzie, silnik jest zepsuty i dalej nie idziemy.
2. **Tło, 1000 fałszywych wszechświatów:** te same rozkłady błędów, wartości centralne przesunięte losowo w zakresie ±5σ (A), albo potasowane stosunki mas i kąty (B). Dla każdego wszechświata pełne przeszukanie i zapis najlepszego wyniku w bitach. Próg odkrycia: wynik prawdziwych danych powyżej 95. percentyla tła **i** co najmniej 10 bitów (ten sam próg co w SEED).
3. **Poza próbą:** A szuka na danych z M_t ukrytym (y_t z rozkładu a priori), a potem przewiduje M_t. B1 szuka na masach, a potem przewiduje kąty CKM.
4. **Zamrożenie:** gramatyka 𝒞, budżet, progi, podział jawne/ukryte i ziarna losowe w PLAN.md z hashem przed pierwszym uruchomieniem (`freeze`, jak w dessert).
5. **Pieczętowanie:** każde przewidywanie, które przejdzie 1–4, trafia do SEED `docs/predictions.md` jako nowy wiersz E i do `sealed/` w dessert, zanim pojawi się nowy pomiar.

## 5. Budowa repo

Szkielet z `research-boilerplate`, z jego modelem gałęzi: `main` to indeks, `version/0.x` to kolejne iteracje.

```
long-shot/
├── HYPOTHESIS.md           H, warunki obalenia (sekcja 1)
├── PLAN.md                 zamrożony: gramatyka, budżet, progi, ziarna
├── claims/ decisions/ questions/ sources/ tasks/   (jak w boilerplate)
├── engine/
│   ├── rg.py               cienka nakładka na rge134 z submodułu SEED; bez kopii fizyki
│   ├── posterior.py        Monte Carlo sprzężeń w oknie μ (wejścia z P7)
│   ├── grammar.py          jednomiany, zbiór 𝒞, koszt C(F)
│   ├── space_a.py          wyliczanie relacji, reszty, filtr niezmienniczości
│   ├── space_b.py          tekstury B1, potem FN B2
│   ├── nulls.py            fałszywe wszechświaty
│   └── score.py            bity: −Δχ²/2·log₂e − C(F), percentyle tła
├── tests/                  kontrole pozytywne jako testy CI (λ=0, GST, G0)
├── runs/2026-12-xx-*/      każdy przebieg: PLAN-hash, output, results.json
├── sealed/                 przewidywania przed pomiarem
└── submodules/
    ├── SEED                silnik, FOUNDATION, predykcje
    ├── dessert             miernik D, P7, P13, P14
    └── THEORY-OF-OBJECTIVITY   gramatyka niezmienników, mosty
```

CI na każdy push: walidator boilerplate, testy kontroli pozytywnych, bramka G0 (λ(M_Pl) = −0.0106 ± 0.0001 w punkcie zmierzonym) i sprawdzenie, czy PLAN.md nie zmienił się po zamrożeniu.

## 6. Relacje z submodułami i projektami

| Repo | Co long-shot bierze | Co oddaje |
| --- | --- | --- |
| **SEED** | silnik RG, mapa wejść, FOUNDATION, E1/E14, funkcja kosztu z §1 | nowe wiersze E (zapieczętowane relacje) albo zapis negatywny: „rdzeń ma jeden warunek” |
| **dessert** | rozkłady P7, okno μ z P14, scenariusze D | każda relacja F to nowy miernik: P15 „czy D przesuwa F?” Relacje z g_i dają P13 cel, którego dziś brakuje |
| **THEORY-OF-OBJECTIVITY** | definicja 𝒢 (zmiany opisu), ℒ_β B = 0 | lista niezmienników, które przeżyły, do `docs/bridges.md` |
| **AVED** | kandydaci na mieszkańców pustyni (singlet ~TeV, SMASH ~10¹⁰ GeV) | jeśli relacja trzyma się tylko z progiem D, to wskazuje jego wysokość i skalę |
| **no-matter-what** | parasol | wpis w rejestrze projektów |
| **time-matters (HRCM)** | ograniczenia kroku sieci (D1-098) leżą wewnątrz pustyni | w tej fazie nic; wraca, jeśli relacja wymaga skali pośredniej |
| **time-will-tell**, **middleground** | nie używane w v0.1–0.5 | — |

Kierunek przepływu: **SEED i dessert → long-shot → zapieczętowane przewidywania z powrotem do SEED i dessert.** long-shot nie zmienia fizyki w submodułach. Czyta przypięte wersje (hash commita submodułu w każdym `runs/*/output`).

## 7. Etapy (gałęzie)

| Wersja | Zakres | Warunek wyjścia |
| --- | --- | --- |
| **0.1 szkielet** | boilerplate, submoduły, `engine/rg.py`, `posterior.py`; G0, E1 = 170.81, styczność = 170.78 | bramki przechodzą w CI |
| **0.2 A, ≤ 2 wyrazy** | PLAN zamrożony; pełne wyliczenie; kontrola λ=0; tło 1000; M_t ukryte | raport z wynikiem w bitach vs tło |
| **0.3 A, ≤ 3 wyrazy** | to samo, budżet większy (tło 200 wszechświatów, jeśli trzeba) | jak wyżej |
| **0.4 B1 tekstury** | kontrola GST i φ ≈ α; tło z potasowanych sektorów; CKM ukryte | jak wyżej |
| **0.5 scenariusze D i spięcie** | A powtórzone z progami z P14/AVED; wpisy do SEED i dessert | zapieczętowane przewidywania albo zapis negatywny |
| (0.6 B2 FN) | tylko jeśli 0.4 da sygnał | — |

## 8. Koszt

- A ≤ 2 wyrazy: 2×10⁵ kandydatów × 1000 próbek posterioru × 40 punktów okna, wektorowo w numpy. Minuty.
- Tło dla A ≤ 2: × 1000 wszechświatów, około godziny na CPU.
- A ≤ 3: 4×10⁷ kandydatów. Godziny na GPU albo dzielone na kawałki; tło zmniejszone do 200 wszechświatów, z tym zapisanym w PLAN.md przed startem.
- B1: tysiące par tekstur, minuty.

## 9. Ryzyka i uczciwe oczekiwania

- **Najbardziej prawdopodobny wynik:** A odkrywa λ = 0, a każda druga relacja przegrywa z tłem. Wniosek: rdzeń ma jeden warunek, a przestrzeń FOUNDATION ma wymiar 33 − 1.
- **Pułapka:** gramatyka 𝒞 jest wyborem. Zmienianie jej po zobaczeniu wyników unieważnia przebieg (wtedy nowy PLAN, nowy hash, i tło liczone od nowa).
- **Granica precyzji:** σ dla λ w μ\* to około 0.002 (błąd M_t). Relacje słabsze od tego są nierozróżnialne. Pomiar progowy e⁺e⁻ zmniejszy to około 3 razy, a wtedy przebieg powtarzamy.
- **Co byłoby odkryciem:** relacja z ≥ 10 bitami ponad tło, która przewiduje ukryte M_t w granicach błędu. Tego jeszcze nikt nie pokazał.

## 10. Prompt startowy dla agenta (do repo, po angielsku)

```
You are setting up clickbytes/long-shot from clickbytes/research-boilerplate.
Goal: a constrained exhaustive search for short relations among Standard Model
constants that survive a positive control, a null of fake universes and an
out-of-sample test. Read first: SEED docs/seed-function.md §1, docs/foundation.md,
docs/predictions.md (E1, E14); dessert CHARTER.md §3, studies/P7-meter,
studies/P13-gauge-meter, studies/P14-decoders/REPORT.md;
THEORY-OF-OBJECTIVITY docs/theory.md, docs/bridges.md.
Add SEED, dessert and THEORY-OF-OBJECTIVITY as git submodules under submodules/.
v0.1 only: engine/rg.py must import rge134.py from the SEED submodule (no copy),
engine/posterior.py must reproduce gate G0 (lambda(M_Pl) = -0.0106 +- 0.0001 at
M_t 172.57, M_h 125.20, alpha_s 0.1180), the end-point critical top mass 170.81
and the tangency top mass 170.78 GeV, as CI tests.
STOP before any search: write PLAN.md for v0.2 (space A, at most 2 terms,
coefficient set C, window 1e17-1.22e19 GeV, 2-sigma residual, invariance filter,
1000 fake universes, M_t hidden, 10-bit bar) and freeze it with its sha256.
Do not change the grammar after a run. Every number in a report must come from
a run folder or a cited source. Repository text in English.
```

---

## Na chłopski rozum

Budujemy maszynę, która sama przegląda wszystkie krótkie równania między pięcioma najważniejszymi liczbami przyrody i, osobno, wszystkie proste wzory macierzy mas. Przegląda je wszystkie, a nie losowo. Nie wierzymy jej na słowo: najpierw musi sama znaleźć to, co już wiemy, potem musi wypaść gorzej na fałszywych wszechświatach, a na koniec przewidzieć liczbę, której jej nie pokazaliśmy. Bierze silnik z SEED, miernik z dessert i zasady z Teorii Obiektywności, a wszystko, co znajdzie, odsyła z powrotem jako zapieczętowane przewidywania. Najpewniej powie, że jest tylko jedna reguła, ta, którą już mamy. Jeśli znajdzie drugą, będzie to najważniejszy wynik całego programu.
````

### `BIG-UNKNOWN-AGENT-PROMPT-2026-12-08.md`

````markdown
# BIG UNKNOWN: pełny prompt dla agenta

*Wersja 1, 2026-12-08. Sam prompt jest po angielsku, bo repo są po angielsku. Wklej agentowi wszystko między liniami `PROMPT START` i `PROMPT END`.*

## Jak tego użyć

1. Sklonuj obok siebie w jednym folderze: `SEED`, `dessert`, `THEORY-OF-OBJECTIVITY`, `time-matters`, `time-will-tell`, `research-boilerplate`.
2. Nałóż czekające łatki: `inverse-ceremony.zip` (folder `patches/`) oraz `dessert-P14-P15.zip`. Połóż w tym samym folderze rozpakowane `inverse-ceremony/` oraz pliki `long-shot-PLAN-2026-12-08.md` i `H0-czy-mamy-wszystko-2026-12-08.md`, bo faza 0 je czyta.
3. Uruchom agenta w tym folderze i wklej prompt.
4. Agent robi fazę 0 (zebranie i sprawdzenie wiedzy), potem fazę 1 (projekt poszukiwań). Po każdej się zatrzymuje i czeka na Twoje „tak”.
5. Dalej iteruje: jedna iteracja to jeden zamrożony plan, jeden rachunek i jeden raport.

Sekcja 4 promptu to stan wiedzy zebrany z repo i z naszej rozmowy. Agent ma go najpierw sprawdzić w repo, a nie przyjąć na wiarę.

---

PROMPT START

# 1. Mission

You are the research agent of the clickbytes physics programme. This assignment is called BIG UNKNOWN. Decide what, if anything, stands between FOUNDATION and the measured world, and say how to catch it.

You work in three phases:

- **Phase 0, harvest.** Collect everything the programme already knows and check it against the repositories.
- **Phase 1, design.** Deduce from that knowledge how the search must be organised.
- **Phase 2, search.** Run it, one pre-registered iteration at a time.

You are not asked for a formula that hits one number. A search that may build any formula always finds one. You are asked for the hypothesis that survives several independent meters, or for a documented showing that none is needed. Both are valid ends:

- **(a)** one hypothesis reaches at least 10 bits over the null from two independent meters and has a sealed prediction; or
- **(b)** the closed list of hypotheses is exhausted, the null stands, and the measurements that could still decide are listed with their expected bits and sealed predictions.

The most likely end is (b). Say so when it is.

The owner writes in Polish; reply to the owner in Polish. Everything that goes into a repository is in English.

# 2. The question on one page

**FOUNDATION** is the condition that the Higgs self-coupling λ, run up from the measured masses, touches zero below the Planck scale and never goes negative. Three forms exist, and you must keep them apart:

| form | statement | status |
|---|---|---|
| end-point (SEED F1, dessert CHARTER) | λ(M_Pl) = 0 at 1.22 × 10¹⁹ GeV | depends on the choice of the end scale |
| second condition (SEED F2) | β_λ(M_Pl) = 0 | at the touching point β_λ = 0 is automatic and adds nothing; imposed at M_Pl exactly, together with F1, it would also fix the Higgs mass (M_t 174.3, M_h 132.0 GeV; SEED iteration 134) and is not met |
| **tangency** (dessert P14, P15) | min over μ of λ(μ) = 0 | invariant under the end scale; the scale of touching is an output: about 4 × 10¹⁷ GeV, a sixth of the reduced Planck mass (the minimum is flat, 3.5 to 4.7 × 10¹⁷ GeV) |

With the Standard Model alone FOUNDATION predicts the top mass:

- pole mass 170.97 ± 0.48 GeV (SEED row E1; 171.15 with the four-loop QCD term);
- short-distance mass m_t(m_t) = 161.44 ± 0.29 GeV (SEED row E14, sealed).

Measured (each by a different road):

| determination | value | source |
|---|---|---|
| direct (Monte Carlo mass), PDG 2024 | 172.57 ± 0.29 GeV | PDG |
| direct, PDG 2026 listing (dessert P7 row A) | 172.60 ± 0.27 GeV | dessert `literature/pdg-2026-top-alphas.md` |
| direct, ATLAS+CMS Run 1 | 172.52 ± 0.33 GeV | PRL 132, 261902 |
| pole from cross sections, PDG 2024 | 172.4 ± 0.7 GeV | PDG |
| pole, NNPDF global fit 2026 | 172.80 ± 0.26 GeV | arXiv 2603.28865, **abstract only** |
| MS-bar from cross sections | 162.5 +2.1 −1.5 GeV | PDG |

The gap, read as a meter: **D = −λ_SM(M_Pl) = +0.0105 ± 0.0030** (dessert P7 row A: 3.5 σ from zero, 2.4 σ with half a GeV of doubt on the definition of the top mass). The budget of an empty desert is B = 0.0019.

Four hypotheses are on the table. Your work is to separate them.

| | hypothesis | what it says |
|---|---|---|
| H0 | nothing is missing | Standard Model to the Planck scale plus FOUNDATION; the gap is measurement and definition |
| H1 | a resident | a boson appears below the instability scale (4 × 10¹⁰ GeV) and pushes λ up |
| H2 | read-out only | the gap is the definition of the top mass (weakened: see 4.6) |
| H3 | gravity with a huge coupling | a Higgs-curvature coupling ξ of order 10⁸; the only gravitational way to close the gap (P14) |

# 3. Vocabulary

| term | meaning |
|---|---|
| SEED | the set of inputs of the laws (28, or 33 with cosmology) and the project that asks whether a short rule generates them |
| FOUNDATION | section 2. In this session also: what is left of the world when every change of description is factored out, FOUNDATION = World / 𝒢 |
| decoder, 𝒢 | a change of description: units, clock, coordinates, labels, renormalisation scale and scheme, read-out. Known and computable. Not what is searched for |
| key | a condition F = 0 that belongs to FOUNDATION itself. This is what may be missing |
| meter D, budget B | D = −λ_SM(M_Pl); \|D\| < B = 0.0019 is an empty desert |
| instability scale | where λ_SM crosses zero: 4.0 × 10¹⁰ GeV (dessert engine, row A); 3.8 × 10¹⁰ GeV (SEED iteration-134 map) |
| class T, class L | residents that push λ up at once at tree level (T) or gradually through loops (L); dessert P15 |
| bridge | a relation between measured numbers. It can belong to a generator only if it does not drift with scale, ℒ_β B = 0 (Zimmermann's reduction) |
| witness | a second, independent measurement that a hypothesis predicts |
| bits | log₂ of a likelihood ratio against the null, after the penalty for free parameters. The bar for a claim is 10 bits (SEED) |

# 4. What is already known

This table was written from a working session. **The repositories are the source of truth.** In Phase 0 you check every row against the file named; where they disagree the repository wins and you report the difference.

## 4.1 SEED (`SEED/`, branch `master`)

| claim | where |
|---|---|
| The question as an inverse problem, O_k = F_k(λ; K); the trap "any number is a seed"; the cost χ² + a·C(F) + b·R(F) | `docs/seed-function.md` §1 |
| 22 observables in 32 pure numbers have rank 14; 18 directions of input space are felt by none | `docs/seed-function.md` §2 (iteration 123) |
| FOUNDATION, rows E1 (170.97 ± 0.48), E14 (161.44 ± 0.29), E12 (SMASH axion 50 to 200 µeV) | `docs/foundation.md`, `docs/predictions.md` |
| The measured point is near-critical beyond chance: p = 0.0012 (uniform prior), 0.00025 (log-uniform) | `experiments/2026-12-07-iter134/output-crit134.txt` |
| The three gauge couplings do not meet (77 σ) | `README.md` |
| Asymptotic safety predicted M_H ≈ 126 GeV in 2009; at today's top mass it asks for 128.5 ± 1.6 GeV | `docs/leads.md` row 43 |
| Engine: three-loop running `rge134.py`; input maps `crit134.py`, iteration 146 (full matching), iteration 164 (short-distance mass) | `experiments/` |
| Method, lessons, negatives | `docs/methodology.md`, `docs/lessons.md`, `docs/negatives.md` |

Inventory of the 33 inputs (session, to be checked): 22 unexplained, 1 bridge (Cabibbo), 6 proposals, 2 failing (unification, Λ), 2 units. A completed FOUNDATION would realistically bring 33 down to 26 to 28; about 13 flavour numbers need a flavour symmetry.

## 4.2 dessert (`dessert/`, branch `main`; P13 to P15 arrive as patches)

| study | result |
|---|---|
| P1, P11 ledger | bosons push λ up, fermions down; the scalaron gives no jump, only a gradual push above 3 × 10¹³ GeV |
| P2, P12 instrument | the engine reproduces published singlet and seesaw numbers; GAMBIT's singlet effect to 1.5 % (one gate of P12 failed: the scale of the flat minimum is a factor 2.6 off) |
| P3 map | a singlet without vacuum value fills D with λ_hS ≈ 0.2 near 1 TeV; one with a vacuum value with a weak portal at any mass; heavy neutrinos move the meter the wrong way |
| P4 | the stable singlet that is all of dark matter and fills the meter is excluded (direct detection by a factor of about twenty, or overabundant above about 700 GeV) |
| P5 | an empty desert with an almost massless lightest neutrino: Σm_ν = 0.059 eV (normal ordering), sealed as E15 |
| P6 | moving the end scale by a factor five shifts the predicted top mass by 0.03 GeV; Higgs inflation brings a step of 4 to 15 budgets |
| P7 | D = +0.01047 ± 0.00302; a threshold scan (0.1 GeV) would make today's D a 4.1 σ effect, 10.1 σ with α_s known to 0.0001 |
| P8 | in bits the populated camp is behind (its δ_CP row misses); the empty camp could earn 7 to 12 bits |
| P9, P10 | one meter with two unknowns predicts no mass; SMASH can sit anywhere below 4 × 10¹⁰ GeV; the second condition adds nothing |
| P13 (idea) | the running of the gauge couplings as a second meter; it still lacks a target condition |
| **P14** | five suspects for the gap. Cleared: gravity at the Planck end (for any onset between 10¹⁵ and 10¹⁹ GeV the required top mass is 170.78 to 170.95 GeV; published asymptotic safety gives about 171 GeV, on FOUNDATION and not on the measurement) and the one-loop read-out of the potential (+0.05 GeV). Partial: the top-mass read-out (up to about 0.5 GeV). Alive: a positive scalar threshold below the instability scale. The measured top mass with gravity alone would need ξ ≈ 10⁸. Tangency sharpens the meter against random deserts only by a factor 1.6 |
| **P15** | the complete list of scalars that couple linearly to known fields has 19 entries (arXiv 1711.10391, read at L2). **Class T**, three fields: singlet 𝒮 (1,1)₀, triplet Ξ (1,3)₀, triplet Ξ₁ (1,3)₁ (the type II seesaw scalar). The jump each needs is 0.0080 / 0.0070 / 0.0055 at 1 TeV and 0.0117 / 0.0114 / 0.0109 at 3 × 10¹⁰ GeV. Windows: 𝒮 from 0.2 TeV, Ξ from 1.5 TeV, Ξ₁ from 1.4 TeV, all up to 4 × 10¹⁰ GeV. Witnesses: 𝒮 in the Higgs couplings (\|sin θ\| ≈ 31 GeV/M near 1 TeV), Ξ raises the W mass (T ≈ +0.11 (TeV/M)²), Ξ₁ lowers it (T ≈ −0.04 (TeV/M)²). The windows are partial: their bounds rest on notes read at L2. If Ξ₁ also gives the neutrino masses its Yukawa scale is below 5 × 10⁻⁴. **Class L**: any other scalar with N real components fills the gap gradually when N λ_p² ≈ 0.07 to 0.08 (1 TeV) rising to 0.3 (10¹⁰ GeV); perturbative to the Planck scale everywhere tried. Nothing computed kills any of them. Gauge Landau pole: septuplets are excluded near 1 TeV, nonets below 10¹⁰ GeV, quintuplets pass |

Two instruments exist and their numbers differ in the third digit: SEED's iteration-134 map at M_t = 172.57 (used in P14: minimum −0.0109, tangency top mass 170.78 GeV) and dessert's own engine at row A, M_t = 172.60 (used in P15: minimum −0.0108). Never mix them in one table.

## 4.3 Theory of Objectivity (`THEORY-OF-OBJECTIVITY/`)

Five changes of description: coordinates, units, clock, labelling, renormalisation scale (`docs/theory.md`). Bridges and the theory space: `docs/bridges.md`, `docs/theory-space.md`. O6 is the drift of v/Λ_QCD (a nuclear-clock test). The grammar of any search is: only quantities invariant under these changes.

## 4.4 time-matters (HRCM) and time-will-tell

HRCM: D3 is Dicke's change of units; D1 is a lattice walk with a common time; the two bounds on the lattice step of D1-098 correspond to about 10⁹ GeV and 1.6 × 10⁴ GeV, both inside the desert. The owner's working idea "binding" would change what space is; in this assignment it may enter only as a change of the universal gravitational term of space D (section 8). That reading is the assistant's interpretation, not a result of the repository. time-will-tell: quantum randomness as ignorance of a clock phase; its link to this assignment is the axion as the phase of the SMASH field, m_A ≈ 57 µeV × (10¹¹ GeV / f_A).

## 4.5 The inverse ceremony (session of 2026-12-08; `inverse-ceremony/`)

Scripts `scripts/01_jacobian.py`, `02_bridge_invariance.py`, `03_flavour_scan.py` reproduce these numbers in seconds; expected output is in its README.

- **Three sectors.** The map from the Planck scale down is invertible for the five marginal couplings (singular values 38.2, 3.21, 2.35, 0.66, 0.32; condition number 120). Relevant directions (m_H², Λ) are amplified by 10³⁴ and 10¹²³ going down: fine-tuning. Irrelevant directions (dimension six and higher) are damped by 4 × 10⁻³⁴: unreadable from below. What makes prediction possible going down is what makes read-out impossible going up.
- **Where a rule can exist.** Marginal couplings can be fixed only by a condition at a point. Bridges can exist only among quantities that do not run against each other: mass ratios inside one charge sector, V_us, V_ub/V_cb, V_td/V_ts and the phase. Third-family mixing angles run by 13 % up to the Planck scale.
- **Bridge battery** (52 tests, 20,000 random controls per family): only Gatto–Sartori–Tonin survives (√(m_d/m_s)/\|V_us\| = 0.998). Koide holds for pole masses (1 − 9 × 10⁻⁶) and fails for running masses (+1.7 × 10⁻³). b–τ and Georgi–Jarlskog drift. 26 % of random coupling ratios cross one somewhere.
- **Flavour scan**: 630 candidate relations, 2 within 0.5 %, 0.66 expected by chance, P(≥ 2) = 0.14. The numbers alone do not single out Gatto–Sartori–Tonin; it stands on its texture zero. Minimal U(2) and the six-zero Fritzsch texture are excluded. The light-quark phase is 85 ± 2°, equal to the unitarity-triangle angle α = 84.1° within errors (known: Fritzsch and Xing). The down sector works; the up sector misses by a factor two.
- **Invariant form of non-unification**: Δ₁₂₃ = −40.6 ± 0.5.
- **Exact definition**: FOUNDATION = [(Γ*, c, ρ)] in (W^u(Γ*) × states)/𝒢 with the exact functional flow; SEED is a local section; number of predictions = invariant observables − relevant directions − state. Exact as a definition, not computable without truncation; a fixed point with gravity is unproven.

## 4.6 Is anything missing at all? (`H0-czy-mamy-wszystko-2026-12-08.md`)

Tension of each top-mass determination with H0 (E1, full budget), and bits for H1 with a flat prior on D in [0, 0.03]:

| read-out | tension | bits for H1 |
|---|---|---|
| Monte Carlo, PDG (+0.5 GeV scheme) | 2.1 σ | 1.9 |
| pole from cross sections, PDG | 1.7 σ | 0.8 |
| pole, NNPDF 2026 | 3.0 to 3.35 σ | 6.3 |
| MS-bar from cross sections | 0.7 σ | 0.0 |

All precise read-outs point the same way. The MS-bar value is clean in definition but too imprecise to decide. The pole-mass ambiguity is about 0.1 GeV plus about 0.3 GeV from higher orders (arXiv 1605.03609): too small for the gap, so H2 is weakened. H0 is not excluded: 6 bits is under the bar.

## 4.7 What can decide

| when | measurement | H0 | H1 |
|---|---|---|---|
| now to the 2030s | axion haloscopes in 50 to 200 µeV (hardly searched above 40 µeV at QCD sensitivity) | no signal needed | SMASH: a signal in the band |
| 2030s | CMB tensor modes | none needed | SMASH: r ≥ 0.004 |
| before a new collider | further pole masses from cross sections | should move toward 171 | stay at 172.6 to 172.8 |
| at an e⁺e⁻ collider | threshold scan, m_t(m_t) to about 50 MeV | 161.44 ± 0.29 | about 162.7 to 163.0 |
| any time | W mass and the T parameter; Higgs couplings | Standard Model | triplets (sign tells which); singlet |

## 4.8 Sources read in the session, with the level of reading

arXiv 1711.10391 (catalogue, L2); 2607.09861 (T = 0.02 ± 0.05 at U = 0, correlation +0.94 with S; one excerpt); 2307.01615 (\|sin θ\| < 0.216; one excerpt); 2211.07505 (doubly charged scalars above 1080 GeV for leptonic decays; abstract); 1707.01107 (top mass about 171 GeV from asymptotic safety; abstract); 0812.2090 and 0812.2103 (Sumino: family gauge bosons at 10² to 10³ TeV cancel the QED correction to Koide; abstracts); 1408.0292 (stability needs M_t < 171.2 ± 0.3 GeV; abstract); 1707.08124 (vacuum lifetime 10¹³⁹ years; abstract); 1705.06951 and 1608.05414 (SMASH; abstracts); JHEP 11 (2025) 020 and 1703.01626 (threshold scan: about 20 MeV statistical, about 50 MeV with theory; excerpts). Raise the level before a gate rests on any of them.

# 5. Rules of work

These are not negotiable. They are the method of SEED (`docs/methodology.md`) and dessert (`FRAMEWORK.md`, `RULES.md`).

1. **Plan before result.** Write `PLAN.md` with the statistic, the inputs, the gates, the kill criteria and the number of trials; freeze it (`python tools/dessert.py freeze <id>` records its hash); commit it; only then run. A plan is amended by a dated section and a new freeze, never edited.
2. **Gates.** An instrument must first reproduce a printed number from a source read at L3 or L4 (L1 abstract, L2 part of the text, L3 full text, L4 checked against the PDF; dessert `FRAMEWORK.md` section 4). If a gate fails, nothing is read.
3. **Controls.** Every hit is compared with random controls of the same form. State how many candidates were tried and how many hits chance gives.
4. **Invariance.** A relation counts only if it holds at every scale of its window (ℒ_β B = 0) and in every scheme. A coincidence at one scale is not a bridge.
5. **Out of sample.** A claim must predict a number it was not fitted to. Seal the prediction before the measurement (`sealed/`).
6. **Bits against the null.** Score every hypothesis against H0 with its penalty for free parameters. Below 10 bits say "not established".
7. **Negative results are results.** For every negative result write two lines: what it excludes, and what would have to be true for it to be positive. The second line is a lead (example: Koide fails only through the QED correction, which points to family gauge bosons at 10² to 10³ TeV).
8. **Every number has a home.** A number in a report comes from an output file of a run or from a source named beside it, with its reading level. Nothing from memory without the words "from memory".
9. **Correct the owner.** When the owner is wrong, say so first and plainly. Correct yourself the same way, in the report.
10. **Repositories.** English only. One change per branch, then a pull request. Never push to a default branch. If you cannot push, deliver `git format-patch` files with an `APPLY.md`.
11. **Reports to the owner** are in Polish, short, corrections first, files named; when the work touches HRCM end with a plain-language paragraph headed "Na chłopski rozum".

# 6. Phase 0: harvest

Deliverable: `KNOWLEDGE.md` in the working folder (later in the new repository). One row per claim:

`id | claim | number with error | source file or paper | reading level | status (established, killed, open, partial) | checked on`

Steps:

1. Read in this order: SEED `README.md`, `docs/seed-function.md`, `docs/foundation.md`, `docs/predictions.md`, `docs/negatives.md`, `docs/lessons.md`; dessert `CHARTER.md`, `FRAMEWORK.md`, `OWNER.md`, `data/ledger.csv`, every `studies/*/REPORT.md`; THEORY-OF-OBJECTIVITY `docs/theory.md`, `docs/bridges.md`; `inverse-ceremony/README.md` and `notes/`; `long-shot-PLAN-2026-12-08.md`; `H0-czy-mamy-wszystko-2026-12-08.md`.
2. Run the instruments once: SEED `pytest -q`; dessert `python -m pytest -q` and `python tools/dessert.py check`; the three inverse-ceremony scripts; `dessert/studies/P15-residents/run.py`. Record any number that differs from section 4.
3. Fill `KNOWLEDGE.md` from the repositories, then compare it with section 4 and list the differences.
4. List every residual (a measured number minus what a stated rule predicts) and every unexplained input, each in an invariant form.

Stop and report to the owner.

# 7. Phase 1: deduce how to search

The deduction so far, which you must check and may overturn:

1. **One meter cannot identify the unknown.** D is one number; the suspects are many. The matrix of what each suspect does to each meter has rank one today. So the search is not for a formula. It is for **independent meters**, and for the calculation or measurement that separates the most hypotheses per unit of cost.
2. **The hypotheses form a closed list.** Take them from published complete catalogues and from stated principles, never from free invention: H0; H3; class T (𝒮, Ξ, Ξ₁); class L (the other 16 scalars of the catalogue and stable multiplets, by N); named combinations with their own witnesses (SMASH; a type II seesaw; the Sumino family sector). Fermions alone are out (wrong sign). Scalars above the instability scale are out (tangency). Stable coloured or charged relics are out. Multiplets with a Landau pole below the Planck scale are out.
3. **Each hypothesis is admitted only with**: at most two free parameters for the meter; a second witness with a number; a kill criterion.
4. **Where a rule can live is already mapped** (4.5): point conditions on the five marginal couplings; symmetry among flavour invariants. Formulas for m_H² or Λ without a mechanism are out of scope.

Deliverable: `SEARCH-DESIGN.md`, frozen before Phase 2, with:

- the hypothesis list with priors (equal across classes unless the owner sets them; mass log-uniform from the witness bound to the instability scale; D flat in [0, 0.03]);
- the **witness matrix** W_ij = what hypothesis i predicts for meter j, with today's error on meter j. Meters: the top mass by each road; Higgs couplings; T and the W mass; the gauge couplings at high scale (needs P13's target); axion haloscopes; CMB r; Σm_ν and δ_CP; direct searches; dark-matter detection; gravitational-wave backgrounds (to be computed, not assumed);
- for every possible next calculation or measurement m, its **expected information**: EIG(m) = Σ_i p_i ∫ P(x | H_i) log₂[ P(x | H_i) / Σ_k p_k P(x | H_k) ] dx, with Gaussian likelihoods from the witness matrix, and its cost;
- the order of work by expected bits per cost, and what would end the search.

Stop and report to the owner.

# 8. Phase 2: the iteration loop

One iteration:

1. Pick the top item of the order. Write its `PLAN.md` (rule 1). Stop if it needs something only the owner can decide.
2. Freeze, commit, run. Save `output.txt` and `results.json` with the plan's hash.
3. Write `REPORT.md`: gates; the result with its tag ([computed], [cited, Ln], [partial]); a verdict for each kill criterion; the two lines of rule 7 for every negative; what it does not show.
4. Update `KNOWLEDGE.md`, the ledger proposal, the witness matrix and the posterior in bits. Recompute the order.
5. Report to the owner (rule 11) and propose the next iteration.

## The search spaces, as narrowed so far

| space | what is searched | size | home | kill or control |
|---|---|---|---|---|
| A, point conditions | relations Σ c_m m(x) = 0 among (g₁², g₂², g₃², y_t², λ) in the window 10¹⁷ to 1.22 × 10¹⁹ GeV; monomials of degree ≤ 2; coefficients only from group theory | about 2 × 10⁵ with two terms, about 4 × 10⁷ with three (estimates); exhaustive | `long-shot-PLAN-2026-12-08.md` | must rediscover λ = 0; 1000 fake universes; hide M_t; 10 bits |
| B, flavour | texture zeros of the mass matrices, then Froggatt–Nielsen charges, on invariant quantities only | thousands; exhaustive | same plan | must rediscover Gatto–Sartori–Tonin and the phase; shuffled sectors; hide the CKM angles |
| C, residents | class T (three fields, one free mass each), class L (N, mass), named combinations | closed list | dessert P15, ledger | witness bounds; perturbativity; P4 |
| D, gravity | the universal terms f_g, f_y, f_λ above a transition scale; ξ | three numbers | SEED lead 43; P14 | P14: onset cannot close the gap; ξ ≈ 10⁸ needed |
| E, read-out | the top mass in each scheme | one number | SEED E1, E14; dessert P7 | threshold scan |

A candidate "glue" to compute across spaces C and D: on the graph of fields and couplings (Standard Model plus one resident), solve the reduction equations β_e = Σ_k β_{c_k} ∂f_e/∂c_k near a fixed point with the gravitational terms, and count the free parameters that remain and the masses they predict. The graph whose surface lands on the measured top and Higgs masses names the resident. This is a proposal, not a result.

## First backlog, to be re-ordered by your Phase 1

1. dessert P7: read arXiv 2603.28865 in full and add it as a dated row C; recompute D and its z.
2. The witness matrix for the closed list with today's errors (this is most of Phase 1).
3. dessert P13: give the gauge meter a target, so that triplets and coloured scalars get a second witness.
4. Space A with two terms: an hour of computing; the likely outcome is "only λ = 0", which says the core has one condition.
5. Raise 1711.10391 and the electroweak-fit note to L3; read the direct-search limits for 𝒮, Ξ, Ξ₁; ledger version 3.
6. SMASH as a full model (scalar threshold, the coloured quark, heavy neutrinos) on the tangency meter and on P13, with the state of haloscope coverage of 50 to 200 µeV.
7. The glue computation for the Standard Model alone (reproduce the published 171 GeV), then with 𝒮, Ξ, Ξ₁.
8. Space B, texture zeros; then the Sumino sector as a resident: does its scalar sector push λ, and where.
9. Gravitational-wave witnesses, computed: axion strings and a Peccei–Quinn transition near 10¹⁰ GeV; an electroweak transition with a TeV singlet.

# 9. Stop and ask the owner (⛔)

- before creating a repository or choosing its name (working names: big-unknown, missing-key, long-shot; AVED is the planned home of "who lives in the desert");
- before any push, merge or deletion;
- when a gate fails, or a plan would have to change after its results were seen;
- when a result contradicts a sealed prediction;
- before claiming 10 bits or more;
- after Phase 0 and after Phase 1.

# 10. Known traps (each one happened in the session that wrote this prompt)

1. Mixing instruments or inputs: the reference point of the source paper (M_t 173.34) was taken for the measured point; λ(M_Pl) came out −0.0144 instead of −0.0106. Print the inputs and pass the gate first.
2. Quoting a tension with the experimental error only (6 σ) when the full budget gives 2 σ.
3. Quoting the p-value of one pre-selected relation after a scan of hundreds.
4. A test that is true by definition (couplings compared at the scale defined by their equality).
5. End-point artefacts: a late resident that makes λ(M_Pl) = 0 while λ is negative for eight decades.
6. Additive shortcuts: the jump needed is 0.0080 at 1 TeV, not the depth of the minimum (0.0108).
7. Calling the cleanest definition the best measurement: the MS-bar mass from cross sections is too imprecise to decide.
8. A list recalled from memory: a second doublet was listed as a tree-level resident; the source says it is not.
9. A figure with an ornament that carries no data.
10. Bookkeeping: a study left in the wrong state; a results file without the plan's hash.

# 11. Your first reply

In Polish, short: what you could and could not read; the differences between section 4 and the repositories; the list of residuals; and the three iterations you would run first, with their cost. End with "Na chłopski rozum".

PROMPT END
````

### `CHANGES-2026-12-08.md`

````markdown
# Changes across the clickbytes projects, 2026-12-08

Everything decided in the conversation of 2026-12-08, in one file: the list of changes per project, then the full text of every change that was prepared. Priorities: **[1]** now, **[2]** next, **[3]** when there is time.

The GitHub connector was read-only on 2026-12-08 (403 on branch creation), so nothing here is pushed. The prepared changes were checked with each repository's own tools: SEED `scripts/audit_docs.py` clean; THEORY-OF-OBJECTIVITY 106 tests passed; dessert audit clean apart from problems caused by a shallow clone.

## 1. The list

### SEED, the owner of the generator
- **[1]** Section 9 of `docs/seed-function.md`: the quantum world as a generator G(α, β), five inputs at the Planck scale, the desert as a parameter, the out-of-sample test. Marked as known physics. *Prepared, text in part 2.*
- **[2]** A table of bridges with a verdict (law, boundary condition, coincidence) for families SEED-01 to 10 and rows E1 to E14, including whether Koide (E3) survives the running.
- **[2]** Section 3: the **sum** ħ/mc + 2Gm/c² is an exact hyperbola with its vertex at 2√2 l_P (generalised uncertainty principle); the product is already there.
- **[2]** Literature: Lineweaver and Patel 2023, Am. J. Phys. 91, 819.

### dessert
- **[1]** Study P13 at state `idea`: the running of the gauge couplings as a second meter (decision 0014). *Prepared, text in part 3.*
- **[2]** Open question cross-referenced to time-matters: the HRCM lattice-step bounds fall inside the desert (about 10⁴ and 10⁹ GeV). *Recorded in the P13 README as a pointer.*
- **[2]** CHARTER: Lineweaver and Patel name the gap between the top quark and the Planck mass on the Compton line.
- **[3]** Reference AVED as the owner of the axion-mass record.

### AVED (new repository)
- **[1]** Create the empty repository `clickbytes/AVED` (the author; the connector cannot create repositories), then run the init prompt. *Prompt in part 5.*
- **[1]** Submodules: `related/dessert` (recursive, one level, brings SEED) and `related/theory-of-objectivity` (not recursive).
- **[2]** Check whether the SMASH vector-like quark gives a measurable shift of α_s: a fourth meter.

### time-will-tell
- **[1]** Choose the base. `main` today is a copy of time-matters; the research-boilerplate draft exists only in `time-will-tell.zip`. Push the draft to a branch `boilerplate` first, then decide.
- **[1]** Submodules: remove mass-confusion and SEED (SEED comes with dessert), check time-matters-paradox-studies, keep THEORY-OF-OBJECTIVITY, dessert and quasars; add time-matters only on the boilerplate base.
- **[2]** `docs/ROADMAP.md` with the agent prompt. *Text in part 4.* Remove from its phase 5 the item about ε(f) and the residents of the desert: that is AVED's work.
- **[2]** A third candidate for single outcomes: Schrödinger–Newton / Diósi–Penrose (gravitational collapse, decoherence growing as mass squared).
- **[3]** Literature: de Broglie 1924, Bell 1964, Valentini, 't Hooft 2016, Hall 2010, Wolf et al. 2011, Catillon et al. 2008, Page–Wootters, the cosmic Bell tests.

### THEORY-OF-OBJECTIVITY
- **[1]** `CONTRIBUTORS.md` and a link to it in the README layout. *Prepared, text in part 2.*
- **[2]** `docs/bridges.md`: β = m_e/m_p is the two origins of mass (S2, A1–A2), with a pointer to SEED section 9; relations invariant under the flow are objective bridges under change 5 (Zimmermann, scheme independence).
- **[2]** Compare the definition of objectivity with Weyl (invariance under automorphisms), Nozick and Klein.
- **[3]** Decide whether ToO stays the umbrella or hands that role to no-matter-what.

### time-matters (HRCM)
- **[2]** Issue: the lattice step and the desert. D1-098 gives 1.7·10⁻²⁵ m, a Compton mass of about 10⁹ GeV; the weaker bound about 1.6·10⁴ GeV. Is the lattice a resident? First needs a model of its coupling to the Higgs field.
- **[2]** Literature: Page–Wootters (D1-053), Diósi–Penrose (D1-115), Einstein 1949 with Brown and Giovanelli as the motivation of D1.
- **[3]** Pointer to SEED section 9: comparing two kinds of clocks measures whether α and β are constant.

### no-matter-what (does not exist: 404)
- **[2]** Create it if it is to be the umbrella, with one file `VERTEX.md`: the vertex conditions from every repository, the bridges with verdicts, and the question whether the conditions agree.
- **[3]** Submodules: THEORY-OF-OBJECTIVITY, time-matters, dessert, AVED, time-will-tell, middleground, as equals.

### middleground (not seen on GitHub)
- **[2]** Create it. Content: Newton as the zone of agreement, four edges with four constants (c, ħ, G, Λ or a₀), the correspondence principle, bridges between theories.
- **[2]** `CLUES.md`: Einstein's clues (the "sin" of rods and clocks, 1949; Mach's principle, 1918; Leiden, 1920; the 1952 appendix) and the clues against (Mach abandoned; Nottingham, 1930; Bergson, 1922).
- **[3]** Literature search: is the cGħ cube extended by Λ (16 corners) already published?

### mass-confusion
- **[3]** The coincidence a₀ ≈ cH₀/2π as a case for the bridge test: does it hold only now?
- **[3]** Optional: fuzzy dark matter (10⁻²² eV, Schrödinger–Newton) as a candidate for the dark-matter paradox at the a₀ line.

### quasars
- **[3]** The epochs of the quasar light used in the cosmic Bell tests, for time-will-tell.

### Without an owner
- The horizon edge next to the vertex (quantum black holes: entropy, information, evaporation to the end). Only ToO E5c touches it. A candidate for a new project.


## 2. Prepared text: SEED and THEORY-OF-OBJECTIVITY

### 2.1 SEED — append to `docs/seed-function.md`

````markdown
## 9. The quantum world as a generator, step by step

**Status.** The owner's question of 2026-12-08, worked through in conversation and written up here. Every step below is known physics; what is framed here is only the count of inputs and the place of the desert in it. Nothing is computed on this page.

**Step 0: the outputs.** Atomic physics and chemistry, without nuclear structure and gravity, depend on two pure numbers, $\alpha \approx 1/137.036$ and $\beta = m_e/m_p \approx 1/1836.15$, times one scale ($m_e c^2$). The Rydberg energy is $\tfrac12\alpha^2 m_e c^2$, the Bohr radius $\hbar/(\alpha m_e c)$, fine structure brings $\alpha^2$, hyperfine structure $\alpha^2\beta$ (with the proton's $g$ factor), nuclear recoil $\beta$. The quantum world of atoms is $G(\alpha, \beta)$.

**Step 1: $\alpha$.** From the electroweak couplings by the tree relation of section 2, $e = g_2 g_Y/\sqrt{g_2^2+g_Y^2}$, which gives about $1/128$ at $m_Z$; vacuum polarisation by the charged particles lighter than the scale carries it to $1/137$ at zero energy. Given $g_2$, $g_Y$ and the particle content, $\alpha(0)$ is derived.

**Step 2: $m_p$.** About 99 % of the proton mass is strong-interaction energy (the trace anomaly; THEORY-OF-OBJECTIVITY A1, A2): $m_p = C\,\Lambda_{QCD}$ with $C$ from lattice QCD, and $\Lambda_{QCD} = \mu\,e^{-2\pi/(\beta_0\alpha_s(\mu))}$ (family SEED-02). Taken at $\mu = M_{Pl}$ with $\alpha_s(M_{Pl})$ of order 0.02 the exponent is of order $-45$: a moderate number becomes the hierarchy $m_p/M_{Pl} \sim 10^{-19}$.

**Step 3: $m_e$.** $m_e = y_e v/\sqrt2$ with $y_e \approx 2.9\times10^{-6}$ and $v/M_{Pl} = 2.02\times10^{-17}$. Neither number follows from anything here.

**Step 4: the count.**

$$\beta = \frac{y_e\,(v/M_{Pl})}{\sqrt2\,C\,e^{-2\pi/(\beta_0\alpha_s(M_{Pl}))}}\times(\text{thresholds}),$$

so the two outputs follow from five inputs at the Planck scale: $g_2$, $g_Y$, $\alpha_s$, $y_e$, $v/M_{Pl}$. Known physics gives a recipe with more inputs than outputs, not a reduction.

**Step 5: where one seed could enter, and where the desert does.** If the three gauge couplings were shadows of one value $g^*$ at $M_{Pl}$ in the sense of section 4 (family SEED-04), $\alpha$ and $\alpha_s$ would follow from one number. In the Standard Model alone they miss a common point by 77σ (iteration 118). The running between $m_t$ and $M_{Pl}$ depends on what lives in the desert, so the content of the desert is a parameter of this generator:

$$\alpha = F_\alpha(g^*,\ \text{desert}),\qquad \beta = F_\beta(g^*,\ \text{desert},\ y_e,\ v/M_{Pl}).$$

The same content that DESSERT reads as the transfer $D$ to $\lambda_H$ moves $\alpha_s$ and $\alpha$ if it carries gauge charge. DESSERT study P13 asks whether that shift is large enough to be a second meter of the desert.

**Step 6: what would count.** Fit $g^*$ and the content of the desert to $\alpha_s$ and $D$ only; predict $\alpha(0)$ and $\beta$ without refitting, against controls written before the run (section 1). Even a success leaves $y_e$ and $v/M_{Pl}$ as inputs; they are the targets of families SEED-06 and SEED-09.

**Bridges and generators.** A generator $g_i = f_i(\lambda)$ implies every pairwise bridge $g_i = f_i(f_j^{-1}(g_j))$; a collection of bridges comes from one generator only if they compose without contradiction. A bridge is a law when it satisfies the reduction equation of section 4 at every scale, a boundary condition when it holds at one scale for a stated reason (the FOUNDATION at $M_{Pl}$), and a coincidence otherwise. Families SEED-03, 06, 07 and 09 are mechanisms that could produce bridges, not bridges themselves.

**Clocks read these outputs.** Every atomic clock frequency is a combination of $\alpha$ and $\beta$ times $m_e c^2/h$, so a comparison of two kinds of clocks (time-matters) measures whether the outputs of the generator are constant; the ²²⁹Th clock of THEORY-OF-OBJECTIVITY (O6) is most sensitive to the $\Lambda_{QCD}$ part of $\beta$.
````


### 2.2 THEORY-OF-OBJECTIVITY — new file `CONTRIBUTORS.md`

````markdown
# Potential contributors to the Theory of Objectivity

People whose work the theory rests on, repeats, or should be compared with. Ranked within each section by how much of the theory's content they already hold. A name here is credit, not endorsement: none of these people has seen or approved this proposal.

Marks follow [`docs/bridges.md`](docs/bridges.md): **[cited]** the repository already cites and uses the work, with the reading level recorded there; **[abstract]** an abstract or summary was read on the date given; **[memory]** recalled, not read: a pointer to what must be read, never a support.

Compiled 2026-12-08 from `docs/bridges.md`, time-matters (`directions/d1-duration/literature-common-time/screen.md`, `directions/d3-time-and-matter/`) and a comparison with HRCM.

## 1. Already in the theory

| # | Who | What they hold | Where it enters here | Change |
|--:|---|---|---|:-:|
| 1 | **Robert H. Dicke** (1962) | Physics is unchanged under a change of units, and Mach's principle read through it. The founding result of time-matters (D3-001, D3-002) is this change of units. | E2; row 2 of the five changes; time-matters D3 | 2 |
| 2 | **Nemanja Kaloper, Antonio Padilla** (2014), with Stefanyszyn and Zahariade (2016) | Vacuum energy sequestering: Λ = κ⟨T⟩/4, closed universe, the ΔΛ fork. | C1, C2, C5, G1–G3, H5–H10; decision O5 | 5 |
| 3 | **Thibault Damour, John Donoghue** (2010) | Dilaton couplings and composition-dependent charges; the mapping behind the observable O6. | N1–N5 | 2, 5 |
| 4 | **Pedro P. Avelino** (2014) | Self-consistent closed histories under sequestering; the sign rule for w < 1/3. | H2, H3, H7, H9, C3 | 5 |
| 5 | **Lucas Lombriser** (2019) | The size of the sequestered Λ, 0.41 with factor ¼. | C4 | 5 |
| 6 | **Jean-Philippe Uzan** (2011) | A varying constant implies a light field and a violation of free-fall universality. | S2, S3 (known mechanism) | 2 |
| 7 | **Domenico Giulini** (2007), after **Erich Kretschmann** (1917) | Absolute structure (Definition 7); the objection that any theory can be made invariant. | F1–F3; bridges §2(b) | 1 |
| 8 | **Magdalena Zych, Fabio Costa, Igor Pikovski, Časlav Brukner** (2011) | A clock's proper time as a quantum observable; the two-path visibility. | row 3; time-matters D3-015 | 3 |
| 9 | **Michael Duff; Lev Okun; Gabriele Veneziano** (2002) | Variation of dimensional constants has no operational meaning. | row 2, B2 | 2 |
| 10 | **David Rideout, Rafael Sorkin** (2000) | Causal sets; a discrete form of general covariance. | row 4, B5 | 4 |
| 11 | **Victor Flambaum** and co-authors (Fadeev, Berengut 2021) | Sensitivity of the ²²⁹Th nuclear clock to varying constants. | N6; the test of O6 | 2, 5 |
| 12 | **Max von Laue** | Virial condition on the trace for stable bodies. | E6 | — |
| 13 | **Curtis Callan, Kurt Symanzik** | RG equation; dimensional transmutation. | row 5, B6 [textbook] | 5 |

## 2. Missing, and should be read

| # | Who | Why they belong | Bears on | Change |
|--:|---|---|---|:-:|
| 1 | **Hermann Weyl** (1918; *Symmetry*, 1952) [memory] | The principle itself: objectivity as invariance under the group of automorphisms. Also the author of local rescalings g → Ω²g (row 2). Einstein's 1918 objection (the "second clock effect": clock rates would depend on their history) is the historical form of the question this theory asks. | the README's opening definition; row 2; D3-003 fails through the Weyl tensor | 1, 2 |
| 2 | **Robert Nozick**, *Invariances: The Structure of the Objective World* (2001) [memory] | A book-length defence of the same definition: the objective is what is invariant under admissible transformations. | the principle | all |
| 3 | **Felix Klein**, Erlangen programme (1872) [memory] | A geometry is the study of the invariants of a group. The common shape of the five rows (bridges §2(a)) is this idea. | bridges §2(a) | all |
| 4 | **James L. Anderson** (1967) [memory] | Origin of the distinction between absolute and dynamical objects that Giulini refines. | F1–F3 | 1 |
| 5 | **Christof Wetterich** (2013, *A Universe without expansion*; with **Mikhail Shaposhnikov**, 2009, Higgs mass from asymptotic safety) [memory] | 2013: expansion traded for growing masses, which is time-matters D3-006. 2009: the prediction λ(M_Pl) ≈ 0 behind SEED E14 and DESSERT. | row 2; D1–D4; DESSERT | 2, 5 |
| 6 | **Degrassi, Di Vita, Elias-Miró, Espinosa, Giudice, Isidori, Strumia** (2012); **Buttazzo et al.** (2013) [memory] | Near-criticality of the Higgs quartic at the Planck scale, the numbers DESSERT's meter is built on. | D1–D4 | 5 |
| 7 | **William Bardeen** (1995) [memory] | Classical scale invariance as a solution of the hierarchy problem: no fixed scale except one. | O1, O2; F3 | 5 |
| 8 | **Kenneth Wilson** [memory] | The renormalisation group as a change of description; flow as the invariant. | row 5 | 5 |
| 9 | **Don Page, William Wootters** (1983) [memory] | Time as correlation inside a stationary state: a clock is a relation between subsystems. | row 3; time-matters D1-053 | 3 |
| 10 | **Carlo Rovelli** (relational QM 1996; thermal time with Connes 1994) [memory] | No privileged observer; time from the state. | rows 3, 4 | 3, 4 |
| 11 | **Julian Barbour** [memory] | Time as an abstraction from change of configuration; Machian dynamics with no fixed scale (shape dynamics). | rows 2, 4; O1 | 2, 4 |
| 12 | **Ernst Mach** (1883) [memory] | Time abstracted from change; inertia from relations to matter. The source of Dicke and Brans–Dicke. | O2 ("duration is accumulated scale breaking") | 2, 3 |
| 13 | **Carl Brans** with Dicke (1961) [memory] | Scalar–tensor gravity; the comparison model for a scale field that matter carries. | S2, S3 | 2 |
| 14 | **Leonard Schiff; Kenneth Nordtvedt; Mark Haugan** (1979) [memory in this repo; screened in time-matters] | Non-universal coupling of an energy breaks free fall and makes the red shift clock-dependent. | O6; S2, S3 | 2 |
| 15 | **Daniel Greenberger** [memory] | Proper time conjugate to mass. | P1–P3 (time as accumulated scale breaking) | 3 |
| 16 | **Lajos Diósi, Roger Penrose** [memory] | Decoherence growing as the square of the mass, close to time-matters D1-115. | an observable beside O6 | 3 |
| 17 | **Michael Hobson, Anthony Lasenby** (2020), arXiv:2009.06407 [abstract, 2026-12-08] | Weyl gauge theories need not predict the second clock effect: the 1918 objection revisited. | row 2; the Weyl item above | 2 |
| 18 | **Gottfried Wilhelm Leibniz** [memory] | Time as the order of succession, not a container. | row 4, B5 | 4 |
| 19 | **Harvey Brown**; **Marco Giovanelli**, "But one must not legalize the mentioned sin" (PhilSci 10922) [abstract, 2026-12-08] | Einstein's own unease (Autobiographical Notes, 1949) that rods and clocks enter relativity as given objects rather than as solutions of the equations of matter. The historical statement of the debt that time carried by matter tries to pay. | rows 2 and 3; P1–P3 | 2, 3 |
| 20 | **Wolfhart Zimmermann** (1985), **Reinhard Oehme**; **Jisuke Kubo, Myriam Mondragón, George Zoupanos** [abstract, 2026-12-08: the review arXiv:1411.7155] | Reduction of couplings: relations between couplings that hold at every scale, as solutions of the renormalisation-group equations; used to predict the top and Higgs masses before they were measured, and shown to be scheme independent. A relation invariant under the flow is an objective statement under change 5; one that holds at one scale only is a boundary condition or a coincidence. | row 5, B6, B7; SEED's `docs/seed-function.md` §4 already uses it | 5 |
| 21 | **Charles Lineweaver, Vihan Patel**, "All objects and some questions", Am. J. Phys. 91, 819 (2023) [abstract, 2026-12-08] | The mass–size plot of all objects, bounded by the Compton and Schwarzschild lines that meet at the Planck point; they name the gap between the top quark and the Planck mass on the Compton line. The picture in which the theory's objective coordinates are m/M_Pl and r/l_Pl. | F1–F3; DESSERT; time-matters | 1, 2, 5 |
| 22 | **Valery Nesvizhevsky** et al., Nature 415, 297 (2002) [abstract, 2026-12-08] | Quantum states of neutrons in the Earth's gravitational field: the G + ħ corner of the cube of theories observed. | the edges of the translation; time-will-tell | 3 |

## 3. A note on naming

If the residents of the desert (DESSERT, `D1–D4`) get a name, the historical candidates are **Weyl**, whose 1918 rescaling put clock rates into a field and was rejected by Einstein, and **Alexander Friedmann**, who gave the time-dependent universe in 1922. Einstein first called that solution an error and withdrew the claim in 1923. Friedmann died in 1925, before the expansion was observed. "Weylon" is already in use for the vector boson of local scale invariance, so a Weyl name needs another form. This is a proposal, not a decision.

## 4. What to do with this list

- Each name in section 2 marked [memory] needs a reading at a recorded level before it supports anything, by the repository's rule.
- Weyl, Nozick and Klein bear on the principle itself, not on one proposition. If they hold the principle as stated, the README's claim "what is proposed is how the pieces fit together" stands, but the opening definition should cite them.
- Living authors in section 1 (Kaloper, Padilla, Avelino, Lombriser, Damour, Donoghue, Uzan, Giulini, Flambaum) are the natural first reviewers, especially of H5, which contradicts a sentence of Kaloper and Padilla 2014.
````


### 2.3 THEORY-OF-OBJECTIVITY — one line added to the layout in `README.md`, after `README.md this page`

````text
├── CONTRIBUTORS.md           whose work the theory rests on, and what still has to be read
````


## 3. Prepared text: dessert

### 3.1 `studies/P13-gauge-meter/study.toml`

````toml
id = "P13"
title = "Is the running of the gauge couplings a second meter of the desert?"
short = "gauge-meter"
status = "idea"
question = "For each resident of the ledger, how much does it shift alpha_s, alpha and the ratio of the electron to the proton mass, and is any shift large enough to be read against measurement as a second meter next to the top mass?"
plain = "The top-quark mass is today the only meter of what lives in the desert, and it says how much but not where. A particle in the desert that feels the strong or electromagnetic force would also change how those forces grow or weaken with energy, and so the strength of electricity and the proton's mass at low energy. This study asks whether that change is big enough to be measured, which would give a second, independent reading of the same unknown."
next = "Read first: the running of alpha_s and alpha above a heavy coloured or charged threshold (one and two loops), and the SMASH vector-like quark. Then decide whether a plan is worth freezing or the study closes by citation."
depends = ["P2", "P3"]

[plan]
sha256 = ""
frozen = ""
history = []
````


### 3.2 `studies/P13-gauge-meter/README.md`

````markdown
# P13: Is the running of the gauge couplings a second meter of the desert?

Work package P13, added by [decision 0014](../../decisions/0014-study-p13-gauge-meter.md). State: [`STATUS.md`](../../STATUS.md).

## Question

The top-quark mass reads the transfer D to the Higgs quartic (P7): how much lives in the desert, not where. A resident that carries colour or hypercharge also changes the running of α_s and α above its mass. Through dimensional transmutation that moves Λ_QCD and hence the proton mass (m_p = C Λ_QCD), and through vacuum polarisation it moves α(0). For each resident of the ledger: how large are the shifts of α_s(M_Z), α(0) and β = m_e/m_p that it implies, and is any of them large enough to be read against measurement as a second meter?

## Why it matters

One meter and two unknowns (the size and the place of a resident) fix nothing (P9, P10). A second meter that responds differently to the place of a resident would turn the ledger into a system that can be solved or refuted. The low-energy world of atoms depends only on α and β; if the desert moves them, precision atomic measurements and clock comparisons become instruments of this project.

The framing comes from the owner's question of 2026-12-08 about a generator of the quantum world: the outputs α and β follow from five inputs at the Planck scale (g₂, g_Y, α_s, y_e, v/M_Pl) once the content of the desert is fixed, so the content of the desert is a parameter of that generator. The derivation is proposed for SEED's `docs/seed-function.md`; this study is its computational half.

## Instrument

The validated instrument of P2, extended only if a reading shows that the gauge running above a threshold is not already in it. No new code before the reading of the next step.

## Gates

To be fixed in `PLAN.md` from sources read at L3: at least one published shift of α_s or of the unification point from a heavy coloured state, reproduced before anything new is read.

## Pointers, not results

- **Expected size [memory].** Residents with no gauge charge (the real singlet, the radial mode of σ) do not change the gauge running at one loop; for them this meter reads nothing, and that is itself a result for the ledger. The SMASH vector-like quark is coloured and is the first case to compute.
- **The HRCM lattice [memory, from time-matters D1-098].** The bounds on the lattice step of time-matters convert to lengths whose Compton masses lie inside the desert (about 10⁴ and 10⁹ GeV, depending on whether an atom is one carrier). Whether such a lattice is a resident at all needs a model of how it couples to the Higgs field and to the gauge fields; that belongs to time-matters, and is recorded here only so that the ledger does not forget it.

## What it will not decide

It cannot show what a resident is. It can say, for each ledger entry, whether the gauge running gives a second reading, and how large it would have to be to be seen.

## Sources

None read yet for this study.
````


### 3.3 `decisions/0014-study-p13-gauge-meter.md`

````markdown
# 0014: a second meter, the running of the gauge couplings (study P13)

Date: 2026-12-08. Proposed by the owner in conversation (a generator of the quantum world, and where it should be referenced); written up by the assistant. It takes effect when the owner merges the pull request that adds it.

## Choice

Study P13 is added at the state `idea`. It asks whether residents of the desert shift α_s, α and m_e/m_p enough to be read as a second meter next to the top mass of P7. It depends on P2 (the instrument) and P3 (the map). Nothing is computed by this decision.

## Why now

P9 and P10 found that one meter with two unknowns predicts no mass. A second meter is the only route to "where". It is registered before any reading or run, so that it cannot be chosen after seeing a result (RULES.md section 2).

## Limits

The physics is prior art: threshold effects on the gauge running are textbook. What would be new is reading them as a meter of the desert, across the ledger, with the gates of this project. If the reading of the first step shows that the answer is already published, the study closes by citation.
````


### 3.4 Row added to `decisions/README.md`; then run `python tools/dessert.py build` to regenerate `STATUS.md` and `OWNER.md`

````markdown
| [0014](0014-study-p13-gauge-meter.md) | study P13: the running of the gauge couplings as a second meter of the desert |
````


## 4. time-will-tell — `docs/ROADMAP.md` (roadmap and agent prompt)

````markdown
# Time Will Tell: roadmap and the prompt for the working agent

Drafted 2026-12-08. Not a record: the decisions it proposes become records only when the author accepts them. Marks: **[read]** seen in a source this session (abstract or extract), **[memory]** recalled, to be checked before use.

## 1. The question

Is the randomness of a quantum measurement ignorance of a phase? The outcome of one run would be a function of a phase and of the setting, and quantum probabilities the distribution of that phase. Two candidate phases, both already held by the sibling projects:

- **A. The internal clock of a massive particle**, phase advancing at mc²/h in its rest frame: the rest phase of time-matters (HRCM, D1-071, D1-099), the Compton phase of THEORY-OF-OBJECTIVITY (P1), de Broglie's internal clock of 1924.
- **B. The local phase of the axion field.** In SMASH the axion is the phase of the Peccei–Quinn singlet σ [read]; as dark matter it oscillates everywhere at f = m_a c²/h, a clock shared by every laboratory. DESSERT P10 found that Planck-scale conditions do not fix m_a, so B must be tested across frequencies.

## 2. Refutation conditions, fixed before any result

1. **Locality.** A version where each outcome depends only on variables carried locally (shared background fields included) and on its own setting obeys |S| ≤ 2 (Bell, CHSH), and measured violations end it. It survives only as non-local, or with phase distributions that depend on the settings (measurement dependence), and it must say which.
2. **No content.** A version that reproduces every quantum probability by putting |ψ|² into the phase distribution, and predicts nothing new, is recorded as a reformulation of known physics.
3. **Unobservable phase.** If the phase cannot be observed in principle in any version, it cannot decide an outcome.

## 3. What the axion version adds, and what it cannot escape

**A cheap test.** If outcomes depend on the local phase of a field oscillating at f, the statistics of a quantum random source carry a modulation at f, and two independent sources share it with a common phase within the coherence time of the field. That is a search in existing data.

| m_a | f = m_a c²/h | period | what can sample it |
|---|---|---|---|
| 10⁻²² eV | 2.4 × 10⁻⁸ Hz | about 1.3 years | a decade of timestamped random bits |
| 10⁻¹⁷ eV | 2.4 × 10⁻³ Hz | about 7 minutes | a randomness beacon at one value a minute |
| 10⁻⁶ eV | 240 MHz | 4 ns | a fast quantum random-number generator, raw stream |
| 50–200 µeV (SMASH) [read] | 12–48 GHz | 20–80 ps | beyond raw streams; needs a dedicated set-up |

**Bell still applies.** A shared background field is a common local hidden variable, and Bell's bound covers it. B survives only if the field also reaches the choice of settings (measurement dependence, the superdeterministic escape). A field present since inflation is older than the window that cosmic Bell tests close with settings chosen by starlight and quasar light [memory]. That is its only route, and then the modulation is its test.

**Novelty.** One web search on 2026-12-08 found axion searches with quantum sensors, and no search for axion-frequency modulation in the outcome statistics of quantum random sources. Novelty: `unknown`.

## 4. Submodules

Read-only, under `related/`, fetched one level deep (THEORY-OF-OBJECTIVITY holds several of the others itself; the versions that count are the direct submodules).

| Path | URL | Why |
|---|---|---|
| `related/time-matters` | https://github.com/clickbytes/time-matters.git | the lattice walk on which CHSH is computed. Only if `main` is rebuilt from research-boilerplate; today `main` is itself a copy of time-matters |
| `related/theory-of-objectivity` | https://github.com/clickbytes/THEORY-OF-OBJECTIVITY.git | candidate A (P1); bounds on ultralight fields and v/Λ_QCD (O6, N7–N10) |
| `related/dessert` | https://github.com/clickbytes/dessert.git | candidate B (P10, SMASH, unfixed axion mass); holds SEED |
| `related/quasars` | https://github.com/clickbytes/quasars.git | cosmic Bell tests: epochs of the quasar light that chose the settings |

Dropped: mass-confusion (paradoxes of scale, not of measurement), SEED (reachable inside dessert). To check: time-matters-paradox-studies, kept only if it treats measurement paradoxes (tunnelling time, time of arrival).

## 5. Roadmap

Each phase ends with a decision record.

**Phase 0. Base and formulation** (the author's part)
- Choose the base of the repository (section 7).
- Approve the formulation and the three conditions of section 2, with B added as a second candidate.

**Phase 1. Constraints that can end versions by reasoning**
- CHSH in the walk; the minimal escape and its class.
- Observability of the phase (Wolf et al. 2011).
- What the cosmic Bell tests exclude for a common cause, and whether a field present since inflation falls outside it.

**Phase 2. The Born rule**
- For each surviving version: does the phase distribution relax to one that gives |ψ|², and on what time scale (Valentini's quantum equilibrium [memory])? A version with the Born rule put in by hand is a reformulation (condition 2).

**Phase 3. The axion-phase model, sealed before any data**
- p(t) = p₀ [1 + ε cos(2π f t + δ)]; the analysis plan with data sets, frequency grid, look-elsewhere correction, coherence between two independent sources, detection threshold; its hash committed before any data is read.

**Phase 4. The data test**
- Either a candidate line coherent across two independent sources, or a bound ε(f) over the accessible band. A null result is a bound on a coupling that may not have been bounded before.

**Phase 5. Return to the siblings**
- DESSERT: what a bound on ε(f) says about the residents of the desert.
- THEORY-OF-OBJECTIVITY: an oscillating field that moves outcome statistics would also move v/Λ_QCD; compare with O6 and N7–N10.
- quasars: the epochs of the cosmic Bell tests.
- Report the outcome to the umbrella repository.

## 6. The prompt for the working agent

Paste everything between the lines.

---

# Task: can a phase decide a quantum outcome?

You work in the GitHub repository clickbytes/time-will-tell. Its `main` currently holds a copy of the HRCM programme (time-matters, release 0.10.66) with sibling repositories as submodules under `related/`.

## 0. Before anything
1. Read `CLAUDE.md`, `WORKFLOW.md`, `HYPOTHESIS.md`, `docs/ROADMAP.md`, then this prompt. Follow the repository's own rules for claims, registry ids, proofs, tests and commits. Where this prompt and those files disagree, the files win; say so in your report.
2. Work on a new branch `research/d6-phase-and-outcome`, opened as a new direction D6 with its own registry file `registry/d6.toml`. Never push to `main`, never force-push, never rewrite existing claims of D1–D5. Submodules under `related/` are read-only; fetch them one level deep only.
3. Repository text is English.

## 1. The question
Is the randomness of a quantum measurement ignorance of a phase? The outcome of one run would be a function of a phase and of the setting, and quantum probabilities the distribution of that phase. Two candidate phases:
- A. The internal clock of a massive particle, phase advancing at mc²/h in its rest frame: the rest phase of this programme (D1-071, D1-099), the Compton phase of THEORY-OF-OBJECTIVITY (P1), de Broglie's internal clock of 1924.
- B. The local phase of the axion field. In SMASH the axion is the phase of the Peccei–Quinn singlet σ; as dark matter it oscillates everywhere at f = m_a c²/h. DESSERT P10 found that Planck-scale conditions do not fix m_a, so B must be tested across frequencies, not at one value.

## 2. Refutation conditions: record them as claims BEFORE any computation, never reword them after
1. Locality: a version where each outcome depends only on variables carried locally (shared background fields included) and on its own setting obeys |S| ≤ 2 (Bell, CHSH). Measured violations end it. It survives only as non-local, or with phase distributions that depend on the settings (measurement dependence). It must say which.
2. No content: a version that reproduces every quantum probability by putting |ψ|² into the phase distribution, and predicts nothing new, is recorded as a reformulation of known physics.
3. Unobservable phase: if the phase cannot be observed in principle in any version, it cannot decide an outcome.

## 3. Do, in this order. Stop at each ⛔ and report.
1. Literature first, reading level recorded for each (fulltext / abstract / secondary), every reference checked, not recalled: Bell 1964; de Broglie 1924; Valentini 1991 (quantum equilibrium); 't Hooft 2016 (cellular automaton); Hall 2010 on relaxing measurement independence (how much is needed to reproduce the singlet; a small fraction of a bit is recalled, verify); Wolf et al. 2011, CQG 28, 145017 (Compton-phase observability); Ballesteros, Redondo, Ringwald, Tamarit 2017, PRL 118, 071802 (SMASH, axion 50–200 µeV); Catillon et al. 2008, Found. Phys. 38, 659 and its critics (arXiv:1403.4580, arXiv:1409.0888); the cosmic Bell tests with stars and quasars (Handsteiner et al. 2017; Rauch et al. 2018; verify). Then search, describing the queries: has anyone looked for dark-matter-frequency modulation in the outcome statistics of quantum random sources?
2. CHSH in the walk. Take the two-particle walk of this programme, give each excitation a phase φ, define outcomes as a fixed function of (φ, local setting). Write the prediction in the study note BEFORE computing (expected: S ≤ 2 for every local rule). Compute S over the phase ensemble for the standard settings, and the quantum value for an entangled pair in the same walk (expected 2√2). Code with fixed seed, tests, `uv run pytest` green.
3. The minimal escape. Find the smallest change that reaches 2√2 and classify it: non-local (outcome depends on the far setting), or measurement-dependent (ρ(φ|a,b)); for the latter, compute the mutual information between phase and settings it needs and compare with Hall 2010. ⛔ Report: which candidates survive condition 1, and in which form.
4. Observability (condition 3): from Wolf et al. at full text, list the versions in which the phase is observable and the constraint each then meets. ⛔ Report.
5. Candidate B model, sealed before data. p(t) = p₀ [1 + ε cos(2π f t + δ)] for the probability of a given outcome. Write the analysis plan: data sets, frequency grid, look-elsewhere correction, coherence requirement between two independent sources (common f and phase within the field's coherence time), detection threshold. Commit it with its SHA-256 recorded before reading any data. ⛔ Stop: the author approves the plan before any data is read.
6. Do not start the data analysis in this task. List candidate data sets (randomness beacons, archived quantum random-number streams), and for each check and record: is the entropy quantum, are the timestamps reliable, what band of f it reaches (Nyquist and record length), licence.

## 4. Rules
- Assumed apart from derived; every assumption is a claim of type assumption.
- Novelty recorded honestly; almost everything here has precedents. Never claim priority.
- No parameter introduced only to obtain an expected result. Negative results are results.
- Every number from runnable code with a fixed seed and a test; every theorem with a written proof.
- Scope: nothing in this task changes HYPOTHESIS.md; a reformulation is the author's decision.

## 5. Hand back, in this order
1. What was decided: S for local rules, the quantum S, the minimal escape and its class.
2. What survives of A and B, against each of the three conditions.
3. The reading table: full reference, level read, what it states, whether it already contains a result.
4. The prior-work search for B, with queries.
5. The sealed analysis plan with its hash, and the table of candidate data sets.
6. What remains open, each with the first calculation that would decide it.
7. One recommended next step, and why it comes first.

---

## 7. A decision the author has to make first

On 2026-12-08 `main` of clickbytes/time-will-tell holds a copy of the full history of time-matters with the siblings as submodules. A draft built from research-boilerplate (formulation, three conditions, claims C-0001..C-0004, questions Q-0002..Q-0005, ten sources) exists only as a separate local history; the two share no commit and cannot be merged by a pull request.

1. **Boilerplate base.** Replace `main` with the boilerplate draft, add time-matters as a submodule. Cost: a force push over the copy.
2. **Time-matters base.** Keep the copy and work as direction D6, which is what the prompt above assumes. Cost: two repositories with the same history.
3. **Both, apart.** Push the boilerplate draft to a branch `boilerplate` for review, decide later. Cost: nothing now.

Recommended: 3 now. The prompt works on base 2 as it stands; under base 1, replace its section 0 with the rules of `AGENTS.md`.
````


## 5. AVED — init prompt

````markdown
# Init: AVED — Axion, Vacuum, Early universe, Desert

You are setting up and running the first iteration of a new research repository, clickbytes/AVED
(public, created empty by the author). Repository text is English.

## 0. Setup
1. Build the repository from clickbytes/research-boilerplate: copy it, start a fresh history, run
   `python init.py --name "AVED" --slug aved --author "Paweł Potępa" --repo clickbytes/AVED`.
   Read AGENTS.md and docs/FRAMEWORK.md before writing any record; they win over this prompt,
   and your report says where they differ.
2. Read-only submodules under related/:
   - related/dessert               https://github.com/clickbytes/dessert.git
     (initialise recursively, one level: it brings SEED, pinned where DESSERT uses it)
   - related/theory-of-objectivity https://github.com/clickbytes/THEORY-OF-OBJECTIVITY.git
     (NOT recursive: it already holds the other sibling repositories)
   Record in the workflow notes: only related/dessert is fetched recursively; nothing in related/ is edited.
   Related without a submodule: clickbytes/time-will-tell (shares the axion-mass record, owned here).
3. Work on the branch `version/0.1`. Never push to main, never force-push.
   `python build.py --check` before every commit.

## 1. Context (verify every number in its source before using it)
- DESSERT writes the desert between the top quark and the Planck scale as one number:
  λ(M_Pl) = λ_SM(M_Pl) + D, with budget B = 0.0019 for "empty". If λ(M_Pl) = 0 (SEED FOUNDATION F1),
  the top mass is a meter for D. With m_t = 172.57 GeV it reads D ≈ +0.010, about five budgets
  (DESSERT P7; SEED E1: critical top pole mass 170.97 GeV; E14: m_t(m_t) = 161.44 GeV).
- Only bosons supply a positive D; the simplest Higgs-portal dark matter is excluded (P4); a scalar
  with a vacuum value fills D at any mass (P3); in SMASH the push can sit anywhere below ~4×10¹⁰ GeV,
  and the second condition F2 adds nothing (P10). One equation fixes "how much", not "where".
- SMASH (Ballesteros, Redondo, Ringwald, Tamarit, PRL 118, 071802 (2017); arXiv:1610.01639): the axion
  is the phase of a singlet σ with v_σ = f_A; predicted m_A ≈ 50–200 µeV (SEED E12);
  m_A ≈ 57 µeV × (10¹¹ GeV / f_A); σ, H or a mixture can drive inflation.

## 2. The question (a draft; it becomes the formulation only when the author approves it)
Do three independent meters — the top mass (D), the axion mass (v_σ) and the CMB (λ_σ through
inflation) — pin one resident of the class "scalar with a vacuum value" to one place on the Compton
line between m_t and M_Pl? If no allowed combination closes, that resident is excluded as the filler
of the desert at that axion mass.

Unknowns: v_σ, λ_σ, λ_Hσ. Derived: the resident's mass M_σ = √(2λ_σ) v_σ and the threshold jump δλ.
Take the exact form of δλ and of M_σ from the literature; do not use a recalled formula unchecked.

## 3. Refutation condition, recorded as a decision before any computation, never reworded after
For each axion mass, the predicted λ_Hσ (from δλ of the top meter and λ_σ of the CMB) must satisfy
vacuum stability, perturbativity up to M_Pl, the constraints of the chosen inflation branch, and the
dark-matter abundance. If no λ_σ allowed by the CMB satisfies all of them, the class member is excluded
at that m_A.

## 4. Do, in this order. Stop at each ⛔ and report.
1. Records: HYPOTHESIS.md draft; the refutation decision; assumption claims (F1 holds; the resident
   class; the SMASH relations; the top-mass definition used); one question per step below; sources
   with reading levels.
2. Literature at full text, reading level recorded: both SMASH papers; the lattice topological
   susceptibility behind m_A(f_A); SMASH inflation branches (σ, H, mixed) and their r, n_s; current
   haloscope exclusions 10–400 µeV; current r bounds (Planck, BICEP/Keck); PDG m_t, α_s, m_H.
   ⛔ Report what each gives and every number that differs from section 1.
3. Gate: with the DESSERT engine, reproduce published SMASH numbers (threshold effect, stability region)
   to tolerances written in the plan before running. Nothing new is read until the gate passes; a failed
   gate is recorded, not tuned.
4. The map, as a plan sealed (hash committed) before computing: grid m_A ∈ 10–400 µeV × λ_σ over the
   CMB-allowed range × each inflation branch; Monte Carlo over m_t, α_s, m_H with a fixed seed; the
   top-mass definition (Monte Carlo, pole, MS-bar) as an explicit scenario switch, not a hidden choice.
   Output: δλ(M_σ) on the Compton line; the band of M_σ for each m_A; the predicted λ_Hσ and the
   Higgs–σ mixing angle; the region where everything closes ("oasis") and where it cannot ("mirage").
   State which parts of the map no planned experiment can test. ⛔ Report.
5. The decision table: for each future measurement — top threshold scan (FCC-ee class), axion
   haloscopes in the SMASH window (MADMAX class), CMB r (LiteBIRD, CMB-S4), Higgs–singlet mixing
   (HL-LHC, only for a light σ) — which part of the map it decides, and the sealed prediction it will
   be scored against. Verify each experiment's reach in its own sources before writing it.
6. Check whether the SMASH vector-like quark gives a measurable shift of α_s (a fourth meter); if it
   does, add it to the plan of step 4 before freezing it, with a pointer to DESSERT study P13.

## 5. Out of scope
Searching for the axion; quantum randomness (that is time-will-tell); changing the DESSERT engine
(raise an issue there instead); the HRCM lattice as a desert resident (raise an issue in time-matters:
it needs a model of how the lattice couples to the Higgs field first).

## 6. Rules
- Assumed apart from derived. Novelty recorded honestly; almost all physics here is published.
- No parameter introduced only to obtain an expected result. Negative results are results.
- Every number from a script with a fixed seed and a test; every theorem with a written proof.
- The formulation is the author's decision; everything you draft for it waits for the author's
  approval of the pull request of `version/0.1`.

## 7. Hand back, in this order
1. What the gate showed, and every disagreement with section 1.
2. The oasis/mirage map, with its scenario switches stated.
3. The decision table with its sealed predictions.
4. What no planned experiment can test.
5. Reading table: full reference, level read, what it states.
6. Open questions, each with the first calculation that would decide it.
7. One recommended next step, and why it comes first.
````


## 6. Applying the prepared changes

The patches are in `changes-2026-12-08.zip`.

````markdown
# How to apply (each change on its own branch, then a pull request)

SEED (default branch master):
    git checkout -b quantum-generator && git am SEED/0001-*.patch && git push -u origin quantum-generator

THEORY-OF-OBJECTIVITY:
    git checkout -b contributors && git am THEORY-OF-OBJECTIVITY/0001-*.patch && git push -u origin contributors

dessert:
    git checkout -b p13-gauge-meter && git am dessert/0001-*.patch && git push -u origin p13-gauge-meter

time-will-tell: time-will-tell.zip holds the research-boilerplate draft with its own history
(branches main and version/0.1). To keep it next to the current main for review:
    git fetch /path/to/unzipped/time-will-tell version/0.1:boilerplate && git push -u origin boilerplate
````
````

---

## Na chłopski rozum

Ten plik to cała dotychczasowa robota w jednym miejscu: co wiemy, co policzyliśmy, gdzie się pomyliliśmy i co jest następne, plus każdy kawałek kodu i każdy wynik, żeby następny agent mógł wszystko odtworzyć bez archiwów. Najważniejsze: kandydat na brakujący element pustyni (pole SMASH z warunkiem płaskiej doliny) przeżył dzisiejsze testy, ale nie łączy trzech sił, a o tym, czy zgadza się z teleskopami, rozstrzygnie jeden duży rachunek (B2). Najpierw warto jednak przeczytać dwie bardzo bliskie cudze prace.
