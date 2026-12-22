import json,re,unicodedata as U,collections,os
M='/mnt/project-files/matrix/v2/data'
N=lambda s:U.normalize('NFC',s or '')
E=[];[E.extend(json.load(open(f'{M}/{c}.json'))) for c in ['torah','fp','lp','wr','nt','dc']]
books=collections.OrderedDict()
for e in E: books.setdefault(e['book'],[]).append(e)
TXT={b:json.load(open(f'{M}/text/{b}.json')) for b in books}
def key(r): p=r.split('.'); return p[0],'.'.join(p[1:3])
order={b:list(TXT[b].keys()) for b in books}; pos={b:{k:i for i,k in enumerate(order[b])} for b in books}
heb_strip=lambda s:re.sub(r'[֑-ׇ]','',N(s).replace('־',' '))
def gk(s): s=U.normalize('NFD',N(s)); s=''.join(c for c in s if not U.combining(c)); return s.lower()
def norm(s): s=re.sub(r'[⸀-⸥⟦⟧\[\]]','',N(s)); return gk(heb_strip(s))
R=collections.defaultdict(list); fields=collections.Counter()
ids=collections.Counter(e['id'] for e in E)
R['dup_ids']=[i for i,c in ids.items() if c>1]
def span(e):
    b=e['book']; s=key(e['ref'])[1]; t=key(e['end'])[1]
    if s not in pos[b] or t not in pos[b]: return None
    return [order[b][i] for i in range(pos[b][s],pos[b][t]+1)]
cover={b:set() for b in books}
for e in E:
    for f in e: fields[f]+=1
    b=e['book']; sp=span(e)
    if sp is None: R['bad_range'].append(e['id']); continue
    if len(sp)>40: R['very_long_range'].append(f"{e['id']}-{e['end']} ({len(sp)} vv)")
    cover[b].update(sp)
    text=norm(' '.join(TXT[b][k][0] if b not in('2Esd','1En','Jub') else TXT[b][k][0] for k in sp))
    def chk(s,label):
        for p in [p.strip() for p in re.split(r'…|\.\.\.',N(s or '')) if p.strip()]:
            if norm(p) not in text: R[label].append(f"{e['id']}: {p[:50]}")
    chk(e.get('heb'),'heb_not_verbatim')
    for p in e.get('purposes') or []: chk(p.get('heb'),'purpose_heb_not_in_range')
    if e.get('priority'): chk(e['priority'].get('heb'),'priority_heb_not_in_range')
for b in books:
    unc=[k for k in order[b] if k not in cover[b]]
    if unc: R['uncovered'].append(f"{b}: {len(unc)} verses: {', '.join(unc[:25])}")
# links: target exists; quoted original words in note present in target or source
alltxt={}
for b in TXT:
    for k,v in TXT[b].items(): alltxt[f'{b}.{k}']=norm(v[0])
lk=0;bad_t=0;miss_words=[]
tok=re.compile(r'[א-ת֑-ׇ־]+(?:\s+[א-ת֑-ׇ־]+)*|[Ͱ-Ͽἀ-῿]+(?:\s+[Ͱ-Ͽἀ-῿]+)*')
for e in E:
    src=norm(' '.join(TXT[e['book']][k][0] for k in (span(e) or [])))
    for l in e.get('links') or []:
        lk+=1; r=l.get('ref','')
        rr=re.match(r'^([1-4]?[A-Za-z]+[0-9]*)\.(\d+)\.(\d+)',r)
        if not rr or f'{rr[1]}.{rr[2]}.{rr[3]}' not in alltxt: bad_t+=1; R['link_target_missing'].append(f"{e['id']} -> {r}"); continue
        tgt=' '.join(alltxt.get(f'{rr[1]}.{rr[2]}.{int(rr[3])+d}','') for d in (-2,-1,0,1,2))
        for m in tok.findall(l.get('note') or ''):
            w=[x for x in norm(m).split() if len(x)>=3]
            if not w: continue
            # word present in target window (consonantal/unaccented, allow prefixes) 
            hit=sum(1 for x in w if x in tgt)
            if hit==0 and not any(x in src for x in w): R['link_words_in_neither'].append(f"{e['id']} -> {r}: {m[:40]}")
            elif hit==0: R['link_words_not_in_target'].append(f"{e['id']} -> {r}: {m[:40]}")
R['fields']=dict(fields); R['n_entries']=len(E); R['n_links']=lk
R['flags']=sum(1 for e in E if e.get('flag')); R['with_meta']=sum(1 for e in E if e.get('meta'))
R['metaCandidate']=sum(1 for e in E if e.get('metaCandidate'))
json.dump(R,open('/root/audit/out/mech3.json','w'),ensure_ascii=False,indent=1)
for k,v in R.items():
    print(k, len(v) if isinstance(v,list) else v)
for k in ['uncovered','heb_not_verbatim','link_target_missing','link_words_in_neither','link_words_not_in_target','purpose_heb_not_in_range','priority_heb_not_in_range','bad_range']:
    print('==',k); print('\n'.join(R.get(k,[])[:12]))
