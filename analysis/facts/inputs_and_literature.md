# Inputs and literature facts

> Quoted passages are the words of their authors, cited where they appear; they are not covered by this repository's CC0 dedication.

Compiled 2026-12-09 by a literature-reading pass. Every number below carries a source identifier, the place in the source and the reading level actually reached.

Reading levels used:
- "abstract": the abstract text as returned by the arXiv API (export.arxiv.org) or INSPIRE; verbatim.
- "full text passage": the PDF (or TeX source) was downloaded and the passage read after text extraction (pdftotext). Greek letters and some symbols are lost in extraction; where a symbol was lost this is said, and the TeX source was read instead where noted.
- "listing page": a PDG summary-table or listing PDF, or an INSPIRE record listing.

Journal references marked "(from DOI string)" were inferred from the DOI where the arXiv record has no journal-ref field. Anything marked "(from memory, unverified)" was not checked in a source.

---

## 1. Standard Model inputs

PDG edition used: Review of Particle Physics 2026, F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026) (citation line printed on the PDG summary-table PDFs; pdg.lbl.gov/2026/). The 2026 edition exists on pdg.lbl.gov (home page read).

| quantity | value | source id | where in the source | reading level | note |
|---|---|---|---|---|---|
| top quark mass, direct measurements | 172.60 +- 0.27 GeV (S = 1.5) | PDG 2026, Summary Table "Quarks", t entry; same value "OUR AVERAGE of 172.60 +- 0.27 GeV" in the t-quark listing (rpp2026-list-t-quark.pdf) | Quarks summary table, line "Mass (direct measurements)"; listing p. with the average | listing page (PDF text) | Definition: extracted from event kinematics (Monte-Carlo mass, not a clean scheme). Footnote [b]: based on published Tevatron Run I/II and LHC 7 TeV measurements; Tevatron EWWG including unpublished Run II reports 173.2 +- 0.9 GeV |
| top quark mass, from cross-section measurements (MS-bar) | 162.5 +2.1 -1.5 GeV | PDG 2026, Summary Table "Quarks", t entry; listing "162.5+2.1 OUR AVERAGE" | line "Mass (from cross-section measurements)" | listing page | MS-bar scheme (symbol lost in extraction; PDG labels it the mass from cross-sections, footnote [a] points to the review "The Top Quark") |
| top quark pole mass, from cross-section measurements | 172.1 +- 0.6 GeV | PDG 2026, Summary Table "Quarks", t entry; listing "172.1 +- 0.6 OUR AVERAGE" | line "Mass (Pole from cross-section measurements)" | listing page | This is the pole-mass entry |
| indirect top pole mass from EW fit | 175.2 +- 1.8 GeV | PDG 2026 review 61 "Top Quark" (Revised September 2025, Canelli, Knue, Maltoni), introduction | text "tension at the 1.7 sigma level" | full text passage | Compared in the review with the LHC combination below |
| LHC combination of direct top mass (ATLAS+CMS, 7 and 8 TeV) | 172.52 +- 0.14 (stat) +- 0.30 (syst) GeV; total 0.33 GeV | arXiv:2402.08713, Phys. Rev. Lett. 132 (2024) 261902, DOI 10.1103/PhysRevLett.132.261902 | abstract; also PDG 2026 review 61, introduction and Table 61.19 last row ("LHC [1]: 172.52 +- 0.14 +- 0.30, 7 and 8 TeV, BLUE") | abstract and full text passage (PDG review) | Title: "Combination of measurements of the top quark mass from data collected by the ATLAS and CMS experiments at sqrt(s) = 7 and 8 TeV". Fifteen input measurements. Not "Run 1 ATLAS+CMS 2014" (arXiv:1403.4427 not opened; the 2024 paper is the latest I found) |
| Higgs boson mass | 125.13 +- 0.11 GeV (S = 1.5) | PDG 2026, Summary Table "Gauge and Higgs Bosons", H entry | line "Mass m" under H | listing page | |
| alpha_s(M_Z) | 0.1180 +- 0.0009 | PDG 2026 review 9 "Quantum Chromodynamics" (Revised August 2025, Huston, Rabbertz, Zanderighi), Sec. 9.4.8, Eq. (9.25) and Fig. 9.4 label | the equation is labelled "(PDG 2025 average)" in the 2026 edition | full text passage | The review text says the world average value is compared with the previous edition and numerous inputs were updated. Eq. number (9.25) read from extraction |
| W boson mass | 80.3625 +- 0.0077 GeV | PDG 2026, Summary Table "Gauge and Higgs Bosons", W entry | line "Mass m" under W; footnote [b] | listing page | Footnote [b]: this value does not include the CDF 2022 measurement (AALTONEN 22). Also in table: m_W/m_Z ratio 0.88136 +- 0.00015, m_Z = 91.1879 +- 0.0020 GeV |

