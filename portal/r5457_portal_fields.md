# HistoCrypt 2027 Portal Fields: DECODE R5457 (ASMi cart. 1597, no. 157; cyphersolver #3333)

- **Portal:** https://ciphersolutions.histocrypt.org/
- **Deadline:** 22 January 2027, 23:59 CET
- **Ready-to-import JSON:** `r5457_portal.json` (portal format histocrypt-ai-cipher-solution, version 1)
- **Primary solver (auto-filled from signed-in account):** Mikael Hammarlind (Independent researcher)
- **Before submitting:** replace [INSERT_ZENODO_DOI_URL_AFTER_DEPOSIT] in repository_url with the permanent archive URL.

---

## 01 Identity and source

### 1.2 Primary solver's real name (from account)
- Auto-filled: Mikael Hammarlind.

### 1.3 Primary solver's affiliation (from account)
- Auto-filled: Independent researcher.

### 1.4 Additional solvers (additional_solvers)
- None ([]).

### 1.1 Project title (title)
```text
DECODE R5457 (ASMi Carteggio Visconteo-Sforzesco, cart. 1597, no. 157): a letter on "questa treugua o pace"
```

### 1.5 Source and precise reference (source_reference)
```text
Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597, no. 157; DECODE R5457, one page, 13 rows, the whole record. Worked from the DECODE image, for research use; it is not reproduced here. The leaf itself carries no name or date. The contemporary key sheet is the key between the chancery of Francesco Sforza and Gian Filippo Fieschi, so Fieschi is very probably the writer and the duke the addressee. The letter was then written after 21 May 1455, unless an earlier copy of the key existed. Key sheet: Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese chancery's register of keys), DECODE R2853, image P72, left page, headed "1455 die 21 maij Mli / Cum M.co d. Johannephilippo de Flisco". DECODE record R5457, https://de-crypt.org/decrypt-web/RecordsView/5457; cyphersolver catalogue 2413 (sign family E3).
```

### 1.6 Link to manuscript images (manuscript_url)
```text
https://de-crypt.org/decrypt-web/RecordsView/5457
```

### 1.7 References (references_text)
```text
Hammarlind, M. (2026). Solution: catalogue 2413 - R5457, a letter on "questa treugua o pace". cyphersolver issue #3333. https://github.com/dbourdeau/cyphersolver/issues/3333
DECODE database record R5457. https://de-crypt.org/decrypt-web/RecordsView/5457
Héder, M.; Megyesi, B. (2022). The DECODE Database of Historical Ciphers and Keys: Version 2. In: Dahlke, C.; Megyesi, B. (eds.), Proceedings of the 5th International Conference on Historical Cryptology HistoCrypt 2022. Linköping Electronic Conference Proceedings 188, pp. 111-114. https://doi.org/10.3384/ecp188397
Hammarlind, M. (2026). R5457: the contemporary key sheet is found (Cremona, Albertoni 97, 21 May 1455, Gian Filippo Fieschi). Comment in cyphersolver issue #3333. https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626
Key sheet: Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese chancery's register of keys), DECODE R2853, image P72, left page.
```

---

## 02 Transcription and solution

### 2.1 Ciphertext transcription (ciphertext_transcription)
```text
# Transcription v3: corrected transcription v2 (SHA-256 2892311fb52c8a93db23a63d158967918a2134a6438bbf927a80ac25ee8e6498) with the two corrections from the image in the key-sheet comment: row 4, sign 2 is Cb (b), not CT (u); row 9, sign 19 is probably .l (t), not + (c). v3 SHA-256 2d3d80f43ccf0d04b3185153c4f302c0af54fabdd67d15d5fcd35f633fedea25. Labels as posted; '[...]' = clear text on the leaf.
01 [io_non_so] ff qz E I # C #p CT 4 id .l T 9- I =T L. Cll +ll r - tt ol o C + 4 tttp L. .l o- o# 6 I op
02 o_ D = T bz G 4 H E T =T S D J L. o CT I - M N ol id O q~ ff V M # o- O L o# 9- N 4 q" tt
03 [me_pare_habiate_a_pensar_qualche_cosa_questo_dico] 22 qp o o# O qp V op qzb o_ # CT ol 6 E O tttp
04 op Cb 6 # lo T =T - q" 9- [como_per_magco_domino_fu_la_sv_informata] bz o_ 4 v7 L. o o# V id I C .l op
05 tttp N - I ol T = # M .l D H N. 4 =T q= 6 op q-a qp E L. D J T -o- ol =T C = 4 id o L. J - M
06 T: T = D .l J 4 CT +ll Cll C L. G - + D 9- [et_poy] I r .l op tt O H Cll M ol tttp I J T .l o# bz
07 E 4 v7 D L ol M + 6 CT id T 22 o L. H E C o_ o# qa qz # op o- 4 = L. Cb D C + ol M .l 4 H L. J
08 q= qp [sono_intrato] 9- V op qzb = 4 id # N L. ? ol T 6 .l J o# qp NN T J + op E C qp id O - tt
09 ll 4 M L. lo =T - H N D T: C = 4 6 E I - .l ol N L. qa D 9- id 4 lo CT # I - =T o# o- M V
10 E Cll op o D H id 4 J # + ol o- T M = o# L. tt L op H E O 6 V ol 9- N O C o- 4 o_ o# bz 22
11 T CT # E ol qa qz O M #p Cll L. E I C 9- + o# id - o- 4 v7 op T +ll ol r L. =T H
12 C J id CT o G 6 V L - M = op V. 9- Cll 4 6 - qp 6 4 + ol E L. I =T T qa D o- 4 qzb o C
13 E - M o# [saluo] q= .l T 6 V qp id # - H op N L. q~ ff
```

