# Mechanical audit 1: original-language text fidelity against independent clones; English fidelity against scrollmapper; versification parity.
import json,re,unicodedata as U,collections,xml.etree.ElementTree as ET,glob,os,sys
M='/mnt/project-files/matrix/v2/data';SRC=os.path.expanduser('~/src')
N=lambda s:U.normalize('NFC',s or '')
res=collections.defaultdict(list)
OT=['Gen','Exod','Lev','Num','Deut','Josh','Judg','1Sam','2Sam','1Kgs','2Kgs','Isa','Jer','Ezek','Hos','Joel','Amos','Obad','Jonah','Mic','Nah','Hab','Zeph','Hag','Zech','Mal','Ps','Job','Prov','Ruth','Song','Eccl','Lam','Esth','Dan','Ezra','Neh','1Chr','2Chr']
NS='{http://www.bibletechnologies.net/2003/OSIS/namespace}'
acc=re.compile('[֑-ֽ֯׀׃]')
def strip_all(s): # consonants+vowels only, no punctuation, for robust compare
    s=N(s).replace(chr(0x5BE),' '); s=acc.sub('',s); s=re.sub(r'\{[PS]\}','',s); s=re.sub(r'[^ְ-ת\w]',' ',s); return ' '.join(s.split())
stats={}
for b in OT:
    T=json.load(open(f'{M}/text/{b}.json'))
    ref={}
    for v in ET.parse(f'{SRC}/morphhb/wlc/{b}.xml').getroot().iter(NS+'verse'):
        toks=[''.join(w.itertext()).replace('/','') for w in v if w.tag==NS+'w']
        ref[v.get('osisID').split('.',1)[1]]=strip_all(' '.join(toks))
    mism=[k for k in ref if k in T and strip_all(T[k][0])!=ref[k]]
    miss=[k for k in ref if k not in T]; extra=[k for k in T if k not in ref]
    noeng=[k for k in T if not T[k][1]]
    stats[b]=dict(verses=len(T),wlc=len(ref),text_mismatch=len(mism),missing=len(miss),extra=len(extra),no_english=len(noeng))
    for k in mism[:20]: res['ot_text_mismatch'].append({'ref':f'{b}.{k}','matrix':T[k][0][:80],'wlc':ref[k][:80]})
    if miss: res['ot_missing_verses'].append({'book':b,'verses':miss[:50]})
    if noeng: res['ot_no_english'].append({'book':b,'n':len(noeng),'verses':noeng[:40]})
# English OT vs JPS (scrollmapper) with reverential restoration
J=json.load(open(f'{SRC}/JPS.json'));jb={x['name']:x for x in J['books']}
JN=['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','I Samuel','II Samuel','I Kings','II Kings','Isaiah','Jeremiah','Ezekiel','Hosea','Joel','Amos','Obadiah','Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi','Psalms','Job','Proverbs','Ruth','Song of Solomon','Ecclesiastes','Lamentations','Esther','Daniel','Ezra','Nehemiah','I Chronicles','II Chronicles']
rest=lambda t:t.replace('HaShem','LORD').replace('G-d','God').replace('L-rd','Lord')
alt=0
for b,nm in zip(OT,JN):
    T=json.load(open(f'{M}/text/{b}.json'))
    for c in jb[nm]['chapters']:
        for v in c['verses']:
            k=f"{c['chapter']}.{v['verse']}"
            if k in T and T[k][1] and T[k][1]!=rest(v['text'].strip()): alt+=1; res['ot_english_altered'].append(f'{b}.{k}')
    # reverential forms remaining / restoration side effects
    for k,(o,e) in T.items():
        if e and re.search(r'HaShem|G-d|L-rd',e): res['ot_reverential_left'].append(f'{b}.{k}')
# raw JPS reverential substitution count and whether "Lord GOD" style forms (Adonai YHWH) are restorable
raw=json.dumps(J)
res['jps_raw_forms']={'HaShem':raw.count('HaShem'),'G-d':raw.count('G-d'),'L-rd':raw.count('L-rd'),'GOD (caps)':raw.count('GOD'),'Lord GOD':raw.count('Lord GOD')}
json.dump({'stats':stats,'res':res},open(os.path.expanduser('~/audit/out/mech1_ot.json'),'w'),ensure_ascii=False,indent=1)
print(json.dumps(stats)[:3000]);print({k:len(v) for k,v in res.items()}, res['jps_raw_forms'])
# chapter verse-count parity WLC vs JPS digital edition
par=[]
for b,nm in zip(OT,JN):
    T=json.load(open(f'{M}/text/{b}.json'))
    wc=collections.Counter(k.split('.')[0] for k in T)
    jc={str(c['chapter']):len(c['verses']) for c in jb[nm]['chapters']}
    for c in sorted(set(wc)|set(jc),key=lambda x:int(x)):
        if wc.get(c,0)!=jc.get(c,0): par.append(f"{b} {c}: WLC {wc.get(c,0)} / JPS-digital {jc.get(c,0)}")
json.dump(par,open(os.path.expanduser('~/audit/out/ot_parity.json'),'w'),indent=0)
print(len(par)); print('\n'.join(par))
