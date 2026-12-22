"""Build data/words2.json + data/wordlinks2.json (second glossary: Greek deuterocanon) from glossary2/out/h*.json."""
import json,glob,re,sys
D=sys.argv[1] if len(sys.argv)>1 else '/home/user/build/data/'
G='/mnt/project-files/matrix/glossary2/'
B={}
for f in glob.glob(G+'batches/h*.json'):
  for it in json.load(open(f)): B[it['id']]=it
R=[]
for f in sorted(glob.glob(G+'out/h*.json')): R+=json.load(open(f))
def txt(v):
  if v is None: return ''
  if isinstance(v,str): return v
  if isinstance(v,list): return ' '.join(txt(x) for x in v)
  if isinstance(v,dict): return ' '.join(txt(x) for k,x in v.items() if not (isinstance(x,str) and x.startswith('http')) and k not in ('url','urls','source'))
  return str(v)
def urls(d):
  out=[]
  if isinstance(d,dict):
    for k,v in d.items():
      for u in (v if isinstance(v,list) else [v]):
        if isinstance(u,str) and u.startswith('https://'): out.append(u)
  return list(dict.fromkeys(out))
def lex(l):
  if isinstance(l,str): return {'source':'','text':l,'urls':[]}
  return {'source':l.get('source',''),'text':txt({k:v for k,v in l.items() if k!='source'}),'urls':urls(l)}
def occ(o): return o['ref'] if isinstance(o,dict) else o
def nt(v):
  if v is None: return ''
  if isinstance(v,str): return v
  refs=v.get('refs') or []
  s=('Occurs in the New Testament: '+', '.join(map(txt,refs))+'.') if v.get('occurs') else 'Does not occur in the New Testament.'
  return (s+' '+txt(v.get('note'))).strip()
def unc(u):
  if not u: return None
  if isinstance(u,str): return {'note':u,'proposals':[]}
  return {'note':txt(u.get('note')),'proposals':[{'meaning':txt(p.get('meaning')),'basis':txt(p.get('basis'))} if isinstance(p,dict) else {'meaning':txt(p),'basis':''} for p in u.get('proposals') or []]}
SW='https://github.com/nathans/lxx-swete'
W=[];link={}
for r in R:
  if r.get('status')=='not rare': continue
  b=B.get(r['id'],{})
  sw=[o.get('swete') for o in r.get('occurrences') or [] if isinstance(o,dict) and o.get('swete')]
  w={'id':'D_'+re.sub(r'[^0-9A-Za-zͰ-Ͽἀ-῿]','_',r['id'][3:]),'lemma':r['lemma'],'tr':r.get('transliteration',''),'pos':r.get('pos',''),'test':'dc',
     'count':r.get('count'),'occ':[occ(o) for o in r.get('occurrences') or []],'passages':r.get('passages') or [],'meaning':txt(r.get('meaning')),
     'lex':[lex(l) for l in r.get('lexicons') or []],'nt':nt(r.get('nt')),'heb':txt(r.get('hebrew')) or None,'unc':unc(r.get('uncertainty')),
     'notes':[txt(r[k]) for k in ('meaningBasis','reason','lemma_correction') if r.get(k)],'swete':sw,'countUrls':[SW],'status':r['status']}
  W.append(w)
  for p in w['passages']:
    for lm in {r['lemma'],b.get('lemma',r['lemma'])}: link.setdefault(p,{})[lm]=w['id']
import unicodedata
W.sort(key=lambda w:''.join(c for c in unicodedata.normalize('NFD',w['lemma'].lower()) if unicodedata.category(c)[0]=='L'))
json.dump({'words':W},open(D+'words2.json','w'),ensure_ascii=False,separators=(',',':'))
json.dump(link,open(D+'wordlinks2.json','w'),ensure_ascii=False,separators=(',',':'))
print('words',len(W),'passages',len(link))