### 2.2 Proposed plaintext (plaintext)
```text
# DECODE R5457, row-by-row decode with the values of the contemporary key sheet
# (Cremona, Biblioteca Statale, ms. Albertoni 97, DECODE R2853, image P72, left page),
# applied to transcription v3 (SHA-256 2d3d80f43ccf0d04b3185153c4f302c0af54fabdd67d15d5fcd35f633fedea25).
# { } = clear text on the leaf, · = null (9-, tt, tttp, bz, ff, S, 22), [ ] = supplied or name sign, [blot] = ?.
# Word signs in capitals. Generated mechanically from transcription v3 and the key with the sheet's values.
01 {io non so}· COMO stiaquesta·treugua·opace·etmolto
02 meda·pensar·ereputandosi [la S.V.] ·inimico·de [Rex Aragonum?] ·
03 {me pare habiate a pensar qualche cosa questo dico}· CHE poi CHE io NON miuolsi·
04 obligara [Rex Aragonum?] ·{como per magco domino fu la sv informata}·mehepoistato
05 ·datoadintender PER lo [Dux Janue] CHE seeraforadesperan
06 zadetreuguaepace·{et poy}tuto·inuno·trato·
07 seheconclusa·pensamo [la S.V.] COMO iomedebeacontener
08 PER CHE {sono intrato}·io NON deside [blot] oaltro CHE farcosa CHE sia·
09 benegrandezadelstatode [la S.V.] e·seguitaromni
10 suopensericomandoe·consilio·diamemo··
11 auiso [la S.V.] COMO inquesta·cosamehoagouern
12 arsupplicandoq·uela CHE lecosetra [la S.V.] eme NON pa
13 sano{saluo} PER tali CHE sianode [la S.V.] ·

Reading with the sheet's values ({ } = clear text on the leaf, [ ] = supplied or name sign), verbatim from https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626 :

{Io non so} como stia questa treugua o pace, et molto me dà [a] pensar. E reputandosi [la S.V.] inimico de [Rex Aragonum?], {me pare habiate a pensar qualche cosa. Questo dico}, che, poi che io non mi volsi obligar a [Rex Aragonum?], {como per Magnifico domino fu la S.V. informata}, me he poi stato dato ad intender per lo [Dux Janue] che se era fora de speranza de treugua e pace, {et poy} tuto in uno trato se he conclusa. Pensa mo [la S.V.] como io me debea contener, perché {sono intrato}; io non desidero altro che far cosa che sia bene [e] grandeza del stato de [la S.V.] e seguitar omni suo penseri, comando e consilio. Dia me mo auiso [la S.V.] como in questa cosa me ho a gouernar, supplicando quela che le cose tra [la S.V.] e me non passano, {saluo} per tali che siano de [la S.V.].

English (verbatim from the same comment):

I do not know how this truce or peace stands, and it gives me much to think about. And since your Lordship is reputed an enemy of [the King of Aragon?], it seems to me that you have something to think about. I say this: that, after I would not bind myself to [the King of Aragon?], as your Lordship was informed by the Magnificent lord, I was then given to understand by the Doge of Genoa that there was no hope of truce and peace, and then all at once it was concluded. Let your Lordship now consider how I should conduct myself, because I have entered into this; I desire nothing other than to do what is for the good and greatness of your Lordship's state, and to follow your every thought, command and counsel. Let your Lordship now advise me how I am to manage this matter, begging you that the things between your Lordship and me go no further, except through such persons as are your Lordship's.

**Doubts**

- q": the raised mark on the leaf is n- or u-like. The sheet has three similar name signs: Rex Aragonum, Veneti and Florentini. Rex Aragonum is chosen for sense and is not proven by shape at DECODE resolution.
- q~ and qa: the marks above the q vary (n-like and a-like). The sheet has "vuy" and "la S. V.ra" side by side with similar marks. Both address the recipient, so the sense does not change, but the wording may.
- The blot in row 8 is still read from context as r in "desidero".
- The sheet was read after the key was known, so the comparison is not blind. The key in this issue was posted before the sheet was found.
```

