import json,re,unicodedata as U,collections,glob,os
M='/mnt/project-files/matrix/v2/data';S='/root/src'
N=lambda s:U.normalize('NFC',s or '')
NT='Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split()
files=sorted(glob.glob(f'{S}/sblgnt/*-morphgnt.txt'))
def g(s): s=N(s); s=re.sub(r'[⸀⸁⸂⸃⸄⸅⸆⸇⸈⸉⸊⸋⸌⸍⸎⸏⸐⸑⸒⸓⸔⸕⸖⸗⸘⸙⸚⸛⸜⸝⸞⸟⸠⸡⸢⸣⸤⸥\[\]]','',s); s=re.sub(r'[^\w\s]',' ',s); return ' '.join(s.lower().split())
out=collections.defaultdict(list);stats={}
A=json.load(open(f'{S}/ASV.json'));ab=A['books'][39:66]
for b,f,ab_ in zip(NT,files,ab):
    ref=collections.OrderedDict()
    for l in open(f):
        p=l.split(); bcv=p[0]; ref.setdefault(f'{int(bcv[2:4])}.{int(bcv[4:6])}',[]).append(p[3])
    T=json.load(open(f'{M}/text/{b}.json'))
    mm=[k for k in ref if k in T and g(T[k][0])!=g(' '.join(ref[k]))]
    miss=[k for k in ref if k not in T]
    for k in mm[:5]: out['nt_text_mismatch'].append({'ref':f'{b}.{k}','m':g(T[k][0])[:90],'r':g(' '.join(ref[k]))[:90]})
    # ASV parity per chapter
    asv={f"{c['chapter']}.{v['verse']}":v['text'] for c in ab_['chapters'] for v in c['verses']}
    gc=collections.Counter(k.split('.')[0] for k in ref); ac=collections.Counter(k.split('.')[0] for k in asv)
    par=[f"{b} {c}: SBLGNT {gc.get(c,0)} / ASV {ac.get(c,0)}" for c in sorted(set(gc)|set(ac),key=int) if gc.get(c,0)!=ac.get(c,0)]
    out['nt_parity']+=par
    noeng=[k for k in T if not T[k][1]]; out['nt_no_english']+= [f'{b}.{k}' for k in noeng]
    asv_only=[k for k in asv if k not in T]; out['asv_verses_not_shown']+=[f'{b}.{k}: '+asv[k][:80] for k in asv_only]
    stats[b]=dict(verses=len(T),sbl=len(ref),mismatch=len(mm),missing=len(miss))
json.dump({'stats':stats,'out':out},open('/root/audit/out/mech2_nt.json','w'),ensure_ascii=False,indent=1)
print({k:len(v) for k,v in out.items()}); print(json.dumps(out['nt_text_mismatch'][:4],ensure_ascii=False)); print('\n'.join(out['nt_parity'])); print('\n'.join(out['asv_verses_not_shown'][:30])); print(out['nt_no_english'][:30])
