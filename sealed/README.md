# Sealed predictions

A sealed file is written once, from result files of this repository, before the measurement it speaks about. It is never edited; a later version is a new file.
The seal is the SHA-256 below together with the commit that added the file. On 2026-12-09 the author allowed the hashes to be published; they are in the notes of the releases v0.6.0 and v0.7.0 of this repository.

| file | sealed on | commit that added it | SHA-256 | written by |
| --- | --- | --- | --- | --- |
| PREDICTIONS-2026-12.md | 2026-12-09 | 15be2049beb5f26ecafc28f7c89803836dad608d | 98560bd870c464f6ff47fd0d0123dbdcb1ff3c18f9bdcca5d25fd811fde68ad6 | `analysis/v06/seal.py` (I-0006) |
| ADDENDUM-2026-12.md | 2026-12-09 | 6168b07d518950d298683feb2f6ae01393c3aa8b | e4cc4f7838a8b513474c7e27395870d1b03ce6bdd6eee0ce6ff9c6ed755fd554 | `analysis/v07/addendum.py` (I-0007) |
| ADDENDUM-2026-12-b.md | 2026-12-09 | 55acea01096d4b8033925e0c2539c9cf3c67942e | 4373ab5dcb1dac1d45251e17268e2d48e1c169cf8b28bcfc30d105f16135a978 | `analysis/v14/addendum.py` (I-0014) |

`tests/test_v06_seal.py` checks that the file still has this hash and that the generator still writes the same bytes from the same result files.
`tests/test_v07_yukawa.py` does the same for the addendum, and `tests/test_v14_running.py` for the second addendum.

## Known after sealing

- 2026-12-09, I-0007 (D-0007): the range of the neutrino Yukawas quoted in section 4 of `PREDICTIONS-2026-12.md` was the solver's bracket, and its falsifier 2 (n_s above 0.986) holds only for y4 up to 0.004. `ADDENDUM-2026-12.md` gives the range, n_s and r along it, and the corrected falsifier. The sealed file is not edited.
- 2026-12-09, I-0008 (C-0049): section 4 of `PREDICTIONS-2026-12.md` quotes an estimate that a KSVZ quark is worth 0.4 to 4.3 standard errors of alpha_s. Propagated through the engine it moves r at the Jordan scale by 1.4 % to 4.3 %, a quarter of a standard error or less, and nothing at the Einstein scale. The estimate overstated the effect; no falsifier changes.