### 2.3 Ciphertext-key-plaintext alignment (alignment)
```text
# Row.group.position | cipher token = key value | plaintext
# R5457 alignment with the values of the contemporary key sheet (Cremona, Biblioteca Statale, ms. Albertoni 97, DECODE R2853, image P72, left page), applied to transcription v3.
# Transcription v3 = corrected transcription v2 (SHA-256 2892311f...) with the two image corrections from the key-sheet comment: row 4, sign 2 Cb (b), not CT (u); row 9, sign 19 probably .l (t), not + (c).
# [ ] = supplied or name sign; · = null.
01.01.clr | [io_non_so] | {io non so} [clear text on the leaf]
01.02.01 | ff = null | · [null on the sheet]
01.02.02 | qz = COMO | COMO [word sign]
01.02.03 | E = s | s
01.02.04 | I = t | t
01.02.05 | # = i | i
01.02.06 | C = a | a
01.02.07 | #p = q | q
01.02.08 | CT = u | u
01.02.09 | 4 = e | e
01.02.10 | id = s | s
01.02.11 | .l = t | t
01.02.12 | T = a | a
01.02.13 | 9- = null | · [null]
01.02.14 | I = t | t
01.02.15 | =T = r | r
01.02.16 | L. = e | e
01.02.17 | Cll = u | u
01.02.18 | +ll = g | g
01.02.19 | r = u | u
01.02.20 | - = a | a
01.02.21 | tt = null | · [null]
01.02.22 | ol = o | o
01.02.23 | o = p | p
01.02.24 | C = a | a
01.02.25 | + = c | c
01.02.26 | 4 = e | e
01.02.27 | tttp = null | · [null]
01.02.28 | L. = e | e
01.02.29 | .l = t | t
01.02.30 | o- = m | m
01.02.31 | o# = o | o
01.02.32 | 6 = l | l
01.02.33 | I = t | t
01.02.34 | op = o | o
02.01.01 | o_ = m | m
02.01.02 | D = e | e
02.01.03 | = = d | d
02.01.04 | T = a | a
02.01.05 | bz = null | · [null]
02.01.06 | G = p | p
02.01.07 | 4 = e | e
02.01.08 | H = n | n
02.01.09 | E = s | s
02.01.10 | T = a | a
02.01.11 | =T = r | r
02.01.12 | S = null | · [null on the sheet]
02.01.13 | D = e | e
02.01.14 | J = r | r
02.01.15 | L. = e | e
02.01.16 | o = p | p
02.01.17 | CT = u | u
02.01.18 | I = t | t
02.01.19 | - = a | a
02.01.20 | M = n | n
02.01.21 | N = d | d
02.01.22 | ol = o | o
02.01.23 | id = s | s
02.01.24 | O = i | i
02.01.25 | q~ = [la S.V.] | [la S.V.] [sheet: la S. V.ra; see doubts]
02.01.26 | ff = null | · [null on the sheet]
02.01.27 | V = i | i
02.01.28 | M = n | n
02.01.29 | # = i | i
02.01.30 | o- = m | m
02.01.31 | O = i | i
02.01.32 | L = c | c
02.01.33 | o# = o | o
02.01.34 | 9- = null | · [null]
02.01.35 | N = d | d
02.01.36 | 4 = e | e
02.01.37 | q" = [Rex Aragonum?] | [Rex Aragonum?] [name sign on the sheet, probably Rex Aragonum; see doubts]
02.01.38 | tt = null | · [null]
03.01.clr | [me_pare_habiate_a_pensar_qualche_cosa_questo_dico] | {me pare habiate a pensar qualche cosa questo dico} [clear text on the leaf]
03.02.01 | 22 = null | · [null on the sheet]
03.02.02 | qp = CHE | CHE [word sign]
03.02.03 | o = p | p
03.02.04 | o# = o | o
03.02.05 | O = i | i
03.02.06 | qp = CHE | CHE [word sign]
03.02.07 | V = i | i
03.02.08 | op = o | o
03.02.09 | qzb = NON | NON [word sign]
03.02.10 | o_ = m | m
03.02.11 | # = i | i
03.02.12 | CT = u | u
03.02.13 | ol = o | o
03.02.14 | 6 = l | l
03.02.15 | E = s | s
03.02.16 | O = i | i
03.02.17 | tttp = null | · [null]
04.01.01 | op = o | o
04.01.02 | Cb = b | b [transcription correction: Cb (b), not CT (u)]
04.01.03 | 6 = l | l
04.01.04 | # = i | i
04.01.05 | lo = g | g
04.01.06 | T = a | a
04.01.07 | =T = r | r
04.01.08 | - = a | a
04.01.09 | q" = [Rex Aragonum?] | [Rex Aragonum?] [name sign on the sheet, probably Rex Aragonum; see doubts]
04.01.10 | 9- = null | · [null]
04.02.clr | [como_per_magco_domino_fu_la_sv_informata] | {como per magco domino fu la sv informata} [clear text on the leaf]
04.03.01 | bz = null | · [null]
04.03.02 | o_ = m | m
04.03.03 | 4 = e | e
04.03.04 | v7 = h | h [sheet: h; ciphertext-only key had l]
04.03.05 | L. = e | e
04.03.06 | o = p | p
04.03.07 | o# = o | o
04.03.08 | V = i | i
04.03.09 | id = s | s
04.03.10 | I = t | t
04.03.11 | C = a | a
04.03.12 | .l = t | t
04.03.13 | op = o | o
05.01.01 | tttp = null | · [null]
05.01.02 | N = d | d
05.01.03 | - = a | a
05.01.04 | I = t | t
05.01.05 | ol = o | o
05.01.06 | T = a | a
05.01.07 | = = d | d
05.01.08 | # = i | i
05.01.09 | M = n | n
05.01.10 | .l = t | t
05.01.11 | D = e | e
05.01.12 | H = n | n
05.01.13 | N. = d | d
05.01.14 | 4 = e | e
05.01.15 | =T = r | r
05.01.16 | q= = PER | PER [word sign]
05.01.17 | 6 = l | l
05.01.18 | op = o | o
05.01.19 | q-a = [Dux Janue] | [Dux Janue] [name sign on the sheet: Dux Janue, the doge of Genoa]
05.01.20 | qp = CHE | CHE [word sign]
05.01.21 | E = s | s
05.01.22 | L. = e | e
05.01.23 | D = e | e
05.01.24 | J = r | r
05.01.25 | T = a | a
05.01.26 | -o- = f | f
05.01.27 | ol = o | o
05.01.28 | =T = r | r
05.01.29 | C = a | a
05.01.30 | = = d | d
05.01.31 | 4 = e | e
05.01.32 | id = s | s
05.01.33 | o = p | p
05.01.34 | L. = e | e
05.01.35 | J = r | r
05.01.36 | - = a | a
05.01.37 | M = n | n
06.01.01 | T: = z | z
06.01.02 | T = a | a
06.01.03 | = = d | d
06.01.04 | D = e | e
06.01.05 | .l = t | t
06.01.06 | J = r | r
06.01.07 | 4 = e | e
06.01.08 | CT = u | u
06.01.09 | +ll = g | g
06.01.10 | Cll = u | u
06.01.11 | C = a | a
06.01.12 | L. = e | e
06.01.13 | G = p | p
06.01.14 | - = a | a
06.01.15 | + = c | c
06.01.16 | D = e | e
06.01.17 | 9- = null | · [null]
06.02.clr | [et_poy] | {et poy} [clear text on the leaf]
06.03.01 | I = t | t
06.03.02 | r = u | u
06.03.03 | .l = t | t
06.03.04 | op = o | o
06.03.05 | tt = null | · [null]
06.03.06 | O = i | i
06.03.07 | H = n | n
06.03.08 | Cll = u | u
06.03.09 | M = n | n
06.03.10 | ol = o | o
06.03.11 | tttp = null | · [null]
06.03.12 | I = t | t
06.03.13 | J = r | r
06.03.14 | T = a | a
06.03.15 | .l = t | t
06.03.16 | o# = o | o
06.03.17 | bz = null | · [null]
07.01.01 | E = s | s
07.01.02 | 4 = e | e
07.01.03 | v7 = h | h [sheet: h; ciphertext-only key had l]
07.01.04 | D = e | e
07.01.05 | L = c | c
07.01.06 | ol = o | o
07.01.07 | M = n | n
07.01.08 | + = c | c
07.01.09 | 6 = l | l
07.01.10 | CT = u | u
07.01.11 | id = s | s
07.01.12 | T = a | a
07.01.13 | 22 = null | · [null on the sheet]
07.01.14 | o = p | p
07.01.15 | L. = e | e
07.01.16 | H = n | n
07.01.17 | E = s | s
07.01.18 | C = a | a
07.01.19 | o_ = m | m
07.01.20 | o# = o | o
07.01.21 | qa = [la S.V.] | [la S.V.] [sheet: la S. V.ra; see doubts]
07.01.22 | qz = COMO | COMO [word sign]
07.01.23 | # = i | i
07.01.24 | op = o | o
07.01.25 | o- = m | m
07.01.26 | 4 = e | e
07.01.27 | = = d | d
07.01.28 | L. = e | e
07.01.29 | Cb = b | b
07.01.30 | D = e | e
07.01.31 | C = a | a
07.01.32 | + = c | c
07.01.33 | ol = o | o
07.01.34 | M = n | n
07.01.35 | .l = t | t
07.01.36 | 4 = e | e
07.01.37 | H = n | n
07.01.38 | L. = e | e
07.01.39 | J = r | r
08.01.01 | q= = PER | PER [word sign]
08.01.02 | qp = CHE | CHE [word sign]
08.02.clr | [sono_intrato] | {sono intrato} [clear text on the leaf]
08.03.01 | 9- = null | · [null]
08.03.02 | V = i | i
08.03.03 | op = o | o
08.03.04 | qzb = NON | NON [word sign]
08.03.05 | = = d | d
08.03.06 | 4 = e | e
08.03.07 | id = s | s
08.03.08 | # = i | i
08.03.09 | N = d | d
08.03.10 | L. = e | e
08.03.11 | ? | [blot] [blotted sign, read as r from 'deside[r]o']
08.03.12 | ol = o | o
08.03.13 | T = a | a
08.03.14 | 6 = l | l
08.03.15 | .l = t | t
08.03.16 | J = r | r
08.03.17 | o# = o | o
08.03.18 | qp = CHE | CHE [word sign]
08.03.19 | NN = f | f
08.03.20 | T = a | a
08.03.21 | J = r | r
08.03.22 | + = c | c
08.03.23 | op = o | o
08.03.24 | E = s | s
08.03.25 | C = a | a
08.03.26 | qp = CHE | CHE [word sign]
08.03.27 | id = s | s
08.03.28 | O = i | i
08.03.29 | - = a | a
08.03.30 | tt = null | · [null]
09.01.01 | ll = b | b
09.01.02 | 4 = e | e
09.01.03 | M = n | n
09.01.04 | L. = e | e
09.01.05 | lo = g | g
09.01.06 | =T = r | r
09.01.07 | - = a | a
09.01.08 | H = n | n
09.01.09 | N = d | d
09.01.10 | D = e | e
09.01.11 | T: = z | z
09.01.12 | C = a | a
09.01.13 | = = d | d
09.01.14 | 4 = e | e
09.01.15 | 6 = l | l
09.01.16 | E = s | s
09.01.17 | I = t | t
09.01.18 | - = a | a
09.01.19 | .l = t | t [transcription correction: probably .l (t), not + (c)]
09.01.20 | ol = o | o
09.01.21 | N = d | d
09.01.22 | L. = e | e
09.01.23 | qa = [la S.V.] | [la S.V.] [sheet: la S. V.ra; see doubts]
09.01.24 | D = e | e
09.01.25 | 9- = null | · [null]
09.01.26 | id = s | s
09.01.27 | 4 = e | e
09.01.28 | lo = g | g
09.01.29 | CT = u | u
09.01.30 | # = i | i
09.01.31 | I = t | t
09.01.32 | - = a | a
09.01.33 | =T = r | r
09.01.34 | o# = o | o
09.01.35 | o- = m | m
09.01.36 | M = n | n
09.01.37 | V = i | i
10.01.01 | E = s | s
10.01.02 | Cll = u | u
10.01.03 | op = o | o
10.01.04 | o = p | p
10.01.05 | D = e | e
10.01.06 | H = n | n
10.01.07 | id = s | s
10.01.08 | 4 = e | e
10.01.09 | J = r | r
10.01.10 | # = i | i
10.01.11 | + = c | c
10.01.12 | ol = o | o
10.01.13 | o- = m | m
10.01.14 | T = a | a
10.01.15 | M = n | n
10.01.16 | = = d | d
10.01.17 | o# = o | o
10.01.18 | L. = e | e
10.01.19 | tt = null | · [null]
10.01.20 | L = c | c
10.01.21 | op = o | o
10.01.22 | H = n | n
10.01.23 | E = s | s
10.01.24 | O = i | i
10.01.25 | 6 = l | l
10.01.26 | V = i | i
10.01.27 | ol = o | o
10.01.28 | 9- = null | · [null]
10.01.29 | N = d | d
10.01.30 | O = i | i
10.01.31 | C = a | a
10.01.32 | o- = m | m
10.01.33 | 4 = e | e
10.01.34 | o_ = m | m
10.01.35 | o# = o | o
10.01.36 | bz = null | · [null]
10.01.37 | 22 = null | · [null on the sheet]
11.01.01 | T = a | a
11.01.02 | CT = u | u
11.01.03 | # = i | i
11.01.04 | E = s | s
11.01.05 | ol = o | o
11.01.06 | qa = [la S.V.] | [la S.V.] [sheet: la S. V.ra; see doubts]
11.01.07 | qz = COMO | COMO [word sign]
11.01.08 | O = i | i
11.01.09 | M = n | n
11.01.10 | #p = q | q
11.01.11 | Cll = u | u
11.01.12 | L. = e | e
11.01.13 | E = s | s
11.01.14 | I = t | t
11.01.15 | C = a | a
11.01.16 | 9- = null | · [null]
11.01.17 | + = c | c
11.01.18 | o# = o | o
11.01.19 | id = s | s
11.01.20 | - = a | a
11.01.21 | o- = m | m
11.01.22 | 4 = e | e
11.01.23 | v7 = h | h [sheet: h; ciphertext-only key had l]
11.01.24 | op = o | o
11.01.25 | T = a | a
11.01.26 | +ll = g | g
11.01.27 | ol = o | o
11.01.28 | r = u | u
11.01.29 | L. = e | e
11.01.30 | =T = r | r
11.01.31 | H = n | n
12.01.01 | C = a | a
12.01.02 | J = r | r
12.01.03 | id = s | s
12.01.04 | CT = u | u
12.01.05 | o = p | p
12.01.06 | G = p | p
12.01.07 | 6 = l | l
12.01.08 | V = i | i
12.01.09 | L = c | c
12.01.10 | - = a | a
12.01.11 | M = n | n
12.01.12 | = = d | d
12.01.13 | op = o | o
12.01.14 | V. = q | q [sheet: q]
12.01.15 | 9- = null | · [null]
12.01.16 | Cll = u | u
12.01.17 | 4 = e | e
12.01.18 | 6 = l | l
12.01.19 | - = a | a
12.01.20 | qp = CHE | CHE [word sign]
12.01.21 | 6 = l | l
12.01.22 | 4 = e | e
12.01.23 | + = c | c
12.01.24 | ol = o | o
12.01.25 | E = s | s
12.01.26 | L. = e | e
12.01.27 | I = t | t
12.01.28 | =T = r | r
12.01.29 | T = a | a
12.01.30 | qa = [la S.V.] | [la S.V.] [sheet: la S. V.ra; see doubts]
12.01.31 | D = e | e
12.01.32 | o- = m | m
12.01.33 | 4 = e | e
12.01.34 | qzb = NON | NON [word sign]
12.01.35 | o = p | p
12.01.36 | C = a | a
13.01.01 | E = s | s
13.01.02 | - = a | a
13.01.03 | M = n | n
13.01.04 | o# = o | o
13.02.clr | [saluo] | {saluo} [clear text on the leaf]
13.03.01 | q= = PER | PER [word sign]
13.03.02 | .l = t | t
13.03.03 | T = a | a
13.03.04 | 6 = l | l
13.03.05 | V = i | i
13.03.06 | qp = CHE | CHE [word sign]
13.03.07 | id = s | s
13.03.08 | # = i | i
13.03.09 | - = a | a
13.03.10 | H = n | n
13.03.11 | op = o | o
13.03.12 | N = d | d
13.03.13 | L. = e | e
13.03.14 | q~ = [la S.V.] | [la S.V.] [sheet: la S. V.ra; see doubts]
13.03.15 | ff = null | · [null on the sheet]
```

