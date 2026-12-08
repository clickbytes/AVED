# Changelog

What changed in what a reader is given, by version. Every entry says which way it cut for the hypothesis: `[for]`, `[against]` or `[neutral]`. A reader is told to weigh the authors' judgement by that ratio, and `python research.py stat` counts it. An entry says what was overturned, not only what was added.

Version numbers: `0.Y.Z`, where `Y` is the iteration and `Z` an erratum to it. Whether the formulation in HYPOTHESIS.md changed is not in the number: a decision record says so, and [VERSIONS.md](VERSIONS.md) shows it. `1.0.0` is reserved for the first formulation with explicit assumptions, its core claims derived, and at least one falsifiable prediction that was not put in by hand. Tooling and rules take no number. A version is in progress until this file has a section for it.

## Unreleased


- [neutral] The repository starts from the research boilerplate: records, one validator, generated views (D-0001). `main` is an index and each iteration is one branch `version/0.Y`; the README is compiled from the records and `VERSIONS.md` lists the released versions.
- [neutral] Step 1 of the master prompt recorded before any computation: the refutation condition (D-0002), the iteration split and the bootstrap commit (D-0003), assumptions C-0001 to C-0005, questions Q-0002 to Q-0007, sources S-0001 to S-0015 (two read as extracts, thirteen not read). Overturned in the prompt so far, pending the primary sources (Q-0002): PRL 118, 071802 is arXiv:1608.05414 per SEED E12, not 1610.01639; DESSERT P7 uses 172.60 GeV, not 172.57; the SMASH jump that gives F1 is 0.0112 to 0.0116, and P10's window starts at 10^8 GeV only because its scan does. Q-0006 asks whether the CMB fixes lambda_sigma at all without xi_sigma.