Could not verify: the PDG listing for the Higgs mass and for the W mass (the listing PDFs at /2026/listings/ for H and W returned 404 under the file names I tried; only the summary table was read for those two). The LHC combination arXiv:1403.4427 (Run 1, 2014) was not opened. The MS-bar sub/superscript of the 162.5 GeV entry was lost in text extraction.

---

## 2. CMB parameters and the tensor bound

| quantity | value | source id | where in the source | reading level | note |
|---|---|---|---|---|---|
| n_s, Planck 2018 | 0.9649 +- 0.0042 (68 %, Planck TT,TE,EE+lowE+lensing) | arXiv:1807.06209 (Planck 2018 results VI, A&A 641, A6 (2020), DOI 10.1051/0004-6361/201833910) | Sec. 3.4 (Scalar spectral index), Eq. (21); Table 2 column TT,TE,EE+lowE+lensing | full text passage | Abstract quotes 0.965 +- 0.004 for "a combined analysis" (unspecified in the abstract) |
| n_s, Planck 2018 with BAO | 0.9665 +- 0.0038 (TT,TE,EE+lowE+lensing+BAO) | arXiv:1807.06209 | Eq. (39) (section number not recorded) | full text passage | |
| ln(10^10 A_s), Planck 2018 | 3.044 +- 0.014 (TT,TE,EE+lowE+lensing); 3.047 +- 0.014 with BAO | arXiv:1807.06209 | Table 2 (the table layout is scrambled in text extraction; the first value agrees with Table 1 "Plik" column, 3.044 +- 0.014, best fit 3.0448) | full text passage | Combined Plik+CamSpec in Table 1: 3.043 +- 0.014. Column assignment of the BAO value 3.047 +- 0.014 inferred from layout, check by hand |
| tau, Planck 2018 | 0.054 +- 0.007 | arXiv:1807.06209 | abstract | abstract | context |
| n_s, ACT DR6 alone | 0.9666 +- 0.0077 | arXiv:2503.14452 (ACT DR6 power spectra, likelihoods and LCDM parameters; JCAP 11 (2025) 062 per INSPIRE) | Table 5, column "ACT", row n_s | full text passage | Table row labels are shifted in text extraction; column order ACT, Planck, W-ACT, P-ACT, P-ACT-LB, P-ACT-LB2 read from the caption and cross-checked against the body numbers 0.9651, 0.9660, 0.9709 |
| n_s, ACT + WMAP (W-ACT) | 0.9660 +- 0.0046 | arXiv:2503.14452 | Eq. (36) and Table 5 | full text passage | |
| n_s, Planck (PR3, rerun with Sroll2) | 0.9651 +- 0.0044 | arXiv:2503.14452 | Eq. (36) and Table 5 | full text passage | |
| n_s, P-ACT (ACT + Planck) | 0.9709 +- 0.0038 | arXiv:2503.14452 | Sec. 8.3 text and Table 5 | full text passage | |
| n_s, P-ACT-LB (ACT+Planck+ CMB lensing from ACT and Planck + DESI DR1 BAO) | 0.9743 +- 0.0034 | arXiv:2503.14452 | Table 5; abstract quotes 0.974 +- 0.003 | full text passage and abstract | |
| n_s, P-ACT-LB2 (as above with DESI DR2 BAO) | 0.9752 +- 0.0030 | arXiv:2503.14452 | Table 5 | full text passage | Abstract of 2503.14452 does not quote this one; check by hand |
| ACT DR6 extended models | N_eff = 2.86 +- 0.13 (2.89 +- 0.11 with BBN); sum m_nu < 0.082 eV (95 %); dn_s/dlnk = 0.0062 +- 0.0052 | arXiv:2503.14454 (Calabrese et al., ACT DR6 constraints on extended cosmological models; JCAP 11 (2025) 063 per INSPIRE) | abstract | abstract | The abstract of 2503.14454 gives no r bound; the paper body was not opened |
| r upper bound, BICEP/Keck 2018 | r_0.05 < 0.036 (95 % CL); sigma(r) = 0.009 from simulations | arXiv:2110.00483 (BICEP/Keck XIII, Phys. Rev. Lett. 127, 151301 (2021)) | abstract | abstract | Data: BICEP2, Keck Array, BICEP3 through 2018 season plus Planck and WMAP maps |
| r bound, Planck 2018 with BK15 | r_0.002 < 0.055 (TT+lowE+lensing+BK15+BAO); r_0.002 < 0.058 (TT,TE,EE+lowE+lensing+BK15+BAO) | arXiv:1807.06209 | Eqs. (43), (44) (section number not recorded); Eq. (42) r_0.002 < 0.10 without BK15 | full text passage | BK15 not BK18 |
| tighter combined r bound | r < 0.032 (BK18 + Planck PR4 + BAO, 95 %) | arXiv:2112.07961 (Tristram et al., PRD 105, 083524, DOI 10.1103/PhysRevD.105.083524) | abstract | abstract | |
| tightest r bound found | r < 0.028 (95 %), 10 datasets incl. BK15, BK18, Planck PR3/PR4, LIGO-Virgo-KAGRA | arXiv:2208.00188 (Galloni et al., JCAP 04 (2023) 062) | abstract | abstract | Model: LCDM + r + n_t, with n_t free; the bound uses the gravitational-wave data and is not directly comparable to BK18+Planck+BAO |