### 2.4 Generated or reconstructed key (generated_key)
```text
# DECODE R5457 key with the values of the contemporary key sheet (Cremona, Biblioteca Statale,
# ms. Albertoni 97, DECODE R2853, image P72, left page). Based on key/key_3333.txt (the key recovered
# from the ciphertext alone, kept unchanged in this package); changes are listed below.
a='T - C',e='4 L. D',i='# O V',o='ol op o#',u='CT Cll r',b='Cb ll',c='+ L',d='= N N.',f='NN -o-',g='lo +ll',h='v7',l='6',m='o- o_',n='M H',p='o G',r='=T J',s='E id',t='I .l',z='T:',q='#p'
Words: qp=che, qz=como, qzb=non, "q="=per
Name and address signs (sheet): q-a = Dux Janue (the doge of Genoa); q" = a name sign, probably Rex Aragonum (see doubts); qa, q~ = la S. V.ra (see doubts)
Letter sign read on the sheet: V. = q
Nulls: 9- tt tttp bz ff S 22 (ff, S and 22 are nulls on the sheet; 22 was read et in #3333)
Label descriptions: T plain T; - bar; C reversed c; 4 lightning-shaped h; L. = L with dot; D barred =; # double cross; O caret; V v;
ol = o-|; op = o with long looped tail; o# = o with double cross; CT = c joined to T; Cll = c joined to ||; r = two horizontal bars with one upright standing on the upper bar;
Cb = c with tail; ll = two strokes; + cross; L plain L; = two bars; N pi (N. dotted); NN = pi with one slanted leg; -o- bar over o;
lo = stroke+o; +ll = cross with double upright; 6 = o with ascender; v7 = triangle; o- , o_ = o on a bar; M = o+o; H = loop-cross-loop;
o circle; G caret with dot; =T bars over T; J T with dot; E |= ; id = inverted T with dot; I =| ; .l = dotted |- ; T: = T with two dots.

Changes from key/key_3333.txt, as stated in https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626 :
- The ciphertext-only key gives a letter value to 42 signs. 40 of them stand on the sheet with the same value.
- v7 (triangle): the sheet has h, #3333 has l. The sheet is right. Moved from l to h.
- N. (dotted pi, one occurrence, d): only the plain pi (d) is on the sheet. Kept as d.
- The word signs che, como, non and per agree. So do the nulls 9-, tt, tttp and bz.
- V.: unread in #3333; q on the sheet. "uela" is explained: V. is q and 9- is a null, so it is "quela".
- ff, S: unread in #3333; nulls on the sheet.
- 22: et in #3333; null on the sheet.
- qa, q~: "V.S.?" / unread in #3333; la S. V.ra on the sheet (see doubts).
- q-a: name, later "quale" in #3333; Dux Janue, the doge of Genoa, on the sheet. The proposal "quale" for q-a is withdrawn.
- q": quello in #3333; a name sign, probably Rex Aragonum (see doubts).
- Label r: described wrongly in #3333. It is two horizontal bars with one upright standing on the upper bar. The sheet has this sign as the third u.
- Transcription corrections from the image: row 4, sign 2 is Cb (b), not CT (u): "obligar a", not "ouligara". Row 9, sign 19 is probably .l (t), not + (c): "stato", not "staco". The second t on the sheet has the same shape.
```

