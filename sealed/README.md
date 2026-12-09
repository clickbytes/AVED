# Sealed predictions

A sealed file is written once, from result files of this repository, before the measurement it speaks about. It is never edited; a later version is a new file.
The seal is the SHA-256 below together with the commit that added the file. **The hash has not been published outside this repository**; doing so is the author's decision.

| file | sealed on | commit that added it | SHA-256 | written by |
| --- | --- | --- | --- | --- |
| PREDICTIONS-2026-12.md | 2026-12-09 | 15be2049beb5f26ecafc28f7c89803836dad608d | 98560bd870c464f6ff47fd0d0123dbdcb1ff3c18f9bdcca5d25fd811fde68ad6 | `analysis/v06/seal.py` (I-0006) |

`tests/test_v06_seal.py` checks that the file still has this hash and that the generator still writes the same bytes from the same result files.
