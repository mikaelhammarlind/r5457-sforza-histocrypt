# Changelog

## v1.1.0 - Contemporary key sheet found (DECODE R2853, Gian Filippo Fieschi, 21 May 1455)

Adds the contemporary key sheet reported by Mikael Hammarlind in cyphersolver issue #3333: https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626

- `issue/comment_3333_r2853_key_sheet.md`: that comment, verbatim. Key sheet: Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese chancery's register of keys), DECODE R2853, image P72, left page, headed "1455 die 21 maij Mli / Cum M.co d. Johannephilippo de Flisco".
- `transcription/transcription_v3.txt`: transcription v2 with the two corrections from the image given in that comment (row 4, sign 2 is Cb (b), not CT (u); row 9, sign 19 is probably .l (t), not + (c)).
- `key/key_r2853.txt`: the key with the sheet's values (v7 = h; V. = q; ff, S and 22 = nulls; q-a = Dux Janue; q" = a name sign, probably Rex Aragonum; qa, q~ = la S. V.ra; corrected description of label r), with the changes from `key/key_3333.txt` listed.
- `decoded/decoded_r2853_row_by_row.txt`: row-by-row decode with the sheet's values, applied to transcription v3.
- `decoded/reading_r2853.txt`: the Italian reading with the sheet's values and the English translation, verbatim from the comment.
- `portal/`: portal JSON, field guide and alignment updated to the sheet's values. The earlier addition (held-out test and the "quale" hypothesis for q-a) is kept verbatim; the "quale" proposal is withdrawn by the later comment (q-a = Dux Janue on the sheet).
- `verify.py`: also checks the v1.1.0 files; `.git` is skipped when listing package files.
- The posted #3333 material (`key/key_3333.txt`, `transcription/transcription_v2.txt`, `decoded/decoded_3333_row_by_row.txt`, `issue/`) is kept unchanged.
- No archive images and no zip or other archive files are included; all files are unpacked.

## v1.0.0

- Initial HistoCrypt 2027 supporting package, as posted in #3333, with the held-out test addition.
