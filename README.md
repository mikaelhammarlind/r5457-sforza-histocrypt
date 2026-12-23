# DECODE R5457 (ASMi, Carteggio Visconteo-Sforzesco, cart. 1597, no. 157): HistoCrypt 2027 supporting files

Supporting package for a HistoCrypt 2027 AI-assisted cipher solution submission by **Mikael Hammarlind** (Independent researcher).

## Provenance

- **DECODE record:** [R5457](https://de-crypt.org/decrypt-web/RecordsView/5457), Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597, no. 157, one page, 13 rows.
- **Catalogue:** cyphersolver catalogue 2413. Solution issue: https://github.com/dbourdeau/cyphersolver/issues/3333
- **Credit:** transcription, solver (own C program), reading and translation made with Claude (Anthropic), for Mikael Hammarlind (as stated in #3333). Image and record: DECODE database (Héder and Megyesi 2022).

## Transcription

- `transcription/transcription_v2.txt`: corrected transcription v2 as posted, SHA-256 `2892311fb52c8a93db23a63d158967918a2134a6438bbf927a80ac25ee8e6498`. v2 contains three post-solution corrections against the image, disclosed in #3333. The blind transcription v1 (trans_v1, SHA-256 `ea68eb9176e5a2a796da275af437cb81d1092bcb22bf49e884247dd12e25ecad`) is the blind test; the v1 file itself is not among the local working files.

## Key

- `key/key_3333.txt`: letter signs by plaintext letter, word signs (qp = che, qz = como, qzb = non, q= = per, 22 = et, q" = quello), nulls (9-, tt, tttp, bz) and label descriptions.
- Key obtained from the ciphertext alone (homophonic simulated annealing, 4-gram model, no crib, no key); word signs, nulls and rare letters completed by hand from context.

## Plaintext

- `decoded/decoded_3333_row_by_row.txt`: row-by-row decode as posted. Reading and English translation are in `issue/solution_2413_R5457_ready.txt`. A letter on "questa treugua o pace"; not dated.

## Controls and later addition

- Reported in #3333: blind v1 real text -2661.2 (all 24 restarts the same optimum), best of two shuffles -2800.9; v2 real -2554.3, best of six shuffles -2693.3.
- `issue/comment_3333_addition_heldout_quale.md`: addition supplied by Mikael Hammarlind, included verbatim: a 4-fold held-out test of the letter key on blind v1 (312 of 357 letter signs = 87% agree; none of 8,000 shuffled keys reached the real score), and the proposed hypothesis `q-a` (row 5) = "quale" (status: hypothesis). The same text is included verbatim in `additional_notes` of `portal/r5457_portal.json`.
- `issue/verify_r5457_original.py`: the original checking script, kept for reference; it reads the original attachment path. Use `verify.py` instead.

Portal import files: `portal/` holds the ready-to-import portal JSON (format histocrypt-ai-cipher-solution, version 1), the field-by-field guide, and `portal/alignment_portal.txt` (the alignment from the JSON).

## Quick verification

Requires only Python 3 (standard library):

```bash
python3 verify.py
sha256sum -c SHA256SUMS
```

`verify.py` checks the locked transcription hashes, reapplies the key to the transcription, regenerates the portal alignment and compares it with the portal JSON, checks the saved control results, checks every checksum in `SHA256SUMS`, and checks that no image or archive files are present. It prints `ALL VERIFICATION CHECKS PASSED` when everything is consistent. `SHA256SUMS` lists every file in this folder except itself.

## Excluded materials

- **No archive images are included** in this package (no .png, .jpg, .jpeg, .pdf, .tif or .webp files). The DECODE image is available only to authenticated DECODE users.
- No zip or other archive files are included; all files are unpacked.
- No third-party corpora are included.
- Nothing in this package has been uploaded to GitHub or Zenodo or submitted to the HistoCrypt portal.

## Files

- `decoded/decoded_3333_row_by_row.txt`
- `issue/comment_3333_addition_heldout_quale.md`
- `issue/issue_3333_body.md`
- `issue/solution_2413_R5457_ready.txt`
- `issue/verify_r5457_original.py`
- `key/key_3333.txt`
- `portal/alignment_portal.txt`
- `portal/r5457_portal.json`
- `portal/r5457_portal_fields.md`
- `transcription/transcription_v2.txt`
- `verify.py`
- `README.md` (this file)
- `SHA256SUMS`
