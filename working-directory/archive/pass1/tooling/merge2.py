# Merge all Pass-1 waves into schema v2 per-corpus data files, plus per-book texts, graph and index.
import json,glob,re,collections,unicodedata,os
W='/tmp/work';OUT='/tmp/build/data'
CORP=[('torah','Torah',['Gen','Exod','Lev','Num','Deut']),
 ('fp','Former Prophets',['Josh','Judg','1Sam','2Sam','1Kgs','2Kgs']),
 ('lp','Latter Prophets',['Isa','Jer','Ezek','Hos','Joel','Amos','Obad','Jonah','Mic','Nah','Hab','Zeph','Hag','Zech','Mal']),
 ('wr','Writings',['Ps','Job','Prov','Ruth','Song','Eccl','Lam','Esth','Dan','Ezra','Neh','1Chr','2Chr']),
 ('nt','New Testament',['Matt','Mark','Luke','John','Acts','Rom','1Cor','2Cor','Gal','Eph','Phil','Col','1Thess','2Thess','1Tim','2Tim','Titus','Phlm','Heb','Jas','1Pet','2Pet','1John','2John','3John','Jude','Rev']),
 ('dc','Deuterocanon, Orthodox and Ethiopian canons',['Tob','Jdt','EsthGk','Wis','Sir','Bar','EpJer','PrAzar','Sus','Bel','1Macc','2Macc','1Esd','PrMan','Ps151','3Macc','4Macc','2Esd','1En','Jub'])]
BOOKS=[b for _,_,bs in CORP for b in bs];CORPUS={b:k for k,_,bs in CORP for b in bs}
# ---- texts and verse order
ORD={};VERSES={};TXT={}
for b in BOOKS:
    vs=[]
    for line in open(f'{W}/text/{b}.txt',encoding='utf-8'):
        if '\t' not in line: continue
        k,t=line.rstrip('\n').split('\t',1);t=re.sub(r'\s*\{[PS]\}\s*',' ',t).strip()
        vs.append(k);TXT[k]=t
    VERSES[b]=vs
    for i,k in enumerate(vs): ORD[k]=(BOOKS.index(b),i)
# ---- English
J=json.load(open('/tmp/src/en/JPS.json'));A=json.load(open('/tmp/src/en/ASV.json'))
JN=['Genesis','Exodus','Leviticus','Numbers','Deuteronomy','Joshua','Judges','I Samuel','II Samuel','I Kings','II Kings','Isaiah','Jeremiah','Ezekiel','Hosea','Joel','Amos','Obadiah','Jonah','Micah','Nahum','Habakkuk','Zephaniah','Haggai','Zechariah','Malachi','Psalms','Job','Proverbs','Ruth','Song of Solomon','Ecclesiastes','Lamentations','Esther','Daniel','Ezra','Nehemiah','I Chronicles','II Chronicles']
JB=[b for b in BOOKS if CORPUS[b]!='nt']
JB=['Gen','Exod','Lev','Num','Deut','Josh','Judg','1Sam','2Sam','1Kgs','2Kgs','Isa','Jer','Ezek','Hos','Joel','Amos','Obad','Jonah','Mic','Nah','Hab','Zeph','Hag','Zech','Mal','Ps','Job','Prov','Ruth','Song','Eccl','Lam','Esth','Dan','Ezra','Neh','1Chr','2Chr']
def restore(t): # printed JPS 1917 forms (digital edition substitutes reverential spellings)
    t=t.replace('HaShem','LORD').replace('G-d','God').replace('L-rd','Lord');return t
ENG={}
jb={x['name']:x for x in J['books']}
for code,nm in zip(JB,JN):
    for c in jb[nm]['chapters']:
        for v in c['verses']: ENG[f"{code}.{c['chapter']}.{v['verse']}"]=restore(v['text'].strip())
NTB=CORP[4][2]
for code,bk in zip(NTB,A['books'][39:66]):
    for c in bk['chapters']:
        for v in c['verses']: ENG[f"{code}.{c['chapter']}.{v['verse']}"]=v['text'].strip()
K=json.load(open('/tmp/src/en/KJVA.json'));kb={b['name']:b for b in K['books']}
def kj(name,code,vmap=lambda c,v:(c,v)):
    for c in kb[name]['chapters']:
        for v in c['verses']:
            cc,vv=vmap(c['chapter'],v['verse'])
            if cc is not None: ENG.setdefault(f"{code}.{cc}.{vv}",v['text'].strip())