Could not verify: any ACT DR6 bound on r (not looked for in the full text of 2503.14452 or 2503.14454). Whether the Planck 2018 abstract value n_s = 0.965 +- 0.004 corresponds to the TT,TE,EE+lowE+lensing combination (the body says it does for 0.9649 +- 0.0042; the abstract does not say). Results newer than 2025 for r (SPT-3G 2505.02827, BICEP/Keck 2016-2024 papers appearing in search) were seen only as titles and not read.

---

## 3. Forecast sensitivities

| quantity | value | source id | where in the source | reading level | note |
|---|---|---|---|---|---|
| LiteBIRD sigma(r) | delta r < 0.001 (total error, 68 %, for fiducial r = 0, including statistical, instrumental systematics, foregrounds, lensing, observer bias); the "full success criterion" | arXiv:2202.02773 (LiteBIRD Collaboration, "Probing Cosmic Inflation with the LiteBIRD CMB Polarization Survey", PTEP 2023, 042F01, DOI 10.1093/ptep/ptac150) | introductory text on the full success criterion; requirement table (Lv1.01, "total uncertainty of delta r < 1 x 10^-3"); Sec. 8 conclusions | full text passage | This is a requirement, not a computed forecast; the abstract carries no number. Total polarization sensitivity 2.2 microK-arcmin (abstract) |
| CMB-S4 sigma(r) | sigma(r) = 0.0005 for a non-detection (science-case requirement); detection of r > 0.003 at > 5 sigma | arXiv:1907.04473 (CMB-S4 Science Case, Reference Design, and Project Plan) | Sec. on small telescopes ("(r) = 0.0005 for a non-detection", Greek symbol lost in extraction); executive summary "r > 0.003 at greater than 5 sigma" | full text passage | Science Book arXiv:1610.02743: "will exceed the sigma(r) = 0.001 benchmark" (Sec. on the deep survey) and target sigma(r) = 0.001 with delensing |
| CMB-S4 sigma(N_eff) | 0.03 ("expected to reach a precision of sigma(N_eff) = 0.03"); goal N_eff <= 0.06 at 95 % | arXiv:1907.04473 | passage on light relics (section number not recorded); executive summary | full text passage | Science Book arXiv:1610.02743 says sigma(N_eff) ~ 0.02-0.03 |
| CMB-S4 sigma(n_s) | 0.002 (LCDM + running, with CMB-S4 noise); sigma(n_run) = 0.0029 | arXiv:1907.04473 | Sec. on the slope of the primordial spectrum | full text passage | Same passage gives Simons Observatory sigma(n_s) = 0.0027 and sigma(n_run) = 0.0038 |
| Simons Observatory sigma(r) | 0.0024 (baseline, no systematics), 0.003 (baseline), 0.002 (goal), for r = 0; "target level sigma(r) = 0.003" in the abstract | arXiv:1808.07445 (Simons Observatory: science goals and forecasts, JCAP 1902 (2019) 056) | abstract (0.003); Table 9, row "r" (columns SO-Baseline no syst, SO-Baseline, SO-Goal, Current 0.03); list of key science goals | abstract and full text passage | Table 9 column headers read from a text extraction with partial layout loss |
| Simons Observatory sigma(N_eff) | 0.055 (SO-Baseline, Fisher), 0.050 (SO-Goal); Table 9: 0.055 / 0.07 / 0.05 | arXiv:1808.07445 | Eq. (6) (section number not recorded); Table 9 | full text passage | |
| Simons Observatory sigma(n_s) | 0.0027 (from the CMB-S4 paper) | arXiv:1907.04473 | see above | full text passage | The SO paper itself: not found as a stated number in the passages searched |