### 2.5 Original key or reference (optional) (original_key_reference)
```text
Contemporary key sheet: Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese chancery's register of keys), DECODE R2853, image P72, left page, headed "1455 die 21 maij Mli / Cum M.co d. Johannephilippo de Flisco". The sheet is the key between the chancery of Francesco Sforza and Gian Filippo Fieschi. The key in #3333 was recovered from the ciphertext alone and posted before the sheet was found; the sheet was read after that key was known, so the comparison is not blind. Reported in https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626 . The sheet image is not reproduced here.
```

---

## 03 Method and verification

### 3.1 Replicable method description (method_description), 3,228 / 6,000 characters
```text
Method record for the decipherment of DECODE R5457 (ASMi, Carteggio Visconteo-Sforzesco, cart. 1597, no. 157; cyphersolver catalogue 2413, sign family E3), as posted in solution issue #3333.

How the key was obtained: from the ciphertext alone.

Transcription, solver (own C program), reading and translation were made with Claude (Anthropic).

1. Blind transcription from the image, frozen before any key or solver:
   trans_v1 SHA-256 ea68eb9176e5a2a796da275af437cb81d1092bcb22bf49e884247dd12e25ecad
2. Homophonic simulated annealing, 4-gram model (targets/serristori1554/italian_model.npz blended with UD Italian-Old and three Sforza readings from this repository). No crib, no key.
   v1: real text -2661.2 (all 24 restarts the same optimum); best of two shuffles -2800.9.
3. Values then completed by hand from context: word signs, nulls and rare letters.
4. Three post-solution corrections against the image, all openly after the fact (trans_v2, SHA-256 2892311fb52c8a93db23a63d158967918a2134a6438bbf927a80ac25ee8e6498):
   row 7 "L C" -> "L. Cb" (two different signs had been merged); row 9 "L" -> "L."; row 12 "O" -> "G".
   v2: real -2554.3; best of six shuffles -2693.3. v2 benefits from the corrections, so v1 is the blind test.
5. Not imposed on the solver: the finished key is regular. Three signs for each vowel and for d (=, N, N.;
   N. occurs once), two for each of b c f g l m n p r s t (b and f occur once per sign); only one seen for q and z.

Alignment in v1.0.0: generated mechanically by applying the posted key, word signs and nulls to the corrected transcription v2 (SHA-256 2892311f...); labels of unidentified signs followed the posted row-by-row decode. Alignment in v1.1.0 (below): generated mechanically by applying the key with the values of the contemporary key sheet (DECODE R2853) to transcription v3.

Replication: verify the transcription hashes; apply the key; compare with the row-by-row decode in #3333; rerun the homophonic simulated-annealing solver with the 4-gram model and shuffled controls.

Update (v1.1.0): the contemporary key sheet was found afterwards: Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese chancery's register of keys), DECODE R2853, image P72, left page, headed "1455 die 21 maij Mli / Cum M.co d. Johannephilippo de Flisco". The ciphertext-only key gives a letter value to 42 signs; 40 of them stand on the sheet with the same value. The other two: the triangle (v7), h on the sheet, l in #3333 (the sheet is right); the dotted pi (N., one occurrence, d), while only the plain pi (d) is on the sheet. The word signs che, como, non and per agree, as do the nulls 9-, tt, tttp and bz. The sheet also gives V. = q, ff and S = nulls, 22 = null, qa and q~ = la S. V.ra, q-a = Dux Janue, and q" = a name sign, probably Rex Aragonum. Two corrections to the transcription from the image: row 4, sign 2 is Cb (b), not CT (u); row 9, sign 19 is probably .l (t), not + (c). With these, transcription v3 (SHA-256 2d3d80f4...) is used for the alignment, the row-by-row decode and the key in this version. The sheet was read after the key was known, so the comparison is not blind. Details: https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626
```

