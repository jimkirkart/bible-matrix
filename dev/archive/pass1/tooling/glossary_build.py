"""Build data/words.json (glossary of words occurring once in their testament) from glossary/out/g*.json,
and a map passage-id -> {listed lemma: word id} used by index.html to link key terms."""
import json,glob,re,sys
D=sys.argv[1] if len(sys.argv)>1 else '/home/user/build/data/'
G='/mnt/project-files/matrix/glossary/'
B={}
for f in glob.glob(G+'batches/g*.json'):
  for it in json.load(open(f)): B[it['id']]=it
R=[]
for f in sorted(glob.glob(G+'out/g*.json')): R+=json.load(open(f))
URLK=('url','scan','markupUrl','urls','source_url','link')
STRONG='https://raw.githubusercontent.com/openscriptures/HebrewLexicon/master/HebrewStrong.xml'
def urls(d):
  out=[]
  for k in URLK:
    v=d.get(k)
    for u in (v if isinstance(v,list) else [v]):
      if isinstance(u,str) and u.startswith('https://') and u not in out: out.append(u)
  return out
def txt(v):
  if v is None: return ''
  if isinstance(v,str): return v
  if isinstance(v,list): return ' '.join(txt(x) for x in v)
  if isinstance(v,dict): return ' '.join(txt(x) for k,x in v.items() if k not in URLK+('source',) and not (isinstance(x,str) and x.startswith('http')))
  return str(v)
def lex(l):
  if isinstance(l,str): return {'source':'','text':l,'urls':[]}
  u=urls(l); s=l.get('source','')
  if not u and 'Strong' in s: u=[STRONG]
  return {'source':s,'text':txt({k:v for k,v in l.items() if k not in ('source',)}),'urls':u}
def vers(v):
  if v is None: return []
  if isinstance(v,str): return [{'text':v,'urls':[]}]
  if isinstance(v,dict): return [{'text':txt(v),'urls':urls(v)+([v['source']] if isinstance(v.get('source'),str) and v['source'].startswith('https://') else [])}]
  return [x for i in v for x in vers(i)]
def unc(u):
  if not u: return None
  if isinstance(u,str): return {'note':u,'proposals':[]}
  return {'note':txt(u.get('note')),'proposals':[{'meaning':txt(p.get('meaning')),'basis':txt(p.get('basis'))} if isinstance(p,dict) else {'meaning':txt(p),'basis':''} for p in u.get('proposals') or []]}
NOTEK=['note','notes','textual_note','matchNote','relatedNote','lemmaNote','matching_note']
CNT=['morphology_source','countSource','count_source','countBasis','attestation','sources']
W=[];link={}
for r in R:
  if r.get('status')=='not rare': continue
  wid=r['id']; b=B.get(wid,{})
  test=b.get('testament') or ('nt' if wid.startswith('G') or re.search('[Ͱ-Ͽἀ-῿]',r['lemma']) else 'ot')
  cu=[]
  for k in CNT:
    v=r.get(k)
    for x in (v if isinstance(v,list) else [v]):
      if isinstance(x,str) and x.startswith('https://'): cu.append(x)
      elif isinstance(x,dict): cu+=[u for u in urls(x)+[y for y in x.values() if isinstance(y,str) and y.startswith('https://')]]
  cu=list(dict.fromkeys(cu))[:3]
  excl=set(r.get('excluded_passages') or [])
  ps=[p for p in r['passages'] if p not in excl]
  w={'id':re.sub(r'[^A-Za-z0-9]','_',wid) if not wid.startswith('G:') else 'G_'+wid[2:],'lemma':r['lemma'],'tr':r.get('transliteration',''),'pos':r.get('pos',''),
     'test':test,'count':r.get('count'),'occ':r.get('occurrences') or [],'passages':ps,'meaning':txt(r.get('meaning')),
     'lex':[lex(l) for l in r.get('lexicons') or []],'ver':vers(r.get('versions')),'unc':unc(r.get('uncertainty')),
     'notes':[txt(r[k]) for k in NOTEK if r.get(k)],'countUrls':cu,'status':r['status'],'listed':b.get('lemma',r['lemma'])}
  W.append(w)
  for p in ps:
    for lm in {w['listed'],w['lemma']}|{txt(r.get(k)) for k in ('listed_lemma','lemmaAsListed','lemma_as_listed') if r.get(k)}:
      link.setdefault(p,{})[lm]=w['id']
W.sort(key=lambda w:(w['test']!='ot',w['lemma']))
json.dump({'words':W},open(D+'words.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(link,open(D+'wordlinks.json','w'),ensure_ascii=False,separators=(',',':'))
print('words',len(W),'ot',sum(w['test']=='ot' for w in W),'nt',sum(w['test']=='nt' for w in W),'passages linked',len(link))