Could not verify: a computed (not required) LiteBIRD forecast sigma(r); the CMB-S4 numbers after the 2019 science case (later CMB-S4 documents, including any 2023-2025 re-scoping, were not looked up); the SO sigma(n_s) in the SO paper itself.

---

## 4. Threshold stabilisation of the EW vacuum by a heavy scalar singlet

| quantity | value | source id | where in the source | reading level | note |
|---|---|---|---|---|---|
| Elias-Miro et al.: title, authors, journal | "Stabilization of the Electroweak Vacuum by a Scalar Threshold Effect"; Joan Elias-Miro, Jose R. Espinosa, Gian F. Giudice, Hyun Min Lee, Alessandro Strumia; JHEP 06 (2012) 031 (INSPIRE; DOI 10.1007/JHEP06(2012)031); report CERN-TH/2012-059 | arXiv:1203.0237 | arXiv API record, INSPIRE record, TeX source | abstract and listing page | |
| their abstract (verbatim) | "We show how a heavy scalar singlet with a large vacuum expectation value can evade the potential instability of the Standard Model electroweak vacuum. The quartic interaction between the heavy scalar singlet and the Higgs doublet leads to a positive tree-level threshold correction for the Higgs quartic coupling, which is very effective in stabilizing the potential. We provide examples, such as the see-saw, invisible axion and unitarized Higgs inflation, where the proposed mechanism is automatically implemented in well-defined ranges of Higgs masses." | arXiv:1203.0237 | abstract | abstract | |
| tree-level shift of the Higgs quartic | lambda = lambda_H - lambda_HS^2 / lambda_S below M_S; shift delta-lambda = lambda_HS^2 / lambda_S | arXiv:1203.0237 | Sec. 2.1 "Threshold Effect", Eq. (5) and the text after it (read in the TeX source, art.tex lines 132-135) | full text passage | Their potential: V0 = lambda_H (H^dag H - v^2/2)^2 + lambda_S (|S|^2 - w^2/2)^2 + 2 lambda_HS (H^dag H - v^2/2)(|S|^2 - w^2/2); singlet S is complex. Normalisation of lambda_HS therefore differs from Lebedev's and SMASH's |
| condition on the singlet mass | needs M_S < Lambda_I (the instability scale); mechanism "independent of the singlet mass" in size | arXiv:1203.0237 | Sec. 2.1 (condition M_S < Lambda_I), Conclusions | full text passage | Fig. 3 uses M_S = 10^4, 10^6, 10^8, 10^10 GeV with Lambda_I(SM) ~ 4 x 10^10 GeV (one-loop RG-improved potential; m_h = 125, M_t = 173.2, alpha_s = 0.1183); the tree-level-RG scale quoted in the text for lambda = 0 is 2 x 10^9 GeV |
| required size of the shift | no single number; Fig. 3 plots Lambda_I against delta-lambda; the text says a "very moderate" shift raises Lambda_I a lot and "can easily make the EW vacuum absolutely stable"; for lambda_HS < 0 "larger values of the shift" are required (Sec. 2.3, Fig. 4 with M_S = 10^8 GeV) | arXiv:1203.0237 | Sec. 2.2, 2.3, Figs. 3-4 | full text passage | I did not read numbers off the figures |
| Lebedev: title, author, journal | "On Stability of the Electroweak Vacuum and the Higgs Portal"; Oleg Lebedev; Eur. Phys. J. C 72 (2012) 2058 (INSPIRE; DOI 10.1140/epjc/s10052-012-2058-2); report DESY 12-028 | arXiv:1203.0156 (v3) | arXiv API record, INSPIRE record | abstract and listing page | |
| his abstract (verbatim) | "In the Standard Model (SM), the Higgs mass around 125 GeV implies that the electroweak vacuum is metastable since the quartic Higgs coupling turns negative at high energies. I point out that a tiny mixing of the Higgs with a heavy singlet can make the electroweak vacuum completely stable. This is due to a tree level correction to the Higgs mass-coupling relation, which survives in the zero-mixing/heavy-singlet limit. Such a situation is experimentally indistinguishable from the SM, unless the Higgs self-coupling can be measured. As a result, Higgs inflation and its variants can still be viable." | arXiv:1203.0156 | abstract | abstract | |
| Lebedev tree-level relation | m_1^2 ~ 2 (lambda_h - lambda_hs^2 / (4 lambda_s)) v^2, i.e. the quartic that fixes m_h is lambda_h - lambda_hs^2/(4 lambda_s) ~ 0.13 | arXiv:1203.0156 | Sec. 2 (TeX source stability.tex, potential V = lambda_h h^4/4 + lambda_hs s^2 h^2/4 + lambda_s s^4/4 + ..., about lines 176 and 240-257) | full text passage | Real singlet; different normalisation from 1203.0237 |
| Lebedev size of the shift / singlet mass | For a TeV-scale singlet the correction to the quartic can be of order 100 %; for a very heavy singlet (m_2 >> TeV) the low-energy mass-coupling relation is not affected, the quartic receives the singlet-induced contribution above the threshold; the mixing can be as small as 10^-7 with the constraint from "activating" the singlet below the SM instability scale. Numerical example (Fig. 1, lambda_s = 0.01, singlet mass sub-TeV): positive quartic at all scales if lambda_hs^2/(4 lambda_s) is greater than about 0.015 | arXiv:1203.0156 | Sec. 2.2 around Eqs. (13)-(14), and Sec. 2.3 numerical example | full text passage | 1-loop RGEs in that example, so the 0.015 figure is a 1-loop-RG, sub-TeV-singlet example; not a general bound |
| SMASH paper: tree-level threshold | lambda-bar_H = lambda_H - lambda_Hsigma^2 / lambda_sigma (Eq. "eq:treematching"); threshold parameter delta = lambda_Hsigma^2 / lambda_sigma (Eq. "THc"); needs m_rho < Lambda_I | arXiv:1610.01639, local copy external/arxiv/1610.01639/SMASHJCAP_re3vised.tex, lines 1004-1026 | Sec. "Stability in the Higgs direction: threshold mechanism" | full text passage (local TeX) | |
| SMASH paper: required delta | stability up to ~30 M_P needs a minimum delta that depends on m_t (Fig. mindelta, one-loop RGEs; line 1142); conclusion: "stability can be achieved if ... delta is between 10^-3 and 10^-1" (line 2185) | arXiv:1610.01639 | tex lines 1142, 2185 | full text passage (local TeX) | |
| SMASH paper: one-loop matching | Not a formula. Procedure stated in words (tex line 1265): "We go beyond the matching of equation (eq:treematching) by doing the matching at one-loop. This is achieved by identifying the derivatives of the SM effective potential with those of the SMASH effective potential evaluated at the one-loop corrected version of (sline1)." Also line 1277: "the true threshold is given by the tree-level delta of equation (THc) supplemented by additional corrections"; line 2623: for very small |lambda_Hsigma| "the threshold stabilisation mechanism would need one-loop threshold effects" | arXiv:1610.01639 | tex lines 1265, 1277, 2623 (Sec. numerical scan; Sec. on tuning) | full text passage (local TeX) | No closed-form one-loop delta lambda_H in the paper; Eq. (sline1) is the SMASH one-loop effective potential line, not read in detail |
| 1203.0237: one-loop matching | No explicit one-loop matching formula. The paper says one-loop RG effects "are typically less important than the tree-level matching condition" and in the numerics includes "the finite one-loop contributions not captured by RG evolution" in the running quartics, with the instability scale shifting by up to an order of magnitude (citing their refs [CEQ, EEGIRS]) | arXiv:1203.0237 | Sec. 2.1 and the numerical-analysis paragraph in Sec. 2.2 (TeX lines 218, 240) | full text passage | |
| Generic one-loop matching of a real singlet to SMEFT | Tree level: lambda -> lambda_h - A^2/M^2 (A the |H|^2 phi trilinear); the one-loop results given are for the dimension-six coefficients (C_H, C_H-box) and anomalous dimensions, not for a one-loop shift of lambda_h | arXiv:1811.08878 (Jiang, Craig, Li, Sutherland, JHEP 02 (2019) 031) Eq. for delta lambda_h = -A^2/M^2; arXiv:2003.05936 (Haisch et al., JHEP 04 (2020) 164) Eq. (quartictree) lambda_h^(0) = -A^2/M^2 | TeX sources, Sec. tree-level and one-loop results | full text passage (partial) | Different model (real singlet with trilinear portal A, no vev); I grepped for a one-loop lambda_h shift and found none, but did not read both papers fully |
| Das, Huitu, Karkkainen on the threshold | Universe 9 (2023) 43 abstract states: "The ... SM Higgs quartic coupling corrections are found to be proportional to the threshold correction. A large correction (>~5%) implies vacuum instability in the model" | DOI 10.3390/universe9010043 (see item 5) | abstract (via INSPIRE record) | abstract | Sentence partly garbled in the INSPIRE abstract (a symbol was dropped); the full paper was not read |