for nm,code in [('Tobit','Tob'),('Judith','Jdt'),('Wisdom','Wis'),('Sirach','Sir'),('I Maccabees','1Macc'),('II Maccabees','2Macc'),('I Esdras','1Esd'),('Prayer of Manasses','PrMan'),('Susanna','Sus'),('Bel and the Dragon','Bel')]: kj(nm,code)
kj('Baruch','Bar',lambda c,v:(c,v) if c<=5 else (None,None))
kj('Baruch','EpJer',lambda c,v:(1,v-1) if c==6 else (None,None))
kj('Prayer of Azariah','PrAzar',lambda c,v:(3,v+23))
ENGONLY={'2Esd','1En','Jub'}
missing_eng=0
for b in BOOKS:
    d={}
    for k in VERSES[b]:
        e=None if b in ENGONLY else ENG.get(k);missing_eng+= e is None and b not in ENGONLY
        d[k.split('.',1)[1]]=[TXT[k],e]
    json.dump(d,open(f'{OUT}/text/{b}.json','w'),ensure_ascii=False,separators=(',',':'))
print('verses',len(ORD),'missing english',missing_eng)
# ---- entries
def vkey(r):
    m=re.match(r'^([1-3]?[A-Za-z0-9]*[A-Za-z]+[0-9]*)\.(\d+)\.(\d+[a-z]?\d*)',r);return f'{m[1]}.{m[2]}.{m[3]}' if m else None
ents=[]
torah=json.load(open('/mnt/project-files/matrix/data/torah.json'))
tags={}
for f in glob.glob(f'{W}/tag_out_*.json'): tags.update(json.load(open(f)))
for e in torah:
    p=e.pop('purpose',None);se=e.pop('speakerEval',None)
    e['purposes']=[p] if p else []
    ev=[]
    if se:
        if isinstance(se,dict): ev.append({'evaluator':se.get('evaluator') or se.get('by') or 'text','of':se.get('of') or (e['speaker'].get('name') or ''),'ref':se.get('ref') or e['ref'],'note':se.get('note') or se.get('text') or json.dumps(se,ensure_ascii=False)})
        else: ev.append({'evaluator':'text','of':e['speaker'].get('name') or '','ref':e['ref'],'note':str(se)})
    e['evaluations']=ev
    t=tags.get(e['id'],{});e['topics']=t.get('topics',[]);e['keyTerms']=t.get('keyTerms',[])
    e['speaker'].setdefault('mediator',None);e.setdefault('ambiguity',None)
    if e.get('priority') and 'kind' not in e['priority']: e['priority']['kind']='ranking'
    e['wave']='torah'
    ents.append(e)
for f in sorted(glob.glob(f'{W}/out/*.json')):
    w=os.path.basename(f)[:2]
    if w[0]=='T': continue
    for e in json.load(open(f)): e['wave']={'FP':'fp','LP':'lp','WR':'wr','NT':'nt','DC':'dc'}[w];ents.append(e)
# dedupe ids
seen=collections.Counter()
for e in ents:
    seen[e['id']]+=1
    if seen[e['id']]>1: e['id']+=f"_{seen[e['id']]}"
# normalize
def fam(l):
    l=l.lower()
    R=[('Heading and superscription',r'superscription|heading|title|colophon|incipit|prologue'),
       ('Letter (epistolary)',r'letter|epistol|household code'),
       ('Vision and apocalyptic',r'vision|apocalyp|theophany|dream'),
       ('Parable and allegory',r'parabl|allegor|fable|riddle'),
       ('Prophetic oracle',r'oracle|woe|prophetic|messenger formula|judgment speech|indictment|sign-act|symbolic|taunt|day-of-yhwh|prediction'),
       ('Casuistic law',r'casuistic'),('Apodictic law',r'apodictic'),
       ('Ritual and cultic prescription',r'ritual|cultic|sacrific|offering|purity|festival calendar|priestly'),
       ('Psalm, hymn, lament, prayer',r'hymn|psalm|lament|prayer|thanksgiving|praise|petition|doxolog|litany|liturgy|imprecation|vow|benediction|confession'),
       ('Wisdom saying and reflection',r'proverb|wisdom|aphoris|saying|numerical|reflection|didactic|maxim'),
       ('Law (other)',r'\blaw|statute|stipulation|regulation|ordinance|legal|command'),
       ('Covenant, oath, blessing, curse',r'covenant|oath|curse|blessing'),
       ('Genealogy, list, census, itinerary',r'genealog|list|census|itinerar|catalog|boundar|register|roster|inventor|measurement|toledot'),
       ('Construction and building account',r'build|construct|tabernacle|architect'),
       ('Narrative',r'^(narrat|historical narr|first-person (plural )?(travel |memoir )?narr|miracle|story|report|account|notice|summary|regnal|aramaic narr|trial narr|memoir)'),
       ('Speech, dialogue, discourse',r'discourse|speech|sermon|dialogue|address|diatribe|argument|pronouncement|proclamation|disputation|controversy|trial|recital|retrospect|exhortation|paraenesis|admonition|instruction|teaching|announcement|promise|catena|citation'),
       ('Narrative',r'narrat|story|report|account|notice|summary|formula|anecdote|etiolog|fulfil'),
       ('Poetry (song, love poem, other)',r'poe|song|poetry|lyric|elegy|acrostic')]
    for n,rx in R:
        if re.search(rx,l): return n
    return 'Other'