### 3.2 Artificial Intelligence systems and other tools used (ai_tools)
```text
Anthropic Claude; Anthropic; [version and access date not recorded in the working files]; settings not recorded; role: transcription, solver (own C program), reading and translation, made with Claude (as stated in #3333); human verification: blind transcription frozen and hashed before any key or solver; three post-solution corrections checked against the image and disclosed in #3333. Key-sheet comment (R2853): image work and text made with Claude (Anthropic), as stated in that comment.
```

### 3.3 Public or permanent project repository (repository_url)
```text
[INSERT_ZENODO_DOI_URL_AFTER_DEPOSIT]
```

### 3.4 Analysis of unresolved or ambiguous parts (unresolved_analysis)
```text
Settled by the contemporary key sheet (DECODE R2853), see https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626 :
S-01 | v7 (triangle) | h on the sheet (l in #3333); the sheet is right | rows 4, 7, 11: "he".
S-02 | V. (row 12) | q | "uela" is explained: V. is q and 9- is a null, so it is "quela".
S-03 | ff, S | nulls | rows 1, 2, 13.
S-04 | 22 | null (read et in #3333) | rows 3, 7, 10.
S-05 | q-a (row 5) | Dux Janue, the doge of Genoa | the proposal "quale" for q-a is withdrawn.
S-06 | row 4, sign 2 | Cb (b), not CT (u) | "obligar a", not "ouligara".

Still open or doubtful:
U-01 | q" (rows 2, 4) | a name sign, probably Rex Aragonum | the raised mark on the leaf is n- or u-like. The sheet has three similar name signs: Rex Aragonum, Veneti and Florentini. Rex Aragonum is chosen for sense and is not proven by shape at DECODE resolution.
U-02 | q~ and qa | la S. V.ra on the sheet | the marks above the q vary (n-like and a-like). The sheet has "vuy" and "la S. V.ra" side by side with similar marks. Both address the recipient, so the sense does not change, but the wording may.
U-03 | row 8 blotted sign '?' | still read from context as r in "desidero" | one letter.
U-04 | row 9, sign 19 | probably .l (t), not + (c): "stato", not "staco"; the second t on the sheet has the same shape | minor, stated as probable.
U-05 | N. (dotted pi, row 5, one occurrence, d) | only the plain pi (d) is on the sheet | one letter.
U-06 | comparison with the sheet | the sheet was read after the key was known, so the comparison is not blind; the key in #3333 was posted before the sheet was found | method caveat.
U-07 | writer, addressee, date | Fieschi is very probably the writer and the duke the addressee; written after 21 May 1455, unless an earlier copy of the key existed; the leaf itself carries no name or date | not certain.
```

