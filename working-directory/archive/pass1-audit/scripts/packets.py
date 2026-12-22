import json,os,re,collections,xml.etree.ElementTree as ET,glob
M='/mnt/project-files/matrix/v2/data';OUT='/mnt/project-files/audit/packets';os.makedirs(OUT,exist_ok=True)
CORP=['torah','fp','lp','wr','nt','dc']
KEEP=['id','ref','end','heb','gloss','claim','speaker','addressee','evaluations','subject','form','setting','purposes','priority','links','divergence','metaCandidate','ambiguity','flag','meta','keyTerms']
mech=json.load(open('/root/audit/out/mech3.json'))
cand=collections.defaultdict(list)
for k in ['link_words_in_neither','link_words_not_in_target','link_target_missing','heb_not_verbatim','priority_heb_not_in_range']:
    for s in mech.get(k,[]): cand[re.split(r'[: ]',s)[0]].append(f'{k}: {s}')
# morphology
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
def wlc(b):
    d={}
    for v in ET.parse(f'/root/src/morphhb/wlc/{b}.xml').getroot().iter(NS+'verse'):
        d[v.get('osisID').split('.',1)[1]]=' '.join(f"{re.sub(chr(91)+chr(0x591)+'-'+chr(0x5AF)+chr(0x5BD)+chr(93),'',''.join(w.itertext()))}[{w.get('lemma')}|{w.get('morph')}]" for w in v if w.tag==NS+'w')
    return d
NT='Matt Mark Luke John Acts Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm Heb Jas 1Pet 2Pet 1John 2John 3John Jude Rev'.split()
ntf=dict(zip(NT,sorted(glob.glob('/root/src/sblgnt/*-morphgnt.txt'))))
def gnt(b):
    d=collections.OrderedDict()
    for l in open(ntf[b]):
        p=l.split(); d.setdefault(f'{int(p[0][2:4])}.{int(p[0][4:6])}',[]).append(f'{p[3]}[{p[6]}|{p[1]}{p[2]}]')
    return {k:' '.join(v) for k,v in d.items()}
units=[];TARGET=80
for c in CORP:
    E=json.load(open(f'{M}/{c}.json'))
    byb=collections.OrderedDict()
    for e in E: byb.setdefault(e['book'],[]).append(e)
    for b,es in byb.items():
        T=json.load(open(f'{M}/text/{b}.json'))
        mor=wlc(b) if os.path.exists(f'/root/src/morphhb/wlc/{b}.xml') and c!='dc' else (gnt(b) if b in ntf else {})
        n=max(1,round(len(es)/TARGET)); size=-(-len(es)//n)
        for i in range(n):
            part=es[i*size:(i+1)*size]
            if not part: continue
            uid=f"{b}-{i+1:02d}"
            keys=list(T.keys()); a=keys.index(part[0]['ref'].split('.',1)[1]); z=max(keys.index(e['end'].split('.',1)[1]) for e in part)
            vv=keys[a:z+1]
            with open(f'{OUT}/{uid}.text.tsv','w') as f:
                for k in vv: f.write(f"{b}.{k}\tORIG\t{T[k][0]}\n{b}.{k}\tENG\t{T[k][1] or '[no English shown in matrix]'}\n" + (f"{b}.{k}\tMORPH\t{mor[k]}\n" if k in mor else ''))
            slim=[{k:e.get(k) for k in KEEP if e.get(k) not in (None,[],'')} for e in part]
            for s in slim:
                if s['id'] in cand: s['_mechanical_candidates']=cand[s['id']]
            json.dump(slim,open(f'{OUT}/{uid}.entries.json','w'),ensure_ascii=False,indent=0)
            units.append({'unit':uid,'corpus':c,'book':b,'entries':len(part),'verses':len(vv),'first':part[0]['id'],'last':part[-1]['id'],'kb':round((os.path.getsize(f'{OUT}/{uid}.text.tsv')+os.path.getsize(f'{OUT}/{uid}.entries.json'))/1024)})
json.dump(units,open(f'{OUT}/../units.json','w'),indent=0)
print(len(units),sum(u['kb'] for u in units),max(u['kb'] for u in units))
for c in CORP: print(c,sum(1 for u in units if u['corpus']==c))
