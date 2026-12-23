#!/usr/bin/env python3
"""Standalone verification for the DECODE R5457 HistoCrypt 2027 supporting package (Python 3 standard library only)."""

import hashlib, json, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
FAILS = []
def check(cond, msg):
    print(('OK   ' if cond else 'FAIL ') + msg)
    if not cond: FAILS.append(msg)
def sha(p): return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
def rd(p): return (ROOT / p).read_text(encoding='utf-8')
def all_files():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        for f in fn:
            out.append(os.path.relpath(os.path.join(dp, f), ROOT))
    return sorted(out)
def check_sums():
    listed = {}
    for ln in rd('SHA256SUMS').splitlines():
        if ln.strip():
            h, f = ln.split('  ', 1); listed[f] = h
    files = [f for f in all_files() if f != 'SHA256SUMS']
    check(sorted(listed) == files, 'SHA256SUMS lists every file in the package (%d files)' % len(files))
    bad = [f for f in files if f in listed and sha(f) != listed[f]]
    check(not bad, 'all SHA-256 checksums match' + ('' if not bad else ': ' + ', '.join(bad)))
IMG = {'.png', '.jpg', '.jpeg', '.pdf', '.tif', '.tiff', '.webp', '.gif', '.bmp'}
ARC = {'.zip', '.tar', '.gz', '.tgz', '.bz2', '.xz', '.7z', '.rar'}
def check_policy():
    fs = all_files()
    imgs = [f for f in fs if Path(f).suffix.lower() in IMG]
    arcs = [f for f in fs if Path(f).suffix.lower() in ARC or f.endswith('.tar.gz')]
    magic = []
    for f in fs:
        b = (ROOT / f).read_bytes()[:8]
        if b.startswith(b'\x89PNG') or b.startswith(b'\xff\xd8\xff') or b.startswith(b'%PDF') or b.startswith(b'PK\x03\x04') or b.startswith(b'\x1f\x8b') or b[257:262] == b'ustar':
            magic.append(f)
    check(not imgs, '0 image files (%d found)' % len(imgs))
    check(not arcs, '0 zip/archive files (%d found)' % len(arcs))
    check(not magic, 'no image/archive content by file signature (%d found)' % len(magic))
def portal(name):
    d = json.loads(rd('portal/' + name + '_portal.json'))
    check(d.get('format') == 'histocrypt-ai-cipher-solution' and d.get('version') == 1, 'portal JSON format histocrypt-ai-cipher-solution v1')
    p = d['project']
    al = [l for l in p['alignment'].split('\n') if l.strip() and not l.startswith('#')]
    fa = [l for l in rd('portal/alignment_portal.txt').split('\n') if l.strip() and not l.startswith('#')]
    check(al == fa, 'portal/alignment_portal.txt matches the alignment in the portal JSON (%d rows)' % len(al))
    check('[INSERT_ZENODO_DOI_URL_AFTER_DEPOSIT]' == p['repository_url'], 'repository_url still holds the Zenodo placeholder (not deposited yet)')
    return p, al
def finish():
    if FAILS:
        print('VERIFICATION FAILED: %d check(s)' % len(FAILS)); sys.exit(1)
    print('ALL VERIFICATION CHECKS PASSED')

print('DECODE R5457 - verification')
check_sums()
def fences(p):
    return re.findall(r'\x60\x60\x60\n(.*?)\x60\x60\x60', rd(p), re.S)
b = fences('issue/solution_2413_R5457_ready.txt')
check(len(b) == 3, 'solution text has 3 code blocks (key, transcription, decode)')
check(b[0] == rd('key/key_3333.txt') and b[1] == rd('transcription/transcription_v2.txt') and b[2] == rd('decoded/decoded_3333_row_by_row.txt'), 'extracted key, transcription and decode files are identical to the blocks in the solution text')
check(hashlib.sha256(b[1].encode()).hexdigest() == '2892311fb52c8a93db23a63d158967918a2134a6438bbf927a80ac25ee8e6498', 'corrected transcription v2 SHA-256 2892311f...')
ib = fences('issue/issue_3333_body.md')
check(len(ib) == 3 and ib[1] == b[1] and ib[2] == b[2] and ib[0] == b[0], 'posted #3333 body has the same key, transcription and decode blocks')

keyb = b[0]
key = {}
for pl, s in re.findall(r"(\w)='([^']*)'", keyb.split('\n')[0]):
    for sym in s.split(): key[sym] = pl
words = {'qp':'CHE','qz':'COMO','qzb':'NON','q=':'PER','22':'ET','q"':'QUELLO'}
nulls = ['9-','tt','tttp','bz']
unk = {'ff':'<ff>','q~':'<q~>','S':'<S>','V.':'<V.>','q-a':'<name>','qa':'<V.S.?>'}
print('     key: %d letter-sign entries' % len(key))
T = [l for l in b[1].split('\n') if l.strip()]
D = [l for l in b[2].split('\n') if l.strip()]
check(len(T) == 13 and len(D) == 13, '13 transcription rows and 13 decode rows')

