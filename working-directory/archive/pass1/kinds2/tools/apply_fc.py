import json,glob,collections,sys
D='/home/user/build/data/'
F=['narrative','conversation','sermon','letter','poetry','vision','parable','genealogy','law','superscription']
C=['fulfillment','prophecy','covenant','promise','blessing_curse','warning','command','confession','lament','petition','prayer','wisdom','doctrine','history']
R={}
for f in sorted(glob.glob('/mnt/project-files/matrix/kinds2/out/c*.json')):
  d=json.load(open(f)); assert d.get('complete'),f
  for k,v in d['passages'].items(): R[k]=v
bad=[];FC=collections.Counter();CC=collections.Counter();n=0;nofit=[]
for c in ['torah','fp','lp','wr','nt','dc']:
  p=D+c+'.json'; d=json.load(open(p)); es=d['entries'] if isinstance(d,dict) else d
  for e in es:
    r=R.get(e['id'])
    if not r: bad.append(e['id']); continue
    fo=r.get('form','');co=r.get('content','');al=r.get('alsoContent','') or ''
    if isinstance(al,list): al=al[0] if al else ''
    assert fo in F+[''] and co in C+[''] and al in C+[''],(e['id'],fo,co,al)
    e['kind']={'form':fo,'content':co,'also':al,'fulfils':r.get('fulfils','') or '','basis':r.get('basis',''),'nofit':r.get('nofit','') or ''}
    FC[fo]+=1;CC[co]+=1;n+=1
    if not fo: nofit.append((e['id'],r.get('nofit','')))
  json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'))
print(n,'missing',len(bad),bad[:5]);print(FC);print(CC)
json.dump(nofit,open('/mnt/project-files/matrix/kinds2/nofit.json','w'),ensure_ascii=False,indent=0)