Could not verify: whether a published closed-form one-loop threshold correction to lambda_H exists for the vev-portal complex-singlet case: none found in 1203.0237, 1610.01639 or the generic-singlet papers I searched; the Das-Huitu-Karkkainen papers (item 5) use the tree-level threshold in the part I read (arXiv:1912.01483, Sec. A "Threshold correction", Eqs. (7)-(10)). The Elias-Miro et al. papers cited as [CEQ, EEGIRS] in 1203.0237 were not opened. The JHEP and EPJC journal references come from INSPIRE (page, volume, year) and the DOI strings.

---

## 5. Das, Huitu, Karkkainen

INSPIRE author query (a Huitu and a Karkkainen) returned 14 records. The following are by C. R. Das, Katri Huitu, Timo J. Karkkainen (all about SMASH, the "Standard Model - Axion - Seesaw - Higgs portal inflation" model, which has a complex singlet sigma with portal coupling, type-I seesaw right-handed neutrinos and a vector-like quark):

| quantity | value | source id | where in the source | reading level | note |
|---|---|---|---|---|---|
| "SMASH-ing Vacuum Metastability" | C. R. Das, Katri Huitu, Timo J. Karkkainen. Abstract: SMASH solves five problems and "numerically ... also the sixth problem 'Vacuum Metastability' through the extended scalar sector" | arXiv:1810.13232 | abstract | abstract | No journal ref in the records returned |
| "Neutrinos, vacuum stability and triple Higgs coupling in SMASH" | Timo J. Karkkainen, Katri Huitu, C. R. Das. Abstract: "...We solve the vacuum metastability problem ... discuss the one-loop correction to triple Higgs coupling lambda_HHH ... In fact, we perform a full two-loop renormalization group analysis of the SMASH model." | arXiv:1912.01483 | abstract; Sec. A "Threshold correction" (Eqs. 7-10) and the RG section | abstract and full text passage | The two-loop beta functions are taken from Ballesteros, Redondo, Ringwald, Tamarit, JCAP 2017, 001 (ref. [20] in this paper), and solved numerically (14 coupled equations); so this paper uses, not derives, the two-loop RGEs |
| "The Higgs Trilinear Coupling and the Scale of New Physics for the SM-Axion-Seesaw-Higgs Portal Inflation (SMASH) Model" | C. R. Das, Katri Huitu, Timo J. Karkkainen. Universe 9 (2023) 43, DOI 10.3390/universe9010043 | INSPIRE record 2606292 (no arXiv number in the record; MDPI preprint DOI 10.20944/preprints202211.0538.v1) | INSPIRE abstract | abstract | Same content as 1912.01483 plus threshold-size result quoted in item 4 |
| conference/proceedings versions | "SMASH model and atmospheric neutrino mass splitting" J. Phys. Conf. Ser. 1390 (2019) 012076; "Neutrino Mass and Singlet in BSM" Phys. Part. Nucl. 51 (2020); "Finding new physics, phenomenological, experimental and astrophysical predictions" J. Phys. Conf. Ser. 1690 (2020) 012091 (with Kurmanaliyev, Mauyey) | INSPIRE records | listing | listing page | |