### 3.5 Additional notes (optional) (additional_notes)
```text
Solution published by M. Hammarlind as cyphersolver issue #3333: https://github.com/dbourdeau/cyphersolver/issues/3333

The blind transcription v1 (trans_v1, SHA-256 ea68eb9176e5a2a796da275af437cb81d1092bcb22bf49e884247dd12e25ecad) is the blind test; v2 contains three post-solution corrections against the image, disclosed in #3333.

Archive: supporting files at https://github.com/mikaelhammarlind/r5457-sforza-histocrypt (release v1.1.0 adds the key sheet R2853); permanent archive: see repository_url. No archive image is included.

--- Addition supplied by M. Hammarlind (verbatim) ---

### Two additions to R5457: a held-out test of the key, and "quale" in row 5

**1. The key tested on rows it was not built from.** Using the blind transcription v1, the rows were split into four groups. For each group the solver found a key from the other rows only, and that key was then applied to the group.

| Rows held out | Letter signs | Agree with final key | Score | Best of 2,000 shuffled keys |
|---|---|---|---|---|
| 1, 5, 9 | 97 | 79 | -156 | -203 |
| 2, 6, 10 | 94 | 79 | -130 | -190 |
| 3, 7, 11, 13 | 91 | 88 | -141 | -215 |
| 4, 8, 12 | 75 | 66 | -95 | -127 |
| Total | 357 | 312 (87%) | | |

None of the 8,000 shuffled keys reached the real score. Limit: which signs are word signs or nulls had already been decided from the whole text, so this tests the letter key only.

**2. Proposed value for the sign `q-a` (row 5): "quale".** The submission took it as a person. On a closer look at the leaf, q with a horizontal bar occurs three times: in rows 2 and 4 with a small raised n or u, already read "quello", and in row 5 with a small raised a. The four `qa` signs (rows 7, 9, 11, 12), which stand for the addressee, have no bar. So `q-a` and `qa` are different signs, and `q-a` belongs with "quello".

The sentence then reads: "... obligar a quello, como per Magnifico domino fu la S.V. informata, me l'è poi stato dato ad intender per lo quale che se era fora de speranza de treugua e pace ..."

English: "... to bind myself to that, as Your Lordship was informed by the Magnifico domino, through whom I was then given to understand that there was no hope of truce and peace ..."

Status: hypothesis. The sign occurs only once, so it cannot be tested elsewhere in the letter.

Still open: `qa` as "V.S." is a guess from context. `q~`, `ff`, `S` and `V.` are unread.

--- Later comment in #3333: the contemporary key sheet (DECODE R2853), verbatim ---
Source: https://github.com/dbourdeau/cyphersolver/issues/3333#issuecomment-8014390626

### R5457: the contemporary key sheet is found (Cremona, Albertoni 97, 21 May 1455, Gian Filippo Fieschi)

**The sheet.** Cremona, Biblioteca Statale, ms. Albertoni 97 (the Milanese chancery's register of keys), DECODE R2853, image P72, left page, headed "1455 die 21 maij Mli / Cum M.co d. Johannephilippo de Flisco". I found no earlier mention of the match in a search of this repository's issues.

**Match with the key in this issue, which was recovered from the ciphertext alone.** That key gives a letter value to 42 signs. 40 of them stand on the sheet with the same value. The other two:

- the triangle (label v7): the sheet has h, the issue has l. The sheet is right, see below.
- the dotted pi (label N., one occurrence, d): only the plain pi (d) is on the sheet.

The word signs che, como, non and per agree. So do the nulls 9-, tt, tttp and bz.

**What the sheet settles**

| Sign | In this issue | On the sheet |
|---|---|---|
| v7 | l | h |
| V. | unread | q |
| ff, S | unread | nulls |
| 22 | et | null |
| qa, q~ | "V.S.?" / unread | la S. V.ra (see doubts) |
| q-a | name, later "quale" | Dux Janue, the doge of Genoa |
| q" | quello | a name sign, probably Rex Aragonum (see doubts) |

My proposal "quale" for q-a is withdrawn. "uela" is explained: V. is q and 9- is a null, so it is "quela".

**Two corrections to the transcription, from the image**

- Row 4, sign 2 is Cb (b), not CT (u): "obligar a", not "ouligara".
- Row 9, sign 19 is probably .l (t), not + (c): "stato", not "staco". The second t on the sheet has the same shape.

The label r is also described wrongly in the issue. It is two horizontal bars with one upright standing on the upper bar. The sheet has this sign as the third u.

**Reading with the sheet's values** ({ } = clear text on the leaf, [ ] = supplied or name sign)

> {Io non so} como stia questa treugua o pace, et molto me dà [a] pensar. E reputandosi [la S.V.] inimico de [Rex Aragonum?], {me pare habiate a pensar qualche cosa. Questo dico}, che, poi che io non mi volsi obligar a [Rex Aragonum?], {como per Magnifico domino fu la S.V. informata}, me he poi stato dato ad intender per lo [Dux Janue] che se era fora de speranza de treugua e pace, {et poy} tuto in uno trato se he conclusa. Pensa mo [la S.V.] como io me debea contener, perché {sono intrato}; io non desidero altro che far cosa che sia bene [e] grandeza del stato de [la S.V.] e seguitar omni suo penseri, comando e consilio. Dia me mo auiso [la S.V.] como in questa cosa me ho a gouernar, supplicando quela che le cose tra [la S.V.] e me non passano, {saluo} per tali che siano de [la S.V.].

English:

> I do not know how this truce or peace stands, and it gives me much to think about. And since your Lordship is reputed an enemy of [the King of Aragon?], it seems to me that you have something to think about. I say this: that, after I would not bind myself to [the King of Aragon?], as your Lordship was informed by the Magnificent lord, I was then given to understand by the Doge of Genoa that there was no hope of truce and peace, and then all at once it was concluded. Let your Lordship now consider how I should conduct myself, because I have entered into this; I desire nothing other than to do what is for the good and greatness of your Lordship's state, and to follow your every thought, command and counsel. Let your Lordship now advise me how I am to manage this matter, begging you that the things between your Lordship and me go no further, except through such persons as are your Lordship's.

**Who and when.** The sheet is the key between the chancery of Francesco Sforza and Gian Filippo Fieschi, so Fieschi is very probably the writer and the duke the addressee. The letter was then written after 21 May 1455, unless an earlier copy of the key existed. The leaf itself carries no name or date.

**Doubts**

- q": the raised mark on the leaf is n- or u-like. The sheet has three similar name signs: Rex Aragonum, Veneti and Florentini. Rex Aragonum is chosen for sense and is not proven by shape at DECODE resolution.
- q~ and qa: the marks above the q vary (n-like and a-like). The sheet has "vuy" and "la S. V.ra" side by side with similar marks. Both address the recipient, so the sense does not change, but the wording may.
- The blot in row 8 is still read from context as r in "desidero".
- The sheet was read after the key was known, so the comparison is not blind. The key in this issue was posted before the sheet was found.

Credit: Mikael Hammarlind; image work and text made with Claude (Anthropic). CC BY 4.0.

Note: this later comment withdraws the proposal "quale" for q-a in the addition above (q-a = Dux Janue, the doge of Genoa, on the sheet). The posted key, transcription v2 and row-by-row decode of #3333 are kept unchanged in the repository (key/key_3333.txt, transcription/transcription_v2.txt, decoded/decoded_3333_row_by_row.txt).
```

---

## Before submitting

- Supporting files: https://github.com/mikaelhammarlind/r5457-sforza-histocrypt (v1.1.0 adds the contemporary key sheet, DECODE R2853). Put the Zenodo record URL of the version to be submitted, https://zenodo.org/records/<ID>, in repository_url.
- manuscript_url uses the DECODE record URL pattern (https://de-crypt.org/decrypt-web/RecordsView/5457, HTTP 200).
- Confirm the author declaration, publication permission and AI pre-review consent in the portal yourself.