PL={'nations':'nation'}
def ntopic(t):
    t=unicodedata.normalize('NFC',t).strip().lower().replace('_',' ').replace('-',' ');t=re.sub(r'\s+',' ',t)
    t=t.replace('fulfillment','fulfilment');return t
tc=collections.Counter(ntopic(t) for e in ents for t in e.get('topics') or [])
merge={}
for t in tc:
    for s in (t[:-1] if t.endswith('s') and not t.endswith('ss') else None, t[:-2] if t.endswith('es') else None, t[:-3]+'y' if t.endswith('ies') else None):
        if s and s in tc and s!=t: merge[t]=s;break
for e in ents:
    e['topics']=list(dict.fromkeys(merge.get(ntopic(t),ntopic(t)) for t in e.get('topics') or []))
    e['formFamily']=fam((e.get('form') or {}).get('label') or '')
    if isinstance(e.get('subject'),str): e['subject']=[e['subject']]
    p=e.get('priority')
    if p:
        if p.get('kind')=='gradation': p['kind']='ranking';p['note']=(p.get('note') or '')+' [Recorded by the reader as a gradation; normalized to the text\'s own ranking.]'
        p.setdefault('kind','ranking')
    e['purposes']=e.get('purposes') or []
    e['book']=vkey(e['ref']).split('.')[0]
# ---- link resolution
cover=collections.defaultdict(list)
for e in ents:
    s=ORD.get(vkey(e['ref']));t=ORD.get(vkey(e.get('end') or e['ref'])) or s
    if s: cover[s[0]].append((s[1],t[1],e['id']))
def fixref(r):
    r=r.strip();m=re.match(r'^[1-3]?[A-Za-z]+\.([1-3][A-Za-z]+\.\d+\.\d+)',r)
    if m: r=m[1]
    m=re.match(r'^([1-3]?[A-Za-z]+)\.(\d+)$',r)
    if m and m[1] in ('Phlm','Obad','Jude','2John','3John'): r=f'{m[1]}.1.{m[2]}'
    return r
inb=collections.defaultdict(list);res=0;unres=0
for e in ents:
    for l in e.get('links') or []:
        l['ref']=fixref(l['ref']);k=vkey(l['ref']);o=ORD.get(k) if k else None
        l['to']=[i for a,b,i in cover.get(o[0],[]) if a<=o[1]<=b and i!=e['id']] if o else []
        if l['to']: res+=1
        else: unres+=1
        for i in l['to']: inb[i].append({'from':e['id'],'type':l['type'],'note':l.get('note')})
for e in ents: e['inbound']=inb.get(e['id'],[])
print('entries',len(ents),'links resolved',res,'unresolved',unres)
# ---- write
for k,name,bs in CORP:
    E=[e for e in ents if CORPUS.get(e['book'])==k]
    E.sort(key=lambda e:(ORD.get(vkey(e['ref'])) or (99,0),e['id']))
    json.dump(E,open(f'{OUT}/{k}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(k,len(E))
def sp(e):
    a=vkey(e['ref']).split('.');b=vkey(e.get('end') or e['ref']).split('.')
    return f"{a[1]}:{a[2]}"+('' if a==b else (f"-{b[2]}" if a[1]==b[1] else f"-{b[1]}:{b[2]}"))
nodes=[[e['id'],e['book'],int(e['ref'].split('.')[1]),CORPUS[e['book']],sp(e),(e['claim'][:140]+('…' if len(e['claim'])>140 else ''))] for e in ents]
edges=[[e['id'],t,l['type']] for e in ents for l in e.get('links') or [] for t in l['to']]
json.dump({'nodes':nodes,'edges':edges},open(f'{OUT}/graph.json','w'),separators=(',',':'))
chap={b:max(int(v.split('.')[1]) for v in VERSES[b]) for b in BOOKS}
idx={'corpora':[{'key':k,'name':n,'books':bs} for k,n,bs in CORP],'chapters':chap,
     'topics':collections.Counter(t for e in ents for t in e['topics']).most_common(),
     'families':collections.Counter(e['formFamily'] for e in ents).most_common(),
     'topicMerges':merge,'counts':{'entries':len(ents),'links':sum(len(e['links']) for e in ents),'resolved':res,'edges':len(edges),
       'purposes':sum(len(e['purposes']) for e in ents),'priority':sum(1 for e in ents if e.get('priority')),'flags':sum(1 for e in ents if e.get('flag')),
       'meta':sum(1 for e in ents if e.get('meta')),'topics':len(set(t for e in ents for t in e['topics']))}}
json.dump(idx,open(f'{OUT}/index.json','w'),ensure_ascii=False,separators=(',',':'))
print(idx['counts']);print(idx['families'])