Answer to the question as posed: there is no paper by these authors specifically titled as a derivation of two-loop RGEs with a complex singlet; the papers above carry out a full two-loop RG analysis of SMASH (type-I seesaw, complex singlet with Higgs portal) numerically, using the two-loop beta functions of Ballesteros et al. (JCAP 2017, 001).

Could not verify: arXiv numbers of the Universe 2023 paper and of the proceedings papers (none in INSPIRE); whether the Ballesteros et al. reference is arXiv:1610.01639 (its journal ref, JCAP 2017, matches the SMASH paper listed in this repository; not checked against the arXiv record). The Das-Huitu-Karkkainen text was read only for arXiv:1912.01483, not for 1810.13232 or the 2023 version. Queries tried: "a Das, Dipankar and a Huitu, Katri and a Karkkainen" (0 hits); "a Huitu, K and a Karkkainen, T and t two-loop" (0 hits); "a Huitu and a Karkkainen" (14 hits); "a Karkkainen and a Huitu" (14 hits); "a Das and a Huitu and a Karkkainen" (6 hits); title queries on SMASH.

---

## 6. Axion dark matter mass in the post-inflationary scenario; haloscopes at 50-200 microeV

Simulations (2020-2026):

| quantity | value | source id | where in the source | reading level | note |
|---|---|---|---|---|---|
| Gorghetto, Hardy, Villadoro, "More Axions from Strings" | lower bound m_a >~ 0.5 meV (N_DW = 1, KSVZ) and >~ 3.5 meV (N_DW = 6) for the reference parameters chosen; the naive misalignment-only value is ~0.028 meV; allowed post-inflationary window 0.5-20 meV in their conclusion | arXiv:2007.04990, SciPost Phys. 10, 050 (2021), DOI 10.21468/SciPostPhys.10.2.050 | Eqs. (6), (7); conclusion text "m_a ~ 0.5 - 20 meV" | abstract (qualitative: "lower bound ... substantially stronger than the naive one from misalignment") and full text passage (numbers) | The >~ symbol was lost in extraction; read as lower bound from the surrounding sentence ("lower bounds on the axion mass") |
| Buschmann et al., "Dark Matter from Axion Strings with Adaptive Mesh Refinement" | m_a in (40, 180) microeV | arXiv:2108.05368, Nature Commun. (DOI 10.1038/s41467-022-28669-y) | abstract | abstract | Abstract also says previous static-lattice predictions spanned 25 to over 500 microeV |
| Kim, Park, Son, "Axion Dark Matter from Cosmic String Network" | derives a lower bound on the axion mass; no number in the abstract | arXiv:2402.00741 | abstract | abstract | Number not read |
| Saikawa, Redondo, Vaquero, Kaltschmidt, "Spectrum of global string networks and the axion dark matter mass" | m_a ~ 95-450 microeV | arXiv:2401.17253, JCAP 10 (2024) 043 | abstract | abstract | Static lattice up to 11264^3 sites; simple power-law extrapolation |
| Benabou, Buschmann, Foster, Safdi, "Axion mass prediction from adaptive mesh refinement cosmological lattice simulations" | m_a in (45, 65) microeV; preliminary evidence it could rise to as much as 300 microeV when string-wall collapse is included | arXiv:2412.08699 | abstract | abstract | Scale-invariant spectrum within 1 % |
| Correia, Hindmarsh, Lizarraga, Lopez-Eiguren, Rummukainen, Urrestilla, "The axion mass in the post-inflationary scenario in a minimal scaling model" | m_a = 17.46(84) microeV (minimal model, 12288^3 grids); non-minimal models "below about 40 microeV" | arXiv:2609.20801 | abstract | abstract | Contradicts the larger-mass results; included as the most recent entry |

