"""Glossary 2 worklist: distinct Greek key-term lemmas of the 17 Greek deuterocanonical books, with a rough stem hit count in Swete's whole Septuagint (guide only; analysts verify)."""
import json,re,glob,os,unicodedata,collections
G='/mnt/project-files/matrix/glossary2/'; D='/home/user/build/data/'
GREEK=['Tob','Jdt','EsthGk','Wis','Sir','Bar','EpJer','PrAzar','Sus','Bel','1Macc','2Macc','3Macc','4Macc','1Esd','PrMan','Ps151']
def norm(s):
  s=unicodedata.normalize('NFD',s.lower()); return ''.join(c for c in s if unicodedata.category(c)[0]=='L').replace('ς','σ')
toks=collections.defaultdict(set)
for f in glob.glob(G+'src/swete/*.txt'):
  bk=os.path.basename(f)
  for l in open(f,encoding='utf-8'):
    p=l.rstrip('\n').split(' ',1)
    if len(p)==2: toks[norm(p[1])].add((bk,p[0]))
END=['ομαι','ευω','οω','εω','αω','ιζω','ω','ος','ον','ης','ις','η','α','ευς','ων','ας','ους','υς','μι']
def stem(n):
  for e in sorted(END,key=len,reverse=True):
    if n.endswith(e) and len(n)-len(e)>=3: return n[:-len(e)]
  return n
L=collections.OrderedDict()
for e in json.load(open(D+'dc.json')):
  if e['book'] not in GREEK: continue
  for k in e.get('keyTerms') or []:
    lm=(k.get('lemma') or '').strip()
    if not re.search('[Ͱ-Ͽἀ-῿]',lm): continue
    w=L.setdefault(lm,{'id':'L2:'+norm(lm).replace(' ','_'),'lemma':lm,'gloss':k.get('gloss'),'passages':[]})
    if e['id'] not in w['passages']: w['passages'].append(e['id'])
items=list(L.values())
for w in items:
  n=norm(w['lemma']); 
  if ' ' in w['lemma']: w['autoStem']=None; w['autoVerses']=None; continue
  s=stem(n); w['autoStem']='^'+s
  vs=set()
  for t,v in toks.items():
    if t.startswith(s): vs|=v
  w['autoVerses']=len(vs)
ids=collections.Counter(w['id'] for w in items)
for w in items:
  if ids[w['id']]>1: w['id']+=':'+str(abs(hash(w['lemma']))%10000)
items.sort(key=lambda w:norm(w['lemma']))
N=20
for i in range(N): json.dump(items[i::N],open(G+f'batches/h{i+1:02d}.json','w'),ensure_ascii=False,indent=0)
c=collections.Counter(min(w['autoVerses'] or 99,5) for w in items)
print(len(items),'auto verse hits dist',sorted(c.items()),'phrases',sum(1 for w in items if w['autoStem'] is None))
