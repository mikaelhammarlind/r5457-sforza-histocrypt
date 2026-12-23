import re,hashlib,collections,difflib,sys
src=open('/home/box/agent-data/agents/50fbdeaf-bd3e-4662-835a-2457bcdc06c4/attachments/4eb4b45aab93966a4a5397e7e8de620251a6a85198f95015b21729d777d5dbe4.txt',encoding='utf-8').read()
blocks=re.findall(r'```\n(.*?)```',src,re.S)
keyb,trb,decb=blocks
key={};conf=collections.defaultdict(set)
kl=keyb.split('\n')[0]
for p,s in re.findall(r"(\w)='([^']*)'",kl):
    for sym in s.split(): conf[sym].add(p); key[sym]=p
words={'qp':'CHE','qz':'COMO','qzb':'NON','q=':'PER','22':'ET','q"':'QUELLO'}
for w,v in words.items(): conf[w].add(v)
nulls=['9-','tt','tttp','bz']
for n in nulls: conf[n].add('·')
print('KEY entries',len(key),'letters',len(set(key.values())))
print('MULTI-VALUE symbols:',{k:v for k,v in conf.items() if len(v)>1})
hom=collections.defaultdict(list)
for s,p in key.items(): hom[p].append(s)
print('homophones per letter:',{p:len(v) for p,v in sorted(hom.items())})
labl=keyb.split('Label descriptions:')[1]
rows=[l for l in trb.split('\n') if l.strip()]
print('rows',len(rows))
unk={'ff','q~','S','V.','q-a','qa','?'}
cnt=collections.Counter();toks_rows=[]
for r in rows:
    t=re.sub(r'\[[^\]]*\]',' ',r).split(); toks_rows.append(t); cnt.update(t)
print('TOTAL tokens',sum(cnt.values()),'unique',len(cnt))
print('COUNTS',sorted(cnt.items(),key=lambda x:-x[1]))
allk=set(key)|set(words)|set(nulls)
print('in key unused:',sorted(s for s in allk if s not in cnt))
print('used not in key (unknowns):',{s:cnt[s] for s in cnt if s not in allk})
print('letter-symbol occurrences:',{p:{s:cnt[s] for s in v} for p,v in sorted(hom.items())})
print('word signs:',{w:cnt[w] for w in words},'nulls:',{n:cnt[n] for n in nulls})
# label descriptions coverage
labsyms=set(re.findall(r'(?:^|;|,)\s*([^\s=;,]+(?: \([^)]*\))?)\s*(?:=|plain|bar|reversed|lightning|double|caret|v;|o with|c joined|bar with|c with|two|cross|pi|stroke|o on|loop|circle|T with|inverted|dotted|\|)',labl))
print('label raw (first tokens):',sorted(labsyms))
# decode
dec=[];
for r in rows:
    out=[]
    for part in re.split(r'(\[[^\]]*\])',r):
        if part.startswith('['): out.append(' {'+part[1:-1].replace('_',' ')+'} '); continue
        for t in part.split():
            if t in key: out.append(key[t])
            elif t in words: out.append(' '+words[t]+' ')
            elif t in nulls: out.append('·')
            else: out.append(' <'+t+'> ')
    dec.append(''.join(out))
st=[re.sub(r'^\d\d ','',l) for l in decb.split('\n') if l.strip()]
norm=lambda s:re.sub(r'\s+','',s)
for i,(a,b) in enumerate(zip(dec,st),1):
    ok=norm(a)==norm(b); sp=re.sub(r'\s+',' ',a.strip())==re.sub(r'\s+',' ',b.strip())
    print(f'ROW {i:02d} nospace_equal={ok} spacing_equal={sp}')
    if not ok:
        print('  MECH :',norm(a)); print('  STATED:',norm(b))
        for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,norm(a),norm(b),autojunk=False).get_opcodes():
            if op!='equal': print('   ',op,repr(norm(a)[i1:i2]),'->',repr(norm(b)[j1:j2]))
    elif not sp: print('  MECH :',a.strip()); print('  STATED:',b.strip())
for name,s in [('block',trb),('block-no-trailing-nl',trb.rstrip('\n')),('rows-joined',"\n".join(rows)),('rows+nl',"\n".join(rows)+"\n")]:
    print('SHA',name,hashlib.sha256(s.encode()).hexdigest())