Haloscopes:

| quantity | value | source id | where in the source | reading level | note |
|---|---|---|---|---|---|
| MADMAX (dielectric haloscope) | planned range 40-400 microeV (10-100 GHz) | arXiv:2003.10894 (MADMAX Status Report) | abstract | abstract | Prototype result: first search at 76.56-76.82 and 79.31-79.53 microeV, |g_agg| down to ~2 x 10^-11 GeV^-1: arXiv:2409.11777, PRL 135 (2025) 041001 (abstract) |
| ALPHA (plasma haloscope, Yale) | Phase I 10-20 GHz (~40-80 microeV) | arXiv:2608.10292 | abstract | abstract | Design and sensitivity projection; no scan done yet |
| ORGAN (cavity, Perth) | planned 15-50 GHz (60-210 microeV) | arXiv:1706.00209 | abstract | abstract | Phase 1a result: excluded g_agg >= 3 x 10^-12 GeV^-1 at 63.2-67.1 microeV (arXiv:2203.12152, Sci. Adv. 8, eabq3765, abstract). That abstract also states SMASH predicts axion DM in 50-200 microeV, needing 12-48 GHz |
| ORGAN-Q | 25.45-26.27 microeV (6.15-6.35 GHz) | arXiv:2407.18586, PRD 111, 095007 (2025) | abstract | abstract | Below the 50-200 microeV window |
| QUAX | 43 microeV (10.40 GHz, arXiv:2012.09498); 36.52-36.55 microeV (8.83 GHz, arXiv:2402.19063) | those two | abstracts | abstract | Below 50 microeV |
| HAYSTAC Phase II | 16.96-19.46 microeV | arXiv:2409.08998, PRL 134, 151006 (2025) | abstract | abstract | Below the window |
| CAPP | 4.24-4.91 microeV (1.025-1.185 GHz) in the CAPP-MAX paper | arXiv:2402.12892 | abstract | abstract | Below the window; I found no CAPP result in 50-200 microeV |