def dec_row(r):
    out = []
    for part in re.split(r'(\[[^\]]*\])', r):
        if part.startswith('['): out.append(' {' + part[1:-1].replace('_', ' ') + '} '); continue
        for t in part.split():
            if t in key: out.append(key[t])
            elif t in words: out.append(' ' + words[t] + ' ')
            elif t in nulls: out.append('·')
            elif t == '?': out.append(' [blot] ')
            elif t in unk: out.append(' ' + unk[t] + ' ')
            else: out.append(' <' + t + '> ')
    return ''.join(out)
ns = lambda s: re.sub(r'\s+', '', s)
match = sum(ns(dec_row(a)) == ns(re.sub(r'^\d\d ', '', x)) for a, x in zip(T, D))
check(match == 13, 'key applied to transcription v2 reproduces the posted decode on %d of 13 rows (ignoring spaces)' % match)
toks = [t for r in T for t in re.sub(r'\[[^\]]*\]', ' ', r).split()]
unm = sorted(set(t for t in toks if t not in key and t not in words and t not in nulls and t not in unk and t != '?'))
check(not unm, 'every cipher token is a letter sign, word sign, null, unidentified sign or blot')

rows = []
for ri, r in enumerate(T, 1):
    gi = 0
    for part in re.split(r'(\[[^\]]*\])', r):
        if not part.strip(): continue
        gi += 1
        if part.startswith('['):
            rows.append('%02d.%02d.clr | %s | {%s} [clear text on the leaf]' % (ri, gi, part, part[1:-1].replace('_', ' '))); continue
        for si, tk in enumerate(part.split(), 1):
            pos = '%02d.%02d.%02d' % (ri, gi, si)
            if tk in key: rows.append('%s | %s = %s | %s' % (pos, tk, key[tk], key[tk]))
            elif tk in words: rows.append('%s | %s = %s | %s [word sign]' % (pos, tk, words[tk], words[tk]))
            elif tk in nulls: rows.append('%s | %s = null | · [null, inferred from sense]' % (pos, tk))
            elif tk == '?': rows.append("%s | ? | [blot] [blotted sign, read as r from 'deside[r]o']" % pos)
            elif tk == 'q-a': rows.append('%s | q-a = <name> | <name> [unidentified]' % pos)
            elif tk == 'qa': rows.append('%s | qa = <V.S.?> | <V.S.?> [unidentified; V.S. is a guess]' % pos)
            elif tk in ('ff', 'q~', 'S', 'V.'): rows.append('%s | %s = <%s> | <%s> [unidentified]' % (pos, tk, tk, tk))
            else: rows.append('%s | %s = ? | ? [unmapped]' % (pos, tk))
p, al = portal('r5457')
check(rows == al, 'portal alignment regenerated from transcription v2 + key matches (%d rows)' % len(rows))

add = rd('issue/comment_3333_addition_heldout_quale.md').strip('\n')
check(add in p['additional_notes'], 'addition supplied by M. Hammarlind (held-out test, q-a = quale) is included verbatim in portal additional_notes')
check(add in rd('portal/r5457_portal_fields.md'), 'the same addition is included verbatim in the portal fields guide')
check(sha('issue/comment_3333_addition_heldout_quale.md') == '84d0d0a6a7c92f2a453a84699ac76dd03ba2384e173ac764ddc52c5c2fd8f1a2', 'addition file unchanged (SHA-256 84d0d0a6...)')
tot = re.search(r'\| Total \| (\d+) \| (\d+) \((\d+)%\)', add)
folds = re.findall(r'^\| [\d, ]+ \| (\d+) \| (\d+) \| (-?\d+) \| (-?\d+) \|$', add, re.M)
if tot and len(folds) == 4:
    ls = sum(int(f[0]) for f in folds); ag = sum(int(f[1]) for f in folds)
    check(ls == int(tot.group(1)) and ag == int(tot.group(2)) and round(100 * ag / ls) == int(tot.group(3)), 'held-out table adds up: %d/%d letter signs agree = %d%%' % (ag, ls, round(100 * ag / ls)))
    check(all(int(f[2]) > int(f[3]) for f in folds), 'each held-out fold: real score above the best of 2,000 shuffled keys')
else:
    check(False, 'held-out table found in the addition')
sol = rd('issue/solution_2413_R5457_ready.txt')
m1 = re.search(r'v1: real text (-?\d+(?:\.\d+)?).*?best of two shuffles (-?\d+(?:\.\d+)?)', sol)
m2 = re.search(r'v2: real (-?\d+(?:\.\d+)?); best of six shuffles (-?\d+(?:\.\d+)?)', sol)
check(bool(m1) and float(m1.group(1)) > float(m1.group(2)), 'blind v1 solver control in #3333: real %s vs best shuffle %s' % (m1.groups() if m1 else ('?', '?')))
check(bool(m2) and float(m2.group(1)) > float(m2.group(2)), 'v2 solver control in #3333: real %s vs best shuffle %s' % (m2.groups() if m2 else ('?', '?')))
check_policy()
finish()