Could not verify: the exact numerical m_a range stated in the Kim-Park-Son abstract; whether Buschmann et al. also published a later mass window; coverage plans of other experiments (CADEx, BREAD, DALI, TASEH, ADMX) were not searched. MADMAX full-scale schedule and funding status were not checked. The ORGAN planned range comes from a 2017 abstract and may have been revised.

---

## Things a reviewer should check by hand

1. PDG 2026 numbers were taken from PDF text extraction of the Summary Tables; the ordinary values (172.60 +- 0.27, 125.13 +- 0.11, 80.3625 +- 0.0077) are clean, but the MS-bar sign and scheme marker next to 162.5 GeV was lost. The alpha_s equation number (9.25) and its "(PDG 2025 average)" label should be checked against the printed review.
2. Planck 2018 Table 2: the column assignment of ln(10^10 A_s) = 3.047 +- 0.014 (with BAO) was inferred from a scrambled extraction. The values 3.044 +- 0.014 and n_s = 0.9649 +- 0.0042 are consistent with Eq. (21) and Table 1.
3. ACT DR6 Table 5: the column order (ACT, Planck, W-ACT, P-ACT, P-ACT-LB, P-ACT-LB2) comes from the caption; the row alignment was shifted in extraction. n_s = 0.9752 +- 0.0030 for P-ACT-LB2 is not in the abstract.
4. The LiteBIRD delta r < 0.001 is a mission requirement ("full success criterion"), not a forecast with a stated central procedure; CMB-S4 numbers are 2019 values.
5. The Greek-letter loss in extraction: sigma(r), sigma(N_eff) and sigma(n_s) lines were identified by context; verify each in the PDF.
6. In 1203.0237 the potential normalisation uses 2 lambda_HS for the portal term, so delta-lambda = lambda_HS^2 / lambda_S; in Lebedev's paper the portal term is lambda_hs/4 and the combination is lambda_hs^2/(4 lambda_s); SMASH uses lambda_Hsigma^2 / lambda_sigma. The three are not interchangeable without checking each Lagrangian.
7. No closed-form one-loop threshold correction to the Higgs quartic from a heavy vev-singlet portal was found. SMASH describes the one-loop matching only in words (tex lines 1265, 1277). If the project needs the formula, it has to be derived or taken from the SMASH authors' code, not from these papers.
8. The Das-Huitu-Karkkainen question: only arXiv:1912.01483 was read beyond its abstract; the 2023 Universe paper has no arXiv number in INSPIRE, and the claim that the two-loop beta functions come from Ballesteros et al. rests on one citation line in 1912.01483.
9. The axion simulation results disagree by an order of magnitude (17 microeV to 450 microeV); the ranges above are the authors' stated ones, taken from abstracts, and Gorghetto et al. numbers (meV) come from the body text.
10. Several 2026 arXiv numbers (for example 2609.20801, 2608.10292) were seen only through the arXiv API abstract; their revision status was not checked.
